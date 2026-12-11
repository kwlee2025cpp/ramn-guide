# 5. Expansion boards

!!! warning "UNTESTED draft"
    We have not done this step on our bench yet. This page is written from
    upstream's documentation (links at the bottom) and will be updated, with
    photos, after the first board is assembled. If anything here disagrees
    with upstream, trust upstream and tell us.

The expansion boards ("pods") add the controls: screen, knobs, sliders, key,
LEDs. They are **not needed** for flashing or for CAN work; the board runs
and talks on CAN without them.

## Which pod goes on which ECU

| ECU | Pod | Controls | Sits |
|-----|-----|----------|------|
| A | **Screens** | display | upright |
| B | **Chassis** | steering knob, side brake, lighting switch | flat |
| C | **Powertrain** | brake and accelerator sliders, shift joystick | flat |
| D | **Body** | engine key, 8 dashboard LEDs | flat |

## Before you start

- ECU A to D should already be flashed ([step 3](ecu-a.md),
  [step 4](ecu-bcd.md)).
- **Unplug the USB cable.** Attach and remove pods only with the board
  unpowered.
- Touch something grounded first; hold boards by the edges
  ([Handling](hardware.md#handling)).

## 1. Free the pods from the panel

- Use a **flush cutter** (Korean shops: 니퍼, 정밀 니퍼, 플러시 커터) on the
  small perforated tabs ("mouse-bites"). Cut close to the pod, flat side of
  the jaws toward the pod.
- **Do not** snap the pods out by bending, and do not use scissors or a nail
  clipper: the squeeze or bend can crack the pod near its edge.
- Smooth the leftover nubs with a small file or fine sandpaper (#400 or
  finer). Work over a damp paper towel and wipe the dust up; do not blow it.
  The fibreglass dust can make skin itch, so gloves are reasonable here.
- **Where to work (e.g. at home):** cut and file inside a cardboard box or
  shallow tray lined with a damp paper towel. It catches the flying nubs and
  the dust. Avoid doing it inside a plastic bag: plastic builds static.
- Cup your other hand loosely over the cutter jaws (nubs can jump) and wear
  glasses. Afterwards wipe up with the damp towel, fold it and bin it, then
  wash your hands.

## 2. Put the screen back on its pod (if it was removed)

The Screens pod has **four** sockets (J2 to J5). The screen goes in **J5, the
top one**, labeled `LIT | CCS | DC | RST | TCS | SI | SO | SCK | GND | 3V3 |
VIN`. Upstream only tested screens in J5.

- Match the labels: the screen's **Vin** pin goes to **VIN**, **Lite** to
  **LIT**.
- J4, just below J5, looks similar. Do not use it.
- The glass is fragile; press on the board edges, not on the glass.

## 3. Attach each pod

Every ECU has the same 26-pin socket (2 rows of 13), but the sockets face
different directions depending on where they sit on the board.

1. **Find pin 1** on the main board socket: the **square pad**, labeled
   `3V3_ECU`. Pin 2 is +5V, pin 4 is GND.
2. Line the pod's pins up with the socket. **Check both ends of both rows.**
   The mistake to avoid is a pod shifted by one column: it still goes in, but
   puts 5 V on the wrong pins.
3. Press straight down, evenly, supporting the main board from underneath.
4. Compare with upstream's photo of an assembled board and its per-ECU
   socket diagrams (links below) before powering on.

*To be added after our first assembly: photos of each pod in place.*

## 4. First power with pods

Power from a phone charger first, as in [step 2](first-power.md). Then
follow upstream's "Trying Out Controls": the bottom of ECU A's screen shows
the status of each control; move each one and watch it change.

LEDs on the Body pod (ECU D), per upstream:

| LED | Meaning | Try |
|-----|---------|-----|
| D1 / D2 | left / right turn indicator | joystick left / right (ECU C) |
| D3, D4, D5 | clearance, low beam, high beam | lighting switch (ECU B) |
| D6 | "battery" | engine key to ACC or IGN |
| D7 | "check engine" | self-driving mode only; see upstream |
| D8 | parking brake | side brake, or brake slider |

"Battery" and "check engine" do not mean anything is wrong with the board.
If the screen does not show `STEER 0%` with the steering knob centred, the
ECU B firmware does not match the potentiometer type (see upstream).

The knob caps can fall off; keep them.

## Upstream references

- [Quick start: Adding Expansions, Trying Out Controls](https://ramn.readthedocs.io/en/latest/quickstart.html)
- [Expansion port: pinout and per-ECU orientation](https://ramn.readthedocs.io/en/latest/hardware/expansions.html)
- [Screens](https://ramn.readthedocs.io/en/latest/hardware/screens.html),
  [Chassis](https://ramn.readthedocs.io/en/latest/hardware/chassis.html),
  [Powertrain](https://ramn.readthedocs.io/en/latest/hardware/powertrain.html),
  [Body](https://ramn.readthedocs.io/en/latest/hardware/body.html)
