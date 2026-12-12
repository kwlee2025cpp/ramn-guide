# Troubleshooting

## Nothing shows up

*Seen 2026-12-12.* Board powered, but `dfu-util -l` lists nothing and the
computer shows no new USB device.

**Most likely: a charge-only cable.** Many micro-USB cables that came with
chargers carry power but no data. Swap to a cable you know transfers files,
unplug and replug. That fixed it for us.

Also try plugging in more directly (fewer hubs/adapters).

On Linux, if the device appears in `lsusb` but `dfu-util` needs `sudo`, add a
udev rule for `0483:df11` (and `0483:5740` for the serial port later).

## `Error during download get_status` after `:leave`

Normal. See [Flash ECU A, step 5](ecu-a.md#5-leave-dfu-and-start-the-firmware).

## `cmp` reports a difference after writing a `.hex`

Write and compare with the `.bin` file. See
[Flash ECU A, step 4](ecu-a.md#4-read-back-and-compare).

## A flat pod looks half-seated

*Seen 2026-12-12.* About 2 mm of bare gold pin shows between a flat pod and
its socket. That is normal: it is the connectors' stack height, and it was
the same on all three flat pods. What matters is that the gap is the **same
at both ends**. If one end sits higher, unplug USB and press that end down.

## A flat pod droops

Flat pods have no standoffs, so a pod's weight can lever on its connector.
Prop the far end with folded card. See
[step 5](expansions.md#3-attach-each-pod).

## D3, D4, D5 are lit with no lighting switch fitted

*Seen 2026-12-12.* On our board SW3 (CHASSIS lighting switch) is not
fitted, yet D3, D4 and D5 were lit from power-on. **Expected:** the
firmware reads a missing switch as its far-right position (high beam), so
ECU D lights all three. Seen on the bus in
[step 6](watching-bus.md).
