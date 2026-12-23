---
title: docsync-verification-hub
description: '다중 저장소 facts.v1.json 제로 트러스트 통합 검증 허브 (docsync v1)'
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 통합 기계 실측 검증 허브 (`docsync v1`)

<!-- [왜] 여러 저장소에 분산된 facts.v1.json을 제로 트러스트 검증 후 한 문서에 집계한다. -->
<!-- [동작] 각 저장소 facts.v1.json의 스키마·열거형을 검증하고 마크다운 이스케이프를 적용해 렌더링한다. -->
<!-- [확인] docsync hub --check --strict 실행으로 의미적 일치와 유출 0건을 검증한다. -->
<!-- [한계] 하위 저장소 원시 XML을 허브에 중복 복사하지 않고 facts.v1.json 해시와 링크로 참조한다. -->

- **종합 판정**: **`PASS`** (`12`개 저장소 집계)

## 1. 저장소별 종합 현황

| 저장소 | 라이선스 | 판정 | 스냅샷 통과 | `facts.v1.json` 해시 |
| :--- | :---: | :---: | :---: | :--- |
| **canary-rollout-lab** | `AGPL-3.0-only` | `PASS` | `2/2` | `b50db96b2f4d856c...` |
| **cli-showcase** | `AGPL-3.0-only` | `PASS` | `2/2` | `eb64942681a537f0...` |
| **docsync** | `AGPL-3.0-only` | `PASS` | `2/2` | `c4bcefa3dfd3c8ec...` |
| **ebpf-wire-to-code-tracer** | `GPL-2.0-only` | `PASS` | `1/1` | `b36fc1867a058d9c...` |
| **enclave-ssh-queue** | `AGPL-3.0-only` | `PASS` | `3/3` | `2bc8e9a10705d0d1...` |
| **papers-i-must-read** | `AGPL-3.0-only` | `PASS` | `0/0` | `5a548522753e4e17...` |
| **pdf-flow-markdown** | `Apache-2.0` | `PASS` | `2/2` | `f71b6d5a1e18c8de...` |
| **pdf-flow-server** | `AGPL-3.0-only` | `PASS` | `13/13` | `fdb6dc6d162dca46...` |
| **pg-orm-boundary-lab** | `Apache-2.0` | `PASS` | `0/0` | `d8a180a5d0ddfa0b...` |
| **refactoring-domain** | `AGPL-3.0-only` | `PASS` | `2/2` | `b3102cf5a6b408b0...` |
| **refactoring-mechanical** | `AGPL-3.0-only` | `PASS` | `2/2` | `c9722753ea6b5a7b...` |
| **settlebook** | `Apache-2.0` | `PASS` | `12/12` | `e74995e391d5a0de...` |

## 2. `canary-rollout-lab` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **S01~S14 카나리 배포 시나리오·훅·계약 단위 테스트 (unittest)** | `PASS` | 23/23 통과 (5 스위트) |

## 3. `cli-showcase` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **정적 웹·ASVS·비트마스크 DP·JS 런타임 계약 테스트 (unittest)** | `PASS` | 16/16 통과 (2 스위트) |

## 4. `docsync` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **문서 매트릭스·보안·원시 파서·SVG 배지·허브 단위 테스트 (unittest)** | `PASS` | 28/28 통과 (6 스위트) |

## 5. `ebpf-wire-to-code-tracer` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **커널 BPF 프로파일링 및 Open-Loop SLA 벤치마크** | `PASS` | 드롭 0건 · kretprobe 누락 0=True · 정격 1000 RPS (최대 8000 RPS) · BPF 21.21 MiB |

## 6. `enclave-ssh-queue` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **Swift 6 단위·정책·스트레스·OpenSSH 종단 테스트 (swift test)** | `PASS` | 41/41 통과 (1 스위트) |
| **기술 스택 카탈로그 추적성 단위 테스트 (unittest)** | `PASS` | 3/3 통과 (1 스위트) |

## 7. `papers-i-must-read` 상세 스냅샷

- *(원시 스냅샷 수집기 없음 — 실시간 코드·매니페스트 검증 모드)*

## 8. `pdf-flow-markdown` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **flow.ir.v1 스키마·불변식·채점 하네스·보안 가드 단위 테스트 (unittest)** | `PASS` | 16/16 통과 (3 스위트) |

## 9. `pdf-flow-server` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | errors=0 |
| **오프라인 $10 비용 가드레일** | `PASS` | exit_code=0 |
| **L9 줄·분기 커버리지 (coverage.py)** | `PASS` | 줄 88.55% (4881/5512) · 분기 72.85% · 종합 85.38% |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **Kubernetes 매니페스트 스키마 검증 (kubeconform)** | `PASS` | invalid=0, resources=11, skipped=1, valid=10 |
| **L8 추상 구문 트리 변이 테스트 (mut-audit)** | `PASS` | 변이 86.07% (105/122 사멸) |
| **주간 서비스 운영 스냅샷** | `PASS` | 운영 4/4 · 월 정가 $1.3 / 실부담 $1.3 |
| **L1~L4 테스트 피라미드 (pytest)** | `PASS` | 93/93 통과 (1 스위트) |
| **정적 분석·보안 규칙 (Ruff)** | `PASS` | security_s_violations=0, violations=0 |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit_code=0 |
| **Terraform 오프라인 단위 테스트** | `PASS` | errored=0, failed=0, passed=4 |
| **인프라·컨테이너 설정 보안 감사 (Trivy)** | `PASS` | 통과 210건 · CRITICAL 0 / HIGH 0 |
| **프론트엔드 단위·슬라이스 테스트 (Vitest)** | `PASS` | 11/11 통과 (6 스위트) |

## 10. `pg-orm-boundary-lab` 상세 스냅샷

- *(원시 스냅샷 수집기 없음 — 실시간 코드·매니페스트 검증 모드)*

## 11. `refactoring-domain` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **단위·종단·하드닝·오라클·진화 루프 테스트 스위트 (unittest)** | `PASS` | 54/57 통과 (11 스위트) |

## 12. `refactoring-mechanical` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **단위·계약·변이·PG 엔진 테스트 스위트 (unittest)** | `PASS` | 47/47 통과 (9 스위트) |

## 13. `settlebook` 상세 스냅샷

| 검증 항목 | 판정 | 기계 추출 수치 |
| :--- | :---: | :--- |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | errors=0 |
| **오프라인 $10 실부담 비용 가드레일** | `PASS` | exit_code=0 |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 발견 0건 |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | failed=0, passed=3, total=3 |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 92.15% (12170/13207) · 분기 72.48% |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 500/500 통과 (69 스위트) · ArchUnit 43/43 |
| **주간 서비스 운영 스냅샷** | `PASS` | 운영 5/5 · 월 정가 $15.04 / 실부담 $0.0 |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 84.39% (838/993 사멸) |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit_code=0 |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | errors=0, valid=True, warnings=0 |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy)** | `PASS` | 통과 303건 · CRITICAL 0 / HIGH 0 |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 294/294 통과 (93 스위트) |
