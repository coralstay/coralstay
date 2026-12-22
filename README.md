<a href="./docs/docsync/HUB.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
    <img alt="coralstay — 실무 백엔드·커널 계측·AI 제어 실험 워크스페이스" src="./assets/header-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <sub>바로가기 · <a href="#핵심-프로젝트">핵심 프로젝트 (4)</a> · <a href="#검증-랩--리팩토링--ai-실험--규격--문헌--거버넌스">검증 랩 · 도구 · 실험 · 문헌</a> · <a href="#github-활동--언어-비중-graphql-스냅샷">활동 · 언어</a> · <a href="#워크스페이스-자가-감사와-검증된-근거">자가 감사 · 검증된 근거</a> · <a href="#상세-탐색--공개-저장소">상세 탐색</a> · <a href="./docs/docsync/HUB.md">통합 검증 허브</a> · <a href="./docs/README.md">문서 색인</a></sub>
</p>

이 워크스페이스에는 **실행 가능한 구현 저장소**와 **프롬프팅 실험(`5,217`건)·설계/학습 스캐폴딩 저장소**가 함께 존재합니다. 아래 목록에는 각 저장소의 실제 구현 상태와 기계 실측 한계를 그대로 표기합니다.

---

# 핵심 프로젝트

실제 실행 가능한 서비스·시스템 도구 `4`개입니다 *(설계 단계 `erp-toy`, 규격 완료·구현 대기 `pdf-flow-markdown`, 학습용 게시판 `react-next-spring-postgresql-terraform-aws`는 아래 목록과 전체 디렉터리로 분리했습니다)*.

### [Settlebook](https://github.com/coralstay/settlebook) &nbsp; `운영 중`
외식 프랜차이즈·다점포 배달 매출 통합 정산 및 불변 복식부기 원장 플랫폼 (`Java 25` · `Spring Boot 4.2` · `PostgreSQL 18 FORCE RLS` · `Cloud Run v2`).
- **기계 실측**: <!-- ds:settlebook.metrics -->`JUnit 287/287`, `ArchUnit 23/23`, `JaCoCo 91.73%`, `PIT` 변이 `84.2%`(`325/386`), `Vitest 169/169`<!-- /ds:settlebook.metrics -->
- **바로가기**: [라이브 웹](https://settlebook-web-nwdgfa6bwq-du.a.run.app) · [코드](https://github.com/coralstay/settlebook) · [실측 리포트](https://github.com/coralstay/settlebook/blob/main/docs/docsync/VERIFICATION.md) · [아키텍처](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md)

### [kray (`ebpf-wire-to-code-tracer`)](https://github.com/coralstay/ebpf-wire-to-code-tracer) &nbsp; `릴리스 v2.0.4`
`L2 XDP` 수신부터 커널 스택(`L3~L6`)·사용자 함수(`L7 Uprobe`)·송신까지 단일 64비트 식별자로 나노초 지연을 추적하는 정적 `musl` C 커널 관측 도구.
- **기계 실측 · 한계**: `54` BPF 프로그램 · `Rocky Linux 9.8` `100/100` 랩 · `160/160` 장애 검증 · 최대 `8,000 RPS` 드롭 `0` *(M:N 코루틴·Ubuntu 미검증)*
- **바로가기**: [라이브 쇼케이스](https://coralstay.github.io/ebpf-wire-to-code-tracer/) · [코드](https://github.com/coralstay/ebpf-wire-to-code-tracer) · [릴리스 `v2.0.4`](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) · [벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md)

### [pdf-flow-server](https://github.com/coralstay/pdf-flow-server) &nbsp; `개발 진행 중`
비동기 PDF → 포터블 마크다운(`.pmd.md`)·JSON 변환 서버 (`FastAPI` · `Celery` · `RabbitMQ` · `PostgreSQL 17` · `Cloud Run v2`). 핵심 변환 코어를 `pdf-flow-markdown` 기반으로 교체 진행 중입니다.
- **기계 실측 · 한계**: 악성 PDF·`TarSlip` 차단 · 월 `$10` 상한 내 실측 `$1.30` · <!-- ds:pdf_flow_server.metrics -->`pytest 93/93`, 변이 `86.07%`(`105/122`), 종합 커버리지 `85.38%` *(분기 `72.85%`)*, `Vitest 11/11`<!-- /ds:pdf_flow_server.metrics -->
- **바로가기**: [라이브 웹](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/) · [Swagger](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/docs) · [코드](https://github.com/coralstay/pdf-flow-server) · [실측 리포트](https://github.com/coralstay/pdf-flow-server/blob/main/docs/docsync/VERIFICATION.md)

### [enclave-ssh-queue](https://github.com/coralstay/enclave-ssh-queue) &nbsp; `개발 진행 중`
AI 코딩 에이전트의 변경 폭발 반경·Diff를 확인한 뒤 Apple Secure Enclave Touch ID로 승인하는 macOS 설치형 메뉴바 앱 (`v0.5.2`).
- **기계 실측 · 한계**: 외부 Swift 패키지 `0`개 · `Swift 41/41` · `SQLite3 WAL` · TOCTOU 차단 *(macOS 전용·미완성)*
- **바로가기**: [코드](https://github.com/coralstay/enclave-ssh-queue) · [가이드](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/GUIDE.md) · [위협 모델](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/security/THREAT_MODEL_AND_AUDIT.md) · [실측 리포트](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/docsync/VERIFICATION.md)

---

## 검증 랩 · 리팩토링 · AI 실험 · 규격 · 문헌 · 거버넌스

### 배포 · 영속성 · 리팩토링 검증
- [**`canary-rollout-lab`**](https://github.com/coralstay/canary-rollout-lab) `운영 연동` — `Cloud Run v2` 점진적 카나리(`1→5→25→50%`)·30분 자동 롤백·파괴적 SQL 정적 차단(`S01~S14`, `unittest 23/23`). `Settlebook`·`pdf-flow-server` 고정 연동 · [엔진](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py) · [14대 시나리오](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/README.md) · [실측](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/docsync/VERIFICATION.md)
- [**`pg-orm-boundary-lab`**](https://github.com/coralstay/pg-orm-boundary-lab) `비용 중단` — `PostgreSQL 18 × Hibernate 7` 6축 영속성 경계 랩(`V5`). 전용 클라우드 비용 부담으로 1계층 성능 실측 중단(`$0.00/월`, 성능 가설 미검증 공개) · [중단 리포트](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md) · [운영 보고](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/ops-reports/OPS_REPORT.md)
- [**`refactoring-mechanical`**](https://github.com/coralstay/refactoring-mechanical) `도구 구현` — 외부 행위 100% 보존 기계적 리팩토링 순서 강제·사후 검증 CLI(`13`언어·`8`프레임워크·`PostgreSQL` 3-릴리스 락, `unittest 47/47`) · [가이드](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/GUIDE.md) · [실측](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/docsync/VERIFICATION.md)
- [**`refactoring-domain`**](https://github.com/coralstay/refactoring-domain) `도구 구현` — 반례 주도 이중 진화 루프 도메인 리팩토링 검증 CLI(`TLA+`·`Quint`·`Alloy 6`·`Lean 4`·`Z3` 연계, 시드 재현 JSON 차분 오라클, `unittest 54/57` [실패 `0` · 외부 솔버 미설치 `3`건 건너뜀]) · [가이드](https://github.com/coralstay/refactoring-domain/blob/main/docs/GUIDE.md) · [템플릿](https://github.com/coralstay/refactoring-domain/tree/main/templates) · [실측](https://github.com/coralstay/refactoring-domain/blob/main/docs/docsync/VERIFICATION.md)

### AI 개발 실험 · 차기 규격 · 설계
- **AI 개발 실험 1** ([아카이브](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md)) `일부 중단 · 진행 중` — 검증 지식 검색 주입과 훅·백로그(`claude-code-agile-hooks`, `Backlog.md`) 제어 실험. 100쪽 대응표본 2단 시각-언어 모델 파이프라인은 실측 열세(규칙 통과율 `89.0%` 대 단일 패스 기준선 `90.0%`, 지연 `2.28배`)로 중단하고 코어 규격(`pdf-flow-markdown`)으로 전환 · [실험 1 카탈로그](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md) · [agile-hooks 가이드](https://github.com/coralstay/claude-code-agile-hooks/blob/main/docs/GUIDE.md)
- **AI 개발 실험 2** ([`cli-showcase`](https://github.com/coralstay/cli-showcase)) `시제품 · 호출 대기` — 명령줄 제어 평면(총 `80`종 카탈로그[`bin` `60`종 + 운영체제 기본 `20`종] · `1,689` 유효 타입 파이프 경로 · `18`종 실측 GIF) 시제품 구축 완료. 라이브 모델 자율 호출 평가는 대기 중(`0`회) · [라이브 쇼케이스](https://coralstay.github.io/cli-showcase/) · [설계 문서](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md)
- [**`pdf-flow-markdown`**](https://github.com/coralstay/pdf-flow-markdown) `규격·하네스` — `pdf-flow-server` 차기 변환 코어용 읽기 흐름 중간 표현(`flow.ir.v1`·`pmd.v2`) 규격 및 `OmniDocBench` 채점 하네스(`unittest 16/16`). 개발 진행 중(라이브 엔진 실측 및 변환기 구현 대기) · [ADR-0001](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0001-reading-flow-standards-and-ir-schema.md) · [ADR-0002](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0002-evaluation-benchmark-and-engine-comparison.md)
- [**`erp-toy`**](https://github.com/coralstay/erp-toy) `설계 단계` — `C# .NET 8` · `Oracle 23ai` 전사적 자원 관리 16테이블 설계 명세, API 계약, 테스트 전략 문서 *(애플리케이션 코드 구현 전 · `0`줄)* · [설계 명세](https://github.com/coralstay/erp-toy/blob/main/docs/DESIGN_SPEC.md) · [테스트 전략](https://github.com/coralstay/erp-toy/blob/main/docs/TEST_STRATEGY.md)

### 기준 문헌 · 거버넌스
- [**`papers-i-must-read`**](https://github.com/coralstay/papers-i-must-read) `기준 문헌` — 44개 저장소 매핑 13대 기둥 무중복 문헌 `72`편(`56`편 공개 PDF 직통 · `52`편 `origin/main` 코드 대조 링크 `146`건), `19`대 방법론, `20`개 저장소 `42`건 인용 감사 원장 · [72편 목록](https://github.com/coralstay/papers-i-must-read/blob/main/docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론·사례](https://github.com/coralstay/papers-i-must-read/blob/main/docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [감사 원장](https://github.com/coralstay/papers-i-must-read/blob/main/docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)
- [**`coralstay/.github`**](https://github.com/coralstay/.github) `거버넌스` — 계정 전역 건강 파일 및 3단계 Rulesets 보호 수준(`Strict`·`Standard`·`Baseline`) 정본, `ADR-0001/0002`, 원격 드리프트 감사 스크립트 · [보호 등급 표](https://github.com/coralstay/.github/blob/main/docs/TIERS_AND_INVENTORY.md) · [ADR-0001](https://github.com/coralstay/.github/blob/main/docs/adr/0001-github-standard-governance-and-tradeoffs.md) · [ADR-0002](https://github.com/coralstay/.github/blob/main/docs/adr/0002-copilot-quota-fallback-and-review-separation.md)

---

## GitHub 활동 · 언어 비중 (GraphQL 스냅샷)

<p align="center">
  <a href="https://github.com/coralstay"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/github-activity-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/cards/github-activity-light.svg"><img alt="GitHub 최근 1년 공개 활동 — 기여 수·커밋·병합 요청 및 16주 추세 스파크라인" src="./assets/cards/github-activity-light.svg" width="49%"></picture></a>
  <a href="https://github.com/coralstay?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/github-languages-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/cards/github-languages-light.svg"><img alt="공개 비포크 언어 비중 상위 6 및 최신 릴리스 요약" src="./assets/cards/github-languages-light.svg" width="49%"></picture></a>
</p>

---

## 워크스페이스 자가 감사와 검증된 근거

> **집계 기준 범례**: GitHub 공개 스냅샷(`2026-12-20`) 기준 공개 저장소는 **`46`개**(`비포크 43` · `포크 3`), 로컬 `workspace-audit` 감사 대상은 **`43`개**, `dev-toolchain` 등록 원장은 **`44`개**입니다. 감사 대상 `43`개 중 `facts.v1.json` 보유 `40`개 가운데 `30`개는 스냅샷 배열이 빈 상태(`0/0`)이고 원시 테스트·보안 산출물을 파싱하는 저장소는 `10`개이며, 통합 검증 허브([`HUB.md`](./docs/docsync/HUB.md))는 이 `10`개와 실시간 검증 대상 `2`개(`pg-orm-boundary-lab`, `papers-i-must-read`) 총 **`12`개**(`41/41 PASS`)를 집계합니다.

### 1. 이 워크스페이스의 문제점 ([`workspace-audit`](https://github.com/coralstay/workspace-audit) 전수 감사 · `43`개 로컬 저장소)
1. **메타·학습 비중 과다**: 전체 `43`개 중 메타 도구·학습 트랙이 `33/43 (76.7%)`, 추적 코드의 `50.9% (45.6만 줄)` 차지. `freeride` 하위 트랙은 대부분 스캐폴딩 단계(`빈 트랙 16/17 · 풀이 0/151`). → [지표·구조 문제 (`docs/01`)](https://github.com/coralstay/workspace-audit/blob/main/docs/01-executive-metrics-and-structural-problems.md) · [학습 트랙 (`docs/05`)](https://github.com/coralstay/workspace-audit/blob/main/docs/05-freeride-tracks-audit.md)
2. **검증 범위·통과 착시 경계**: `facts.v1.json` 보유 `40`개 중 `30`개가 스냅샷 `0/0` 상태로 `PASS`를 표시(원시 파싱 `10`개 + 실시간 검증 `2`개만 허브 집계). `erp-toy`는 애플리케이션 코드 `0`줄, `claude-code-agile-hooks` 터미널 문자열 검사는 미결 우회 벡터 `7`건 별도 추적 중. → [시스템·토이 (`docs/04`)](https://github.com/coralstay/workspace-audit/blob/main/docs/04-systems-and-toy-projects-audit.md) · [훅 보안 한계 (`03-미결-사항.md`)](https://github.com/coralstay/claude-code-agile-hooks/blob/main/design/4-구현-계획서/03-미결-사항.md)
3. **실험 가설 미실증·중단**: AI 실험 1의 2단 시각-언어 모델 파이프라인은 대응표본 열세로 중단, AI 실험 2(`cli-showcase`)는 제어 평면 시제품 구축 후 라이브 모델 호출 `0`회 상태. → [팩토리·인프라 (`docs/03`)](https://github.com/coralstay/workspace-audit/blob/main/docs/03-factory-ops-and-infra-audit.md)
4. **저장소 위생 · 유지보수 리스크**: 다수 실험 저장소 병행으로 감사 시점 미커밋 잔여, 다이어그램 스크립트 중복(`5`곳), 단일 개발자 기준 장기 유지보수 부담 존재. → [감사 요약](https://github.com/coralstay/workspace-audit) · [내구성 평가 (`docs/07`)](https://github.com/coralstay/workspace-audit/blob/main/docs/07-ai-durability-and-strategic-decision.md)

### 2. 이 워크스페이스의 문제점에도 불구하고 — 개별 저장소에서 검증된 4대 실행 근거
1. **짧은 주기 구현 · 전달**: `Settlebook` `7`일(`97`커밋)·`pdf-flow-server` `8`일(`63`커밋)·`enclave-ssh-queue` `5`일(`v0.5.2`)·`canary-rollout-lab` `4`일(`14`시나리오)·`docsync` `2`일 단위로 초기 설계·테스트·배포(또는 릴리스) 파이프라인 구축. → [`settlebook` 커밋](https://github.com/coralstay/settlebook/commits/main) · [`pdf-flow-server` 커밋](https://github.com/coralstay/pdf-flow-server/commits/main) · [`enclave-ssh-queue` 릴리스](https://github.com/coralstay/enclave-ssh-queue/releases/tag/v0.5.2)
2. **비결정적 AI 통제 경계**: "모델은 확률적으로 실수한다"는 전제로 변경 범위·Diff 검토 후 Touch ID 승인 앱(`enclave-ssh-queue`), 39종 결정론적 커밋·테스트 훅(`claude-code-agile-hooks`, 미결 우회 `7`건 별도 추적), 반례 차분 검증기(`refactoring-domain`) 구현. → [`enclave-ssh-queue` 아키텍처](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/ARCHITECTURE.md) · [`agile-hooks` 가이드](https://github.com/coralstay/claude-code-agile-hooks/blob/main/docs/GUIDE.md) · [`refactoring-domain` 가이드](https://github.com/coralstay/refactoring-domain/blob/main/docs/GUIDE.md)
3. **기계 실측 · 한계 투명 공개**: 원시 XML·JSON 아티팩트 재파싱([`HUB.md`](./docs/docsync/HUB.md) `12`개 저장소 `41/41 PASS`)과 실패·중단 과제(`pg-orm-boundary-lab` 1계층 미검증, 2단 시각-언어 모델 중단) 삭제 없는 원문 공개 병행. → [`settlebook` 동시성 리포트](https://github.com/coralstay/settlebook/blob/main/docs/reports/CONCURRENCY_AND_RECONCILIATION_REPORT.md) · [`pg-orm-boundary-lab` 중단 보고](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md)
4. **실커널 계측 · 운영 표준화**: `kray`(`v2.0.4`) `Rocky Linux 9.8` 실커널 계측 검증에 더해, `dev-toolchain` 저장소 원장(`repos.tsv`), `bin` `60`종 단일 정본, `.github` Rulesets, `papers-i-must-read` `72`편 원전 대조로 운영 기준 코드화. → [`kray` 벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md) · [`repos.tsv`](https://github.com/coralstay/dev-toolchain/blob/main/workspace/repos.tsv) · [`bin` 허브](https://github.com/coralstay/bin/blob/main/README.md)

### 3. 프롬프트 실험 · 1차 원문 근거
- **프롬프트 원장 (`central-docs`)**: [전체 색인 (`5,217`건)](https://github.com/coralstay/central-docs/blob/main/prompts/README.md) · [Claude Code (`3,329`건)](https://github.com/coralstay/central-docs/tree/main/prompts/claude) · [Antigravity (`1,855`건)](https://github.com/coralstay/central-docs/tree/main/prompts/antigravity) · 보조 도구 Codex·Cursor (`33`건) · [프롬프트 계층 (`L0~L4`)](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [전체 궤적 (`63`세션 · `62,297`단계)](https://github.com/coralstay/central-docs/blob/main/trajectories/README.md)
- **세션 원문 · 의사결정 · 서지**: [`agile-hooks` 세션 (`180`프롬프트)](https://github.com/coralstay/central-docs/blob/main/trajectories/sessions/claude/2026-11-17_69deb7c6-part1.md) · [`kray eBPF` 세션 (`66`프롬프트)](https://github.com/coralstay/central-docs/blob/main/trajectories/sessions/antigravity/2026-11-04_146f4985-part1.md) · [의사결정 (`995`건)](https://github.com/coralstay/central-docs/blob/main/DECISIONS_INDEX.md) · [서지 검증 (`234`권)](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md)
- **공개 활동 스냅샷 · 허브**: [GitHub GraphQL 스냅샷 (`4,157`커밋 · `399` 병합 요청)](./docs/stats/github-metrics.v1.json) · [통합 검증 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md) · [프로필 문서 색인 (`docs/README.md`)](./docs/README.md)

---

## 상세 탐색 · 공개 저장소

<details>
<summary><strong>핵심 프로젝트 · 규격 상세 문서</strong> — 설계 · API · 보안 · 장애 런북 · 참고 자료</summary>

[![프롬프트 근거](./badges/toy-references.svg)](https://github.com/coralstay/central-docs/blob/main/prompts/README.md)
[![문서일치 허브](./docs/badges/docsync-hub.svg)](./docs/docsync/HUB.md)
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

- [**Settlebook**](https://github.com/coralstay/settlebook): [OpenAPI 3.1 계약](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [DB 파티셔닝·키셋 (`ADR-0002`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [OWASP 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [기술 스택 63종](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md)
- [**kray (`ebpf-wire-to-code-tracer`)**](https://github.com/coralstay/ebpf-wire-to-code-tracer): [3단계 학습 커리큘럼](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/learning/01_theory_ebpf_and_phantom_latency.md) · [통합 명세 아카이브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/COMPLETE_LEARNING_REFERENCE.md) · [실측 리포트](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/docsync/VERIFICATION.md) · [외부 원전 116건](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/ref/README.md)
- [**pdf-flow-server**](https://github.com/coralstay/pdf-flow-server) *(개발 진행 중)*: [아키텍처](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [3NF DB 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [STRIDE API 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [배포 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [OWASP 감사](https://github.com/coralstay/pdf-flow-server/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [운영 리포트](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md)
- [**enclave-ssh-queue**](https://github.com/coralstay/enclave-ssh-queue) *(개발 진행 중)*: `brew tap coralstay/tap && brew install --cask coralstay/tap/enclave-ssh-queue` · [아웃박스·동시성](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/OUTBOX_AND_CONCURRENCY_DESIGN.md) · [SSH 프로토콜](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/SSH_AGENT_PROTOCOL_AND_CLI.md) · [지원 환경·한계](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/compatibility.md) · [실측 리포트](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/docsync/VERIFICATION.md)
- [**pdf-flow-markdown**](https://github.com/coralstay/pdf-flow-markdown) *(규격·하네스 · 개발 진행 중)*: [문제 정의](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/00-problem-and-requirements.md) · [CLI 계약](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/cli-contract.md) · [`flow.ir.v1` 스키마](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json) · [채점 하네스](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py) · [보안·저작권 경계](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/security-boundary.md)
- [**erp-toy**](https://github.com/coralstay/erp-toy) *(설계 단계 · 코드 0줄)*: [API 계약](https://github.com/coralstay/erp-toy/blob/main/docs/API_CONTRACT.md) · [CI/CD 전략](https://github.com/coralstay/erp-toy/blob/main/docs/CICD_STRATEGY.md) · [운영 절차서](https://github.com/coralstay/erp-toy/blob/main/docs/RUNBOOK.md) · [레퍼런스 허브](https://github.com/coralstay/erp-toy/blob/main/references/README.md)

</details>

<details>
<summary><strong>AI 개발 실험 1·2 출발 질문 및 평가 루브릭</strong> — 설계 문서 직통</summary>

- **출발 질문**: *"확률적 대형 언어 모델(Large Language Model)에게 프로그래밍을 맡길 때, 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?"*
- **공통 6대 축 평가 루브릭**: [`experiment-rubric.md`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md) *(설계 중)*
- **상세 아카이브**: [실험 1 카탈로그 (`doctree` · `agile-hooks` · `Backlog.md`)](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md) · [실험 2 명령줄 제어 평면 설계](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md)

</details>

<details>
<summary><strong>최근 릴리스 · 공개 코드 병합 요청</strong> · <code>GraphQL 스냅샷</code> — 최신 태그 · 최근 코드 변경</summary>

<!-- github-metrics:start id="recent.activity" -->
> **기준일**: `2026-12-20` · GitHub GraphQL 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json)) 기준이며, 비공개 저장소와 프로필 메타 저장소(`coralstay`) 자체 문서 병합 요청은 제외했습니다.

### 최신 태그 릴리스

| 저장소 | 최신 태그 | 배포일 |
| :--- | :---: | :---: |
| [**`ebpf-wire-to-code-tracer`**](https://github.com/coralstay/ebpf-wire-to-code-tracer) | [`v2.0.4`](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) | `2026-12-19` |
| [**`enclave-ssh-queue`**](https://github.com/coralstay/enclave-ssh-queue) | [`v0.5.2`](https://github.com/coralstay/enclave-ssh-queue/releases/tag/v0.5.2) | `2026-12-18` |

### 최근 공개 코드·도구 병합 요청

| 저장소 | 병합 요청 | 병합일 |
| :--- | :--- | :---: |
| **`enclave-ssh-queue`** | [#2 docs(docsync): add swift test, tech-stack unittest, and gitleaks raw co…](https://github.com/coralstay/enclave-ssh-queue/pull/2) | `2026-12-20` |
| **`docsync`** | [#1 docs(docsync): add unittest JUnit XML and gitleaks raw collectors (28/2…](https://github.com/coralstay/docsync/pull/1) | `2026-12-20` |
| **`.github`** | [#4 docs(governance): exclude langgraph and llama_index forks in catalog](https://github.com/coralstay/.github/pull/4) | `2026-12-20` |
| **`canary-rollout-lab`** | [#9 docs(docsync): add unittest JUnit XML and gitleaks raw collectors (23/2…](https://github.com/coralstay/canary-rollout-lab/pull/9) | `2026-12-20` |
| **`pdf-flow-markdown`** | [#3 docs(docsync): add unittest JUnit XML and gitleaks raw collectors (16/1…](https://github.com/coralstay/pdf-flow-markdown/pull/3) | `2026-12-20` |
| **`settlebook`** | [#60 feat: add tenant admin console, webhook HMAC secret rotation, and ops s…](https://github.com/coralstay/settlebook/pull/60) | `2026-12-20` |
<!-- github-metrics:end id="recent.activity" -->

</details>

<!-- github-metrics:start id="repo.directory" -->
<details>
<summary><strong>공개 저장소 전체 목록</strong> · <code>46 (비포크 43 · 포크 3)</code> — 주제별 coralstay 공개 저장소 디렉터리</summary>

> GitHub `GraphQL` 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json), 기준일 `2026-12-20`) 기준 공개 저장소 **`46`개**(`비포크 43` · `포크 3`, `Backlog.md` 포크 1개는 AI 개발 실험 1에 포함)를 자동 집계했습니다 *(비공개 저장소는 제외하며, 스냅샷 기준일 이후 공개된 `workspace-audit` 등 신규 저장소는 다음 일일 자동 동기화에서 자동 편입됩니다)*.

### 핵심 프로젝트 · 파일럿 · 경계 검증 (9개)
- [**`settlebook`**](https://github.com/coralstay/settlebook): 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고 불변 복식부기 원장과 회계 전표를 발행·대사하는 백엔드·웹 플랫폼입니다. `Java 25`, `Spring Boot 4.2`, `PostgreSQL 18` 행 수준 보안, `Next.js` 운영 콘솔 및 `Cloud Run v2` 서버리스 배포 구성을 포함합니다.
- [**`ebpf-wire-to-code-tracer`**](https://github.com/coralstay/ebpf-wire-to-code-tracer): 리눅스 네트워크 카드 수신(`L2 XDP`)부터 커널 스택과 사용자 함수(`L7 Uprobe`)까지 단일 64비트 요청 식별자로 나노초 지연을 추적하는 커널 관측 도구(`kray`, `v2.0.4`)입니다. 정적 `musl` C 데몬, 무의존 Python 제어 평면, `Rocky Linux 9.8` 실커널 검증과 3단계 학습 쇼케이스를 함께 공개합니다 *(M:N 코루틴·Ubuntu 미검증)*.
- [**`pdf-flow-server`**](https://github.com/coralstay/pdf-flow-server): PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 JSON으로 변환하기 위해 만들고 있는 비동기 문서 처리 서버입니다 *(미완성 · 개발 진행 중 — 핵심 변환 코어를 `pdf-flow-markdown` 기반으로 교체·고도화 진행 중)*. `FastAPI`, `Celery`, `RabbitMQ`, `PostgreSQL` 파이프라인과 9계층 자동 검증 및 월 `$10` 비용 가드레일을 제공합니다.
- [**`enclave-ssh-queue`**](https://github.com/coralstay/enclave-ssh-queue): AI 코딩 에이전트가 어디서 얼마나 코드를 수정했는지 파악하기 어려운 문제를 풀기 위해 개발 중인 **개발자용 승인 버튼(macOS 설치형 메뉴바 SSH 에이전트, 미완성 · 개발 진행 중)**입니다. Apple Secure Enclave 하드웨어 키, `SQLite3 WAL` 영속 아웃박스, 1-depth 폭발 반경·내장 Diff 뷰어와 Touch ID 1회 토글 승인 흐름을 외부 패키지 0개로 구현하고 있습니다.
- [**`pdf-flow-markdown`**](https://github.com/coralstay/pdf-flow-markdown): 이미지 기반 PDF에서 사람 기준 읽기 흐름을 보존하는 표준 중간 표현(`flow.ir.v1`)과 포터블 마크다운(`pmd.v2`) 규격·변환 저장소입니다 *(미완성 · 개발 진행 중 — 1·2단계 규격 및 3단계 통제 비교 실험 설계 완료, 라이브 엔진 실측 및 코어 구현 대기)*.
- [**`erp-toy`**](https://github.com/coralstay/erp-toy): `C#` / `.NET 8`, `Oracle Database Free 23ai`, `ASP.NET Core` + `CoreWCF`, `Blazor Web App`, `Terraform`, `Google Cloud Run` 기반 전사적 자원 관리(Enterprise Resource Planning) 설계 저장소입니다 *(코드 구현 전 설계 단계 · 애플리케이션 코드 0줄)*. 16개 물리 테이블 설계 명세, `HTTP JSON`·`CoreWCF SOAP` API 계약, 통합 테스트 전략·운영 절차서와 레퍼런스 허브를 포함합니다.
- [**`react-next-spring-postgresql-terraform-aws`**](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws): `Next.js`, `Spring Boot`, `PostgreSQL`, `Terraform`, `AWS` 스택으로 구성한 게시판 웹 애플리케이션 토이 프로젝트입니다. 프론트엔드·백엔드·인프라 계층 분리와 단위·접근성·변이 테스트 구성을 다룹니다.
- [**`canary-rollout-lab`**](https://github.com/coralstay/canary-rollout-lab): `Google Cloud Run v2` 서버리스 서비스를 대상으로 점진적 카나리 배포와 30분 감시 자동 롤백을 수행하는 순수 Python 제어 엔진입니다. 14대 배포·장애 시나리오(`S01~S14`)와 파괴적 SQL 마이그레이션 정적 차단을 포함하며 `Settlebook`과 `pdf-flow-server`에 고정 연동되어 있습니다.
- [**`pg-orm-boundary-lab`**](https://github.com/coralstay/pg-orm-boundary-lab): `PostgreSQL 18`과 `Hibernate 7` 간 영속성 경계를 6개 단일 변인 축(`EXP-01~EXP-06`)으로 설계한 비교 랩 저장소입니다. 전용 클라우드 벤치마크 비용 부담으로 1계층 성능 실측은 중단했으며(`$0.00/월`), 0계층 기능 스모크와 무결성 감사를 투명하게 공개합니다.

### AI 개발 실험 1 — 소프트웨어 팩토리 · 에이전트 제어 · 아카이브 (8개)
- [**`coralstay-software-factory`**](https://github.com/coralstay/coralstay-software-factory): 역할 격리 기반 소프트웨어 팩토리(`Sigkill Foundry`)의 아키텍처와 명세 주도 설계 문서를 관리하는 상위 저장소입니다. 에이전트 오케스트레이션, 훅 규율, 커밋 도구 등 하위 컴포넌트 간 계약을 정의합니다.
- [**`agent-orchestrator`**](https://github.com/coralstay/agent-orchestrator): 작업 단위별로 역할형 코딩 에이전트 프로세스를 생성하고 회수하는 JVM 기반 오케스트레이터입니다. 문맥 오염을 막기 위해 프로세스 경계에서 세션을 격리·관리하는 구조를 검증합니다.
- [**`claude-code-agile-hooks`**](https://github.com/coralstay/claude-code-agile-hooks): Claude Code 세션에 테스트 게이트, 상태 전이 정책, 커밋 범위 검사를 강제하는 39종 독립 Python 훅 규율 레이어입니다. 3,300건 이상의 단위·회귀 테스트를 포함하며, 터미널 문자열 검사의 미결 우회 벡터(`03-미결-사항.md`)를 별도로 추적합니다.
- [**`coding-agent-git-commit-tool`**](https://github.com/coralstay/coding-agent-git-commit-tool): 코딩 에이전트가 작성하는 Git 커밋 메시지의 형식을 검사하고 모델·태스크 트레일러를 자동 기록하는 훅 도구입니다. 커밋 범위 일관성과 개행·트레일러 주입 차단을 강제합니다.
- [**`Backlog.md`**](https://github.com/coralstay/Backlog.md): 사람과 AI 에이전트가 Git 저장소 안에서 태스크와 드래프트를 공유·추적하기 위한 백로그 관리 도구입니다. 저장소별 담당 에이전트 간 작업 인계 단위로 활용합니다. *(포크)*
- [**`central-docs`**](https://github.com/coralstay/central-docs): 코딩 에이전트에 다양한 프롬프트를 입력해 프로젝트·프로그램의 진행 방향과 출력물을 확인한 실험 프롬프트 시계열(`5,217`건 · `63`세션), 소프트웨어 공학 의사결정 기록(`995`건), 보유 도서 `234`권 서지 검증 결과를 모은 중앙 아카이브입니다.
- [**`central-docs-collector`**](https://github.com/coralstay/central-docs-collector): 워크스페이스 전반에 흩어진 설계·보안·운영 문서와 에이전트 지침·프롬프트 이력을 수집해 `central-docs`로 정리하는 명령줄 도구입니다. 반복 가능한 오프라인 수집 파이프라인을 제공합니다.
- [**`github-gardenning`**](https://github.com/coralstay/github-gardenning): 다중 저장소를 읽기 전용으로 관측해 3×3 운영 매트릭스, 프롬프트→코드 인과 분석, 통합 한계 기록을 정리하는 관측 저장소입니다. 프로젝트 전반의 미해결 과제와 회귀 지점을 추적합니다.

### AI 개발 실험 2 — 명령줄 제어 평면 · 개발·품질·운영 도구 (16개)
- [**`cli-showcase`**](https://github.com/coralstay/cli-showcase): 결정론적 명령줄 도구 제어 평면의 4대 아키텍처 패턴, 18종 실측 `GIF`, 오프라인 타입 파이프 경로 탐색 시제품(총 80종 카탈로그[`bin` 60종 + 운영체제 기본 20종] · 1,689 유효 경로)을 공개하는 쇼케이스 저장소입니다 *(라이브 모델 호출 평가는 대기 중)*.
- [**`docsync`**](https://github.com/coralstay/docsync): 프로젝트 유형별 필수 문서 매트릭스, 통일 5절 `README.md` 가독성 규격, 원시 검증 산출물 재파싱을 오프라인으로 강제하는 문서 일관성 엔진입니다. 다중 저장소 통합 검증 허브 생성과 GitHub Actions 오프라인 검사 액션을 제공합니다.
- [**`engineering-baselines`**](https://github.com/coralstay/engineering-baselines): 에이전트 친화 명령줄 도구 표준, 워크스페이스 단일 정본 카탈로그(`bin-cli-catalog.json`), 블랙박스 계약 감사기(`cli-audit`)와 매 턴 계측기(`cli-matrix`)를 관리하는 저장소입니다. 실험 1·2 공통 6대 축 평가 루브릭 초안(설계 중)을 보관합니다.
- [**`bin`**](https://github.com/coralstay/bin): 워크스페이스 전역에서 사용하는 자체 제작 CLI 21종과 버전 고정 오픈소스 도구 39종을 한곳에 연결하는 심볼릭 링크 허브입니다. `cli-catalog` 및 `dev-toolchain` 감사와 연동해 도구 누락·드리프트를 차단합니다.
- [**`dev-toolchain`**](https://github.com/coralstay/dev-toolchain): macOS 개발 환경의 언어 런타임(`asdf`), 오픈소스 툴체인(`@oss`), 저장소 배치와 에이전트 담당 표(`repos.tsv`)를 단일 정본으로 관리하는 도구입니다. 도구 감사(`workspace tools audit`)와 소유권 조회(`workspace owner`) 기능을 제공합니다.
- [**`requirements-engineering`**](https://github.com/coralstay/requirements-engineering): `ISO/IEC/IEEE 29148`, `EARS`, `GORE` 기반 `P0·P1·P2` 요구사항 공학 기준과 결정론적 명세·추적성 린터(`req-lint`)를 제공하는 저장소입니다. 요구사항 누락과 우선순위 혼선을 정적으로 점검합니다.
- [**`refactoring-mechanical`**](https://github.com/coralstay/refactoring-mechanical): 외부 행위를 100% 보존하는 기계적 리팩토링(Mechanical Refactoring) 전용 13개 언어·8개 프레임워크·PostgreSQL 단일 고정 순서 강제 전략 선택·검증 명령줄 도구입니다. 테스트 준비도(`L0`~`L3`), 3-릴리스 락 안전 이관과 사후 행위 보존 게이트를 제공합니다.
- [**`refactoring-domain`**](https://github.com/coralstay/refactoring-domain): `req-lint`와 `refactoring-mechanical` 이후의 도메인 로직 리팩토링(Domain Refactoring)을 반례 주도 이중 진화 루프로 검증하는 보편 명령줄 도구입니다. 도메인 코어 비결정성 5요소 정적 진단, 100% 시드 재현 줄 단위 `JSON` 차분 오라클, `TLA+`·`Quint`·`Alloy 6`·`Lean 4`·`Z3` 연계, 사람 불변식 승인 해시와 외부 루프 도구 코퍼스 검증을 제공합니다.
- [**`source-header`**](https://github.com/coralstay/source-header): 모든 소스·테스트·설정 파일의 YAML 머리말과 `[왜][동작][확인][한계]` 4절 주석을 단일 정본으로 검사·유지하는 린터입니다. Git `pre-commit` 훅과 원격 CI에서 문서화 누락을 차단합니다.
- [**`session-checkpoints`**](https://github.com/coralstay/session-checkpoints): 다중 저장소에서 작업 중인 코딩 에이전트 세션의 상태를 결정론적으로 저장·복원하는 체크포인트 CLI(`ck`) 및 Python SDK입니다. 장기 작업 중단 후 컨텍스트 복구를 지원합니다.
- [**`engineering-standards`**](https://github.com/coralstay/engineering-standards): `SWEBOK V4.0a`, `PMBOK 8th`, `ISO 29119` · `ISTQB` · `IEEE 1012` · `OWASP ASVS` 등 3대 공학 표준을 정리하고 검증하는 저장소입니다. 프로젝트와 도구 설계의 공통 표준 참조점으로 사용합니다.
- [**`homebrew-tap`**](https://github.com/coralstay/homebrew-tap): `enclave-ssh-queue`를 포함한 `coralstay` macOS 앱과 명령줄 도구를 배포하는 공식 Homebrew Tap 저장소입니다. 릴리스 파이프라인에서 버전과 `SHA-256` 해시를 자동 동기화합니다.
- [**`omnivim`**](https://github.com/coralstay/omnivim): JetBrains, VS Code, 터미널 환경에서 일관된 Vim 키바인딩을 유지하고 123개 실습 드릴을 제공하는 구성·훈련 저장소입니다. 설정 감사기와 회귀 테스트를 포함합니다.
- [**`troubleshooting`**](https://github.com/coralstay/troubleshooting): 실제 시스템·네트워크 개발 과정에서 겪은 장애의 원인 분석, 최소 재현 코드, 해결 절차를 기록하는 저장소입니다. 재현 가능한 테스트로 동일한 오류 재발을 방지합니다.
- [**`coralstay`**](https://github.com/coralstay/coralstay): GitHub 프로필 대문(`README.md`)과 다중 저장소 통합 문서일치 검증 허브(`docs/docsync/HUB.md`), 일일·주간 자동 동기화 워크플로를 관리하는 메타 저장소입니다.
- [**`.github`**](https://github.com/coralstay/.github): `coralstay` 계정 전역 기본 커뮤니티 건강 파일(`SECURITY.md`, `CONTRIBUTING.md`, `pull_request_template.md`)과 GitHub 표준 거버넌스 아키텍처 결정 기록(`ADR`), 3단계 보호 수준(`Strict`·`Standard`·`Baseline`) 규칙 집합 정본 및 원격 드리프트 감사 도구를 관리하는 특수 저장소입니다.

### 학습 설계 · 스캐폴딩 트랙 · `freeride` (대부분 풀이 미채움) (10개)
- [**`freeride`**](https://github.com/coralstay/freeride): 보유 원서와 공식 문서를 기반으로 실습 카타 스캐폴딩과 출처 색인을 통합 관리하는 마스터 워크스페이스입니다 *(하위 트랙 대부분은 스캐폴딩 단계이며 풀이 코드는 미채움 상태)*.
- [**`doctree`**](https://github.com/coralstay/doctree): 도서 PDF 대장, 구글 드라이브 3-Way 동기화, 검증된 `@snippet` 관리 및 트랙 무결성 감사를 수행하는 명령줄 도구입니다. `freeride` 전 트랙의 스캐폴딩과 문서 색인을 지원합니다.
- [**`handcrafted-python`**](https://github.com/coralstay/handcrafted-python): Python·데이터과학·AI 학습 스캐폴딩과 100쪽 대응표본 광학문자인식(OCR)·시각-언어 모델 2단 파이프라인 비교 실험 기록(실측 열세로 중단)을 보관하는 트랙입니다.
- [**`handcrafted-java`**](https://github.com/coralstay/handcrafted-java): Java Language Specification과 JVM 동시성·가비지 컬렉션·백엔드 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`handcrafted-cpp`**](https://github.com/coralstay/handcrafted-cpp): C/C++ 메모리 모델, Linux 시스템 프로그래밍, 자료구조·알고리즘 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`databases`**](https://github.com/coralstay/databases): 관계형 데이터베이스 모델링, SQL 튜닝, 인덱스·조인 실행 계획, 트랜잭션 격리 수준 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`networking`**](https://github.com/coralstay/networking): TCP/IP, HTTP, 데이터 통신과 네트워크 프로토콜 동작 원리를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`cloud-devops`**](https://github.com/coralstay/cloud-devops): AWS 클라우드, Docker·Podman·Kubernetes 컨테이너 오케스트레이션, CI/CD 및 관측성 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`software-architecture`**](https://github.com/coralstay/software-architecture): 분산 시스템, 확장성, 데이터 중심 설계, API 아키텍처 패턴 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.
- [**`coding-style-refactoring-principles`**](https://github.com/coralstay/coding-style-refactoring-principles): 클린 코드, 리팩토링, 단위 테스트, 도메인 주도 설계 원칙 주제를 다루는 학습 스캐폴딩 트랙입니다 *(카타 풀이 미채움)*.

### 읽어야 할 문서 (1개)
- [**`papers-i-must-read`**](https://github.com/coralstay/papers-i-must-read): 실험 1·2와 에이전트 공학·실전 시스템 작업을 진행하며 함께 읽어 두어야 할 13대 기둥 무중복 문헌 72편(56편 공개 PDF 직통 · 52편 origin/main 실제 코드 대조 링크 · 44개 저장소 매핑), 19대 소프트웨어 공학 방법론, 실무 하네스 및 11개 기업 사례를 정리한 문서 저장소입니다. 20개 저장소 42건의 인용·방법론 감사 원장과 반증 가능한 실험 가설을 함께 관리합니다.

### 외부 포크 · 참조 저장소 (2개)
- [**`langgraph`**](https://github.com/coralstay/langgraph): Build resilient agents.
- [**`llama_index`**](https://github.com/coralstay/llama_index): LlamaIndex is the document processing platform for AI

</details>
<!-- github-metrics:end id="repo.directory" -->

---

<!-- docsync:start id="hub.summary" -->
> **통합 문서일치 검증 허브 (`docsync v2`)**: 종합 판정 **`PASS`** · `12개` 저장소 · `41/41` 기계 실측 스냅샷 통과 — [통합 검증 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md)
<!-- docsync:end id="hub.summary" -->
