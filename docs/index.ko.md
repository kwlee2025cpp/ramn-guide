# RAMN 실험 노트

[RAMN](https://github.com/ToyotaInfoTech/RAMN) 보드(Resistant Automotive
Miniature Network: STM32L552 ECU 4개가 하나의 CAN / CAN-FD 버스로 연결됨)를
처음 구동하는 과정을 실제 보드에서 해 보며 기록한 실용 노트입니다.

!!! warning "비공식 문서"
    Toyota Motor Corporation과 무관하며 공식 승인을 받은 문서가 아닙니다.
    공식 문서는 <https://ramn.readthedocs.io> 이며, 이 노트와 공식 문서가
    다르면 공식 문서를 따르십시오.

## 읽는 방법

- 모든 단계에 **어디서 시험했는지**(보드, OS, 날짜)를 적습니다.
  **아직 시험 안 함** 으로 표시된 단계는 결과가 아니라 계획입니다.
- 페이지 순서는 실제 작업 순서와 같습니다: 구성품 → 첫 전원 → ECU A →
  ECU B/C/D → 확장 보드.
- [작업 기록](log.md)은 실제로 한 일의 날짜별 기록입니다.

## 준비물

우리 보드에서 사용한 것:

- RAMN 세트: 메인 보드와 확장 보드("포드") 4개.
- **데이터**가 통하는 마이크로 USB 케이블. 충전기에 딸려 온 케이블 중
  상당수는 전원만 전달합니다([문제 해결](troubleshooting.md)).
- 첫 전원 인가용 휴대폰 충전기.
- macOS 또는 Linux 컴퓨터(우리는 macOS 사용). `dfu-util` 과 Python 3
  (`pyserial`, `python-can`, `intelhex`) 필요.
- 커밋 하나로 고정한 업스트림 RAMN(아래 참고). 펌웨어 파일과
  `canboot.py` 도구가 들어 있습니다.
- 포드 분리용: 니퍼(플러시 또는 대각 니퍼), 종이 상자나 쟁반, 젖은 키친타월,
  니트릴 장갑.
- 선택: 멀티미터(우리는 Hioki 3244-60 사용), 포드를 받칠 접은 판지 조각.

우리 보드에는 부품 두 개가 실장되어 있지 않았습니다: SW3(조명 스위치,
CHASSIS)와 SW4(엔진 키, BODY). 이 조작부가 필요하면 부품을 직접
구하십시오.

## 전체 순서 요약

1. 구성품을 확인하고 취급 요령을 읽습니다([1단계](hardware.md)).
2. 선택: 멀티미터 점검. 그다음 휴대폰 충전기로 1분 시험
   ([2단계](first-power.md)).
3. ECU A를 USB로 플래싱하고, 다시 읽어 비교하고, `V` 에 응답하는지
   확인합니다([3단계](ecu-a.md)).
4. ECU A를 거쳐 CAN으로 ECU B, C, D를 플래싱하고, 버스에 통신이 있는지
   확인합니다([4단계](ecu-bcd.md)).
5. 패널에서 포드를 분리해 장착하고, 전원을 넣고, 조작부를 하나씩
   시험합니다([5단계](expansions.md)).
6. ECU A를 통해 버스의 프레임을 관찰합니다([6단계](watching-bus.md)).
7. 한 일과 본 것을 기록합니다. 우리 기록은 [작업 기록](log.md)입니다.

문제가 생기면 [문제 해결](troubleshooting.md)을 보십시오.

## 진행 상황

| 단계 | 상태 |
|------|------|
| 첫 전원 (충전기) | 시험 완료, macOS 작업대, 2026-12-12 |
| 멀티미터 점검 | [시험함 2026-12-12 (플래싱 후)](first-power.md) |
| ECU A USB DFU 플래싱 | 시험 완료, macOS, 2026-12-12 |
| ECU B, C, D CAN 플래싱 | 시험 완료, macOS, 2026-12-12 |
| 확장 보드 | [시험함 2026-12-12 (SW3, SW4 미실장)](expansions.md) |
| 버스 관찰 | [시험함 2026-12-12, macOS (Linux 방법은 아직)](watching-bus.md) |

## 사용한 펌웨어 버전

업스트림 커밋
[`6c1e19c`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware)
(`scripts/firmware/`). 커밋 하나를 고정하고, 바꾸기로 결정할 때까지 그대로
사용하십시오.

---

*이강원이 Claude(Anthropic)의 도움을 받아 작성했습니다.
[기여자](credits.md) 참고.*
