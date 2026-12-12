# RAMN 실험 노트

[RAMN](https://github.com/ToyotaInfoTech/RAMN) 보드(Resistant Automotive
Miniature Network: STM32L552 ECU 4개를 CAN / CAN-FD 버스 하나로 연결한 보드)를
실제로 처음 구동하면서 정리한 실습 노트입니다.

!!! warning "비공식 문서"
    Toyota Motor Corporation과 관계없는 비공식 문서입니다. 공식 문서는
    <https://ramn.readthedocs.io> 이며, 이 노트와 내용이 다르면 공식 문서를
    따르세요.

## 읽는 방법

- 모든 단계에 **어디서 테스트했는지**(보드, OS, 날짜)를 적었습니다.
  **아직 테스트하지 않음** 으로 표시된 단계는 결과가 아니라 계획입니다.
- 페이지 순서가 실제 작업 순서입니다: 구성품 → 첫 전원 인가 → ECU A →
  ECU B/C/D → 확장 보드 → CAN 버스 모니터링.
- [작업 기록](log.md)에는 실제로 한 일을 날짜별로 남겼습니다.
- 이 노트에서 **플래싱**은 펌웨어를 MCU의 플래시 메모리에 쓰는 것(흔히
  "펌웨어 굽기", "펌웨어 다운로드")을 말합니다.

## 준비물

저희가 사용한 것:

- RAMN 세트: 메인 보드와 확장 보드("포드") 4개.
- **데이터 전송이 되는** 마이크로 USB 케이블. 충전기에 딸려 오는 케이블 중
  상당수는 충전 전용입니다([문제 해결](troubleshooting.md) 참고).
- 첫 전원 인가용 휴대폰 충전기.
- macOS 또는 Linux 컴퓨터(저희는 macOS). `dfu-util` 과 Python 3
  (`pyserial`, `python-can`, `intelhex`)가 필요합니다.
- 특정 커밋으로 고정한 업스트림 RAMN 저장소(아래 참고). 펌웨어 파일과
  `canboot.py` 도구가 들어 있습니다.
- 포드 분리용: 니퍼(전자용 정밀 니퍼, 흔히 "리드 커터"로 판매. 일반
  니퍼도 됨), 종이 상자나 쟁반, 젖은 키친타월, 니트릴 장갑.
- 선택: 멀티미터(저희는 Hioki 3244-60), 포드를 받칠 접은 판지.

저희 보드에는 SW3(조명 스위치, CHASSIS)와 SW4(시동 키, BODY) 두 부품이
미실장 상태였습니다. 이 스위치가 필요하면 부품을 따로 구해야 합니다.

## 전체 순서 요약

1. 구성품을 확인하고 취급 요령을 읽습니다([1단계](hardware.md)).
2. 선택: 멀티미터로 점검합니다. 그다음 휴대폰 충전기로 1분간 전원을
   넣어 봅니다([2단계](first-power.md)).
3. ECU A를 USB로 플래싱하고, 다시 읽어 일치하는지 비교한 뒤, `V` 명령에
   응답하는지 확인합니다([3단계](ecu-a.md)).
4. ECU A를 거쳐 CAN으로 ECU B, C, D를 플래싱하고, 버스에 통신이 있는지
   확인합니다([4단계](ecu-bcd.md)).
5. 패널에서 포드를 분리해 장착하고, 전원을 넣어 스위치·노브·슬라이더를
   하나씩 확인합니다([5단계](expansions.md)).
6. ECU A를 통해 CAN 버스 데이터를 모니터링합니다([6단계](watching-bus.md)).
7. 한 일과 결과를 기록합니다. 저희 기록은 [작업 기록](log.md)에 있습니다.

문제가 생기면 [문제 해결](troubleshooting.md)을 참고하세요.

## 진행 상황

| 단계 | 상태 |
|------|------|
| 첫 전원 인가 (충전기) | 테스트 완료, macOS, 2026-12-12 |
| 멀티미터 점검 | [테스트 완료, 2026-12-12 (플래싱 후)](first-power.md) |
| ECU A USB DFU 플래싱 | 테스트 완료, macOS, 2026-12-12 |
| ECU B, C, D CAN 플래싱 | 테스트 완료, macOS, 2026-12-12 |
| 확장 보드 | [테스트 완료, 2026-12-12 (SW3, SW4 미실장)](expansions.md) |
| CAN 버스 모니터링 | [테스트 완료, 2026-12-12, macOS (Linux 방법은 아직)](watching-bus.md) |

## 사용한 펌웨어 버전

업스트림 커밋
[`6c1e19c`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware)
(`scripts/firmware/`). 커밋 하나로 고정해 두고, 바꾸기로 정할 때까지 그대로
쓰세요.

---

*이강원이 Claude(Anthropic)의 도움을 받아 작성했습니다.
[기여자](credits.md) 참고.*
