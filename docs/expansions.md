# 5. Expansion boards

!!! note "Tested on our bench, 2026-12-12"
    All four sections were done on one board, with the result notes marked
    "On our bench". Our board had two parts not fitted (the CHASSIS lighting
    switch SW3 and the BODY engine key SW4), so those two controls are not
    tested. If anything here disagrees with upstream, trust upstream and
    tell us.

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

![Where to cut, in order](img/panel-cuts.svg)

*Drawing adapted from the RAMN hardware design files, © Toyota Motor
Corporation, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*

*Drawn from upstream's panel Gerbers (`hardware/orders/pods_panel`),
component side up, half-round BODY on the left. Check it matches your panel
before cutting.*

The panel has **14 perforated tabs** ("mouse-bites", the grey dots): one to
the top rail and one to the bottom rail for each pod, and a short bridge
between neighbouring pods. Work **one gap at a time from the left**. The rails are only the frame,
so cut them first: that opens room for the cutter to reach the bridge.

| Cuts | What | How |
|------|------|-----|
| 1, 2 | top and bottom rail, in the BODY / CHASSIS gap | straight across, cutter flat, from the outside edge |
| 3 | bridge BODY / CHASSIS | through the opening you just made; BODY comes away |
| 4, 5, 6 | same for the CHASSIS / SCREENS gap | |
| 7, 8, 9 | same for the SCREENS / POWERTRAIN gap | |
| 10 to 17 | the rail joints on each loose piece | easy now; cut in the gap, then trim |

*Tested on our bench, 2026-12-12: all four pods freed this way with a
large diagonal cutter; every joint broke cleanly along its hole line.* (Our first plan,
cutting the bridge with the rails still on, did not work: the cutter's
handles hit the rail.)

- **CHASSIS:** its silver hand-brake slide switch (SW2) overhangs the edge
  next to bridge 3. Keep the jaws on the BODY half of that bridge.
- **Joints under a header: snap, don't cut.** On some pods the 26-pin header
  overhangs the edge right above a joint, so the cutter cannot get a jaw
  on top. Per the panel design files: BODY's top rail joint (cut 10),
  CHASSIS's top rail joint, and POWERTRAIN's edge at bridge 9. Do this only
  when that is the **last** joint holding the piece: lay the pod flat,
  press it down next to the joint (not on the header), and bend the strip
  **downward**, away from the header, slowly, until it cracks along the hole
  line. Never bend upward into the header. *Tested on BODY, 2026-12-12: it
  broke cleanly along the holes.*
- **Check the edge under the header** afterwards: a leftover nub there can
  stop the pod seating fully on the main board.
- **Tool:** a flush cutter or diagonal cutter (Korean shops: 니퍼). **Do
  not** snap pods out by bending, and do not use scissors or a nail clipper:
  the squeeze or bend can crack the pod near its edge.
- **Cut away from the pod:** bridges in the middle, rail tabs in the 3 mm gap
  between rail and pod. Use the front of the jaws, close slowly.
- **SCREENS:** its right-angle pin header sticks out toward CHASSIS, over
  bridge 6. Cut 6 a little toward the CHASSIS side and keep the jaws off the
  pins.
- **Then trim** each pod's leftover stubs back to the perforation in small
  bites, and file flush with a small file or fine sandpaper (#400 or finer).
- **Where to work (e.g. at home):** inside a cardboard box or shallow tray
  lined with a damp paper towel. It catches the flying bits and the dust.
  Avoid a plastic bag: plastic builds static.
- Cup your other hand loosely over the jaws (bits can jump) and wear
  glasses. The fibreglass dust can make skin itch, so gloves are reasonable.
  Afterwards wipe up with the damp towel (do not blow the dust), fold it and
  bin it, then wash your hands.
- Filing and sanding make the finest dust. Work lightly over the damp towel,
  don't breathe the dust in (a mask helps), and keep food and children away.

## 2. Put the screen back on its pod (if it was removed)

The Screens pod has **four** sockets (J2 to J5). The screen goes in **J5, the
top one**, labeled `LIT | CCS | DC | RST | TCS | SI | SO | SCK | GND | 3V3 |
VIN`. Upstream only tested screens in J5.

- Match the labels: the screen's **Vin** pin goes to **VIN**, **Lite** to
  **LIT**.
- J4, just below J5, looks similar. Do not use it.
- The glass is fragile; press on the board edges, not on the glass.
- Hold the Screens pod from behind while you push, or take the pod off
  first; otherwise the push levers the pod and bends its pins.

**On our bench:** with the labels matched, the screen's two end pins (Lite,
Vin) sat in J5's two end holes, glass facing out, same side as the pod's
printed labels. Leave the protective film on until you are done.

![Screen in J5: Lite at the left end, Vin at the right end](img/bench/screen-in-j5.jpg){ width="600" }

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

**On our bench:**

- BODY, CHASSIS and POWERTRAIN lie flat, components up, overhanging the
  board edge. SCREENS stands upright with its printed side facing the
  middle of the board.
- A thin band (about 2 mm) of bare gold pin stays visible between each flat
  pod and its socket. It was the same on all three pods, so it is how these
  connectors stack, not a half-seated pod. What matters is that the band is
  the **same height at both ends**.
- The flat pods have no standoffs. If one droops, push it level again and
  prop its far end (folded card works) so its weight does not lever the
  pins.
- We checked each pod by photo before pressing: both ends of the pin row
  flush with both ends of the socket.

![BODY held over the ECU D socket before pressing](img/bench/body-over-ecu-d.jpg){ width="600" }

![Side view: the same thin band of bare pin along the whole connector (arrows: equal at both ends)](img/bench/body-gap-side.jpg){ width="600" }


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

**On our bench** (phone charger, all four pods): the screen started at once
with a falling-character animation and a status bar `STEER BRAKE ACCEL HB`.
Every fitted control changed it:

![First power with all four pods: screen running, BODY LEDs lit](img/bench/first-power.jpg){ width="600" }

| Control | Pod (ECU) | What we saw |
|---------|-----------|-------------|
| Accelerator slider | POWERTRAIN (C) | ACCEL 100% → 45% → 0% |
| Brake slider | POWERTRAIN (C) | BRAKE 100% → 63% → 0%; D8 went out at 0% |
| Steering knob | CHASSIS (B) | STEER L 98% → R 100% |
| Side brake switch | CHASSIS (B) | D8 lit again with the brake slider at 0% |
| Joystick | POWERTRAIN (C) | `UP` / `DW` beside ACCEL when pushed up / down; right / left switches ECU A's screen (right showed a `CAN RX MONITOR` page: CAN IDs and their data bytes); centre press shows `MD`; D2 (right turn indicator) seen lit |

Each value travels over CAN from one ECU to another (to ECU A's screen, or
ECU D's LEDs), so this also shows the bus works between all four ECUs.

![Joystick right: ECU A's CAN RX MONITOR page](img/bench/can-rx-monitor.jpg){ width="600" }

Not tested: the lighting switch and the engine key, because SW3 and SW4 are
not fitted on our board. With SW3 missing, D3, D4 and D5 were lit from
power-on. That is expected: the firmware reads a missing lighting switch
as its high-beam position ([step 6](watching-bus.md)). On the bus, ECU D
also reported D1 (left turn) on after a joystick-left press.

## Upstream references

- [Quick start: Adding Expansions, Trying Out Controls](https://ramn.readthedocs.io/en/latest/quickstart.html)
- [Expansion port: pinout and per-ECU orientation](https://ramn.readthedocs.io/en/latest/hardware/expansions.html)
- [Screens](https://ramn.readthedocs.io/en/latest/hardware/screens.html),
  [Chassis](https://ramn.readthedocs.io/en/latest/hardware/chassis.html),
  [Powertrain](https://ramn.readthedocs.io/en/latest/hardware/powertrain.html),
  [Body](https://ramn.readthedocs.io/en/latest/hardware/body.html)
