# Bench log

Newest first. One line per session: what was done, on which board, result.

## 2026-12-12: board k1, macOS

- Charger test, 1 min: nothing hot.
- First micro-USB cable was charge-only (no USB device seen); second cable
  worked.
- ECU A: DFU detected; full 512 KB read: blank (all `0xFF`).
- ECU A: wrote `ECUA.bin` (`6c1e19c`), read back, **identical**; left DFU.
- ECU A answered `V` with `V1 SLCAN RAMN (Dec  7 2026)`.
- Not done yet: multimeter checks, ECU B/C/D, expansion boards.
