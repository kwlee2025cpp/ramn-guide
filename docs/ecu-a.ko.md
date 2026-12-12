# 3. ECU A USB 플래싱 (DFU)

*테스트: 보드 1개, macOS, dfu-util 0.11, 펌웨어 `6c1e19c`, 2026-12-12.*

새 보드의 ECU A는 STM32 **USB DFU 부트로더**로 부팅하므로, 컴퓨터에서
`dfu-util` 로 바로 펌웨어를 쓸 수 있습니다. ST-Link 같은 프로그래머나
점퍼 설정이 필요 없습니다.

공식 문서에도 플래싱 방법(Windows 포함)이 있습니다. 여기서는 macOS / Linux
커맨드라인 방식을 소개합니다.

## 0. 설치

```bash
brew install dfu-util          # macOS
sudo apt install dfu-util      # Debian / Ubuntu / Raspberry Pi OS
```

고정한 커밋(`6c1e19c`)의 업스트림 [`scripts/firmware/`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware) 에서
[`ECUA.bin`](https://github.com/ToyotaInfoTech/RAMN/raw/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware/ECUA.bin) 을 내려받아 해시를 확인합니다:

```bash
shasum -a 256 ECUA.bin     # macOS  (Linux: sha256sum ECUA.bin)
```

`6c1e19c` 기준 값:
`85ebf0abcdac29daa1751fabe772d09f4d583c086d2fae08e842cd9342a1c59c`.

## 1. 보드 인식 확인

**데이터 전송이 되는** 마이크로 USB 케이블로 보드를 컴퓨터에 연결합니다.

```bash
dfu-util -l
```

`[0483:df11]` 과 `@Internal Flash /0x08000000/256*02Kg`(256 페이지 × 2 KB =
512 KB)가 표시되면 정상 인식된 것입니다. 아무것도 나오지 않으면
[문제 해결](troubleshooting.md#nothing-shows-up)을 참고하세요.

## 2. 현재 내용 백업 (읽기만)

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:0x80000 -U before.bin
```

새 보드라면 524288바이트가 전부 `0xFF` 입니다. 기록용으로 보관하세요.

## 3. 쓰기

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000 -D ECUA.bin
```

## 4. 다시 읽어 비교 { #4-read-back-and-compare }

파일 크기만큼 정확히 읽어서 일치하는지 비교합니다:

```bash
SIZE=$(wc -c < ECUA.bin)
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:$SIZE -U back.bin
cmp ECUA.bin back.bin && echo VERIFIED
```

쓰기와 비교에는 같은 `.bin` 파일을 쓰세요. (`.hex` 버전에는 쓰지 않는
작은 빈 구간이 있어 다시 읽은 값과 달라집니다. 문제는 없지만 `cmp` 는
실패합니다.)

## 5. DFU 종료, 펌웨어 시작 { #5-leave-dfu-and-start-the-firmware }

```bash
dfu-util -d 0483:df11 -c 1 -a 0 -s 0x08000000:leave -D ECUA.bin
```

!!! note "여기서 나는 오류는 정상"
    `Error during download get_status` 로 끝날 수 있습니다. 요청대로 칩이
    재시작했기 때문이며 쓰기 실패가 아닙니다. 실제 검증은 4단계에서 끝났습니다.

## 6. ECU A 동작 확인

이제 보드가 **RAMN Composite Device** 와 시리얼 포트로 인식됩니다:
macOS는 `/dev/cu.usbmodem…`, Linux는 `/dev/ttyACM0`.

`V` + 캐리지 리턴(slcan "버전" 명령)을 보냅니다. Python 예:

```python
import serial, time
s = serial.Serial("/dev/cu.usbmodemXXXX", 115200, timeout=1)  # 내 포트로 변경
s.write(b"V\r"); time.sleep(0.3); print(s.read(200))
```

우리 보드의 응답: `V1 SLCAN RAMN (Dec  7 2026 …)`.
