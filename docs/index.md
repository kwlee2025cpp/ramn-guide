# RAMN bench notes

Practical notes for bringing up a
[RAMN](https://github.com/ToyotaInfoTech/RAMN) board (Resistant Automotive
Miniature Network: four STM32L552 ECUs on one CAN / CAN-FD bus), written as
we go on a real board.

!!! warning "Unofficial"
    Not affiliated with or endorsed by Toyota Motor Corporation. The official
    documentation is <https://ramn.readthedocs.io>; when these notes and the
    official docs disagree, the official docs win.

## How to read these notes

- Every step says **where it was tested** (board, OS, date). Steps marked
  **not yet tested** are plans, not results.
- The pages follow the order you will use them: box → first power →
  ECU A → ECU B/C/D → expansion boards.
- The [Bench log](log.md) is the dated record of what was actually done.

## What you need

What we used on our board:

- A RAMN set: main board and four expansion boards ("pods").
- A micro-USB cable that carries **data**. Many cables that came with
  chargers carry power only ([Troubleshooting](troubleshooting.md)).
- A phone charger, for the first power-up.
- A computer with macOS or Linux (we used macOS), with `dfu-util` and
  Python 3 (`pyserial`, `python-can`, `intelhex`).
- Upstream RAMN at one pinned commit (see below), for the firmware files
  and the `canboot.py` tool.
- For the pods: a flush or diagonal cutter, a cardboard box or tray, a damp
  paper towel and nitrile gloves.
- Optional: a digital multimeter (auto-ranging is easiest) and a bit of folded card
  to prop a pod.

On our board two parts were not fitted: SW3 (lighting switch, CHASSIS) and
SW4 (engine key, BODY). If you want those controls, source the parts
yourself.

## The whole path, in short

1. Check the set and read the handling notes ([step 1](hardware.md)).
2. Optional meter checks, then one minute on a phone charger
   ([step 2](first-power.md)).
3. Flash ECU A over USB, read it back, check it answers `V`
   ([step 3](ecu-a.md)).
4. Flash ECU B, C and D over CAN through ECU A, then check the bus has
   traffic ([step 4](ecu-bcd.md)).
5. Free the pods from the panel, attach them, power up and try each
   control ([step 5](expansions.md)).
6. Watch the frames on the bus through ECU A ([step 6](watching-bus.md)).
7. Write down what you did and what you saw. Ours is the
   [Bench log](log.md).

If something goes wrong, see [Troubleshooting](troubleshooting.md).

## Status

| Step | Status |
|------|--------|
| First power (charger) | tested, macOS bench, 2026-12-12 |
| Multimeter checks | [tested 2026-12-12 (after flashing)](first-power.md) |
| Flash ECU A over USB DFU | tested, macOS, 2026-12-12 |
| Flash ECU B, C, D over CAN | tested, macOS, 2026-12-12 |
| Expansion boards | [tested 2026-12-12 (SW3, SW4 not fitted)](expansions.md) |
| Watching the bus | [tested 2026-12-12, macOS (Linux route not yet)](watching-bus.md) |

## Firmware version used

Upstream commit
[`6c1e19c`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware)
(`scripts/firmware/`). Pin one commit and keep using it until you decide to
move.

---

*Written by Kangwon Lee with help from Claude (Anthropic). See
[Credits](credits.md).*
