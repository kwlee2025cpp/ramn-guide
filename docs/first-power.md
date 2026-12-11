# 2. First power

*Tested: one board, 2026-12-12.*

## Optional: multimeter checks before power

With nothing connected, if you have a meter:

| Measure | Expect | Why |
|---------|--------|-----|
| Continuity, power test points (see the official docs for which TPs) | **no** beep | no short on the supply |
| Resistance, CAN-H to CAN-L | about **60 Ω** | two 120 Ω terminators in parallel |

*(Our first board skipped this step; no meter yet.)*

## One-minute charger test

1. Plug the board into a **phone charger** (not a computer).
2. Wait about a minute. **No LEDs is normal**: a new board's chips are blank.
3. Lightly touch the four ECU chips and the parts near the USB connector.
   Warm is fine; too hot to keep a finger on → unplug and stop.
4. Unplug.

Result on our board: nothing hot.
