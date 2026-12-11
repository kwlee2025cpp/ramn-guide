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
