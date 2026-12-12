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
  ECU B/C/D.
- [작업 기록](log.md)은 실제로 한 일의 날짜별 기록입니다.

## 진행 상황

| 단계 | 상태 |
|------|------|
| 첫 전원 (충전기) | 시험 완료, macOS 작업대, 2026-12-12 |
| ECU A USB DFU 플래싱 | 시험 완료, macOS, 2026-12-12 |
| ECU B, C, D CAN 플래싱 | 시험 완료, macOS, 2026-12-12 |
| 확장 보드 | [포드 분리 시험함 2026-12-12, 장착은 시험 전](expansions.md) |

## 사용한 펌웨어 버전

업스트림 커밋
[`6c1e19c`](https://github.com/ToyotaInfoTech/RAMN/tree/6c1e19c6c6c305c797cfe77217355483e165b131/scripts/firmware)
(`scripts/firmware/`). 커밋 하나를 고정하고, 바꾸기로 결정할 때까지 그대로
사용하십시오.

---

*이강원이 Claude(Anthropic)의 도움을 받아 작성했습니다.
[기여자](credits.md) 참고.*
