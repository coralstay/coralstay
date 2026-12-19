<div align="center">

# coralstay

**확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?**

[토이 프로젝트](#1-토이-프로젝트) · [배포 및 DB 경계 검증](#2-배포-및-데이터베이스-경계-검증) · [실험 1 · 실험 2](#3-ai로-개발하기) · [필독 문헌 48편](https://github.com/coralstay/must-read-papers) · [통합 검증 허브](./docs/docsync/HUB.md)

</div>

### 한눈에 보는 구성

| 영역 | 핵심 역할 | 대표 저장소 · 바로가기 | 현재 상태 |
| :--- | :--- | :--- | :--- |
| **결과물 (토이 프로젝트)** | 실험 1·2의 근거 기반 프롬프팅·자동 검증을 웹 서비스·리눅스 커널 도구까지 적용 | [`Settlebook`](https://github.com/coralstay/settlebook) · [`pdf-flow-server`](https://github.com/coralstay/pdf-flow-server) · [`ebpf-wire-to-code-tracer`](https://github.com/coralstay/ebpf-wire-to-code-tracer) ([쇼케이스](https://coralstay.github.io/ebpf-wire-to-code-tracer/)) | 웹 2종 운영 · 커널 도구 `v2.0.4` 배포 |
| **경계 검증 랩** | 토이 프로젝트 운영 중 부딪힌 카나리 롤백·DB 경계 질문을 독립 분리 | [`canary-rollout-lab`](https://github.com/coralstay/canary-rollout-lab) · [`pg-orm-boundary-lab`](https://github.com/coralstay/pg-orm-boundary-lab) | 1건 운영 연동 · 1건 비용 중단 공개 |
| **AI 개발 실험 1 · 2** | 통제 장치 vs 프롬프트(실험 1) · 표준 명령줄 도구 전용 실행(실험 2) | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) · [`cli-showcase`](https://coralstay.github.io/cli-showcase/) · [`docsync`](https://github.com/coralstay/docsync) | 절반 관측 중 · 절반 기구 제작 중 |
| **공통 이론 · 감사 정본** | 세계 최상위 필독 문헌 48편 · 19대 방법론 · 42건 적대적 감사 원장 | [`must-read-papers`](https://github.com/coralstay/must-read-papers) | 2판 정본 공개 · 워크스페이스 정화 중 |

---

<div align="center">

## 1. 토이 프로젝트

**도서 · 공식 문서 · 오픈소스 근거 프롬프팅 · 9계층 자동 검증 · 클라우드 실운영 · 6대 설계 문서 공개**

[![프롬프트 근거](./badges/toy-references.svg)](https://github.com/coralstay/settlebook/blob/main/references/README.md)
[![검증 체계](./badges/toy-verification.svg)](./reports/VERIFICATION_HUB.md)
[![문서일치 허브](./docs/badges/docsync-hub.svg)](./docs/docsync/HUB.md)
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

</div>

> 아래 **실험 1 · 실험 2**에서 검증 중인 개발 방식을 실제 서비스·커널 도구 배포까지 끝까지 적용한 **결과물(Outcome)**입니다.
> 기계 실측 통합 허브는 [docs/docsync/HUB.md](./docs/docsync/HUB.md)(`docsync v2`)와 [reports/VERIFICATION_HUB.md](./reports/VERIFICATION_HUB.md)(구 57개 원시 아티팩트 허브 · [`.legacy`](./reports/.legacy/README.md))에서 함께 공개합니다.

<!-- docsync:start id="hub.summary" -->
> **단일 지점 문서일치 검증 허브 (`docsync v2`)**: 종합 판정 **`PASS`** · `3개` 저장소 · `25/25` 기계 실측 스냅샷 통과 — [통합 표준 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md) · [구 허브 아카이브 (`reports/.legacy`)](./reports/.legacy/README.md)
<!-- docsync:end id="hub.summary" -->

### 1. [Settlebook](https://github.com/coralstay/settlebook)
- **소개**: 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고, 불변 복식부기 원장과 회계 전표를 자동으로 발행·대사합니다.
- **실측 · 특징**: 24만 행 원장 조회 `34.18ms → 0.23ms`(`148.6배`) 단축, 행 수준 보안(`Row-Level Security`), <!-- ds:settlebook.metrics -->`JUnit 89/89`, `ArchUnit 16/16`, `JaCoCo 86.06%`, `PIT` 변이 `91.14%`(`288/316`), `Vitest 72/72`<!-- /ds:settlebook.metrics -->, `Trivy`/`SBOM`/`SLSA`, 수동 배포 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹(`Cloud Run v2` 서버리스)](https://settlebook-web-nwdgfa6bwq-du.a.run.app) *(API 본체 `ingress=internal` 내부 격리)* · [OpenAPI 3.1 계약(`contracts/openapi/`)](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [서버리스 카나리·A/B 배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md) · [데이터베이스 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [API 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0003-http-rfc-and-rest-api-design.md) · [전체 문서](https://github.com/coralstay/settlebook/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`11종 PASS`)](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#3-settlebook-원시-리포트) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/settlebook/blob/main/references/README.md)

<details>
<summary>Settlebook 운영 · 보안 · 기술 스택 세부 문서 보기 (4건)</summary>

- [CI/CD·리뷰 가이드](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/cicd-and-code-review.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [보안 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [기술 스택 추적](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md)

</details>

### 2. [pdf-flow-server](https://github.com/coralstay/pdf-flow-server) *(비동기 PDF 변환 서버 · 구 `media-orchestrator`)*
- **소개**: PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 `JSON`으로 변환하는 비동기 문서 변환·수집 서버입니다.
- **실측 · 특징**: 웹·큐·데이터베이스 무의존 순수 코어, 악성 PDF·`TarSlip` 차단, 오프라인 재현 번들(`doc-repro`), <!-- ds:pdf_flow_server.metrics -->`pytest 93/93`, 변이 `86.07%`(`105/122`), 종합 커버리지 `85.38%` *(분기 `72.85%`)*, `Vitest 11/11`<!-- /ds:pdf_flow_server.metrics -->, 월 `$10` 비용 가드레일, 수동 배포(`dev`/`prod`) 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/) · [Swagger UI](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/docs) · [OpenAPI JSON](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/openapi.json) · [계약(`contracts/openapi/`)](https://github.com/coralstay/pdf-flow-server/tree/main/contracts/openapi)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [데이터베이스 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [API 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [전체 문서](https://github.com/coralstay/pdf-flow-server/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`12종 PASS`)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#2-pdf-flow-server-원시-리포트) · [운영 리포트](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) · [참고 자료(`MANIFEST.md`)](https://github.com/coralstay/pdf-flow-server/blob/main/references/MANIFEST.md)

<details>
<summary>pdf-flow-server 운영 · 배포 · 보안 · 기술 스택 세부 문서 보기 (5건)</summary>

- [CI/CD·리뷰 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/CICD_AND_CODE_REVIEW_GUIDE.md) · [배포 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [보안 감사](https://github.com/coralstay/pdf-flow-server/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [기술 스택 추적](https://github.com/coralstay/pdf-flow-server/blob/main/docs/tech-stack/README.md)

</details>

### 3. [ebpf-wire-to-code-tracer (`kray`)](https://github.com/coralstay/ebpf-wire-to-code-tracer) *(커널 관측 도구 · `v2.0.4`)*
- **소개**: 네트워크 카드 수신(`L2 XDP`)부터 커널 스택(`L3~L6`)·사용자 함수(`L7 Uprobe`)·송신(`Egress`)까지 단일 64비트 요청 식별자(`req_id`)로 나노초 지연을 실측하는 리눅스 커널 관측 도구입니다.
- **실측 · 특징**: `54개 BPF 프로그램(6모듈)`·`24개 맵`, 상시 관측 커널 히스토그램(고속 정상 요청 `100%` 억제 · 통제 실험 `95.49%`), `musl -static` 정적 C 데몬(`~1.9 MiB`, 외부 공유 라이브러리 `0`개) + 무의존 `Python 3.9+` 제어 평면, `Rocky Linux 9.8 aarch64` 단일 가상 머신 실커널 검증(`100/100` 랩, `FAIL-01~08` `160/160 PASS`), `SLSA` 서명 릴리스. *(한계: `M:N` 사용자 공간 코루틴·비특권 컨테이너·Ubuntu 미검증 명시)*
- **설치 · 쇼케이스**: **[라이브 쇼케이스 · 3단계 학습 허브(`GitHub Pages`)](https://coralstay.github.io/ebpf-wire-to-code-tracer/)** *(실커널 `VHS GIF` 8종 · Node.js/`OpenJDK 25`/Python/C 실증)* · [서명 릴리스(`v2.0.4`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4)
- **설계 · 운영 문서**: [리뉴얼 3단계 학습 커리큘럼](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/learning/01_ebpf_fundamentals_and_design_intent.md) · [통합 10권 학습·명세 아카이브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/COMPLETE_LEARNING_REFERENCE.md) · [전체 문서(`docs/README.md`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/README.md)
- **실측 · 근거**: [BPF 프로파일링 · SLA 벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md) · [원시 벤치마크(`JSON`)](./reports/raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [외부 원전·오픈소스 정본(`116건`)](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/ref/README.md)

---

<div align="center">

## 2. 배포 및 데이터베이스 경계 검증

**토이 프로젝트에서 부딪힌 점진적 배포 안전성(운영 연동)과 데이터베이스 대 객체-관계 매핑 경계(비용 중단 · 아카이브)를 독립 저장소로 분리 검증**

</div>

> 운영 연동 중인 항목과 클라우드 비용 부담으로 중단한 항목 모두 **검증 범위와 미검증 한계를 숨김없이 공개**합니다.

### [canary-rollout-lab](https://github.com/coralstay/canary-rollout-lab) — 서버리스 점진적 카나리 배포 · 자동 롤백 *(운영 연동)*
- **구현 · 연동**: `Google Cloud Run v2` 대상 외부 패키지 0개 순수 `Python 3` 카나리 제어 엔진 및 14대 배포·장애 시나리오(`S01~S14`). `Settlebook`·`pdf-flow-server` 양 저장소에서 40자리 불변 커밋 해시로 고정 연동(`1% → 5% → 25% → 50%`, `50:50` A/B 정지 창, 30분 감시 자동 롤백, 파괴적 데이터 정의 언어·`Flyway` 정적 차단, 추가 고정비 `$0.00/월`).
- **현재 한계**: 현재 엔진은 고정 최소 요청 수 및 산술 임계치 비교로 동작하며, 비모수 통계 검정·검정력 산출 등 고도화 기법은 후속 설계 참조로 분리해 두었습니다.
- **바로가기**: [카나리 제어 엔진(`canary_rollout.py`)](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py) · [SQL 마이그레이션 가드](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/sql_migration_guard.py) · [14대 배포 시나리오 지도](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/README.md)

<details>
<summary>시나리오 · 거버넌스 · 서비스 적용 문서 보기 (7건)</summary>

- **시나리오 문서**: [통계·관찰(`S01~S04`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S01_S04_STATISTICAL_AND_SOAK.md) · [상태·데이터(`S05~S09`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S05_S09_STATE_DATA_AND_TIERS.md) · [파이프라인·복구(`S10~S14`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S10_S14_PIPELINE_INFRA_AND_RECOVERY.md)
- **거버넌스 · 설계**: [에이전트 푸시·배포 거버넌스](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/AGENTIC_PUSH_CI_CD_GOVERNANCE.md) · [CNCF OpenFeature 객체지향 설계](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/OPENFEATURE_OOP_ARCHITECTURE.md)
- **적용 명세**: [Settlebook 적용 명세](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md) · [pdf-flow-server 적용 명세](https://github.com/coralstay/pdf-flow-server/blob/main/docs/DEPLOYMENT_STRATEGY.md)

</details>

### [pg-orm-boundary-lab](https://github.com/coralstay/pg-orm-boundary-lab) — PostgreSQL 18 대 Hibernate 7 영속성 경계 비교 *(클라우드 비용 중단 · 아카이브)*
- **설계 범위**: `Java 25` + `Spring Boot 4.2` + `Hibernate 7` + `PostgreSQL 18` 환경에서 연산 배치·접근 추상화·대량 적재·물리 저장소·무결성 강제·행 수준 보안 6개 단일 변인 축(`EXP-01~EXP-06`)을 분리 설계(`V5`).
- **중단 사유 · 미검증 공개**: 전용 리눅스 클라우드 벤치마크(`Google Compute Engine c2-standard-16`)의 **비용 부담으로 1계층 성능 실측을 공식 중단(`$0.00/월` 유지)했으며, 6축 성능·통계 가설은 100% 미검증 상태**입니다. 9개 독립 에이전트 포렌식 감사와 코드-설계 간극을 그대로 공개했습니다. *(로컬 0계층 기능 스모크 `11/11` [`EXP-06` 단일 테이블 부분 스모크] · 합성 통계 단위 검증 `7/7` · 가드 `6/6` · 보안·정적 검사 `0건`)*
- **바로가기**: [중단·무결성 리포트](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md) · [비용 중단 감사(`$0.00/월`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/ops-reports/OPS_REPORT.md) · [0계층·CI 가이드](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/operations/CICD_AND_EXPERIMENT_GUIDE.md) · [아키텍처 결정(`ADR-0001`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/adr/0001-six-axis-persistence-boundary-design.md)

---

<div align="center">

## 3. AI로 개발하기

**대학 졸업·캡스톤(발화 의도 추론 시스템)의 연장선 · 공통 필독 문헌 · 단일 평가 루브릭 · 실험 1 및 실험 2**

</div>

> **출발점과 현재 단계**: 대학 졸업·캡스톤에서 만들던 발화 의도 추론 시스템(앞단 음성 인식 미완성)의 질문 — *"자연어 의도를 놓치지 않고 결정론적 시스템 동작으로 옮기는 방법"* — 에서 출발해 두 실험을 진행 중입니다. 현재 **절반은 실전 관측 중, 절반은 실험 기구 제작 중**이며, [`docsync`](https://github.com/coralstay/docsync) v2로 저장소 유형별 필수 문서와 `README.md` 포맷을 정비하고 있습니다.

### 공통 기반 (필독 문헌 · 단일 평가 루브릭 · 우선순위 · 문서 포맷)

| 공통 기반 | 핵심 내용 | 바로가기 |
| :--- | :--- | :--- |
| **필독 문헌 · 방법론 · 적대적 감사** | 세계 최상위 세미나 기준 8대 기둥 무중복 핵심 48편(동료 심사·원전 32 + 프리프린트 16), 19대 소프트웨어 공학 개발 방법론, 실무 하네스([`affaan-m/ECC`](https://github.com/affaan-m/ECC)), 11개 기업 사례, 20개 저장소 42건 적대적 감사 원장 및 반증 가능한 가설 | **[`must-read-papers`](https://github.com/coralstay/must-read-papers)** · [핵심 48편](https://github.com/coralstay/must-read-papers/blob/main/docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [19대 방법론·기업 사례](https://github.com/coralstay/must-read-papers/blob/main/docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [적대적 감사 원장](https://github.com/coralstay/must-read-papers/blob/main/docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [이론·실험 가설](https://github.com/coralstay/must-read-papers/blob/main/docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) |
| **단일 6대 축 평가 루브릭** | 실험 1(정책·스펙 준수율)과 실험 2(명령줄 카탈로그 준수율)의 축 2 구성을 분리하고 `pass^k` 이진 사각지대를 보정한 공통 채점 기준 및 매 턴 스냅샷 계측기 | **[평가 루브릭(`experiment-rubric.md`)](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md)** · [`cli-matrix.py`](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) |
| **문서 포맷 · 우선순위 · 한계 추적** | 프로젝트 유형(`T1`~`T7`)별 필수 문서·`README` 5단 요약 검증기(`docsync`), 요구사항 우선순위(`P0·P1·P2`) 판정 기준, 통합 할 일·한계 기록 | [`docsync`](https://github.com/coralstay/docsync) · [우선순위 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) · [통합 할 일·한계 기록](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md) · [상세 문서(`docs/`)](./docs/) |

---

### 실험 1 — 통제 장치(훅·린트) 대 프롬프트 단독 제어 & 지식 코드화

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

- **실험 가설**: Claude Code · Antigravity 개발에서 훅·린트·격리 프로세스 같은 결정론적 통제 장치를 겹겹이 거는 편이 나은지, 프롬프트만으로 가볍게 제어하는 편이 나은지 직접 부딪혀 보며 경계를 측정합니다.
- **진행 현황**: 프롬프트 `5,000+`건 누적 · 프롬프트→코드 인과 분석 9편 · 서재 검증 카탈로그(`항목 234건 / 고유 233권`, 중복 1건 식별) · 상단 토이 프로젝트 실전 관측 중 → 공통 6대 축 대조 실험 확장 중.
- **바로가기**: **[전체 동작 흐름 · 저장소 카탈로그 (`EXPERIMENT_1_ARCHIVE_AND_CATALOG.md`)](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md)** · [프롬프트 쇼케이스(`5,000+건`)](https://github.com/coralstay/central-docs/tree/main/prompts) · [프롬프트→코드 인과 분석(9편)](https://github.com/coralstay/github-gardenning/tree/main/prompt-methods)

<details>
<summary>공개 아카이브 및 실험 1 핵심 저장소 보기 (13건)</summary>

- **공개 아카이브**: [전체 4도구 시계열](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md) · [5계층 맥락 계보](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [서재 검증 카탈로그(고유 233권)](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) · [doctree 2트랙 지식 허브](https://github.com/coralstay/freeride/blob/main/references/OFFICIAL_DOCS_AND_SOURCES.md)
- **핵심 저장소**: [`freeride`](https://github.com/coralstay/freeride) · [`doctree`](https://github.com/coralstay/doctree) · [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) · [`agent-orchestrator`](https://github.com/coralstay/agent-orchestrator) · [`claude-code-agile-hooks`](https://github.com/coralstay/claude-code-agile-hooks) · [`requirements-engineering`](https://github.com/coralstay/requirements-engineering) · [`source-header`](https://github.com/coralstay/source-header) · [`central-docs-collector`](https://github.com/coralstay/central-docs-collector) · [`github-gardenning`](https://github.com/coralstay/github-gardenning)

</details>

---

### 실험 2 — 결정론적 명령줄 인터페이스(Command-Line Interface) 전용 실행 · 제어 평면

[![런타임 환경](./badges/runtime.svg)](https://github.com/coralstay/dev-toolchain)

- **실험 가설**: 대형 언어 모델에게 자유 셸이나 추측 편집을 허용하지 않고, **단일 정본 카탈로그·타입 그래프·표준 6키 `JSON` 봉투·유닉스 파이프를 지키는 표준 명령줄 도구만 조합해 작업을 맡겼을 때** 추측 오류·거짓 완료·문맥 낭비가 얼마나 줄고 어디서 한계에 부딪히는지 매 턴 스냅샷으로 계측합니다.
- **진행 현황 및 범위**: 표준 명령줄 도구(`자체 19 · 외부 고정 39 · 운영체제 기본 20`), `CLI-01 ~ CLI-09` 블랙박스 계약 통과, 오프라인 정적 타입 파이프 조합 열거 시제품(`1,581` 경로 · `SyPet` 개념 영감 · 대형 언어 모델 호출 0회), `cli-matrix` 57턴 파일럿 실측(`89.7%` 준수율) 완료 → 대조 실험 진입 중.
- **바로가기**: **[라이브 쇼케이스 · 17종 실측 `GIF` (`cli-showcase`)](https://coralstay.github.io/cli-showcase/)** ([저장소](https://github.com/coralstay/cli-showcase)) · **[실험 2 상세 설계 및 선행 근거 (`EXPERIMENT_2_CLI_CONTROL_PLANE.md`)](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md)** · [57턴 파일럿 실측 매트릭스](https://github.com/coralstay/engineering-baselines/blob/main/docs/pilot-matrix-sample.md)

<details>
<summary>계측 스키마 및 실험 2 핵심 저장소 보기 (9건)</summary>

- **계측 도구 · 스키마**: [`cli-matrix` 매 턴 스냅샷 기록기](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) · [턴 스냅샷 JSON Schema](https://github.com/coralstay/engineering-baselines/blob/main/schemas/cli-turn-snapshot.v1.schema.json)
- **핵심 저장소**: [`cli-showcase`](https://github.com/coralstay/cli-showcase) · [`docsync`](https://github.com/coralstay/docsync) · [`engineering-baselines`](https://github.com/coralstay/engineering-baselines) (`bin-cli-catalog.json` · `cli-catalog` · `cli-audit` · `cli-matrix`) · [`bin`](https://github.com/coralstay/bin) (`58종` 횡단 심볼릭 링크) · [`dev-toolchain`](https://github.com/coralstay/dev-toolchain) · [`session-checkpoints`](https://github.com/coralstay/session-checkpoints) · [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue)

</details>
