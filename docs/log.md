# Bench log

Newest first. One line per session: what was done, on which board, result.

## 2026-12-12: board k1, macOS

- Charger test, 1 min: nothing hot.
- First micro-USB cable was charge-only (no USB device seen); second cable
  worked.
- ECU A: DFU detected; full 512 KB read: blank (all `0xFF`).
- ECU A: wrote `ECUA.bin` (`6c1e19c`), read back, **identical**; left DFU.
- ECU A answered `V` with `V1 SLCAN RAMN (Dec  7 2026)`.
- ECU B, C, D (over CAN via ECU A): all blank before; written with
  `-e -p -v`, `--reset` on D. C and D printed `Target is successfully
  programmed`; B's output was lost, so B was read back: 132,424 / 132,424
  bytes match.
- Bus check: 741 frames in 2 s from 10 CAN IDs. All four ECUs running.
- Screen module unplugged from its pod carrier and stored on foam.
- Panel: a large diagonal cutter could not reach the BODY / CHASSIS bridge
  (handles hit the rail). Cutting both rails in that gap first worked; the
  bridge then broke cleanly along its perforation. BODY's bottom rail joint
  was cut; its top rail joint sits under the J8 header, so it was snapped
  downward (pod held flat) and broke along the holes. BODY is free.
- POWERTRAIN freed the same way (rails cut in the SCREENS / POWERTRAIN gap,
  then the joints bent off along their hole lines).
- CHASSIS and SCREENS freed last. All four pods are out of the panel.
- Multimeter, round 1 (USB unplugged, Hioki 3244-60 on Ω, probed from the
  underside), test points from the board's design file:
    - TP4 to TP5 (CAN): 60.0 Ω. TP6 to TP7: 59.9 Ω. Both bus terminators
      (120 Ω each, in parallel) are fine.
    - TP3 (5 V) to TP1 (GND): reading climbs (about 2 kΩ, then into MΩ).
      No short. A climbing reading is the rail capacitors charging.
    - Socket pin 1 (3V3) of ECU A, B, C, D to TP1: all far above 0 Ω,
      climbing. No short.
- Multimeter, round 2 (phone charger, DC V, black probe on TP1):
    - TP2 (USB 5 V) and TP3 (board 5 V): 5.18 V each.
    - Socket pin 1 (3V3) of the four ECUs: 3.303, 3.309, 3.313 V and about
      3.3 V (one reading lost to glare in the photo). All four ECUs powered,
      as expected once ECU A is flashed.

    ![3.309 V on a socket pin 1, probed from the underside](img/bench/meter-3v3.jpg){ width="600" }
- Pods attached (USB unplugged): BODY on D, screen into J5, SCREENS on A,
  CHASSIS on B, POWERTRAIN on C. Each checked by photo before pressing.
- First power with all four pods: screen on, status bar live. Accelerator,
  brake, steering, side brake and joystick all respond (details on
  [page 5](expansions.md)). The whole board works.
- Watching the bus (board on the Mac, listen-only through ECU A): 60 s at
  rest, then 60 s moving each control. All 10 IDs present; brake, accel,
  steering, shift, horn, turn indicators and side brake each changed their
  ID as expected. `150` reads lighting position 4 with SW3 missing, which
  explains D3 to D5 being lit. ECU D reported D1 (left turn) on after a
  left press. Details on [step 6](watching-bus.md).
- macOS: `can.viewer` read ECU A directly. Then a small listen-only relay
  (`ramn_relay.py`, socketcand over `127.0.0.1`) let four programs watch at
  once; hostile-client checks passed (see [step 6](watching-bus.md)).
  Apple Container's stock kernel (6.18.56) has no CAN support (`AF_CAN`
  and `vcan` both "not supported"), so SocketCAN in a container would need
  a custom kernel.
