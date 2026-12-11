# 1. What's in the box

*Seen on one set, 2026-12-12. Your set may differ.*

- **Main board** (yellow, "RAMN V1"): four ECUs labeled A, B, C, D, the CAN
  bus between them, and one **micro-USB** connector (J1).
- **Four expansion boards**, which may still be joined in a production panel:
    - **Body**: ignition key switch, light LEDs
    - **Chassis**: lighting / hand brake / steering (rotary knob)
    - **Screen**: small colour display
    - **Powertrain**: brake and accelerator sliders, shift joystick

## The micro-USB connector does two things

1. **Power** for the whole board.
2. **Data**, but only to **ECU A**. ECU A is the USB-to-CAN gateway; ECU B, C
   and D are reached *through* ECU A over the CAN bus.

!!! danger "No fuse"
    The board has no fuse on the USB power. For the very first power-up use a
    phone charger, not your laptop (see [First power](first-power.md)).

## Leave the expansion boards for later

They are not needed for power-up or flashing. If they are still in the
panel, leave them there until the main board is flashed and working. When
you separate them, cut the tabs with flush cutters rather than snapping
(bending can crack parts near the edge, or the screen glass).
