<a href="./docs/docsync/HUB.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
    <img alt="coralstay — 실무 백엔드·커널 계측·AI 제어 실험 워크스페이스" src="./assets/header-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <sub>바로가기 · <a href="#핵심-프로젝트">핵심 프로젝트</a> · <a href="#에이전트-도구-생태계--설계--문헌">도구·설계·문헌</a> · <a href="#github-활동--언어-비중-graphql-스냅샷">활동·언어</a> · <a href="#자가-감사와-검증된-근거">자가 감사</a> · <a href="#상세-탐색--공개-저장소">상세 탐색</a> · <a href="./docs/docsync/HUB.md">검증 허브</a></sub>
</p>

> **AI-native Junior** — 소프트웨어 엔지니어링을 바탕으로 다양한 산업을 이해하려합니다.

**업무 방식**: 출력물과 결정론적 도구·테스트·린터 결과를 확인하며 AI와 반복 상호작용해 일정 수준까지 완성합니다. 직접 작성하지 않은 AI 코드를 파악하는 과정은 실무에서 타인·팀의 레거시 코드를 온보딩하는 과정과 같습니다. 인지 부채(Cognitive Debt)가 쌓이지 않도록 핵심 실행 흐름을 직접 추적·수정·디버깅하고, 반례와 테스트로 동작을 확인하며 질문·논의·코드 인스펙션을 거쳐 직접 설명·검증할 수 있는 범위에서 문제를 풀어냅니다.

**문맥 · 문서화 기준**: 각 저장소의 아키텍처·계약·배포·보안·런북 문서를 주제별로 분리해 관리합니다. 코딩 에이전트에 작업별 필요 파일만 프롬프트 문맥으로 직접 지정해 문맥 오염을 줄이고 작업 단위를 작게 유지하며, 사람도 변경 근거를 맥락별로 바로 추적할 수 있게 구성했습니다.

---

# 핵심 프로젝트

실제 실행 가능한 대표 서비스·시스템 도구 `3`개입니다 *(진행 중 서비스·에이전트 도구 생태계·설계 저장소는 아래 목록과 전체 디렉터리로 분리)*.

### [Settlebook](https://github.com/coralstay/settlebook) &nbsp; `운영 중`
복잡한 정산 과정을 소재로 삼아 **실제 작은 코드베이스에서 인지부하를 낮춰 빠르게 파악하는 구조**와 **AI가 코드를 작성할 때 어디까지 위임하고 어디를 경계로 막아야 하는지**를 실험 중인 백엔드·웹 플랫폼 (`Java 25` · `Spring Boot 4.2` · `PostgreSQL 18 FORCE RLS` · `Cloud Run v2`).
- **기계 실측**: <!-- ds:settlebook.metrics -->`JUnit 523/523`, `ArchUnit 49/49`, `JaCoCo 92.8%`, `PIT` 변이 `83.72%`(`792/946`), `Vitest 307/307`<!-- /ds:settlebook.metrics -->
- **바로가기 · 기술 추적**: [라이브 웹](https://settlebook-web-nwdgfa6bwq-du.a.run.app) · [**엔지니어링 실험실 (`/labs`)**](https://settlebook-web-nwdgfa6bwq-du.a.run.app/labs) · [6계층 캐싱 (`/labs/caching`)](https://settlebook-web-nwdgfa6bwq-du.a.run.app/labs/caching) · [코드](https://github.com/coralstay/settlebook) · [**기술 스택 65종 추적 허브**](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md) · [전체 문서 색인](https://github.com/coralstay/settlebook/blob/main/docs/README.md)
- **종류별 문서**: [아키텍처 (`ADR-0001`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0001-architecture-and-tech-stack.md) · [DB 파티셔닝·키셋 (`ADR-0002`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [6계층 캐싱 (`ADR-0007`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0007-end-to-end-caching-strategy.md) · [DDD 4계층·프론트 (`ADR-0008`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0008-ddd-and-bulletproof-react-structure.md) · [OpenAPI 3.1 계약](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [OWASP 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [실측 리포트](https://github.com/coralstay/settlebook/blob/main/docs/docsync/VERIFICATION.md) · [동시성·대사 실측](https://github.com/coralstay/settlebook/blob/main/docs/reports/CONCURRENCY_AND_RECONCILIATION_REPORT.md) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md)

### [kray (`ebpf-wire-to-code-tracer`)](https://github.com/coralstay/ebpf-wire-to-code-tracer) &nbsp; `릴리스 v2.0.4`
`L2 XDP` 수신부터 커널 스택(`L3~L6`)·사용자 함수(`L7 Uprobe`)·송신까지 단일 64비트 식별자로 나노초 지연을 추적하는 커널 관측 도구.
- **기계 실측 · 한계**: `54` BPF 프로그램 · `Rocky Linux 9.8` `100/100` 랩 · `160/160` 장애 검증 · 최대 `8,000 RPS` 드롭 `0` *(M:N 코루틴·Ubuntu 미검증)*
- **바로가기 · 기술 추적**: [라이브 쇼케이스](https://coralstay.github.io/ebpf-wire-to-code-tracer/) · [**반증 기반 코드베이스 해부 9장 (`GitHub Pages`)**](https://coralstay.github.io/ebpf-wire-to-code-tracer/#learning) · [코드](https://github.com/coralstay/ebpf-wire-to-code-tracer) · [릴리스 `v2.0.4`](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) · [**기술 스택 21종 추적 허브**](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/tech-stack/README.md) · [문서·명세 허브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/README.md) · [외부 원전 116건](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/ref/README.md)
- **종류별 문서**: [219파일 의존성 역추적 해부도](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/references/05_full_follow_along_blueprint.md) · [통합 명세 아카이브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/COMPLETE_LEARNING_REFERENCE.md) · [프로토콜·ABI 규격](https://github.com/coralstay/ebpf-wire-to-code-tracer/tree/main/docs/specifications) · [커널 아키텍처](https://github.com/coralstay/ebpf-wire-to-code-tracer/tree/main/docs/kernel_architecture) · [실측 리포트](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/docsync/VERIFICATION.md) · [SLA 벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md)

### [enclave-ssh-queue](https://github.com/coralstay/enclave-ssh-queue) (바이브코딩) &nbsp; `개발 진행 중`
AI 코딩 에이전트의 3계층 호출 그래프 변경 영향 범위·P4Merge 불변 Diff를 확인한 뒤 Apple Secure Enclave Touch ID로 승인하는 macOS 설치형 메뉴바 앱 (`v0.6.0`).
- **기계 실측 · 한계**: 외부 Swift 패키지 `0`개 · `Swift 55/55` · `SQLite3 WAL` · TOCTOU 차단 *(macOS 전용·미완성)*
- **바로가기 · 기술 추적**: [코드](https://github.com/coralstay/enclave-ssh-queue) · [**기술 스택 20종 추적 허브**](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/tech-stack/README.md) · [전체 문서 색인](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/README.md)
- **종류별 문서**: [가이드](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/GUIDE.md) · [아키텍처](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/ARCHITECTURE.md) · [아웃박스·동시성](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/OUTBOX_AND_CONCURRENCY_DESIGN.md) · [SSH 프로토콜](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/SSH_AGENT_PROTOCOL_AND_CLI.md) · [위협 모델](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/security/THREAT_MODEL_AND_AUDIT.md) · [지원 환경·한계](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/compatibility.md) · [실측 리포트](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/docsync/VERIFICATION.md)

---

## 에이전트 도구 생태계 · 설계 · 문헌

### 에이전트 도구 생태계
- **AI 실험 1** ([아카이브](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md)) `일부 중단` — 훅·프로세스 격리·백로그 실험. 2단 시각-언어 모델 열세(`89%` 대 `90%`)로 중단 · [`agent-orchestrator` 7종](https://github.com/coralstay/agent-orchestrator/blob/main/docs/tech-stack/README.md) · [`agile-hooks` 8종](https://github.com/coralstay/claude-code-agile-hooks/blob/main/docs/tech-stack/README.md).
- **AI 실험 2** ([`cli-showcase`](https://github.com/coralstay/cli-showcase)) `호출 대기` — 명령줄 제어 평면(`80`종·`1,689` 경로) 시제품 완료, 호출 `0`회 · [기술 스택 7종](https://github.com/coralstay/cli-showcase/blob/main/docs/tech-stack/README.md).
- [**`refactoring-mechanical`**](https://github.com/coralstay/refactoring-mechanical) `도구` — 행위 보존 기계적 리팩토링 CLI(`13`언어·`PostgreSQL` 락, `47/47`) · [기술 스택 7종](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/tech-stack/README.md).
- [**`refactoring-domain`**](https://github.com/coralstay/refactoring-domain) `도구` — 반례 주도 도메인 리팩토링 CLI(`TLA+`·`Lean 4`·`Z3`, `54/57` [건너뜀 `3`]) · [기술 스택 8종](https://github.com/coralstay/refactoring-domain/blob/main/docs/tech-stack/README.md).
- [**`docsync`**](https://github.com/coralstay/docsync) · [**`dev-toolchain`**](https://github.com/coralstay/dev-toolchain) `도구` — 문서일치·워크스페이스 정본 엔진 · [`docsync` 8종](https://github.com/coralstay/docsync/blob/main/docs/tech-stack/README.md) · [`dev-toolchain` 8종](https://github.com/coralstay/dev-toolchain/blob/main/docs/tech-stack/README.md).

### 진행 중 서비스 · 설계 명세
- [**`pdf-flow-server`**](https://github.com/coralstay/pdf-flow-server) `개발 진행 중` — 비동기 PDF 변환 서버(`FastAPI`·`Celery`·`RabbitMQ`·`PostgreSQL 17`), `pdf-flow-markdown` 코어 교체 중 · <!-- ds:pdf_flow_server.metrics -->`pytest 93/93`, 변이 `86.07%`(`105/122`), 종합 커버리지 `85.38%` *(분기 `72.85%`)*, `Vitest 11/11`<!-- /ds:pdf_flow_server.metrics --> · [기술 스택 47종](https://github.com/coralstay/pdf-flow-server/blob/main/docs/tech-stack/README.md).
- [**`pdf-flow-markdown`**](https://github.com/coralstay/pdf-flow-markdown) `규격·하네스` — 차기 코어 규격(`flow.ir.v1`·`pmd.v2`)·하네스(`16/16`), 구현 대기 · [기술 스택 7종](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/tech-stack/README.md).
- [**`crawl-forge`**](https://github.com/coralstay/crawl-forge) `설계` — 합법성·준수 우선 웹 스크래핑 플랫폼 설계·API·운영 명세 *(코드 `0`줄 · 7라운드 교차 감사)* · [기술 스택 10종](https://github.com/coralstay/crawl-forge/blob/main/docs/tech-stack/README.md).

### 배포 · 영속성 검증 랩
- [**`canary-rollout-lab`**](https://github.com/coralstay/canary-rollout-lab) `운영 연동` — `Cloud Run v2` 카나리·자동 롤백·파괴적 SQL 차단(`23/23`) · [기술 스택 8종](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/tech-stack/README.md).
- [**`pg-orm-boundary-lab`**](https://github.com/coralstay/pg-orm-boundary-lab) `비용 중단` — `PostgreSQL 18 × Hibernate 7` 랩. 1계층 중단(`$0/월`, 미검증) · [기술 스택 11종](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/tech-stack/README.md).

### 문헌 · 거버넌스
- [**`papers-i-must-read`**](https://github.com/coralstay/papers-i-must-read) `문헌` — 13대 기둥 `72`편(`56`편 PDF·`146`건 코드 대조), `42`건 인용 감사.
- [**`coralstay/.github`**](https://github.com/coralstay/.github) `거버넌스` — 전역 건강 파일, 3단계 Rulesets(`Strict`·`Standard`·`Baseline`), 감사.

---

## GitHub 활동 · 언어 비중 (GraphQL 스냅샷)

<p align="center">
  <a href="https://github.com/coralstay"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/github-activity-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/cards/github-activity-light.svg"><img alt="GitHub 최근 1년 공개 활동 — 기여 수·커밋·병합 요청 및 16주 추세 스파크라인" src="./assets/cards/github-activity-light.svg" width="49%"></picture></a>
  <a href="https://github.com/coralstay?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/github-languages-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/cards/github-languages-light.svg"><img alt="공개 비포크 언어 비중 상위 6 및 최신 릴리스 요약" src="./assets/cards/github-languages-light.svg" width="49%"></picture></a>
</p>

---

## 자가 감사와 검증된 근거

### 1. 이 워크스페이스의 문제점 ([`workspace-audit`](https://github.com/coralstay/workspace-audit) · `42`개 감사)
1. **메타·학습 과다**: 메타·학습이 `33/42 (78.6%)`. `freeride` 스캐폴딩(`빈 트랙 16/17`, `풀이 0/151`). ([`docs/01`](https://github.com/coralstay/workspace-audit/blob/main/docs/01-executive-metrics-and-structural-problems.md))
2. **검증 착시·미결**: `facts.v1.json` `30/40`은 `0/0` 빈 스냅샷. `agile-hooks` 미결 `7`건. ([`docs/04`](https://github.com/coralstay/workspace-audit/blob/main/docs/04-systems-and-toy-projects-audit.md))
3. **실험 중단·미실증**: 2단 시각-언어 모델 열세 중단, `cli-showcase` 라이브 호출 `0`회. ([`docs/03`](https://github.com/coralstay/workspace-audit/blob/main/docs/03-factory-ops-and-infra-audit.md))
4. **유지보수 리스크**: 감사 시점 미커밋 잔여, 다이어그램 중복(`5`곳), 단일 개발자 유지보수 부담. ([`docs/07`](https://github.com/coralstay/workspace-audit/blob/main/docs/07-ai-durability-and-strategic-decision.md))

### 2. 이 워크스페이스의 문제점에도 불구하고 — 4대 검증 근거
1. **짧은 주기 전달**: `Settlebook` `7`일(`97`커밋)·`pdf-flow-server` `8`일(`63`커밋)·`enclave-ssh-queue` `5`일 구축. ([커밋](https://github.com/coralstay/settlebook/commits/main))
2. **AI 통제 경계**: Diff·Touch ID 승인(`enclave-ssh-queue`), 39종 훅(`agile-hooks`), 반례 검증(`refactoring-domain`). ([설계](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/ARCHITECTURE.md))
3. **기계 실측·공개**: 원시 재파싱([`HUB.md`](./docs/docsync/HUB.md) `12`개 `41/41 PASS`)과 중단·미검증 보고서 원문 공개. ([리포트](https://github.com/coralstay/settlebook/blob/main/docs/reports/CONCURRENCY_AND_RECONCILIATION_REPORT.md))
4. **실커널·표준화**: `kray` `Rocky Linux 9.8` 실커널 검증, `repos.tsv`·`bin` `60`종·Rulesets·문헌 `72`편 대조. ([벤치마크](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md))

---

## 상세 탐색 · 공개 저장소

<details>
<summary><strong>핵심 프로젝트 · 도구 · 규격 상세 문서</strong> — 설계 · API · 보안 · 장애 런북 · 실측 링크</summary>

[![프롬프트 근거](./badges/toy-references.svg)](https://github.com/coralstay/central-docs/blob/main/prompts/README.md)
[![문서일치 허브](./docs/badges/docsync-hub.svg)](./docs/docsync/HUB.md)
[![운영 환경](./badges/toy-live.svg)](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md)
[![공개 범위](./badges/toy-docs.svg)](https://github.com/coralstay/settlebook/tree/main/docs)

- [**Settlebook**](https://github.com/coralstay/settlebook): [엔지니어링 실험실 (`/labs`)](https://settlebook-web-nwdgfa6bwq-du.a.run.app/labs) · [6계층 캐싱 (`ADR-0007`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0007-end-to-end-caching-strategy.md) · [DDD 4계층·프론트 (`ADR-0008`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0008-ddd-and-bulletproof-react-structure.md) · [OpenAPI 3.1 계약](https://github.com/coralstay/settlebook/tree/main/contracts/openapi) · [DB 파티셔닝·키셋 (`ADR-0002`)](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) · [배포 전략](https://github.com/coralstay/settlebook/blob/main/docs/DEPLOYMENT_STRATEGY.md) · [장애 런북](https://github.com/coralstay/settlebook/blob/main/docs/runbooks/incident-response.md) · [OWASP 감사](https://github.com/coralstay/settlebook/blob/main/docs/security/owasp-audit-report.md) · [기술 스택 65종](https://github.com/coralstay/settlebook/blob/main/docs/tech-stack/README.md) · [운영 리포트](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md)
- [**kray (`ebpf-wire-to-code-tracer`)**](https://github.com/coralstay/ebpf-wire-to-code-tracer): [반증 기반 코드베이스 해부 9장 (`GitHub Pages`)](https://coralstay.github.io/ebpf-wire-to-code-tracer/#learning) · [219파일 의존성 역추적 해부도](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/references/05_full_follow_along_blueprint.md) · [통합 명세 아카이브](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/COMPLETE_LEARNING_REFERENCE.md) · [기술 스택 21종](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/tech-stack/README.md) · [실측 리포트](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/docs/docsync/VERIFICATION.md) · [외부 원전 116건](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/ref/README.md)
- [**pdf-flow-server**](https://github.com/coralstay/pdf-flow-server) *(개발 진행 중)*: [아키텍처](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/ARCHITECTURE_DECISIONS.md) · [3NF DB 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/DATABASE_3NF_DESIGN.md) · [STRIDE API 설계](https://github.com/coralstay/pdf-flow-server/blob/main/docs/architecture/API_STANDARDS_AND_STRIDE.md) · [배포 가이드](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/DEPLOYMENT_AND_ONPREM_GUIDE.md) · [장애 런북](https://github.com/coralstay/pdf-flow-server/blob/main/docs/operations/INCIDENT_RUNBOOK.md) · [OWASP 감사](https://github.com/coralstay/pdf-flow-server/blob/main/docs/security/OWASP_SECURITY_AUDIT.md) · [기술 스택 47종](https://github.com/coralstay/pdf-flow-server/blob/main/docs/tech-stack/README.md) · [운영 리포트](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md)
- [**enclave-ssh-queue**](https://github.com/coralstay/enclave-ssh-queue) *(개발 진행 중)*: `brew tap coralstay/tap && brew install --cask coralstay/tap/enclave-ssh-queue` · [아웃박스·동시성](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/OUTBOX_AND_CONCURRENCY_DESIGN.md) · [SSH 프로토콜](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/architecture/SSH_AGENT_PROTOCOL_AND_CLI.md) · [지원 환경·한계](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/compatibility.md) · [기술 스택 20종](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/tech-stack/README.md) · [실측 리포트](https://github.com/coralstay/enclave-ssh-queue/blob/main/docs/docsync/VERIFICATION.md)
- [**pdf-flow-markdown**](https://github.com/coralstay/pdf-flow-markdown) *(규격·하네스 · 개발 진행 중)*: [문제 정의](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/00-problem-and-requirements.md) · [CLI 계약](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/cli-contract.md) · [`flow.ir.v1` 스키마](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json) · [채점 하네스](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py) · [ADR-0001](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0001-reading-flow-standards-and-ir-schema.md) · [ADR-0002](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/adr/0002-evaluation-benchmark-and-engine-comparison.md) · [기술 스택 7종](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/tech-stack/README.md) · [보안·저작권 경계](https://github.com/coralstay/pdf-flow-markdown/blob/main/docs/security-boundary.md)
- [**crawl-forge**](https://github.com/coralstay/crawl-forge) *(설계 단계 · 코드 0줄)*: [설계 명세](https://github.com/coralstay/crawl-forge/blob/main/docs/DESIGN_SPEC.md) · [API 계약](https://github.com/coralstay/crawl-forge/blob/main/docs/API_CONTRACT.md) · [테스트 전략](https://github.com/coralstay/crawl-forge/blob/main/docs/TEST_STRATEGY.md) · [CI/CD 전략](https://github.com/coralstay/crawl-forge/blob/main/docs/CICD_STRATEGY.md) · [운영 절차서](https://github.com/coralstay/crawl-forge/blob/main/docs/RUNBOOK.md) · [7라운드 교차 감사](https://github.com/coralstay/crawl-forge/blob/main/docs/CROSS_VERIFICATION_REPORT.md) · [기술 스택 10종](https://github.com/coralstay/crawl-forge/blob/main/docs/tech-stack/README.md) · [레퍼런스 허브](https://github.com/coralstay/crawl-forge/blob/main/references/README.md)
- **검증 랩 · 리팩토링 도구**: `canary-rollout-lab` ([엔진](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py) · [14대 시나리오](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/scenarios/README.md) · [기술 스택 8종](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/tech-stack/README.md) · [실측](https://github.com/coralstay/canary-rollout-lab/blob/main/docs/docsync/VERIFICATION.md)) · `pg-orm-boundary-lab` ([중단 리포트](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/reports/VERIFICATION_REPORT.md) · [기술 스택 11종](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/tech-stack/README.md) · [운영 보고](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/docs/ops-reports/OPS_REPORT.md)) · `refactoring-mechanical` ([가이드](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/GUIDE.md) · [기술 스택 7종](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/tech-stack/README.md) · [실측](https://github.com/coralstay/refactoring-mechanical/blob/main/docs/docsync/VERIFICATION.md)) · `refactoring-domain` ([가이드](https://github.com/coralstay/refactoring-domain/blob/main/docs/GUIDE.md) · [템플릿](https://github.com/coralstay/refactoring-domain/tree/main/templates) · [기술 스택 8종](https://github.com/coralstay/refactoring-domain/blob/main/docs/tech-stack/README.md) · [실측](https://github.com/coralstay/refactoring-domain/blob/main/docs/docsync/VERIFICATION.md))
- **기준 문헌 · 거버넌스**: `papers-i-must-read` ([72편 목록](https://github.com/coralstay/papers-i-must-read/blob/main/docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론·사례](https://github.com/coralstay/papers-i-must-read/blob/main/docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [감사 원장](https://github.com/coralstay/papers-i-must-read/blob/main/docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)) · `coralstay/.github` ([보호 등급 표](https://github.com/coralstay/.github/blob/main/docs/TIERS_AND_INVENTORY.md) · [ADR-0001](https://github.com/coralstay/.github/blob/main/docs/adr/0001-github-standard-governance-and-tradeoffs.md) · [ADR-0002](https://github.com/coralstay/.github/blob/main/docs/adr/0002-copilot-quota-fallback-and-review-separation.md))

</details>

<details>
<summary><strong>집계 기준 범례 · 프롬프트 원장 · 1차 원문 근거</strong> — 저장소 수 대조 · 5,217건 색인 · 세션·의사결정·서지</summary>

> **집계 기준 범례**: GitHub 공개 스냅샷 기준 공개 저장소는 **`47`개**(`비포크 44` · `포크 3`), 로컬 `workspace-audit` 감사 대상은 **`42`개**, `dev-toolchain` 등록 원장은 **`44`개**입니다. 감사 대상 `42`개 중 `facts.v1.json` 보유 `40`개 가운데 `30`개는 스냅샷 배열이 빈 상태(`0/0`)이고 원시 테스트·보안 산출물을 파싱하는 저장소는 `10`개이며, 통합 검증 허브([`HUB.md`](./docs/docsync/HUB.md))는 이 `10`개와 실시간 검증 대상 `2`개(`pg-orm-boundary-lab`, `papers-i-must-read`) 총 **`12`개**(`41/41 PASS`)를 집계합니다.

- **프롬프트 원장 (`central-docs`)**: [전체 색인 (`5,217`건)](https://github.com/coralstay/central-docs/blob/main/prompts/README.md) · [Claude Code (`3,329`건)](https://github.com/coralstay/central-docs/tree/main/prompts/claude) · [Antigravity (`1,855`건)](https://github.com/coralstay/central-docs/tree/main/prompts/antigravity) · 보조 도구 Codex·Cursor (`33`건) · [프롬프트 계층 (`L0~L4`)](https://github.com/coralstay/central-docs/blob/main/PROMPT_HIERARCHY.md) · [전체 궤적 (`63`세션 · `62,297`단계)](https://github.com/coralstay/central-docs/blob/main/trajectories/README.md)
- **세션 원문 · 의사결정 · 서지**: [`agile-hooks` 세션 (`180`프롬프트)](https://github.com/coralstay/central-docs/blob/main/trajectories/sessions/claude/2026-11-17_69deb7c6-part1.md) · [`kray eBPF` 세션 (`66`프롬프트)](https://github.com/coralstay/central-docs/blob/main/trajectories/sessions/antigravity/2026-11-04_146f4985-part1.md) · [의사결정 (`995`건)](https://github.com/coralstay/central-docs/blob/main/DECISIONS_INDEX.md) · [서지 검증 (`234`권)](https://github.com/coralstay/central-docs/blob/main/references/verified-library-catalog.md)
- **자가 감사 · 실행 근거 추가 링크**: [학습 트랙 감사 (`docs/05`)](https://github.com/coralstay/workspace-audit/blob/main/docs/05-freeride-tracks-audit.md) · [훅 보안 한계 (`03-미결-사항.md`)](https://github.com/coralstay/claude-code-agile-hooks/blob/main/design/4-구현-계획서/03-미결-사항.md) · [`pdf-flow-server` 커밋](https://github.com/coralstay/pdf-flow-server/commits/main) · [`enclave-ssh-queue` 릴리스](https://github.com/coralstay/enclave-ssh-queue/releases/tag/v0.6.0) · [`agile-hooks` 가이드](https://github.com/coralstay/claude-code-agile-hooks/blob/main/docs/GUIDE.md) · [`repos.tsv`](https://github.com/coralstay/dev-toolchain/blob/main/workspace/repos.tsv) · [`bin` 허브](https://github.com/coralstay/bin/blob/main/README.md)
- **공개 활동 스냅샷 · 허브**: [GitHub GraphQL 스냅샷 (`4,157`커밋 · `399` 병합 요청)](./docs/stats/github-metrics.v1.json) · [통합 검증 허브 (`docs/docsync/HUB.md`)](./docs/docsync/HUB.md) · [프로필 문서 색인 (`docs/README.md`)](./docs/README.md)

</details>

<details>
<summary><strong>AI 개발 실험 1·2 출발 질문 및 평가 루브릭</strong> — 설계 문서 직통</summary>

- **출발 질문**: *"확률적 대형 언어 모델(Large Language Model)에게 프로그래밍을 맡길 때, 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?"*
- **공통 6대 축 평가 루브릭**: [`experiment-rubric.md`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md) *(설계 중)*
- **상세 아카이브**: [실험 1 카탈로그 (`doctree` · `agile-hooks` · `Backlog.md`)](./docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md) · [실험 2 명령줄 제어 평면 설계](./docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md) · [라이브 쇼케이스](https://coralstay.github.io/cli-showcase/)

</details>

<details>
<summary><strong>최근 릴리스 · 공개 코드 병합 요청</strong> · <code>GraphQL 스냅샷</code> — 최신 태그 · 최근 코드 변경</summary>

<!-- github-metrics:start id="recent.activity" -->
> **기준일**: `2026-12-24` · GitHub GraphQL 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json)) 기준이며, 비공개 저장소와 프로필 메타 저장소(`coralstay`) 자체 문서 병합 요청은 제외했습니다.

### 최신 태그 릴리스

| 저장소 | 최신 태그 | 배포일 |
| :--- | :---: | :---: |
| [**`enclave-ssh-queue`**](https://github.com/coralstay/enclave-ssh-queue) | [`v0.6.0`](https://github.com/coralstay/enclave-ssh-queue/releases/tag/v0.6.0) | `2026-12-24` |
| [**`ebpf-wire-to-code-tracer`**](https://github.com/coralstay/ebpf-wire-to-code-tracer) | [`v2.0.4`](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) | `2026-12-19` |

### 최근 공개 코드·도구 병합 요청

| 저장소 | 병합 요청 | 병합일 |
| :--- | :--- | :---: |
| **`ebpf-wire-to-code-tracer`** | [#4 refactor(daemon,progs): multi-PID perf-map LRU, multi-TU kray_daemon_ct…](https://github.com/coralstay/ebpf-wire-to-code-tracer/pull/4) | `2026-12-24` |
| **`settlebook`** | [#77 docs(references): collect caching-strategy (33) and http-rest-useful-pa…](https://github.com/coralstay/settlebook/pull/77) | `2026-12-24` |
| **`enclave-ssh-queue`** | [#13 chore(release): prepare v0.6.0](https://github.com/coralstay/enclave-ssh-queue/pull/13) | `2026-12-24` |
| **`ebpf-wire-to-code-tracer`** | [#3 feat: ADR-02 Step 0 CO-RE, Phase 1 M:N + tail stack, and DRAFT-4 SLO sn…](https://github.com/coralstay/ebpf-wire-to-code-tracer/pull/3) | `2026-12-24` |
| **`settlebook`** | [#76 fix(frontend): serve non-cacheable 307 + Cache-Control: no-store for le…](https://github.com/coralstay/settlebook/pull/76) | `2026-12-24` |
| **`enclave-ssh-queue`** | [#12 feat(ui,core): add macOS arrival alerts and read/write/high-risk Git pu…](https://github.com/coralstay/enclave-ssh-queue/pull/12) | `2026-12-24` |
<!-- github-metrics:end id="recent.activity" -->

</details>

<!-- github-metrics:start id="repo.directory" -->
<details>
<summary><strong>공개 저장소 전체 목록</strong> · <code>47 (비포크 44 · 포크 3)</code> — 주제별 coralstay 공개 저장소 디렉터리</summary>

> GitHub `GraphQL` 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json), 기준일 `2026-12-24`) 기준 공개 저장소 **`47`개**(`비포크 44` · `포크 3`, `Backlog.md` 포크 1개는 AI 개발 실험 1에 포함)를 자동 집계했습니다 *(비공개 저장소는 제외하며, 스냅샷 기준일 이후 공개된 `workspace-audit` 등 신규 저장소는 다음 일일 자동 동기화에서 자동 편입됩니다)*.

### 핵심 프로젝트 · 파일럿 · 경계 검증 (9개)
- [**`settlebook`**](https://github.com/coralstay/settlebook): 외식 프랜차이즈·다점포의 배달 매출을 통합 정산하고 불변 복식부기 원장과 회계 전표를 발행·대사하는 백엔드·웹 플랫폼입니다. `Java 25`, `Spring Boot 4.2`, `PostgreSQL 18` 행 수준 보안, `Next.js` 운영 콘솔 및 `Cloud Run v2` 서버리스 배포 구성을 포함합니다.
- [**`ebpf-wire-to-code-tracer`**](https://github.com/coralstay/ebpf-wire-to-code-tracer): 리눅스 네트워크 카드 수신(`L2 XDP`)부터 커널 스택과 사용자 함수(`L7 Uprobe`)까지 단일 64비트 요청 식별자로 나노초 지연을 추적하는 커널 관측 도구(`kray`, `v2.0.4`)입니다. `GNU C Library (glibc 2.34+)` C 데몬, 무의존 Python 제어 평면, `Rocky Linux 9.8` 실커널 검증과 반증 기반 코드베이스 해부 9장 쇼케이스를 함께 공개합니다 *(M:N 코루틴·Ubuntu 미검증)*.
- [**`pdf-flow-server`**](https://github.com/coralstay/pdf-flow-server): PDF 문서를 검증·추출해 포터블 마크다운(`.pmd.md`)과 구조화 JSON으로 변환하기 위해 만들고 있는 비동기 문서 처리 서버입니다 *(미완성 · 개발 진행 중 — 핵심 변환 코어를 `pdf-flow-markdown` 기반으로 교체·고도화 진행 중)*. `FastAPI`, `Celery`, `RabbitMQ`, `PostgreSQL` 파이프라인과 9계층 자동 검증 및 월 `$10` 비용 가드레일을 제공합니다.
- [**`enclave-ssh-queue`**](https://github.com/coralstay/enclave-ssh-queue): AI 코딩 에이전트가 어디서 얼마나 코드를 수정했는지 파악하기 어려운 문제를 풀기 위해 개발 중인 **개발자용 승인 버튼(macOS 설치형 메뉴바 SSH 에이전트, 바이브코딩 · 미완성 · 개발 진행 중)**입니다. Apple Secure Enclave 하드웨어 키, `SQLite3 WAL` 영속 아웃박스, 3계층 호출 그래프 영향 범위·P4Merge 불변 Diff 뷰어·하루 단위 감사 로그·도착 알림과 Touch ID 1회 토글 승인 흐름을 외부 패키지 0개로 구현하고 있습니다.
- [**`pdf-flow-markdown`**](https://github.com/coralstay/pdf-flow-markdown): 이미지 기반 PDF에서 사람 기준 읽기 흐름을 보존하는 표준 중간 표현(`flow.ir.v1`)과 포터블 마크다운(`pmd.v2`) 규격·변환 저장소입니다 *(미완성 · 개발 진행 중 — 1·2단계 규격 및 3단계 통제 비교 실험 설계 완료, 라이브 엔진 실측 및 코어 구현 대기)*.
- [**`crawl-forge`**](https://github.com/coralstay/crawl-forge): `robots.txt`·`llms.txt`·이용약관 준수 경계, `Python 3.12`·`PostgreSQL 18`·`Playwright` 기반 적응형 웹 수집·자동 복구·관측성 설계 정본 저장소입니다 *(설계 단계 · 애플리케이션 코드 0줄 · 7회전 독립 3-에이전트 교차 검증 만장일치 GO)*.
- [**`react-next-spring-postgresql-terraform-aws`**](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws): `Next.js`, `Spring Boot`, `PostgreSQL`, `Terraform`, `AWS` 스택으로 구성한 게시판 웹 애플리케이션 토이 프로젝트입니다. 프론트엔드·백엔드·인프라 계층 분리와 단위·접근성·변이 테스트 구성을 다룹니다.
- [**`canary-rollout-lab`**](https://github.com/coralstay/canary-rollout-lab): `Google Cloud Run v2` 서버리스 서비스를 대상으로 점진적 카나리 배포와 30분 감시 자동 롤백을 수행하는 순수 Python 제어 엔진입니다. 14대 배포·장애 시나리오(`S01~S14`)와 파괴적 SQL 마이그레이션 정적 차단을 포함하며 `Settlebook`과 `pdf-flow-server`에 고정 연동되어 있습니다.
- [**`pg-orm-boundary-lab`**](https://github.com/coralstay/pg-orm-boundary-lab): `PostgreSQL 18`과 `Hibernate 7` 간 영속성 경계를 6개 단일 변인 축(`EXP-01~EXP-06`)으로 설계한 비교 랩 저장소입니다. 전용 클라우드 벤치마크 비용 부담으로 1계층 성능 실측은 중단했으며(`$0.00/월`), 0계층 기능 스모크와 무결성 감사를 공개합니다.

### AI 개발 실험 1 — 소프트웨어 팩토리 · 에이전트 제어 · 아카이브 (9개)
- [**`coralstay-software-factory`**](https://github.com/coralstay/coralstay-software-factory): 역할 격리 기반 소프트웨어 팩토리(`Sigkill Foundry`)의 아키텍처와 명세 주도 설계 문서를 관리하는 상위 저장소입니다. 에이전트 오케스트레이션, 훅 규율, 커밋 도구 등 하위 컴포넌트 간 계약을 정의합니다.
- [**`agent-orchestrator`**](https://github.com/coralstay/agent-orchestrator): 작업 단위별로 역할형 코딩 에이전트 프로세스를 생성하고 회수하는 JVM 기반 오케스트레이터입니다. 문맥 오염을 막기 위해 프로세스 경계에서 세션을 격리·관리하는 구조를 검증합니다.
- [**`claude-code-agile-hooks`**](https://github.com/coralstay/claude-code-agile-hooks): Claude Code 세션에 테스트 게이트, 상태 전이 정책, 커밋 범위 검사를 강제하는 39종 독립 Python 훅 규율 레이어입니다. 3,300건 이상의 단위·회귀 테스트를 포함하며, 터미널 문자열 검사의 미결 우회 벡터(`03-미결-사항.md`)를 별도로 추적합니다.
- [**`coding-agent-git-commit-tool`**](https://github.com/coralstay/coding-agent-git-commit-tool): 코딩 에이전트가 작성하는 Git 커밋 메시지의 형식을 검사하고 모델·태스크 트레일러를 자동 기록하는 훅 도구입니다. 커밋 범위 일관성과 개행·트레일러 주입 차단을 강제합니다.
- [**`Backlog.md`**](https://github.com/coralstay/Backlog.md): 사람과 AI 에이전트가 Git 저장소 안에서 태스크와 드래프트를 공유·추적하기 위한 백로그 관리 도구입니다. 저장소별 담당 에이전트 간 작업 인계 단위로 활용합니다. *(포크)*
- [**`central-docs`**](https://github.com/coralstay/central-docs): 코딩 에이전트에 다양한 프롬프트를 입력해 프로젝트·프로그램의 진행 방향과 출력물을 확인한 실험 프롬프트 시계열(`5,217`건 · `63`세션), 소프트웨어 공학 의사결정 기록(`995`건), 보유 도서 `234`권 서지 검증 결과를 모은 중앙 아카이브입니다.
- [**`central-docs-collector`**](https://github.com/coralstay/central-docs-collector): 워크스페이스 전반에 흩어진 설계·보안·운영 문서와 에이전트 지침·프롬프트 이력을 수집해 `central-docs`로 정리하는 명령줄 도구입니다. 반복 가능한 오프라인 수집 파이프라인을 제공합니다.
- [**`workspace-audit`**](https://github.com/coralstay/workspace-audit): 로컬 워크스페이스 42개 등록 저장소의 코드·문서·검증 착시·미커밋 상태를 동일 기준으로 전수 점검한 자가 감사 리포트 저장소입니다.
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
- [**`troubleshooting`**](https://github.com/coralstay/troubleshooting): 실제 시스템·네트워크 개발 과정에서 겪은 장애의 원인 분석, 최소 재현 코드, 해결 절차 및 [공용 진단 명령어 기준표](https://github.com/coralstay/troubleshooting/blob/main/docs/FREQUENT_DIAGNOSTIC_COMMANDS.md)를 기록하는 저장소입니다([`#1` Secretive SSH agent `short read`](https://github.com/coralstay/troubleshooting/blob/main/troubleshooting-1.md) · [`#2` 2009 Oracle `ORA-01000` · Java `Exception Propagation` 및 `2009`/`2026` 런타임 교체 재현](https://github.com/coralstay/troubleshooting/blob/main/troubleshooting-2.md)). 재현 가능한 테스트로 동일한 오류 재발을 방지합니다.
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
