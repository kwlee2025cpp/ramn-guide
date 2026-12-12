# 6. 버스 관찰하기

!!! warning "아직 시험 안 함"
    이 페이지는 업스트림 문서와 펌웨어를 바탕으로 한 계획입니다. 아래 ID
    목록만 우리 보드에서 확인했습니다([4단계](ecu-bcd.md) 참고). 각 절은
    실제로 해 본 뒤 "우리 작업대에서" 메모를 붙입니다.

ECU A는 **USB-CAN 어댑터**(slcan) 역할도 합니다. ECU A의 USB 포트로 ECU
4개가 보내는 모든 프레임을 차량 CAN 네트워크처럼 볼 수 있습니다. 관찰은
듣기만 하며, 어떤 ECU에도 쓰지 않습니다.

*필요한 것:* ECU A~D 플래싱 완료([3단계](ecu-a.md), [4단계](ecu-bcd.md)).
포드([5단계](expansions.md))는 선택이지만, 없으면 값이 바뀌지 않습니다.

## 누가 무엇을 보내나

고정한 커밋의 업스트림 펌웨어 기준(`ramn_vehicle_specific.h`,
`ramn_traffic_profiles.c`). [4단계](ecu-bcd.md)에서 센 10개 ID입니다.

| ID (16진) | 신호 | 보내는 ECU | 포드 조작부 |
|-----------|------|------------|-------------|
| `024` | 브레이크 | ECU C | 브레이크 슬라이더 |
| `039` | 가속 | ECU C | 가속 슬라이더 |
| `062` | 조향 | ECU B | 조향 노브 |
| `077` | 변속 | ECU C | 조이스틱 위 / 아래 |
| `098` | 경적 | ECU C | 조이스틱 가운데 누름 |
| `150` | 조명 명령 | ECU B | 조명 스위치 (SW3) |
| `1A7` | 방향 지시등 | ECU C | 조이스틱 왼쪽 / 오른쪽 |
| `1B8` | 엔진 키 | ECU D | 엔진 키 (SW4) |
| `1BB` | 조명 상태 | ECU D | (D3~D5) |
| `1D3` | 사이드 브레이크 | ECU B | 사이드 브레이크 스위치 |

업스트림 설명: 데이터 첫 2바이트가 값, 다음 2바이트가 메시지 카운터,
마지막 4바이트가 앞 4바이트의 CRC32입니다.

## 방법 1: Linux(라즈베리 파이), 업스트림 방식

Linux에는 CAN 지원(SocketCAN)이 내장되어 있습니다. `slcand` 가 ECU A의
시리얼 포트를 네트워크 인터페이스 `can0` 으로 바꿉니다.

```bash
sudo apt install can-utils
sudo slcand -o -c /dev/ttyACM0 && sudo ip link set up can0
```

ECU A에 할당된 포트를 쓰십시오(`dmesg` 로 확인). `can0` 이 잘 안 되면
업스트림은 `slcan0` 이라는 이름을 권합니다.

**ID별 최신 프레임, 바뀐 부분 강조:**

```bash
cansniffer -c can0
```

**모든 프레임**, 또는 한 ID만(`ID:마스크`):

```bash
candump can0
candump can0,024:7ff
```

**중지**하고 다른 도구가 시리얼 포트를 쓸 수 있게 하기:

```bash
sudo killall -w slcand
```

시리얼 포트는 한 프로그램만 잡을 수 있지만 `can0` 은 여러 프로그램이 함께
쓸 수 있습니다.

## 방법 2: macOS, python-can 사용

macOS에는 SocketCAN이 없어 `candump` 를 쓸 수 없습니다. python-can([4단계](ecu-bcd.md)에서
이미 설치)으로 ECU A를 slcan 어댑터로 열어 ID별 한 줄씩 실시간 표를 볼 수
있습니다:

```bash
python -m can.viewer -i slcan -c /dev/cu.usbmodemXXXX
```

`q` 로 끝냅니다. 먼저 이 포트를 쓰는 다른 프로그램을 닫으십시오.

## 해 볼 것

[5단계](expansions.md)의 조작부마다 해당 ID를 보면서 어느 바이트가 바뀌는지
기록합니다:

1. 브레이크·가속 슬라이더: `024`, `039`.
2. 조향 노브: `062`.
3. 사이드 브레이크: `1D3`.
4. 조이스틱 위 / 아래, 가운데, 왼쪽 / 오른쪽: `077`, `098`, `1A7`.
5. 조명: 아무것도 건드리지 않고 `150` 을 봅니다. 우리 보드에는 SW3가 없는데
   D3~D5가 켜져 있습니다. ECU B가 여기서 보내는 값이 그 이유를 보여 줄 수
   있습니다.

## 업스트림 참고

- 업스트림 quickstart, "Starting slcand", "Observing CAN Traffic with
  Cansniffer", "Dumping CAN Traffic":
  <https://ramn.readthedocs.io/en/latest/quickstart.html>
- 업스트림 CAN 튜토리얼(slcan, SocketCAN, 비트레이트):
  <https://ramn.readthedocs.io/en/latest/userguide/can_tutorial.html>
