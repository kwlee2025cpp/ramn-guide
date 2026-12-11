# 4. Flash ECU B, C, D over CAN

!!! warning "Not yet tested"
    This page is a plan. It will be filled in after we flash our board.

ECU B, C and D have no USB. They are programmed **through ECU A**, which
forwards bootloader commands over the board's CAN bus. Upstream provides a
script for this in `scripts/STbootloader/` (see the official docs).

Known before we start:

- **Disconnect any external CAN device** (adapters, badges, analyzers) from
  the RAMN bus while flashing; extra nodes can make it fail.
- Judge success by the script's printed result, not only its exit code.
- Flash one ECU at a time and check each before the next.
