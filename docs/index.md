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
  ECU A → ECU B/C/D.
- The [Bench log](log.md) is the dated record of what was actually done.

## Status

| Step | Status |
|------|--------|
| First power (charger) | tested, macOS bench, 2026-12-12 |
| Flash ECU A over USB DFU | tested, macOS, 2026-12-12 |
| Flash ECU B, C, D over CAN | tested, macOS, 2026-12-12 |
| Expansion boards | [freeing pods tested 2026-12-12; attaching UNTESTED](expansions.md) |

## Firmware version used

Upstream commit
[`6c1e19c`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware)
(`scripts/firmware/`). Pin one commit and keep using it until you decide to
move.

---

*Written by Kangwon Lee with help from Claude (Anthropic). See
[Credits](credits.md).*
