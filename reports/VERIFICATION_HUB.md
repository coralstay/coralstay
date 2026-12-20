# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-20T09:09:44Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 10:00(프로필 허브 `weekly-hub.yml`) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`287/287` 통과** (`ArchUnit` **`23/16`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `91.73%` · 분기 `73.75%`** · **변이 `84.2%`** (`325/386` 사멸 · 미커버 `13`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`169/169` 통과** (`62` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
| **settlebook** | 보안·인프라·비용 (`gitleaks`·`Trivy`·`Terraform`·`Helm`·비용 가드) | `gitleaks` **`0`건** · `Trivy` 통과 **`303`건**(`HIGH/CRITICAL 0`) · `Helm` **`3/3`** · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`helm-lint.json`](./raw/settlebook/helm-lint.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) · [Security](https://github.com/coralstay/settlebook/actions/runs/49195375185) |
| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |
| **pdf-flow-server** | 파이썬 `L1~L4` 테스트 피라미드 | **`93/93` 통과** | [`pytest-l1-l4.junit.xml`](./raw/pdf-flow-server/pytest-l1-l4.junit.xml) |
| **pdf-flow-server** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `88.55%` · 분기 `72.85%` · 종합 `85.38%`** | [`coverage.json`](./raw/pdf-flow-server/coverage.json) |
| **pdf-flow-server** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `86.07%`** (`105/122` 사멸) | [`mutation-preflight.json`](./raw/pdf-flow-server/mutation-preflight.json) |
| **pdf-flow-server** | 보안·인프라·비용 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`·비용 가드) | 위반/유출/취약 `0건` · `Trivy` 통과 `210`건 · `Terraform` `4`건 · `K8s` `10`건 · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/pdf-flow-server/trivy-config.json) · [`terraform-test.jsonl`](./raw/pdf-flow-server/terraform-test.jsonl) · [`cost-guardrails.json`](./raw/pdf-flow-server/cost-guardrails.json) |
| **pdf-flow-server** | 프론트엔드 테스트 (`Vitest`) | **`11/11` 통과** (`6` 스위트) | [`frontend-vitest.json`](./raw/pdf-flow-server/frontend-vitest.json) |
| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`PASS` (`5/5`)** · `gitleaks` `0`건 · `source-header` `exit 0` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |
| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`119,948` bytes) · 릴리스 `v2.0.4` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.4](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) |
| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`39`종** · 프롬프트 **`5,184`건** · 근거 자료(`settlebook` 공식문서 `64`건/OSS `38`종 · `pdf-flow-server` 도서 `44`권/공식문서 `35`건/OSS `34`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |

---

## 2. `pdf-flow-server` 원시 리포트

> 판정: **`12/12` PASS** · 기준 커밋: `0638fb927e` · 원본 저장소 리포트: [coralstay/pdf-flow-server/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reports/VERIFICATION_REPORT.md)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **L1~L4 테스트 피라미드 (단위·ArchUnit·슬라이스·계약)** | `PASS` | 93/93 통과 (14.535s) | [`pytest-l1-l4.junit.xml`](./raw/pdf-flow-server/pytest-l1-l4.junit.xml) | `a7e685d86b245fbf...` |
| **L9 줄·분기 커버리지 (coverage.py)** | `PASS` | 줄 88.55% · 분기 72.85% · 종합 85.38% | [`coverage.json`](./raw/pdf-flow-server/coverage.json) | `45d8bea840db3d78...` |
| **L8 AST 변이 테스트 (코어 3종: preflight·portable_markdown·text_normalization)** | `PASS` | 변이 점수 86.07% (105/122 사멸) | [`mutation-preflight.json`](./raw/pdf-flow-server/mutation-preflight.json) | `c3caa23f382877e4...` |
| **정적 분석 · 보안 규칙 (Ruff + Bandit S)** | `PASS` | 위반 0건 (보안 S 0건) | [`ruff.json`](./raw/pdf-flow-server/ruff.json) | `37517e5f3dc66819...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/pdf-flow-server/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Dockerfile 설정 보안 감사 (Trivy config)** | `PASS` | 통과 210건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/pdf-flow-server/trivy-config.json) | `290113448bc093d4...` |
| **Kubernetes 매니페스트 스키마 검증 (kubeconform)** | `PASS` | 유효 10건 · 오류 0건 | [`kubeconform.json`](./raw/pdf-flow-server/kubeconform.json) | `410d770e880043cd...` |
| **GCP Terraform 오프라인 단위 테스트 (terraform test)** | `PASS` | 통과 4건 (실패 0) | [`terraform-test.jsonl`](./raw/pdf-flow-server/terraform-test.jsonl) | `0f519bd78eed9e47...` |
| **오프라인 $10 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/pdf-flow-server/cost-guardrails.json) | `ee23a3f5805638df...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/pdf-flow-server/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/pdf-flow-server/source-header.json) | `0765c95806b10add...` |
| **프론트엔드 단위·슬라이스 테스트 (Vitest)** | `PASS` | 11/11 통과 (6 스위트) | [`frontend-vitest.json`](./raw/pdf-flow-server/frontend-vitest.json) | `3cdee6e84b89ccef...` |

---

## 3. `settlebook` 원시 리포트

> 판정: **`11/11` PASS** · 기준 커밋: `ed3a9d48e0` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 287/287 통과 (45 스위트, ArchUnit 23/16, 149.13s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `c0668e81a77a3802...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 91.73% (5637/6145) · 분기 73.75% (1767/2396) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `5c2dd0c8d44fe130...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 84.2% (325/386 사멸, 미커버 13) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `bd94009dadd24aa4...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 169/169 통과 (62 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `c33cebffa6f6d6f2...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 303건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `06f7c3784af032d3...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `af079bdf1f64a33a...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`45개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `ArchitectureBoundaryTest` | `23/23` | `4.77s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `16ce8ceb6f8438dd...` |
| `ConcurrencyAndReconciliationExperimentTest` | `7/7` | `21.364s` | [`TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml) | `a31440395e70862f...` |
| `ConcurrencyStressIntegrationTest` | `13/13` | `8.676s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `c82f1dd2869ae141...` |
| `DomainModelInvariantTest` | `9/9` | `0.026s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `c89e2fc7eed47a87...` |
| ` AuthResponse Complete 6-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `7/7` | `0.008s` | [`TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml) | `f69f89a9b1a535a5...` |
| ` Defensive Copy & Collection Immutability (Code Complete Data-Flow Integrity)` | `1/1` | `0.002s` | [`TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml) | `ff1c5f7ce3548649...` |
| ` IngestionOutcome Complete 12-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `13/13` | `0.013s` | [`TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml) | `1aed914844d3d8de...` |
| ` KeysetLedgerPage Complete 8-Row Boolean Decision Table (ISO/IEC/IEEE 29119-4)` | `8/8` | `0.062s` | [`TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml) | `c0dadd08d415ca99...` |
| ` Ledger & DailySettlement Boundary-Value and Balance Guards` | `19/19` | `0.024s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml) | `24d00bc09bf5b687...` |
| ` LoginRequest 3-Value Boundary-Value Analysis (ISO/IEC/IEEE 29119-4)` | `10/10` | `0.02s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml) | `3228ba71f10d6845...` |
| ` Lombok Builder, With, Security Redaction, and UtilityClass Guards` | `4/4` | `0.013s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml) | `1842d7110cc8e88d...` |
| ` Null-Safety Guard Coverage Across All 26 DTOs (Code Complete Bad-Data Class)` | `42/42` | `0.089s` | [`TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml) | `8c3e19d263db09ee...` |
| `0 <-> Java Record 1:1 Schema Mapping` | `1/1` | `0.016s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml) | `f00833f89ec58dfc...` |
| ` Store, Voucher, Reconciliation, CircuitBreaker, and RuleSnapshot Guards` | `23/23` | `0.031s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml) | `13bc8b8461cc3131...` |
| `ExperimentLabIntegrationTest` | `3/3` | `8.346s` | [`TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml) | `434445319eb86575...` |
| ` 리포트·대사 기간 상한, 대사 오버플로 및 ErpClientProperties 설정 보정` | `4/4` | `0.02s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml) | `4e790d7fabf1e49b...` |
| ` 정산 규칙 계정과목 무결성 (32자 길이·중복·시스템 예약 코드 차단)` | `2/2` | `0.624s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml) | `d840c5c6ced88437...` |
| ` 웹훅 정규화·수집 경계 (64비트 정수 절삭, 극단 시각, 길이, 빈 본문)` | `4/4` | `0.292s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml) | `5f66da651f17ad35...` |
| `FeatureFlagServiceTest` | `2/2` | `0.075s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `aa26391bec2fba9d...` |
| `LockLabIntegrationTest` | `1/1` | `8.77s` | [`TEST-com.settlebook.api.LockLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.LockLabIntegrationTest.xml) | `24716105f93e22bc...` |
| `M1FoundationIntegrationTest` | `3/3` | `5.89s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `cb8e4b094e27193f...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `5.894s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `981eed7e8ccc3e2c...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `7.821s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `00ba5009734c221f...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `6.172s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `2c9184e4965baa4e...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `31.25s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `b1f6caa8b8745f3a...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `12.042s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `ff93c8370dc8377b...` |
| `OpenApiContractSnapshotTest` | `2/2` | `0.381s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `ac6f46c8d0c99be2...` |
| `OpenFeatureOopTest` | `6/6` | `0.106s` | [`TEST-com.settlebook.api.OpenFeatureOopTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenFeatureOopTest.xml) | `23cd57b6e2a2bec9...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `8.446s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `9a57facf03f49b98...` |
| `SafeguardLiveVerificationIntegrationTest` | `3/3` | `6.126s` | [`TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml) | `f3e9b833ca933558...` |
| `ServerlessInlineOutboxListenerTest` | `3/3` | `0.14s` | [`TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml) | `49442b25ae102b4c...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.01s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `eb1872af9dfaed57...` |
| `WebMvcSliceTest` | `4/4` | `0.378s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `f63790042f1b69a2...` |
| `GlobalExceptionHandlerTest` | `2/2` | `0.001s` | [`TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml) | `25e97faf0685e36c...` |
| `ExperimentGrpcIntegrationTest` | `1/1` | `5.725s` | [`TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml) | `6738b4d375a47796...` |
| `MaintenanceRetentionWorkerTest` | `1/1` | `0.236s` | [`TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml) | `6ef7a00a81d86742...` |
| `OutboxAndSubscriberSafeguardTest` | `6/6` | `0.475s` | [`TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml) | `875359a1c002eb46...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.008s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `0688cd24c5bd01f8...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.01s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `9f4e86e3cd7a91b2...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `6bbf1671efefc693...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.138s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `ab13e667223f4a44...` |
| `VoucherDispatchSafeguardTest` | `4/4` | `0.242s` | [`TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml) | `a804dcb1617e6d81...` |
| `AccountingErpSimulatorTests` | `6/6` | `3.976s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `50dbeb79293c613a...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.362s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `4f1df0c97b4d935b...` |
| `ChaosControlStateTest` | `8/8` | `0.061s` | [`TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml) | `42b0fadce1b12361...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `27599.8ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **pdf-flow-server** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) |
