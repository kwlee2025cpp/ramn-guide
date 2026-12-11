# 4. Flash ECU B, C, D over CAN

*Tested: one board, macOS, firmware `6c1e19c`, 2026-12-12. ECU A must
already be flashed ([step 3](ecu-a.md)).*

ECU B, C and D have no USB. ECU A puts each one into the STM32 **CAN
bootloader** and forwards the programming commands over the board's CAN bus.
Upstream's tool for this is `scripts/STbootloader/canboot.py` (needs
`pyserial`, `python-can`, `intelhex`; see `scripts/requirements.txt`).

!!! warning "Before you start"
    - **Disconnect every external CAN device** (adapters, badges, analyzers)
      from the RAMN bus. Extra nodes can make the bootloader fail.
    - Leave the expansion boards off. They are not needed.

Run the commands from `scripts/STbootloader/`. `PORT` is ECU A's serial port
(`/dev/cu.usbmodem…` on macOS, `/dev/ttyACM0` on Linux); upstream also
accepts `AUTO`.

## 1. Check the path (read only)

```bash
python canboot.py PORT B -I
```

Expect `Successfully entered Bootloader of ECU B` and `Chip ID: 0472`
(STM32L552). Same for C and D.

## 2. Save what's there (read only)

```bash
python canboot.py PORT B -d -r FLASH -o ecuB-before.hex
```

About 15 s for 512 KB. On a new board it is all `0xFF`.

## 3. Write, one ECU at a time

```bash
python canboot.py PORT B -i ../firmware/ECUB.hex -e -p -v
python canboot.py PORT C -i ../firmware/ECUC.hex -e -p -v
python canboot.py PORT D -i ../firmware/ECUD.hex -e -p -v --reset
```

`-e` erase, `-p` program, `-v` verify; `--reset` on the **last** one restarts
all ECUs so B, C and D start running. This is the order upstream's own
`linux/ProgramECU_BCD.sh` uses. Each write took about 10 s for us.

!!! note "Judge by the words, not the exit code"
    Success is the line `Target is successfully programmed`. Don't rely on
    the exit code. If the output got lost, read the ECU back (step 2 with a
    new file name) and compare it with the firmware file. We did that for
    ECU B: all 132,424 bytes matched.

## 4. Check the ECUs are talking

Open the bus through ECU A (slcan) and listen, for example:

```python
import serial, time
s = serial.Serial("/dev/cu.usbmodemXXXX", 115200, timeout=0.2)
s.write(b"O\r"); time.sleep(2); data = s.read(65536); s.write(b"C\r")
frames = [f for f in data.split(b"\r") if f[:1] in b"tTdDbB"]
print(len(frames), "frames in 2 s")
```

Our board: **741 frames in 2 s from 10 CAN IDs** (`024`, `039`, `062`,
`077`, `098`, `150`, `1A7`, `1B8`, `1BB`, `1D3`).
