# 3. ECU A USB 플래싱 (DFU)

*시험: 보드 1개, macOS, dfu-util 0.11, 펌웨어 `6c1e19c`, 2026-12-12.*

새 보드의 ECU A는 STM32 **USB DFU 부트로더**로 시작하므로 컴퓨터에서
`dfu-util` 로 바로 프로그래밍할 수 있습니다. 프로그래머나 점퍼가 필요
없습니다.

공식 문서에도 플래싱 방법(Windows 포함)이 있습니다. 이 페이지는 우리가 쓴
macOS / Linux 명령줄 방법입니다.

## 0. 설치

```bash
brew install dfu-util          # macOS
sudo apt install dfu-util      # Debian / Ubuntu / Raspberry Pi OS
```

고정한 커밋의 업스트림 `scripts/firmware/` 에서 `ECUA.bin` 을 내려받아
확인합니다:

```bash
shasum -a 256 ECUA.bin     # macOS  (Linux: sha256sum ECUA.bin)
```

`6c1e19c` 의 값:
`85ebf0abcdac29daa1751fabe772d09f4d583c086d2fae08e842cd9342a1c59c`.

## 1. 보드 인식 확인

**데이터** 마이크로 USB 케이블로 보드를 컴퓨터에 연결합니다.

```bash
dfu-util -l
```

`[0483:df11]` 과 `@Internal Flash /0x08000000/256*02Kg`(256 페이지 × 2 KB =
512 KB)가 보여야 합니다. 아무것도 없으면
[문제 해결](troubleshooting.md#_2)을 보십시오.

## 2. 현재 내용 저장 (읽기만)

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:0x80000 -U before.bin
```

새 보드라면 524288 바이트 전부 `0xFF` 입니다. 기록으로 보관하십시오.

## 3. 쓰기

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000 -D ECUA.bin
```

## 4. 다시 읽어 비교

파일 크기만큼 정확히 읽어 비교합니다:

```bash
SIZE=$(wc -c < ECUA.bin)
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:$SIZE -U back.bin
cmp ECUA.bin back.bin && echo VERIFIED
```

쓰기와 비교에 같은 `.bin` 파일을 쓰십시오. (`.hex` 판은 프로그래밍하지 않는
작은 빈 구간이 있어 다시 읽으면 값이 다릅니다. 무해하지만 `cmp` 가
실패합니다.)

## 5. DFU 종료, 펌웨어 시작

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:leave -D ECUA.bin
```

!!! note "여기서 나는 오류는 정상"
    `Error during download get_status` 로 끝날 수 있습니다. 요청대로 칩이
    재시작한 것이지 쓰기 실패가 아닙니다. 실제 확인은 4단계입니다.

## 6. ECU A 동작 확인

이제 보드가 **RAMN Composite Device** 와 시리얼 포트로 보입니다:
macOS는 `/dev/cu.usbmodem…`, Linux는 `/dev/ttyACM0`.

`V` + 캐리지 리턴(slcan "버전" 명령)을 보냅니다. 예: Python

```python
import serial, time
s = serial.Serial("/dev/cu.usbmodemXXXX", 115200, timeout=1)  # 내 포트로
s.write(b"V\r"); time.sleep(0.3); print(s.read(200))
```

우리 보드의 응답: `V1 SLCAN RAMN (Dec  7 2026 …)`.
