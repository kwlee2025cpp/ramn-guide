#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Kangwon Lee
"""ramn_relay.py: share RAMN ECU A's slcan port with several programs (macOS).

macOS has no SocketCAN, so only one program at a time can open ECU A's
serial port. This relay opens the port once and serves the frames over TCP
with the socketcand text protocol (rawmode), so several python-can programs
can watch the bus at the same time.

Safety, by design:
  * LISTEN-ONLY. Nothing is ever written to the RAMN bus; anything a client
    sends after the handshake is read and thrown away.
  * Binds to 127.0.0.1 by default. A wildcard address (0.0.0.0 / ::) is
    refused unless you pass --allow-any. The socketcand protocol has no
    password and no encryption, so never expose it to a network you don't
    control.
  * At most --max-clients clients (default 4); each client's backlog is
    capped, and a slow client loses frames instead of slowing the others.

Usage:
  python ramn_relay.py /dev/cu.usbmodemXXXX
  python -m can.viewer -i socketcand -c can0 \
      --bus-kwargs host=127.0.0.1 port=29536 2>/dev/null

Needs python-can and pyserial. From "RAMN bench notes",
https://kwlee2025cpp.github.io/ramn-guide/ (unofficial, not affiliated
with Toyota). Kangwon Lee with help from Claude (Anthropic).
"""
import argparse
import queue
import signal
import socket
import sys
import threading

import can

WILDCARD = {"0.0.0.0", "::", ""}
HANDSHAKE_TIMEOUT_S = 10
MAX_HANDSHAKE_BYTES = 256
CLIENT_BACKLOG = 5000  # frames, about 13 s of RAMN traffic

ap = argparse.ArgumentParser(description="Listen-only socketcand relay for RAMN (ECU A slcan).")
ap.add_argument("port", help="ECU A serial port, e.g. /dev/cu.usbmodemXXXX")
ap.add_argument("--host", default="127.0.0.1", help="address to listen on (default 127.0.0.1)")
ap.add_argument("--tcp-port", type=int, default=29536, help="TCP port (default 29536)")
ap.add_argument("--max-clients", type=int, default=4, help="maximum clients at once (default 4)")
ap.add_argument("--allow-any", action="store_true",
                help="allow a wildcard --host such as 0.0.0.0 (exposes the bus to the network)")
args = ap.parse_args()

if args.host in WILDCARD and not args.allow_any:
    sys.exit(f"refusing to listen on '{args.host}': that exposes the bus to every network "
             "this computer is on. Use a specific address, or --allow-any if you really mean it.")

clients = []
lock = threading.Lock()
stopping = threading.Event()


def frame_line(m):
    cid = f"{m.arbitration_id:08X}" if m.is_extended_id else f"{m.arbitration_id:03X}"
    return f"< frame {cid} {m.timestamp:.6f} {m.data.hex().upper()} >".encode("ascii")


def reader(bus):
    n = 0
    while not stopping.is_set():
        try:
            m = bus.recv(1.0)
        except Exception:
            if stopping.is_set():
                return
            raise
        if m is None or m.is_error_frame:
            continue
        line = frame_line(m)
        n += 1
        with lock:
            for q in clients:
                try:
                    q.put_nowait(line)
                except queue.Full:
                    pass  # slow client: drop the frame, never block the others
        if n % 10000 == 0:
            print(f"{n} frames relayed, {len(clients)} client(s)", flush=True)


def handshake(conn):
    """socketcand: '< hi >', then accept '< open X >' and '< rawmode >'."""
    conn.settimeout(HANDSHAKE_TIMEOUT_S)
    conn.sendall(b"< hi >")
    buf = b""
    while True:
        chunk = conn.recv(64)
        if not chunk:
            return False
        buf += chunk
        if len(buf) > MAX_HANDSHAKE_BYTES:
            return False
        while b">" in buf:
            cmd, buf = buf.split(b">", 1)
            cmd = cmd.strip().lstrip(b"<").strip()
            if cmd.startswith(b"open "):
                conn.sendall(b"< ok >")
            elif cmd == b"rawmode":
                conn.sendall(b"< ok >")
                return True
            else:
                conn.sendall(b"< error >")
                return False


def serve(conn, addr):
    who = f"{addr[0]}:{addr[1]}"
    q = queue.Queue(maxsize=CLIENT_BACKLOG)
    registered = False
    try:
        with lock:
            if len(clients) >= args.max_clients:
                print(f"refused {who}: already {args.max_clients} clients", flush=True)
                conn.sendall(b"< error >")
                return
        if not handshake(conn):
            print(f"dropped {who}: bad handshake", flush=True)
            return
        with lock:
            if len(clients) >= args.max_clients:
                conn.sendall(b"< error >")
                return
            clients.append(q)
            registered = True
        print(f"client {who} connected ({len(clients)}/{args.max_clients})", flush=True)
        conn.settimeout(None)

        def discard_input():  # listen-only: whatever the client sends goes nowhere
            try:
                while conn.recv(1024):
                    pass
            except OSError:
                pass
            q.put(None)

        threading.Thread(target=discard_input, daemon=True).start()
        while (line := q.get()) is not None:
            conn.sendall(line)
    except OSError:
        pass
    finally:
        if registered:
            with lock:
                clients.remove(q)
            print(f"client {who} left", flush=True)
        conn.close()


def main():
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    bus = can.Bus(interface="slcan", channel=args.port)
    srv = socket.create_server((args.host, args.tcp_port))
    threading.Thread(target=reader, args=(bus,), daemon=True).start()
    print(f"LISTEN-ONLY relay: {args.port} -> socketcand on {args.host}:{args.tcp_port}, "
          f"max {args.max_clients} clients. Ctrl-C to stop.", flush=True)
    try:
        while True:
            conn, addr = srv.accept()
            threading.Thread(target=serve, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        pass
    finally:
        stopping.set()
        srv.close()
        bus.shutdown()
        print("stopped", flush=True)


if __name__ == "__main__":
    main()
