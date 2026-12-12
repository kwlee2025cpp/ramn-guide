# 6. Watching the bus

!!! warning "Not yet tested"
    This page is a plan built from the upstream docs and firmware. Only the
    ID list below has been seen on our board (see [step 4](ecu-bcd.md)).
    Each section gets an "On our bench" note once we have run it.

ECU A is also a **USB-to-CAN adapter** (slcan). Through its USB port you
can watch every frame the four ECUs send, like a vehicle CAN network.
Watching only listens: it does not write to any ECU.

*Needs:* ECU A to D flashed ([step 3](ecu-a.md), [step 4](ecu-bcd.md)).
The pods ([step 5](expansions.md)) are optional, but without them the
values do not change.

## Who sends what

From the upstream firmware at our pinned commit
(`ramn_vehicle_specific.h`, `ramn_traffic_profiles.c`). These are the 10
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

## What to try

For each control from [step 5](expansions.md#4-first-power-with-pods),
watch its ID and write down which byte changes:

1. Brake and accelerator sliders: `024`, `039`.
2. Steering knob: `062`.
3. Side brake: `1D3`.
4. Joystick up / down, centre, left / right: `077`, `098`, `1A7`.
5. Lighting: watch `150` with nothing touched. Our board has no SW3, yet
   D3 to D5 are lit; the value ECU B sends here may show why.

## Upstream references

- Upstream quickstart, "Starting slcand", "Observing CAN Traffic with
  Cansniffer" and "Dumping CAN Traffic":
  <https://ramn.readthedocs.io/en/latest/quickstart.html>
- Upstream CAN tutorial (slcan, SocketCAN, bitrates):
  <https://ramn.readthedocs.io/en/latest/userguide/can_tutorial.html>
