# 6. Watching the bus

!!! note "Tested on our bench, 2026-12-12 (macOS)"
    We watched the bus on a Mac with a short Python script that opens ECU A's
    serial port and listens, the same way as the check in
    [step 4](ecu-bcd.md#4-check-the-ecus-are-talking). Every control we
    moved showed up; results are in "On our bench" below. The macOS
    `can.viewer` route and the relay are tested too; the Linux route is
    **not yet tested**.

ECU A is also a **USB-to-CAN adapter** (slcan). Through its USB port you
can watch every frame the four ECUs send, like a vehicle CAN network.
Watching only listens: it does not write to any ECU.

*Needs:* ECU A to D flashed ([step 3](ecu-a.md), [step 4](ecu-bcd.md)).
The pods ([step 5](expansions.md)) are optional, but without them the
values do not change.

## Who sends what

From the upstream firmware at our pinned commit (`6c1e19c`):
[`ramn_vehicle_specific.h`](https://github.com/ToyotaInfoTech/RAMN/blob/6c1e19c6c6c305c797cfe77217355483e165b131/firmware/RAMNV1/Core/Inc/ramn_vehicle_specific.h),
[`ramn_traffic_profiles.c`](https://github.com/ToyotaInfoTech/RAMN/blob/6c1e19c6c6c305c797cfe77217355483e165b131/firmware/RAMNV1/Core/Src/ramn_traffic_profiles.c). These are the 10
IDs we counted in [step 4](ecu-bcd.md#4-check-the-ecus-are-talking).

| ID (hex) | Signal | Sent by | Pod control |
|----------|--------|---------|-------------|
| `024` | brake | ECU C | brake slider |
| `039` | accelerator | ECU C | accelerator slider |
| `062` | steering | ECU B | steering knob |
| `077` | shift | ECU C | joystick up / down |
| `098` | horn | ECU C | joystick centre press |
| `150` | lights command | ECU B | lighting switch (SW3) |
| `1A7` | turn indicators | ECU C | joystick left / right |
| `1B8` | engine key | ECU D | engine key (SW4) |
| `1BB` | lights status | ECU D | (D3 to D5) |
| `1D3` | side brake | ECU B | side brake switch |

Upstream says the first two data bytes carry the value, the next two are a
message counter, and the last four a CRC32 of the first four.

### On our bench

Two recordings, 2026-12-12: 60 s with nothing touched, then 60 s while
moving each control in turn. Values are data bytes 0 and 1 in hex, read
with the firmware source at our [pinned commit](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131).

| ID | At rest | While moving | Meaning |
|----|---------|--------------|---------|
| `024` brake | `00 00` | up to `0F FF` | 12-bit slider value |
| `039` accelerator | `00 00` | up to `0D B9` (as far as we pushed) | 12-bit slider value |
| `062` steering | about `07 E5`, jitters | `00 17` to `0F FF` | 12-bit knob value, centre in the middle |
| `077` shift | `00 01` | byte 1: `02` up, `03` down, `04` right, `05` left, `06` centre press; byte 0 went `00` → `01` on up and back on down | byte 1 = joystick position, byte 0 = gear |
| `098` horn | `00 FF` | `01 FF` while the centre was pressed | horn on / off |
| `1A7` turn indicators | `00 00` | `01 00` right, `00 01` left (each press toggles) | indicator state |
| `1D3` side brake | `00 00` | `01 00` while on | switch state |
| `150` lights command | `04 00` | `02 00` while the side brake was on | switch position (see below) |
| `1B8` engine key | `01 00` | no change | key position 1 (SW4 not fitted) |
| `1BB` LED status (ECU D) | `38` | see below | one bit per LED |

`1BB` byte 0, from the firmware's LED list: `08` D3 tail lamp, `10` D4 low
beam, `20` D5 high beam, `04` D8 side brake, `40` D1 left turn, `80` D2
right turn (`01` D6 battery, `02` D7 check engine were not seen). What we
saw:

- `38` at rest: D3, D4 and D5 on.
- `3C` with the brake slider up: D8 added.
- `38` and `B8` alternating about once a second: D2 (right turn)
  blinking. `78` once after a left press: D1 (left turn).
- `0C` / `8C` while the side brake was on: D8, D3, and D2 still blinking.
  D4 and D5 went off, because `150` changed to position 2 at that moment.

**Why D3 to D5 are lit with no lighting switch.** ECU B reports the
lighting switch at position 4 (far right, high beam), and the firmware
defines a missing (floating) switch as position 4. ECU D then lights tail
lamp, low and high beam. So on a board without SW3 this is expected, not a
fault.

We have not checked why `150` moved to position 2 while the side brake was
on. With SW3 missing, that input is not connected to anything.

## Route 1: Linux (Raspberry Pi), upstream's way

Linux has built-in CAN support (SocketCAN). `slcand` turns ECU A's serial
port into a network interface `can0`.

```bash
sudo apt install can-utils
sudo slcand -o -c /dev/ttyACM0 && sudo ip link set up can0
```

Use the port your system gave ECU A (`dmesg` shows it). If `can0` gives
trouble, upstream suggests the name `slcan0` instead.

**Latest frame per ID, changes highlighted:**

```bash
cansniffer -c can0
```

**Every frame**, or one ID only (`ID:mask`):

```bash
candump can0
candump can0,024:7ff
```

**Stop** and free the serial port for other tools:

```bash
sudo killall -w slcand
```

Only one program can hold the serial port, but many can share `can0`.

## Route 2: macOS, with python-can

macOS has no SocketCAN, so `candump` does not exist there. python-can
(already installed for [step 4](ecu-bcd.md)) can open ECU A as an slcan
adapter and show a live table, one line per ID:

```bash
python -m can.viewer -i slcan -c /dev/cu.usbmodemXXXX
```

Press `q` to quit. Close any other program using the port first.

*On our bench, 2026-12-12 (python-can 4.6.1, run from the conda env's
`python`):* the table came up straight away with all 10 IDs and the same
values as in "On our bench" above (e.g. `0x150  04 00 …`, `0x1BB  38 00 …`).
`062`, `024` and `039` update about every 10 ms, the rest about every
100 ms. No bitrate option was needed.

### Several programs at once: the relay (macOS)

On Linux, `slcand` lets many programs share ECU A. On macOS only one
program can hold the serial port, so we wrote a small relay:
[`ramn_relay.py`](tools/ramn_relay.py). It opens the port once and serves
the frames on your own computer with the **socketcand** protocol (an
existing "CAN over TCP" text protocol), which python-can can read.

```bash
python ramn_relay.py /dev/cu.usbmodemXXXX
```

Wait for the line starting `LISTEN-ONLY relay:`, then in other terminals
start up to four clients, for example:

```bash
python -m can.viewer -i socketcand -c can0 \
    --bus-kwargs host=127.0.0.1 port=29536 2>/dev/null
```

`2>/dev/null` hides python-can's "Got incomplete message" warnings, which
are harmless (a frame split across two network reads) but scribble over the
table. In a script, use
`can.Bus(interface="socketcand", host="127.0.0.1", port=29536, channel="can0")`.
Stop the relay with Ctrl-C.

!!! warning "Keep it local and listen-only"
    socketcand has no password and no encryption: anyone who can reach the
    port can read the bus. The relay therefore listens on `127.0.0.1` only
    and refuses `0.0.0.0` unless you add `--allow-any`; don't, on a shared
    or public network. It is **listen-only**: it never writes to the RAMN
    bus, and throws away anything a client sends. A relay that could also
    *send* would let anyone who reaches it inject frames, including
    diagnostic commands, into the ECUs.

*On our bench, 2026-12-12 (macOS, python-can 4.6.1):* four clients at once
each received every frame (about 1,480 in 4 s, all 10 IDs); a fifth was
refused; a garbage handshake was dropped; a brake frame sent by a client
never reached the bus (`024` stayed `00 00`); `can.viewer` worked through
it as above. A client started before the relay was listening gave up after
10 s, hence "wait for the line".

## What to try

For each control from [step 5](expansions.md#4-first-power-with-pods),
watch its ID and write down which byte changes:

1. Brake and accelerator sliders: `024`, `039`.
2. Steering knob: `062`.
3. Side brake: `1D3`.
4. Joystick up / down, centre, left / right: `077`, `098`, `1A7`.
5. Lighting: watch `150` and `1BB`. On a board without SW3 expect `150`
   at position 4 and D3 to D5 lit (see above).

## Upstream references

- Upstream quickstart, "Starting slcand", "Observing CAN Traffic with
  Cansniffer" and "Dumping CAN Traffic":
  <https://ramn.readthedocs.io/en/latest/quickstart.html>
- Upstream CAN tutorial (slcan, SocketCAN, bitrates):
  <https://ramn.readthedocs.io/en/latest/userguide/can_tutorial.html>
