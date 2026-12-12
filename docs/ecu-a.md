# 3. Flash ECU A over USB (DFU)

*Tested: one board, macOS, dfu-util 0.11, firmware `6c1e19c`, 2026-12-12.*

A new board's ECU A starts in the STM32 **USB DFU bootloader**, so a
computer can program it with `dfu-util`. No programmer or jumper needed.

The official docs also describe flashing (including on Windows); this page is
the macOS / Linux command-line route we used.

## 0. Install

```bash
brew install dfu-util          # macOS
sudo apt install dfu-util      # Debian / Ubuntu / Raspberry Pi OS
```

Download [`ECUA.bin`](https://github.com/ToyotaInfoTech/RAMN/raw/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware/ECUA.bin) from upstream
[`scripts/firmware/`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware) at the pinned commit (`6c1e19c`) and check it:

```bash
shasum -a 256 ECUA.bin     # macOS  (Linux: sha256sum ECUA.bin)
```

For `6c1e19c` we got
`85ebf0abcdac29daa1751fabe772d09f4d583c086d2fae08e842cd9342a1c59c`.

## 1. See the board

Connect the board to the computer with a **data** micro-USB cable.

```bash
dfu-util -l
```

Expect lines with `[0483:df11]` and `@Internal Flash /0x08000000/256*02Kg`
(256 pages × 2 KB = 512 KB). Nothing listed → see
[Troubleshooting](troubleshooting.md#nothing-shows-up).

## 2. Save what's there (read only)

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:0x80000 -U before.bin
```

On a new board all 524288 bytes should be `0xFF`. Keep the file as a record.

## 3. Write

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000 -D ECUA.bin
```

## 4. Read back and compare

Read back exactly the file's size, then compare:

```bash
SIZE=$(wc -c < ECUA.bin)
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:$SIZE -U back.bin
cmp ECUA.bin back.bin && echo VERIFIED
```

Use the same `.bin` file for writing and comparing. (The `.hex` version
leaves a small unprogrammed gap that reads back differently; harmless, but
it makes `cmp` fail.)

## 5. Leave DFU and start the firmware

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:leave -D ECUA.bin
```

!!! note "An error here is normal"
    It may end with `Error during download get_status`. That is the chip
    resetting as asked, not a failed write. Step 4 is the real check.

## 6. Check ECU A is alive

The board now shows up as **RAMN Composite Device** with a serial port:
`/dev/cu.usbmodem…` on macOS, `/dev/ttyACM0` on Linux.

Send `V` + carriage return (slcan "version"), for example with Python:

```python
import serial, time
s = serial.Serial("/dev/cu.usbmodemXXXX", 115200, timeout=1)  # your port
s.write(b"V\r"); time.sleep(0.3); print(s.read(200))
```

Our board answered `V1 SLCAN RAMN (Dec  7 2026 …)`.
