# Same job, different failure

This page goes with a live demo on a RAMN board: one ECU's firmware in its
original C and in a Rust port, given the same fault. Everything here is
labelled **measured** (on our board, with the number of runs), **read from
the code**, or **not tested**.

!!! warning "Training board, not a car"
    RAMN is Toyota's open-source training board. This port is unofficial, not
    made or endorsed by Toyota or the RAMN maintainers, and not for vehicles.

## What you just saw

We held ECU D's CAN transmit line for 3 seconds. The ECU's CAN controller
counts the errors and goes **bus-off**: it stops sending. What happens next
depends on one setting.

| Firmware | Recovery | After the fault | Runs |
|---|---|---|---|
| C | off (shipped) | silent until reset | 33/33 |
| C | on | back in ~3.1 s | 15/15 |
| Rust | on (default) | back in ~3.1 s | 60/60 |
| Rust | off | silent until reset | 30/30 |

Times are from the start of the fault. All runs measured on our board.

The outcome follows the switch, not the language.

## Who decided?

**Read from the code.** In C, the switch is a line in `ramn_config.h`, and it
ships commented out:

```c
// This flag can be used to automatically reset CAN/CAN-FD peripheral if it enters bus-off mode.
// #define AUTO_RECOVER_BUSOFF
```

In the Rust port, the CAN driver (Embassy, `embassy-stm32` 0.6.0) has
recovery **on** by default. The port now sets it explicitly:

```rust
.set_automatic_bus_off_recovery(AUTO_RECOVER_BUS_OFF); // off with feature `no-auto-recover`
```

Neither is a bug. Which one is right depends on the system. In our first
version, nobody chose it: the port inherited the driver's default.

## The timeline of one fault

Measured on our board, Rust port with recovery on:

| Time | What happens |
|---|---|
| 0 s | fault starts: the transmit line is held |
| within ms | errors pile up, the controller goes bus-off, the warning lamp blinks |
| 3 s | the fault injection releases the line |
| about 3.1 s | the ECU rejoins the bus by itself and sends again |

Two of our own mistakes, measured:

1. **Old messages after the fault.** The first version sent its queued
   status messages after rejoining. They were almost 3 seconds old. The fix:
   no message is sent more than 50 ms after it was queued. Now the first
   message after rejoining is at most a few ms old.
2. **A fix that hid the warning.** The first fix for the lamp made it look
   steady instead of blinking. Now the lamp keeps blinking for 1 s after the
   last bus-off seen.

Real ECUs usually use a limited policy between these two ends: a few quick
retries, then slower ones, plus a fault record. That is not part of this demo.

## Checklist: inherited defaults

Questions to ask when you review a rewrite, of software or of a component
under it. Items from our port, each marked with how far it is checked.
The questions apply to any CAN ECU; the C and Rust answers below are
ours.

- **Bus-off recovery.** C: off. Rust: on (driver default).
  *Measured.*
- **Age of the first messages after recovery.** C: 0-4 ms (its recovery
  resets the controller). Rust: 50 ms limit, added after the first version
  sent 3 s old messages. *Measured.*
- **Send order when several frames wait.** C: first in, first out. Rust:
  lowest ID first (kept from the driver default). *Seen on the board for two
  other ECUs.*
- **Protocol exception handling.** C: off. Rust: on (driver default).
  *Read from the code, not fault-tested.*
- **Which IDs the hardware accepts.** C: listed IDs only. Rust: all, filtered
  in software. *Read from the code, not fault-tested.*
- **Reaction to an error storm.** C: shuts the controller down. Rust: none.
  *Read from the code, not fault-tested.*
- **Who can change recovery while running.** C: a diagnostic routine. Rust:
  nobody (build option). *Read from the code.*

For any rewrite, ask for each row: **what did the original do, what does the
new one do, who chose that, and was it tested under a fault?**

## Does the port hold up otherwise?

Measured on one board, overnight 2026-12-19/20, current code (`5335a62`):

- ECU D alone, 115 minutes: no bad checksums, no skipped counters, no
  restarts; the 16-bit message counter wrapped once without trouble. Same
  for the original C.
- Rust on three of the four ECUs (B, C and D) for 2 hours: no bad or missing
  messages.
- Then 90 minutes of random hostile frames (886,504 frames): no bad
  messages, and the same diagnostic answers before and after.

**Not tested:** two boards side by side; causing bus-off by attacking from
another node (the demo uses fault injection built into test firmware); any
production ECU.

## Try it without a board

The code is open source: <https://github.com/kwlee2025cpp/ramn-ecu-d-rust>.
With Rust and Python 3 installed:

```bash
git clone https://github.com/kwlee2025cpp/ramn-ecu-d-rust
cd ramn-ecu-d-rust
cargo test --manifest-path ramn-d-core/Cargo.toml
cargo run -q --manifest-path ramn-d-core/Cargo.toml --example sim > sim.log
python3 tools/ecu_d_runner.py sim.log
```

The version described when the demo was first proposed is the tag
[`dcsg2-submission`](https://github.com/kwlee2025cpp/ramn-ecu-d-rust/tree/dcsg2-submission).

## How it was made

The port, the test scripts and this page were written with an AI coding
assistant (Claude, through Claude Code), directed and tested on hardware by
Kangwon Lee. Every number here comes from recorded runs on our board, except
where a row says "read from the code".
