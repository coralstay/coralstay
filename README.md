<div align="center">

# coralstay

**확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?**

[토이 프로젝트](#1-토이-프로젝트) · [배포 및 DB 경계 검증](#2-배포-및-데이터베이스-경계-검증) · [AI로 개발하기 (실험 1 · 2)](#3-ai로-개발하기) · [학습 · 실습 트랙](#4-학습--실습-트랙-freeride) · [읽어야 할 문서](#5-읽어야-할-문서) · [통합 검증 허브](./docs/docsync/HUB.md)

</div>

<!-- docsync:start id="hub.summary" -->
> **통합 문서일치 검증 허브 (`docsync v2`)**: 종합 판정 **`PASS`** · `5개` 저장소 · `26/26` 기계 실측 스냅샷 통과 — [통합 검증 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md)
<!-- docsync:end id="hub.summary" -->

---

<div align="center">

## 1. 토이 프로젝트

**도서 · 공식 문서 · 오픈소스 근거 프롬프팅 · 자동 검증 · 설계 · 운영 · 기술 스택 추적 공개**

[![프롬프트 근거](./badges/toy-references.svg)](https://github.com/coralstay/settlebook/blob/main/references/README.md)
[![문서일치 허브](./docs/badges/docsync-hub.svg)](./docs/docsync/HUB.md)
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

</div>

### 1. [Settlebook](https://github.com/coralstay/settlebook)
- **소개**: 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고, 불변 복식부기 원장과 회계 전표를 자동으로 발행·대사합니다.
- **실측 · 특징**: 행 수준 보안(`Row-Level Security`), <!-- ds:settlebook.metrics -->`JUnit 89/89`, `ArchUnit 16/16`, `JaCoCo 86.06%`, `PIT` 변이 `91.14%`(`288/316`), `Vitest 72/72`<!-- /ds:settlebook.metrics -->, `Trivy`/`SBOM`/`SLSA`, 수동 배포 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹(`Cloud Run v2` 서버리스)](https://settlebook-web-nwdgfa6bwq-du.a.run.app) *(API 본체 `ingress=internal` 내부 격리)* · [OpenAPI 3.1 계약(`contracts/openapi/`)](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [서버리스 카나리·A/B 배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md) · [데이터베이스 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [API 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0003-http-rfc-and-rest-api-design.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/cicd-and-code-review.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [보안 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [기술 스택 추적 (63종)](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md) · [전체 문서](https://github.com/coralstay/settlebook/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`VERIFICATION.md`)](https://github.com/coralstay/settlebook/blob/main/docs/docsync/VERIFICATION.md) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/settlebook/blob/main/references/README.md)

### 2. [pdf-flow-server](https://github.com/coralstay/pdf-flow-server)
- **소개**: PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 `JSON`으로 변환하는 비동기 문서 변환·수집 서버입니다.
- **실측 · 특징**: 웹·큐·데이터베이스 무의존 순수 코어, 악성 PDF·`TarSlip` 차단, 오프라인 재현 번들(`doc-repro`), <!-- ds:pdf_flow_server.metrics -->`pytest 93/93`, 변이 `86.07%`(`105/122`), 종합 커버리지 `85.38%` *(분기 `72.85%`)*, `Vitest 11/11`<!-- /ds:pdf_flow_server.metrics -->, 월 `$10` 비용 가드레일, 수동 배포(`dev`/`prod`) 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/) · [Swagger UI](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/docs) · [OpenAPI JSON](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/openapi.json) · [계약(`contracts/openapi/`)](https://github.com/coralstay/pdf-flow-server/tree/main/contracts/openapi)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [데이터베이스 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [API 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/CICD_AND_CODE_REVIEW_GUIDE.md) · [배포 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [보안 감사](https://github.com/coralstay/pdf-flow-server/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [기술 스택 추적](https://github.com/coralstay/pdf-flow-server/blob/main/docs/tech-stack/README.md) · [전체 문서](https://github.com/coralstay/pdf-flow-server/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`VERIFICATION.md`)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/docsync/VERIFICATION.md) · [운영 리포트](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) · [참고 자료(`MANIFEST.md`)](https://github.com/coralstay/pdf-flow-server/blob/main/references/MANIFEST.md)

### 3. [pdf-flow-markdown](https://github.com/coralstay/pdf-flow-markdown)
- **소개**: 이미지 기반 PDF에서 사람 기준 읽기 흐름(`Reading Flow`)을 보존해 표준 중간 표현(`flow.ir.v1`)과 결정론적 포터블 마크다운(`pmd.v2`)으로 변환하기 위한 표준 규격·통제 평가·로컬 변환 도구 저장소입니다.
- **실측 · 특징**: 1·2단계 규격 확정 및 3단계 통제 비교 실험 설계 완료(라이브 엔진 실측 대기), `flow.ir.v1` JSON Schema (`Draft 2020-12`, 12대 불변식), 무의존 Python 단위 테스트 `16/16`, 저작권 PDF·비밀 4중 차단 가드.
- **설치 · CLI**: [CLI 계약·스키마](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/cli-contract.md) · [`spec/flow.ir.v1.schema.json`](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json) · [채점 하네스(`eval_flow_benchmark.py`)](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py)
- **설계 · 운영 문서**: [문제 정의·요구사항](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/00-problem-and-requirements.md) · [아키텍처 (`ADR-0001`)](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0001-reading-flow-standards-and-ir-schema.md) · [CI/CD·검증 가이드](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/cicd-guide.md) · [보안·저작권 경계](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/security-boundary.md) · [전체 문서](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/README.md)
- **실측 · 근거**: [통제 비교 실험 설계 (`ADR-0002`)](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0002-evaluation-benchmark-and-engine-comparison.md) · [실측 리포트(`VERIFICATION.md`)](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/docsync/VERIFICATION.md) · [참고 자료](https://github.com/coralstay/pdf-flow-markdown/blob/main/references/README.md)

### 4. [ebpf-wire-to-code-tracer (`kray`)](https://github.com/coralstay/ebpf-wire-to-code-tracer)
- **소개**: 네트워크 카드 수신(`L2 XDP`)부터 커널 스택(`L3~L6`)·사용자 함수(`L7 Uprobe`)·송신(`Egress`)까지 단일 64비트 요청 식별자(`req_id`)로 나노초 지연을 실측하는 리눅스 커널 관측 도구입니다.
- **실측 · 특징**: `54개 BPF 프로그램(6모듈)`·`24개 맵`, 상시 관측 커널 히스토그램(고속 정상 요청 `100%` 억제 · 통제 실험 `95.49%`), `musl -static` 정적 C 데몬(`~1.9 MiB`, 외부 공유 라이브러리 `0`개) + 무의존 `Python 3.9+` 제어 평면, `Rocky Linux 9.8 aarch64` 단일 가상 머신 실커널 검증(`100/100` 랩, `FAIL-01~08` `160/160 PASS`), `SLSA` 서명 릴리스. *(한계: `M:N` 사용자 공간 코루틴·비특권 컨테이너·Ubuntu 미검증)*
- **설치 · 쇼케이스**: [라이브 쇼케이스 · 3단계 학습 허브(`GitHub Pages`)](https://coralstay.github.io/ebpf-wire-to-code-tracer/) · [서명 릴리스(`v2.0.4`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4)
- **설계 · 운영 문서**: [3단계 학습 커리큘럼](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/learning/01_ebpf_fundamentals_and_design_intent.md) · [통합 10권 학습·명세 아카이브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/COMPLETE_LEARNING_REFERENCE.md) · [전체 문서(`docs/README.md`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/README.md)
- **실측 · 근거**: [BPF 프로파일링 · SLA 벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md) · [실측 리포트(`VERIFICATION.md`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/docsync/VERIFICATION.md) · [외부 원전·오픈소스 정본(`116건`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/ref/README.md)

### 5. [enclave-ssh-queue](https://github.com/coralstay/enclave-ssh-queue) *(파일럿 프로젝트)*
- **소개**: *"어떻게 하면 에이전트와 함께 변경 지점들을 잘 확인하면서 프로그래밍할까?"*라는 질문에서 시작한 파일럿 프로젝트입니다. Apple Secure Enclave 하드웨어 키를 직접 제어하면서, 푸시·서명 직전에 불변 Git 스냅샷 기반 **1-depth 폭발 반경·3~5파일 슬라이스·내장 Diff 뷰어**로 변경 지점을 확인하고 영속 `SQLite3 WAL` 아웃박스에서 Touch ID 1회 토글과 마우스 클릭으로 승인하는 macOS 메뉴바 SSH 에이전트입니다.
- **실측 · 특징**: 제3자 Swift 패키지 의존성 `0`개(macOS 시스템 프레임워크 전용), `self-pipe` 소켓 대기 CPU `0%` · 동시 연결 상한 `64`, `BEGIN IMMEDIATE` 원자 단일 점유 및 `gate.sock` 연결 전 무제한 대기, 불변 스냅샷 TOCTOU·심볼릭 링크·옵션 주입 차단, 기술 스택 `20`종 자동 추적(`--check`), `SLSA v1.0`/`SPDX 2.3` 릴리스.
- **설치 · CLI**: `brew tap coralstay/tap && brew install --cask coralstay/tap/enclave-ssh-queue` · [상세 사용 가이드 (`GUIDE.md`)](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/GUIDE.md) · [릴리스·Homebrew 가이드](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/operations/RELEASE_AND_HOMEBREW_GUIDE.md)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/ARCHITECTURE.md) · [아웃박스·동시성](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/OUTBOX_AND_CONCURRENCY_DESIGN.md) · [프로토콜·CLI](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/SSH_AGENT_PROTOCOL_AND_CLI.md) · [CI/CD·검증 가이드](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/operations/CICD_AND_VERIFICATION_GUIDE.md) · [이전·장애 런북](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/operations/MIGRATION_AND_RUNBOOK.md) · [보안 감사·위협 모델](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/security/THREAT_MODEL_AND_AUDIT.md) · [지원 환경·한계](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/compatibility.md) · [기술 스택 추적 (20종)](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/tech-stack/README.md) · [전체 문서](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/README.md)
- **실측 · 근거**: [실측 리포트(`VERIFICATION.md`)](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/docsync/VERIFICATION.md) · [운영·공급망 리포트(`OPS_REPORT.md`)](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/ops-reports/OPS_REPORT.md) · [참고 규격(`references/`)](https://github.com/coralstay/enclave-ssh-queue/blob/main/references/README.md)

### 6. [react-next-spring-postgresql-terraform-aws](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws)
- **소개**: `Next.js` · `Spring Boot` · `PostgreSQL` · `Terraform` · `AWS` 기반 풀스택 게시판 웹 애플리케이션 토이 프로젝트입니다.

---

<div align="center">

## 2. 배포 및 데이터베이스 경계 검증

**토이 프로젝트 운영 중 부딪힌 점진적 배포 안전성과 데이터베이스 대 객체-관계 매핑 경계를 독립 저장소로 분리 검증**

</div>

| 저장소 | 상태 | 핵심 내용 | 바로가기 |
| :--- | :--- | :--- | :--- |
| [**`canary-rollout-lab`**](https://github.com/coralstay/canary-rollout-lab) | 운영 연동 | `Cloud Run v2` 대상 무의존 Python 카나리 제어 엔진(`1%→5%→25%→50%`), 30분 자동 롤백, 14대 시나리오(`S01~S14`), `Settlebook`·`pdf-flow-server` 커밋 해시 고정 연동 | [엔진](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py) · [14대 시나리오](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/README.md) · [실측 리포트](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/docsync/VERIFICATION.md) |
| [**`pg-orm-boundary-lab`**](https://github.com/coralstay/pg-orm-boundary-lab) | 비용 중단 · 아카이브 | `Java 25` · `Spring Boot 4.2` · `Hibernate 7` · `PostgreSQL 18` 6축 영속성 경계 비교(`V5`). 클라우드 비용 부담으로 1계층 성능 실측 중단(`$0.00/월` 유지, 성능 가설 미검증 공개) | [중단·무결성 리포트](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md) · [비용 중단 감사](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/ops-reports/OPS_REPORT.md) · [ADR-0001](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/adr/0001-six-axis-persistence-boundary-design.md) |

---

<div align="center">

## 3. AI로 개발하기

**대학 졸업·캡스톤(발화 의도 추론 시스템)에서 출발한 질문 — 실험 1(통제 장치 대 프롬프트) · 실험 2(명령줄 제어 평면) 및 관련 저장소 전체 목록**

</div>

> **출발 질문**: *"자연어 발화 속 의도를 놓치지 않고 결정론적 시스템 동작으로 옮기는 방법"*에서 출발해 두 실험을 진행 중입니다. 현재 절반은 관측 중, 절반은 실험 기구 제작 중이며 공통 6대 축 평가 루브릭([`experiment-rubric.md`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md))으로 측정합니다.

### 실험 1 — 통제 장치(훅·린트·격리) 대 프롬프트 단독 제어 & 소프트웨어 팩토리 (8개 저장소)

| 저장소 | 역할 |
| :--- | :--- |
| [**`coralstay-software-factory`**](https://github.com/coralstay/coralstay-software-factory) | Sigkill Foundry 소프트웨어 팩토리 아키텍처 및 명세 주도 설계(SDD) 저장소 |
| [**`agent-orchestrator`**](https://github.com/coralstay/agent-orchestrator) | 역할형 에이전트 스폰·회수 JVM 오케스트레이터 |
| [**`claude-code-agile-hooks`**](https://github.com/coralstay/claude-code-agile-hooks) | Claude Code 규율 레이어 (훅 · 테스트 게이트 · 상태 전이 정책) |
| [**`coding-agent-git-commit-tool`**](https://github.com/coralstay/coding-agent-git-commit-tool) | 코딩 에이전트 커밋 메시지 형식 검사 및 모델·태스크 트레일러 자동 기록 훅 |
| [**`Backlog.md`**](https://github.com/coralstay/Backlog.md) | 사람과 AI 에이전트 간 Git 기반 백로그·태스크 협업 관리 도구 |
| [**`central-docs`**](https://github.com/coralstay/central-docs) | 소프트웨어 공학 의사결정 · 프롬프트 시계열(`5,000+`건) · 도서 서지 아카이브 |
| [**`central-docs-collector`**](https://github.com/coralstay/central-docs-collector) | 워크스페이스 설계·보안·운영 문서 및 에이전트 지침·프롬프트 중앙 수집기 |
| [**`github-gardenning`**](https://github.com/coralstay/github-gardenning) | 다중 저장소 읽기 전용 관측 · 3×3 운영 매트릭스 · 프롬프트→코드 인과 분석 · 한계 기록 |

- 상세 설계 및 아카이브 문서: [실험 1 동작 흐름 · 저장소 카탈로그](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md)

### 실험 2 — 결정론적 명령줄 인터페이스(Command-Line Interface) 제어 평면 · 개발·품질·운영 도구 (12개 저장소)

| 저장소 | 역할 |
| :--- | :--- |
| [**`cli-showcase`**](https://github.com/coralstay/cli-showcase) | 명령줄 도구 제어 평면 · 17종 실측 `GIF` · 오프라인 타입 파이프 경로 쇼케이스 ([라이브 페이지](https://coralstay.github.io/cli-showcase/)) |
| [**`docsync`**](https://github.com/coralstay/docsync) | 오프라인 다중 저장소 문서 일관성 · 프로젝트 유형별 필수 문서 매트릭스 · 통일 `README.md` 검증 엔진 |
| [**`engineering-baselines`**](https://github.com/coralstay/engineering-baselines) | CLI 표준 10선 · 단일 정본 카탈로그(`bin-cli-catalog.json`) · 블랙박스 감사기(`cli-audit`) · 매 턴 계측기(`cli-matrix`) |
| [**`bin`**](https://github.com/coralstay/bin) | 워크스페이스 횡단 명령줄 도구 심볼릭 링크 허브(자체 `19`종 · 외부 핀 고정 `39`종) |
| [**`dev-toolchain`**](https://github.com/coralstay/dev-toolchain) | `macOS` 언어 런타임(`asdf`) · 오픈소스 툴체인(`@oss`) · 저장소 배치 및 소유권(`repos.tsv`) 통합 관리자 |
| [**`requirements-engineering`**](https://github.com/coralstay/requirements-engineering) | `P0·P1·P2` 요구사항 공학(`ISO/IEC/IEEE 29148`, `EARS`, `GORE`) 및 결정론적 `SRS`/`RTM` 린터(`req-lint`) |
| [**`source-header`**](https://github.com/coralstay/source-header) | 모든 소스·문서의 YAML 머리말 및 4절 주석(`[왜][동작][확인][한계]`) 검사·유지 도구 |
| [**`session-checkpoints`**](https://github.com/coralstay/session-checkpoints) | 다중 저장소 코딩 에이전트 세션 체크포인트 CLI(`ck`) 및 Python SDK |
| [**`engineering-standards`**](https://github.com/coralstay/engineering-standards) | `SWEBOK V4.0a` · `PMBOK 8th` · `ISO 29119` / `ISTQB` / `IEEE 1012` / `OWASP ASVS` 3대 공학 표준 저장소 |
| [**`homebrew-tap`**](https://github.com/coralstay/homebrew-tap) | `coralstay` macOS 앱 및 CLI 배포용 Homebrew Tap (`enclave-ssh-queue` Cask) |
| [**`omnivim`**](https://github.com/coralstay/omnivim) | JetBrains · VS Code · CLI 통합 Vim 키바인딩 및 123개 실습 드릴 |
| [**`troubleshooting`**](https://github.com/coralstay/troubleshooting) | 실제 시스템·네트워크 장애 원인 분석, 재현 코드 및 해결 기록 |

- 상세 설계 문서: [실험 2 명령줄 제어 평면 설계 및 선행 근거](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md) · [프로필 전체 상세 문서 (`docs/`)](./docs/)

---

<div align="center">

## 4. 학습 · 실습 트랙 (`freeride`)

**보유 원서·공식 문서 기반 지식 코드화 및 다국어 카타 수련 저장소 (10개 저장소)**

</div>

| 저장소 | 역할 |
| :--- | :--- |
| [**`freeride`**](https://github.com/coralstay/freeride) | 원서 기반 카타 수련 마스터 워크스페이스 및 공식 문서·출처 색인 |
| [**`doctree`**](https://github.com/coralstay/doctree) | 도서 PDF 대장 · 3-Way 동기화 · 스니펫 관리 CLI |
| [**`handcrafted-python`**](https://github.com/coralstay/handcrafted-python) | Python 데이터과학 · 알고리즘 · AI 실습 트랙 |
| [**`handcrafted-java`**](https://github.com/coralstay/handcrafted-java) | Java Language Specification 및 JVM 생태계 실습 트랙 |
| [**`handcrafted-cpp`**](https://github.com/coralstay/handcrafted-cpp) | C/C++ 및 Linux 시스템 프로그래밍 · 알고리즘 실습 트랙 |
| [**`databases`**](https://github.com/coralstay/databases) | SQL · 스키마 설계 · 실행 계획 튜닝 실습 트랙 |
| [**`networking`**](https://github.com/coralstay/networking) | 컴퓨터 네트워크 · HTTP · 프로토콜 실습 트랙 |
| [**`cloud-devops`**](https://github.com/coralstay/cloud-devops) | 클라우드 · 컨테이너(Docker/Kubernetes/Podman) · DevOps · 관측성 실습 트랙 |
| [**`software-architecture`**](https://github.com/coralstay/software-architecture) | 소프트웨어 아키텍처 · 분산 시스템 · 확장성 · API 설계 실습 트랙 |
| [**`coding-style-refactoring-principles`**](https://github.com/coralstay/coding-style-refactoring-principles) | 클린 코드 · 리팩터링 · 단위 테스트 다국어 실습 트랙 |

---

<div align="center">

## 5. 읽어야 할 문서

</div>

실험 1·2와 토이 프로젝트를 진행하면서 함께 읽어 두어야 할 논문, 고전 원전, 소프트웨어 공학 방법론, 실무 사례 및 인용 감사 기록을 한곳에 정리했습니다.

| 저장소 | 내용 | 바로가기 |
| :--- | :--- | :--- |
| [**`must-read-papers`**](https://github.com/coralstay/must-read-papers) | 8대 주제 무중복 문헌 48편(동료 심사·원전 32 · 프리프린트 16), 19대 소프트웨어 공학 방법론, 실무 하네스([`affaan-m/ECC`](https://github.com/affaan-m/ECC)), 11개 기업 사례, 20개 저장소 42건 인용·방법론 감사 원장 및 실험 가설 | [핵심 읽어야 할 문서 48편](https://github.com/coralstay/must-read-papers/blob/main/docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론·기업 사례](https://github.com/coralstay/must-read-papers/blob/main/docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [인용 감사 원장](https://github.com/coralstay/must-read-papers/blob/main/docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [이론·실험 가설](https://github.com/coralstay/must-read-papers/blob/main/docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) |
