# 2. First power

*Tested: one board, 2026-12-12.*

## Optional: multimeter checks

*Tested on our board, 2026-12-12, with a Hioki 3244-60. We did these after
flashing, once we had a meter. Round 1 needs no power, so it also works
before the first power-up.*

Test points are named as in the board's design files; we probed them from
the underside. On each ECU's pod socket, pin 1 is the **square** pad.

**Round 1: USB unplugged, meter on Ω.**

| Measure | Expect | We got |
|---------|--------|--------|
| TP4 to TP5 (CAN) | about **60 Ω** (two 120 Ω terminators in parallel) | 60.0 Ω |
| TP6 to TP7 (CAN) | about **60 Ω** | 59.9 Ω |
| TP3 (5 V) to TP1 (GND) | **not** near 0 Ω | about 2 kΩ, then climbing into MΩ |
| Pin 1 (3V3) of each pod socket to TP1 | **not** near 0 Ω | all high, climbing |

A reading that keeps climbing is the rail capacitors charging from the
meter. That is normal. A steady reading near 0 Ω would be a short: stop
there.

**Round 2: phone charger, meter on DC V, black probe on TP1.**

| Measure | Expect | We got |
|---------|--------|--------|
| TP2 (USB 5 V) | about 5 V | 5.18 V |
| TP3 (board 5 V) | about 5 V | 5.18 V |
| Pin 1 (3V3) of each pod socket | about 3.3 V | 3.303, 3.309, 3.313 V, about 3.3 V |

We measured round 2 with all four ECUs already flashed; we have not checked
the 3.3 V readings on a blank board.

![3.309 V on a pod socket's pin 1, probed from the underside](img/bench/meter-3v3.jpg){ width="600" }

## One-minute charger test

1. Plug the board into a **phone charger** (not a computer).
2. Wait about a minute. **No LEDs is normal**: a new board's chips are blank.
3. Lightly touch the four ECU chips and the parts near the USB connector.
   Warm is fine; too hot to keep a finger on → unplug and stop.
4. Unplug.

Result on our board: nothing hot.
