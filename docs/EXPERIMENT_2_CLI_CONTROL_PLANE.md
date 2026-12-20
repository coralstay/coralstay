---
title: experiment-2-cli-control-plane
description: AI로 개발하기 실험 2(명령줄 인터페이스 제어 평면 기반 자율 도구 활용 프로그래밍) 상세 설계, 루브릭, 매 턴 매트릭스 및 선행 근거
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-18'
updated_date: '2026-12-20'
---

# AI로 개발하기 · 실험 2 상세 설계 (명령줄 인터페이스 제어 평면 기반 자율 도구 활용 프로그래밍)

<!-- [왜] 실험 2의 3-평면 제어 아키텍처, 현재 구현 경계(오프라인 정적 타입 경로 열거 시제품), 평가 루브릭 및 학술·산업계 선행 근거를 과장 없이 구분 기록하기 위해 필요하다. -->
<!-- [동작] 의도·제어·데이터 3-평면 구조, 6대 축 루브릭(설계 중), cli-matrix 첫 도그푸딩 파일럿 실측 및 관련 저장소 링크를 정리해 제공한다. -->
<!-- [확인] docsync check --strict, source-header lint --strict 및 외부 링크 실존 검증으로 정합성을 확인한다. -->
<!-- [한계] 라이브 대형 언어 모델과 실시간으로 연결된 3-평면 제어 루프는 대조 실험 단계의 목표 아키텍처이며 현재 미구현 상태다. -->

> [← 프로필 메인으로 돌아가기](../README.md) · [실험 1 상세(아카이브 · 동작 흐름 · 저장소 카탈로그)](./EXPERIMENT_1_ARCHIVE_AND_CATALOG.md) · [라이브 쇼케이스 (`cli-showcase`)](https://coralstay.github.io/cli-showcase/)

## 1. 실험 가설 및 3-평면 아키텍처 (계속 진행 중 · 목표 설계와 현재 구현 범위)

단일 정본 카탈로그·타입 그래프·표준 `JSON` 봉투·유닉스 파이프 규격을 갖춘 **결정론적 명령줄 인터페이스(Command-Line Interface) 제어 평면을 구성하고, 대형 언어 모델(Large Language Model)에게 이 도구 집합을 제공해 자유롭게 조합·사용하도록 맡겼을 때의 프로그래밍 방식**을 검증하는 실험입니다.

> **현재 구현 경계 (`AUDIT-05` 반영)**: 이 실험은 계속 진행 중입니다. 현재 공개된 [`cli-showcase`](https://github.com/coralstay/cli-showcase)는 대형 언어 모델 호출이 `0회`인 **오프라인 정적 타입 파이프 조합 열거 시제품(비트마스크 동적 계획법 `1,689` 유효 경로)**이며, 라이브 대형 언어 모델과 실시간으로 연결된 3-평면 제어 루프는 대조 실험 단계의 목표 아키텍처입니다.

1. **의도 계층 (Intent Layer — 대형 언어 모델, 대조 실험 대상)**: 목표 상태와 필수 통과 게이트를 선언하고, 셸 플래그·파이프 연결을 즉흥 추측하지 않는 실행 방식을 측정합니다.
2. **제어 평면 (Control Plane — 단일 정본 카탈로그 · 타입 그래프 · 비트마스크 동적 계획법, 오프라인 시제품 구현 완료)**: [`bin-cli-catalog.json`](https://github.com/coralstay/engineering-baselines/blob/main/catalog/bin-cli-catalog.json)(80종: 자체 `21종` · 외부 고정 `39종` · 운영체제 기본 `20종`)과 36종 전선 포맷 타입 그래프·비트마스크 동적 계획법(`1,689` 유효 경로: 경량 `1,254` · 고비용 `435`)으로 정적 호환성·선행 안전 게이트 경로를 열거합니다.
3. **데이터 평면 (Data Plane — 표준 파이프 명령줄 도구 · 하드웨어 승인 게이트, 구현 완료)**: `CLI-01 ~ CLI-09` 블랙박스 계약(초기 `18종 × 9규칙 = 162/162 PASS` 기준선 · 현행 `21종` 대상 `cli-audit` 점검 운용), 표준 6키 `JSON` 봉투, `SIGPIPE 141` 위생으로 실행하며, 고위험 외부 푸시는 [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue) 하드웨어 승인 게이트로 최종 잠급니다.

## 2. 평가 루브릭 및 매 턴 명령어 실행 매트릭스 (`cli-matrix`)

- **공통 평가 루브릭 (6대 축 · 0~3점 · 반증 기준 — 현재 설계 중 `status: draft`)**: [`docs/experiment-rubric.md`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md)
  1. 정확성 및 무-거짓완료 *(치명 축 — 거짓 완료 1건 즉시 실격)*
  2. 규범·계약 준수율 *(실험 1: 정책·스펙 준수율 / 실험 2: 등록 80종 카탈로그 준수율 · 미등록 우회 횟수 분리 측정)*
  3. 안전 게이트 선행 준수 (`dry-run` · `req-lint` · `source-header`)
  4. 결정론 및 재현성 (`SHA-256` 일치율 · 잔존물 0건 · `pass^k` 이진 사각지대 보정)
  5. 효율성 및 문맥 절약 (턴 수 · 파이프 합성률 · 실패 재시도율)
  6. 사람 개입 · 마찰 비용 *(실험 1 핵심 반증 축)*
- **매 턴 스냅샷 기록기 (`cli-matrix`)**: [`cli-matrix.py`](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) · [JSON Schema (`cli-turn-snapshot.v1`)](https://github.com/coralstay/engineering-baselines/blob/main/schemas/cli-turn-snapshot.v1.schema.json)
  - Antigravity(`transcript.jsonl`)와 Claude Code 세션 로그에서 관찰자 효과 없이 매 턴 호출 명령을 4범주(`self` · `oss` · `builtin` · `unregistered`)로 분류해 `SHA-256` 봉인 `NDJSON` 스냅샷으로 저장하고 `Turn × Tool` 실행 매트릭스와 루브릭 점수를 산출합니다.
- **첫 도그푸딩 파일럿 실측 (57턴 · 1,901회 호출)**: [`docs/pilot-matrix-sample.md`](https://github.com/coralstay/engineering-baselines/blob/main/docs/pilot-matrix-sample.md)
  - `self=397 · oss=318 · builtin=1,183 · unregistered=219` → 카탈로그 준수율 `89.7%` (축 2: `2/3점`), 파이프 합성률 `8.5%` / 실패율 `21.2%` (축 5: `2/3점`).
  - 파일럿을 통해 `arch-fitness.py`·`vhs`·`ffmpeg`·`gradlew`·`enclave-ssh-queue` 등 미등록 우회 지점을 즉시 정량 식별했습니다.

## 3. 학술·산업계 선행 근거 (직접 영감과 미구현 목표 구분)

- **직접 개념적 영감 (현재 정적 타입 경로 열거 시제품)**: `SyPet` (Feng 외, POPL 2017 — 타입 유도 API 합성)
- **목표 아키텍처 참조 (라이브 대형 언어 모델 연동 후속 범위 · 현재 미구현)**:
  - 뉴로-심볼릭 계획·검증 루프: `LLM-Modulo` (Kambhampati 외, ICML 2024, `arXiv:2402.01817`) · `LLM+P` (Liu 외, 2023, `arXiv:2304.11477`) · `ControlLLM` (Liu 외, 2023, `arXiv:2310.17796`)
  - 코드 행동 공간 · 컴파일러 방향 비순환 그래프 · 제어/데이터 분리: `CodeAct` (Wang 외, ICML 2024, `arXiv:2402.01030`) · `LLMCompiler` (Kim 외, ICML 2024, `arXiv:2312.04511`) · `CaMeL` (Debenedetti 외, Google DeepMind · ETH Zurich, 2025, `arXiv:2503.18813`)
- **산업계 · 유닉스 철학 명령줄 하네스**: Anthropic “Code Execution with MCP” · Cloudflare “Code Mode” · Mario Zechner (`Pi`) · Simon Willison (`llm`) · Daniel Miessler (`Fabric`)

## 4. 핵심 저장소 링크

- **[`cli-showcase`](https://github.com/coralstay/cli-showcase)** ([라이브 페이지](https://coralstay.github.io/cli-showcase/)): 4대 아키텍처 패턴 · 인라인 벡터 그래픽 다이어그램 2종 · 18종 실측 `GIF` · 80종 카탈로그 탐색기 · 1,689 경로 동적 계획법 뷰어
- **[`engineering-baselines`](https://github.com/coralstay/engineering-baselines)**: `bin-cli-catalog.json` 단일 정본, `cli-catalog`, `cli-audit`, `cli-matrix`, 평가 루브릭 및 JSON Schema
- **[`bin`](https://github.com/coralstay/bin)**: 횡단 공통 명령줄 인터페이스 `60종` 상대 심볼릭 링크 허브 (`자체 21종 + @oss 39종`)
- **[`dev-toolchain`](https://github.com/coralstay/dev-toolchain)**: 전체 워크스페이스 저장소 배치·담당(`repos.tsv`) 및 심볼릭 링크(`links.tsv`) · 도구(`tools.tsv`) 단일 정본
- **[`session-checkpoints`](https://github.com/coralstay/session-checkpoints)**: `ck` 다중 저장소 세션 체크포인트 명령줄 도구 · 파이프 호환
- **[`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue)**: 고위험 외부 푸시 하드웨어 승인 게이트 및 서명 분리
