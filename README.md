<div align="center">

# coralstay

</div>

---

<div align="center">

## 토이 프로젝트 (결과물)

**도서 · 공식 문서 · 오픈소스 근거 프롬프팅 · 9계층 자동 검증 · 클라우드 실운영 · 6대 설계 문서 공개**

`Reference-Grounded Prompting` · `9-Layer Verification` · `Live Cloud Deployment` · `Code-Synced Docs`

[![프롬프트 근거](./badges/toy-references.svg)](https://github.com/coralstay/settlebook/blob/main/references/README.md)
[![검증 체계](./badges/toy-verification.svg)](./reports/VERIFICATION_HUB.md)
[![문서일치 허브](./docs/badges/docsync-hub.svg)](./docs/docsync/HUB.md)
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

</div>

> 아래 **AI로 개발하기 실험 1 · 실험 2**에서 구축·검증 중인 방식(근거 기반 프롬프팅 · 자동 검증)을 실제 서비스에 끝까지 적용해 배포한 **결과물(Outcome)**입니다.
>
> **기계 실측 · 운영 · 주간 리뷰 통합 허브**: [docs/docsync/HUB.md](./docs/docsync/HUB.md) (`docsync v1` 제로 트러스트 허브) · [reports/VERIFICATION_HUB.md](./reports/VERIFICATION_HUB.md) *(구 57개 원시 아티팩트 허브 · [`.legacy` 아카이브](./reports/.legacy/README.md))*

<!-- docsync:start id="hub.summary" -->
> **단일 지점 문서일치 검증 허브 (`docsync v1`)**: 종합 판정 **`PASS`** · `3개` 저장소 · `25/25` 기계 실측 스냅샷 통과 — [통합 표준 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md) · [구 허브 아카이브 (`reports/.legacy`)](./reports/.legacy/README.md)
<!-- docsync:end id="hub.summary" -->

### 1. [Settlebook](https://github.com/coralstay/settlebook)
- **소개**: 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고, 불변 복식부기 원장과 회계 전표를 자동으로 발행·대사합니다.
- **실측 · 특징**: 24만 행 원장 조회 `34.18ms → 0.23ms`(`148.6배`) 단축, 행 수준 보안(`Row-Level Security`), <!-- ds:settlebook.metrics -->`JUnit 89/89`, 현행 `ArchUnit 23규칙`, `JaCoCo 86.06%`, `PIT` 변이 `91.14%`(`288/316`), `Vitest 72/72`<!-- /ds:settlebook.metrics -->, `Trivy`/`SBOM`/`SLSA`, 수동 배포 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹(`Cloud Run v2` 서버리스)](https://settlebook-web-nwdgfa6bwq-du.a.run.app) *(API 본체 `ingress=internal` 내부 격리)* · [OpenAPI 3.1 계약(`contracts/openapi/`)](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [서버리스 카나리·A/B 배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md) · [데이터베이스 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [API 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0003-http-rfc-and-rest-api-design.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/cicd-and-code-review.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [보안 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [기술 스택 추적](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md) · [전체 문서](https://github.com/coralstay/settlebook/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`11종 PASS`)](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#3-settlebook-원시-리포트) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/settlebook/blob/main/references/README.md)

### 2. [media-orchestrator](https://github.com/coralstay/media-orchestrator) (진행중)
- **소개**: PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 `JSON`으로 변환하는 문서 처리 서비스입니다.
- **실측 · 특징**: 웹·큐·DB 무의존 순수 코어, 악성 PDF·`TarSlip` 차단, 오프라인 재현 번들(`doc-repro`), <!-- ds:media_orchestrator.metrics -->`pytest 93/93`, 변이 `86.07%`(`105/122`), 커버리지 `85.38%`, `Vitest 11/11`<!-- /ds:media_orchestrator.metrics -->, 월 `$10` 비용 가드레일, 수동 배포(`dev`/`prod`) 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/) · [Swagger UI](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/docs) · [OpenAPI JSON](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/openapi.json) · [계약(`contracts/openapi/`)](https://github.com/coralstay/media-orchestrator/tree/main/contracts/openapi)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [데이터베이스 설계](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [API 설계](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/CICD_AND_CODE_REVIEW_GUIDE.md) · [배포 가이드](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [보안 감사](https://github.com/coralstay/media-orchestrator/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [기술 스택 추적](https://github.com/coralstay/media-orchestrator/blob/main/docs/tech-stack/README.md) · [전체 문서](https://github.com/coralstay/media-orchestrator/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`12종 PASS`)](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#2-media-orchestrator-원시-리포트) · [운영 리포트](https://github.com/coralstay/media-orchestrator/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/media-orchestrator/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/media-orchestrator/blob/main/references/MANIFEST.md)

---

> **이 실험들의 기반이 되는 근거**: **[`coralstay/must-read-papers`](https://github.com/coralstay/must-read-papers)** — 세계 최상위 연구 세미나 기준 8대 기둥 무중복 핵심 필독 문헌 48편(동료 심사·원전 32편 + 최전선 프리프린트 16편), 19대 소프트웨어 공학 개발 방법론 · 실무 하네스([`affaan-m/ECC`](https://github.com/affaan-m/ECC) 포함) · 11개 기업 프로덕션 사례, 그리고 20개 저장소 42건 적대적 감사 원장 및 반증 가능한 실험 가설을 정리한 공통 근거 저장소입니다.

<div align="center">

## 점진적 배포 · 데이터베이스 경계 검증

**토이 프로젝트에서 부딪힌 점진적 배포 안전성(운영 연동)과 데이터베이스 대 객체-관계 매핑 경계(클라우드 비용 중단 · 아카이브)를 독립 저장소로 분리 검증**

`Progressive Canary Rollout` · `14 Deployment Scenarios` · `PostgreSQL 18 vs Hibernate 7 Boundaries` · `Zero-Standing-Cost Honesty`

</div>

> 상단 토이 프로젝트(`Settlebook` · `media-orchestrator`)를 설계·운영하며 부딪힌 두 가지 구체적인 질문 — **① 트래픽 분할 배포 중 장애가 나면 어떻게 자동으로 되돌릴 것인가**, **② `PostgreSQL 18`과 `Hibernate 7`의 역할 경계를 어디에 그어야 하는가** — 를 독립 저장소로 분리해 검증한 기록입니다. 운영 연동 중인 항목과 클라우드 비용 부담으로 중단한 항목 모두 검증 범위와 한계를 숨김없이 공개합니다.

### 1. [canary-rollout-lab](https://github.com/coralstay/canary-rollout-lab) — 서버리스 점진적 카나리 배포 · 자동 롤백 (운영 연동)
- **목적 · 소개**: `Google Cloud Run v2` 서버리스 환경에서 트래픽을 단계적으로 열면서 이상 징후를 감지·자동 복구하기 위한 순수 `Python 3` 표준 라이브러리(외부 패키지 0개) 카나리 제어 엔진 및 14대 배포·장애 시나리오(`S01~S14`) 정본 저장소입니다.
- **검증 · 특징**: `Settlebook`·`media-orchestrator` 양 저장소에서 40자리 불변 커밋 해시로 고정 연동(`1% → 5% → 25% → 50%` 단계 전진, `50:50` A/B 테스트 정지 창, 30분 감시 자동 롤백, 파괴적 데이터 정의 언어·`Flyway` 정적 차단, 추가 고정비 `$0.00/월`), `S01~S14` 결정적 장애 주입 시뮬레이션 및 모델 C 푸시 잠금 거버넌스.
- **설계 · 시나리오 문서**: [14대 배포 시나리오 지도](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/README.md) · [통계·관찰(`S01~S04`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S01_S04_STATISTICAL_AND_SOAK.md) · [상태·데이터(`S05~S09`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S05_S09_STATE_DATA_AND_TIERS.md) · [파이프라인·복구(`S10~S14`)](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/S10_S14_PIPELINE_INFRA_AND_RECOVERY.md) · [에이전트 푸시·배포 거버넌스](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/AGENTIC_PUSH_CI_CD_GOVERNANCE.md) · [CNCF OpenFeature 객체지향 설계](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/OPENFEATURE_OOP_ARCHITECTURE.md)
- **핵심 코드 · 적용 사례**: [카나리 제어 엔진(`canary_rollout.py`)](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py) · [SQL 마이그레이션 가드](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/sql_migration_guard.py) · [Settlebook 적용 명세](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md) · [media-orchestrator 적용 명세](https://github.com/coralstay/media-orchestrator/blob/main/docs/DEPLOYMENT_STRATEGY.md)

### 2. [pg-orm-boundary-lab](https://github.com/coralstay/pg-orm-boundary-lab) — PostgreSQL 18 대 Hibernate 7 영속성 경계 비교 (클라우드 비용 중단 · 아카이브)
- **목적 · 소개**: `Java 25` + `Spring Boot 4.2` + `Hibernate 7` + `PostgreSQL 18` 환경에서 모호한 이분법(`Java Persistence API 우선 대 데이터베이스 스키마 우선`)을 폐기하고, 연산 배치·접근 추상화·대량 적재·물리 저장소·무결성 강제·행 수준 보안 6개 단일 변인 축(`EXP-01~EXP-06`)의 경계를 분리 비교하기 위해 구성한 저장소(`V5`)입니다.
- **중단 사유 · 검증 범위**: 전용 리눅스 클라우드 벤치마크(`Google Compute Engine c2-standard-16`)의 **클라우드 비용 부담으로 1계층 성능 실측을 공식 중단(`$0.00/월` 상시 과금 유지)했으며, 6축 성능·통계 가설은 100% 미검증 상태**입니다. 9개 독립 에이전트 포렌식 감사 결과와 확인된 코드-설계 간극(1계층 오케스트레이터 미구현·일부 축 교란 포함)을 숨김없이 공개했습니다. (`0계층` 로컬 `PostgreSQL 18` 기능 스모크 `11/11` [`EXP-06`은 단일 테이블 부분 스모크] · 합성 통계 단위 검증 `7/7` · 가드 `6/6` · `SQLFluff`/`Gitleaks`/`Trivy` `0건` 통과)
- **3대 표준 리포트 · 설계**: [실험 중단·무결성 검증 리포트(`VERIFICATION_REPORT.md`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md) · [비용 중단·`$0.00/월` 운영 감사(`OPS_REPORT.md`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/ops-reports/OPS_REPORT.md) · [CI·보안·푸시 잠금 및 0계층 가이드(`CICD_AND_EXPERIMENT_GUIDE.md`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/operations/CICD_AND_EXPERIMENT_GUIDE.md) · [아키텍처 결정(`ADR-0001`)](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/adr/0001-six-axis-persistence-boundary-design.md)

---

<div align="center">

## AI로 개발하기 (실험 1 · 실험 2 공통)

**대학 졸업·캡스톤 프로젝트의 연장선 · 공통 핵심 질문 · 단일 평가 루브릭 · 공통 필독 논문·이론 연구 · 공통 우선순위(`P0·P1·P2`) 및 문서 정리**

</div>

- **핵심 질문**: *“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 결정론적인 시스템 동작으로 옮길 것인가 — 그리고 확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 통제 장치(훅·린트)·프롬프트·표준 명령줄 인터페이스(Command-Line Interface) 중 어디까지를 결정론적으로 강제해야 실제 품질과 효율이 극대화되는가?”*
- **출발점 (대학 졸업 · 캡스톤 연장선)**: 대학 졸업·캡스톤 프로젝트로 만들던 **발화 의도 추론 시스템**(당시 앞단 음성 인식(`Speech-to-Text`)은 완성하지 못함)에서 품었던 질문의 연장선에서 아래 두 실험을 진행 중입니다.
- **현재 진행 단계**: 두 실험 모두 계속 진행 중이나, 현재는 **절반은 실제 실험·관측 진행 중**, **나머지 절반은 실험 기구(장치) 제작 단계**입니다.
- **공통 우선 작업 (문서 정리)**: `central-docs`와 각 저장소에 형식이 제각각 쌓인 마크다운 문서의 종류와 포맷 기준을 먼저 정하고 정리 중입니다.
- **공통 To-do · 우선순위 (`P0 · P1 · P2`)**: [`P0 · P1 · P2` 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) · [통합 할 일·분기점·한계 Record (`PROJECT_LIMITS_AND_IDEAS.md`)](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md)
- **공통 단일 평가 루브릭 (실험 1·2 동일 6대 축 적용)**: **[실험 1·2 공통 평가 루브릭 (`experiment-rubric.md`)](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md)** *(참고 원전 명세: Brookhart 2013 · 행동 기준 평정 척도(Behaviorally Anchored Rating Scales, 1963) · ISO/IEC 25010:2023 · NIST AI 100-1 · SWE-bench · τ-bench `pass^k` · AI Agents That Matter · SPACE 2021)* · [`cli-matrix`](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) 매 턴 실행 스냅샷 계측
- **공통 필독 논문 · 고전 원전 · 방법론 · 적대적 감사 (`must-read-papers`)**: **[내가 반드시 읽어야 할 페이퍼들 (`must-read-papers`)](https://github.com/coralstay/must-read-papers)** *(세계 최상위 연구 세미나 기준 8대 기둥 48편 무중복 핵심 정본 · 에이전트 운영체제(`Agent OS`) · 19대 소프트웨어 공학 개발 방법론 · 실무 하네스([`affaan-m/ECC`](https://github.com/affaan-m/ECC) 포함) · 11개 글로벌 기업 사례 · 20개 저장소 42건 적대적 감사 원장 · 반증 가능한 이론·가설)* — [핵심 필독 정본 48편](https://github.com/coralstay/must-read-papers/blob/main/docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [19대 SE 방법론 · 실무 · 11개 기업 사례](https://github.com/coralstay/must-read-papers/blob/main/docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [적대적 감사 · 문서 정리 원장](https://github.com/coralstay/must-read-papers/blob/main/docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [이론 토대 · 실험 가설 · 6대 미해결 과제](https://github.com/coralstay/must-read-papers/blob/main/docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)

---

<div align="center">

## AI로 개발하기 · 실험 1

**문서·지식의 코드화 · 프롬프트 5계층 맥락 기록 · 훅·린트 통제 장치 vs 프롬프트 단독 제어 경계 실험**

`Knowledge-as-Code` · `Prompt-to-Code Traceability` · `Hooks vs Prompt-Only` · `Ongoing`

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

</div>

- **실험 1 가설 · 방식**: Claude Code · Antigravity로 개발할 때, 훅·린트·격리 프로세스 같은 통제 장치를 겹겹이 거는 편이 나은지, 프롬프트만으로 가볍게 제어하는 편이 나은지 직접 부딪혀 보며 경계를 측정합니다.
- **진행 현황**: 프롬프트 `5,000+`건 누적 · 인과 분석 9편 · 상단 토이 프로젝트 실전 적용 관측 중 → 공통 6대 축 루브릭 기반 대조 실험 확장 중.
- **공개 프롬프트 · 지식 아카이브**: [Claude·Antigravity 프롬프트 쇼케이스(`5,000+건`)](https://github.com/coralstay/central-docs/tree/main/prompts) · [전체 4도구 시계열](https://github.com/coralstay/central-docs/blob/main/prompt__EXTRACTED__ALL_PROMPTS_TIMELINE.md) · [5계층 맥락 계보](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [프롬프트→코드 인과 분석(9편)](https://github.com/coralstay/github-gardenning/tree/main/prompt-methods) · [234권 서재 재검증](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md) · [doctree 2트랙 지식 허브](https://github.com/coralstay/freeride/blob/main/references/OFFICIAL_DOCS_AND_SOURCES.md)
- **핵심 저장소**: [`freeride`](https://github.com/coralstay/freeride) · [`doctree`](https://github.com/coralstay/doctree) · [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) · [`agent-orchestrator`](https://github.com/coralstay/agent-orchestrator) · [`claude-code-agile-hooks`](https://github.com/coralstay/claude-code-agile-hooks) · [`requirements-engineering`](https://github.com/coralstay/requirements-engineering) · [`source-header`](https://github.com/coralstay/source-header) · [`central-docs-collector`](https://github.com/coralstay/central-docs-collector) · [`github-gardenning`](https://github.com/coralstay/github-gardenning)
- **상세 아키텍처 · 전체 카탈로그**: [전체 동작 흐름 다이어그램 · 34개 저장소 위계·상세 카드 · 로컬 구조 (`docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md`)](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md)

---

<div align="center">

## AI로 개발하기 · 실험 2

**대형 언어 모델의 결정론적 명령줄 인터페이스(`CLI`) 전용 작업 수행 · 3-평면 제어 평면 · 매 턴 실행 매트릭스 실험**

`Typed Control Plane` · `Pipes & Filters` · `6-Key JSON Envelope` · `Per-Turn Execution Matrix` · `Ongoing`

[![런타임 환경](./badges/runtime.svg)](https://github.com/coralstay/dev-toolchain)
[![검증 체계](./badges/toy-verification.svg)](https://coralstay.github.io/cli-showcase/)

</div>

- **실험 2 가설 · 방식**: 대형 언어 모델에게 자유 셸이나 추측 편집을 허용하지 않고, **단일 정본 카탈로그·타입 그래프·표준 6키 `JSON` 봉투·유닉스 파이프를 지키는 77종 명령줄 도구만 조합해 작업을 수행하도록 맡겼을 때** 추측 오류·거짓 완료·문맥 낭비가 얼마나 줄고 어디서 한계에 부딪히는지 매 턴 스냅샷으로 계측합니다.
- **진행 현황**: 77종 표준 명령줄 도구(`자체 18종 · 외부 고정 39종 · 운영체제 기본 20종`), `CLI-01 ~ CLI-09` 블랙박스 계약(`162/162 PASS`), 비트마스크 동적 계획법(`1,581` 경로), `cli-matrix` 제작 완료 → 57턴 파일럿 계측을 시작으로 공통 6대 축 루브릭 대조 실험 진입 중.
- **라이브 쇼케이스 (실측 `GIF` · 다이어그램)**: **[결정론적 명령줄 도구 자동화 · 4대 패턴·벡터 다이어그램 · 17종 실측 `GIF` (`cli-showcase`)](https://coralstay.github.io/cli-showcase/)** ([저장소](https://github.com/coralstay/cli-showcase))
- **매 턴 명령어 실행 매트릭스 · 파일럿 실측**: [`cli-matrix` 매 턴 스냅샷 기록기](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) · [턴 스냅샷 JSON Schema](https://github.com/coralstay/engineering-baselines/blob/main/schemas/cli-turn-snapshot.v1.schema.json) · [57턴 도그푸딩 파일럿 실측 매트릭스 (`89.7%` 준수율)](https://github.com/coralstay/engineering-baselines/blob/main/docs/pilot-matrix-sample.md)
- **핵심 저장소**: [`cli-showcase`](https://github.com/coralstay/cli-showcase) · [`docsync`](https://github.com/coralstay/docsync) · [`engineering-baselines`](https://github.com/coralstay/engineering-baselines) (`bin-cli-catalog.json` · `cli-catalog` · `cli-audit` · `cli-matrix`) · [`bin`](https://github.com/coralstay/bin) (`57종` 횡단 심볼릭 링크) · [`dev-toolchain`](https://github.com/coralstay/dev-toolchain) · [`session-checkpoints`](https://github.com/coralstay/session-checkpoints) · [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue)
- **상세 설계 · 선행 연구 근거**: [3-평면 제어 평면 상세 · 4대 패턴 · 학술/산업계 선행 근거 8갈래 (`docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md`)](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md)
