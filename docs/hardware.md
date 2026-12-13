# 1. What's in the box

*Seen on one set, 2026-12-12. Your set may differ.*

!!! warning "Open the parcel carefully"
    Our parcel from the board maker held a lot of what looked like
    glass-fibre fragments, and the skin irritation it caused lasted weeks.
    Yours may arrive clean, but take care anyway: **wear gloves and a mask
    whenever you handle the delivery box**, open it over a damp paper towel,
    keep it away from your face and your phone, then fold the towel away and
    wash your hands. If irritation lasts, see a
    doctor.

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
you separate them, cut the joints with a flush or diagonal cutter wherever
the cutter can reach; a few joints that sit under a header have to be
snapped instead. We unplugged the screen module first. Details and order:
[step 5](expansions.md).

## Handling

- Touch something grounded before picking the board up; static (ESD) is the
  main risk to the chips, especially in dry winter air.
- Hold boards **by the edges**; avoid chips and header pins.
- Store them in their anti-static bag or on foam, not on plastic.
- Nitrile gloves are optional: useful when cutting pods out (fibreglass
  dust can make hands itch) and to keep skin oil off contacts, but ordinary nitrile is **not**
  ESD protection. A wrist strap + mat is the proper fix if you do this often.
- The screen is a separate module plugged into its pod. If you unplug it,
  note how the pin labels line up so it goes back the same way.
