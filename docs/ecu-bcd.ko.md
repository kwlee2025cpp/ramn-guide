# 4. ECU B, C, D CAN 플래싱

*시험: 보드 1개, macOS, 펌웨어 `6c1e19c`, 2026-12-12. ECU A가 먼저
플래싱되어 있어야 합니다([3단계](ecu-a.md)).*

ECU B, C, D에는 USB가 없습니다. ECU A가 각 ECU를 STM32 **CAN 부트로더**로
진입시키고, 프로그래밍 명령을 보드의 CAN 버스로 전달합니다. 업스트림 도구는
`scripts/STbootloader/canboot.py` 입니다(`pyserial`, `python-can`,
`intelhex` 필요, `scripts/requirements.txt` 참고).

!!! warning "시작 전에"
    - RAMN 버스에서 **외부 CAN 장치를 모두 분리**하십시오(어댑터, 배지,
      분석기). 다른 노드가 있으면 부트로더가 실패할 수 있습니다.
    - 확장 보드는 빼 두십시오. 필요 없습니다.

명령은 `scripts/STbootloader/` 에서 실행합니다. `PORT` 는 ECU A의 시리얼
포트입니다(macOS `/dev/cu.usbmodem…`, Linux `/dev/ttyACM0`). 업스트림은
`AUTO` 도 받습니다.

## 1. 경로 확인 (읽기만)

```bash
python canboot.py PORT B -I
```

`Successfully entered Bootloader of ECU B` 와 `Chip ID: 0472`(STM32L552)가
나와야 합니다. C, D도 같습니다.

## 2. 현재 내용 저장 (읽기만)

```bash
python canboot.py PORT B -d -r FLASH -o ecuB-before.hex
```

512 KB에 약 15초. 새 보드라면 전부 `0xFF` 입니다.

## 3. 쓰기, ECU 하나씩

```bash
python canboot.py PORT B -i ../firmware/ECUB.hex -e -p -v
python canboot.py PORT C -i ../firmware/ECUC.hex -e -p -v
python canboot.py PORT D -i ../firmware/ECUD.hex -e -p -v --reset
```

`-e` 지우기, `-p` 쓰기, `-v` 검증. **마지막** ECU에 `--reset` 을 주면 모든
ECU가 재시작되어 B, C, D가 동작을 시작합니다. 업스트림
`linux/ProgramECU_BCD.sh` 와 같은 순서입니다. 우리는 ECU 하나에 약 10초
걸렸습니다.

!!! note "종료 코드가 아니라 출력 문구로 판단"
    성공 표시는 `Target is successfully programmed` 문구입니다. 종료 코드에
    의존하지 마십시오. 출력이 사라졌다면 ECU를 다시 읽어(2단계, 새 파일명)
    펌웨어 파일과 비교하십시오. 우리는 ECU B에서 그렇게 했고 132,424 바이트
    모두 일치했습니다.

## 4. ECU 통신 확인

ECU A(slcan)로 버스를 열고 들어 봅니다. 예:

```python
import serial, time
s = serial.Serial("/dev/cu.usbmodemXXXX", 115200, timeout=0.2)
s.write(b"O\r"); time.sleep(2); data = s.read(65536); s.write(b"C\r")
frames = [f for f in data.split(b"\r") if f[:1] in b"tTdDbB"]
print(len(frames), "frames in 2 s")
```

우리 보드: **2초에 741 프레임, CAN ID 10개** (`024`, `039`, `062`,
`077`, `098`, `150`, `1A7`, `1B8`, `1BB`, `1D3`).
