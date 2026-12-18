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
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

</div>

> 아래 **AI로 개발하기 실험 1 · 실험 2**에서 구축·검증 중인 방식(근거 기반 프롬프팅 · 자동 검증)을 실제 서비스에 끝까지 적용해 배포한 **결과물(Outcome)**입니다.
>
> **기계 실측 · 운영 · 주간 리뷰 통합 허브**: [reports/VERIFICATION_HUB.md](./reports/VERIFICATION_HUB.md) *(57개 원시 아티팩트 `SHA-256` 매주 월요일 자동 동기화)*

### 1. [Settlebook](https://github.com/coralstay/settlebook)
- **소개**: 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고, 불변 복식부기 원장과 회계 전표를 자동으로 발행·대사합니다.
- **실측 · 특징**: 24만 행 원장 조회 `34.18ms → 0.23ms`(`148.6배`) 단축, 행 수준 보안(`Row-Level Security`), `JUnit 89/89`, `ArchUnit 16/16`, `JaCoCo 86.06%`, `PIT` 변이 `91.14%`(`288/316`), `Vitest 72/72`, `Trivy`/`SBOM`/`SLSA`, 수동 배포 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹](https://settlebook.8-232-76-212.sslip.io) · [Swagger UI](https://settlebook.8-232-76-212.sslip.io/swagger-ui/index.html) · [OpenAPI JSON](https://settlebook.8-232-76-212.sslip.io/v3/api-docs) · [계약(`contracts/openapi/`)](https://github.com/coralstay/settlebook/tree/main/contracts/openapi)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md) · [데이터베이스 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [API 설계](https://github.com/coralstay/settlebook/blob/main/docs/adr/0003-http-rfc-and-rest-api-design.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/cicd-and-code-review.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [보안 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [전체 문서](https://github.com/coralstay/settlebook/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`11종 PASS`)](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#3-settlebook-원시-리포트) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/settlebook/blob/main/references/README.md)

### 2. [media-orchestrator](https://github.com/coralstay/media-orchestrator)
- **소개**: PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 `JSON`으로 변환하는 문서 처리 서비스입니다.
- **실측 · 특징**: 웹·큐·DB 무의존 순수 코어, 악성 PDF·`TarSlip` 차단, 오프라인 재현 번들(`doc-repro`), `pytest 93/93`, 변이 `86.07%`(`105/122`), 커버리지 `85.38%`, `Vitest 11/11`, 월 `$10` 비용 가드레일, 수동 배포(`dev`/`prod`) 및 주간 자동 리포트.
- **웹 · API**: [라이브 웹](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/) · [Swagger UI](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/docs) · [OpenAPI JSON](https://media-orchestrator-gateway-hh4g3hs3ka-du.a.run.app/openapi.json) · [계약(`contracts/openapi/`)](https://github.com/coralstay/media-orchestrator/tree/main/contracts/openapi)
- **설계 · 운영 문서**: [아키텍처](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [데이터베이스 설계](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [API 설계](https://github.com/coralstay/media-orchestrator/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [CI/CD·리뷰 가이드](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/CICD_AND_CODE_REVIEW_GUIDE.md) · [배포 가이드](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/media-orchestrator/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [보안 감사](https://github.com/coralstay/media-orchestrator/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [전체 문서](https://github.com/coralstay/media-orchestrator/tree/main/docs)
- **주간 실측 · 근거**: [실측 리포트(`12종 PASS`)](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md) · [원시 허브](./reports/VERIFICATION_HUB.md#2-media-orchestrator-원시-리포트) · [운영 리포트](https://github.com/coralstay/media-orchestrator/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰](https://github.com/coralstay/media-orchestrator/blob/main/docs/reviews/LATEST.md) · [참고 자료(`references/`)](https://github.com/coralstay/media-orchestrator/blob/main/references/MANIFEST.md)

---

<div align="center">

## AI로 개발하기 · 실험 1

**문서·지식의 코드화 · 프롬프트 5계층 맥락 기록 · 훅·린트 통제 장치 vs 프롬프트 단독 제어 경계 실험**

`Knowledge-as-Code` · `Prompt-to-Code Traceability` · `Hooks vs Prompt-Only` · `Ongoing`

[![저장소](./badges/repos.svg)](https://github.com/coralstay?tab=repositories)
[![작업 방식](./badges/languages.svg)](https://github.com/coralstay/coralstay-software-factory)
[![추적 기록](./badges/archive.svg)](https://github.com/coralstay/central-docs)

</div>

> **현재 단계 (진행 중 · 절반 실증 / 절반 기구 보강):** 프롬프트 `5,000+`건 누적 · 인과 분석 9편 · 상단 토이 프로젝트 실전 적용은 실제 관측이 진행 중이며, 통제 장치 vs 프롬프트 단독 제어의 정량 대조를 위한 공통 평가 루브릭을 보강해 이어가는 중입니다.

- **핵심 질문**: Claude Code · Antigravity로 개발할 때, 훅·린트·격리 프로세스 같은 통제 장치를 겹겹이 거는 편이 나은지, 프롬프트만으로 가볍게 제어하는 편이 나은지 직접 부딪혀 보며 그 경계를 측정합니다. *(대학 시절 만들던 발화 의도 추론 시스템에서 품었던 “자연어 의도를 어떻게 놓치지 않고 시스템 동작으로 옮길 것인가”의 연장선)*
- **평가 루브릭 · 우선순위 기준**: [실험 1·2 공통 평가 루브릭 (6대 축 · 반증 기준)](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md) · [`P0·P1·P2` 판정 기준표](https://github.com/coralstay/requirements-engineering/blob/main/docs/01-p1-lifecycle-gore-prioritization-and-traceability.md#3-우선순위-결정-p0--p1--p2-triage--정량-산정--wiegers--beatty-2013) · [통합 할 일·분기점·한계 Record](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md)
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

> **현재 단계 (진행 중 · 실험 기구 제작 완료 → 본 실험 진입):** 77종 표준 명령줄 도구(`자체 18종 · 외부 고정 39종 · 운영체제 기본 20종`), `CLI-01 ~ CLI-09` 블랙박스 계약(`162/162 PASS`), 비트마스크 동적 계획법 제어 평면(`1,581` 경로), 평가 루브릭 및 매 턴 스냅샷 기록기(`cli-matrix`) 구축을 마치고, 57턴 파일럿 계측을 시작으로 대조 실험(표준 CLI 전용 vs 자유 셸)에 진입하는 중입니다.

- **핵심 질문**: 대형 언어 모델(Large Language Model)에게 자유 셸이나 추측 편집을 허용하지 않고, **단일 정본 카탈로그·타입 그래프·표준 6키 `JSON` 봉투·유닉스 파이프를 지키는 77종 명령줄 도구만 조합해 작업을 수행하도록 맡겼을 때** 추측 오류·거짓 완료·문맥 낭비가 실제로 얼마나 줄고 어디서 한계에 부딪히는지 매 턴 스냅샷으로 계측합니다.
- **라이브 쇼케이스 (실측 `GIF` · 다이어그램)**: **[결정론적 CLI 자동화 · 4대 패턴·벡터 다이어그램 · 17종 실측 `GIF` (`cli-showcase`)](https://coralstay.github.io/cli-showcase/)** ([저장소](https://github.com/coralstay/cli-showcase))
- **평가 루브릭 · 매 턴 명령어 실행 매트릭스**: [실험 1·2 공통 평가 루브릭](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md) · [`cli-matrix` 매 턴 스냅샷 기록기](https://github.com/coralstay/engineering-baselines/blob/main/cli-matrix.py) · [턴 스냅샷 JSON Schema](https://github.com/coralstay/engineering-baselines/blob/main/schemas/cli-turn-snapshot.v1.schema.json) · [57턴 도그푸딩 파일럿 실측 매트릭스 (`89.7%` 준수율)](https://github.com/coralstay/engineering-baselines/blob/main/docs/pilot-matrix-sample.md)
- **핵심 저장소**: [`cli-showcase`](https://github.com/coralstay/cli-showcase) · [`engineering-baselines`](https://github.com/coralstay/engineering-baselines) (`bin-cli-catalog.json` · `cli-catalog` · `cli-audit` · `cli-matrix`) · [`bin`](https://github.com/coralstay/bin) (`57종` 횡단 심볼릭 링크) · [`dev-toolchain`](https://github.com/coralstay/dev-toolchain) · [`session-checkpoints`](https://github.com/coralstay/session-checkpoints) · [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue)
- **상세 설계 · 선행 연구 근거**: [3-평면 제어 평면 상세 · 4대 패턴 · 학술/산업계 선행 근거 8갈래 (`docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md`)](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md)
