# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-26T07:03:24Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 매일 10:00 및 `downstream-metrics-updated` 이벤트(프로필 허브 `weekly-hub.yml`, 자동 병합) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`523/523` 통과** (`ArchUnit` **`49/49`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `92.8%` · 분기 `73.98%`** · **변이 `83.72%`** (`792/946` 사멸 · 미커버 `20`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`307/307` 통과** (`95` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
| **settlebook** | 보안·인프라·비용 (`gitleaks`·`Trivy`·`Terraform`·`Helm`·비용 가드) | `gitleaks` **`0`건** · `Trivy` 통과 **`303`건**(`HIGH/CRITICAL 0`) · `Helm` **`3/3`** · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`helm-lint.json`](./raw/settlebook/helm-lint.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) · [Security](https://github.com/coralstay/settlebook/actions/runs/49195375185) |
| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |
| **pdf-flow-server** | 파이썬 `L1~L4` 테스트 피라미드 | **`93/93` 통과** | [`pytest-l1-l4.junit.xml`](./raw/pdf-flow-server/pytest-l1-l4.junit.xml) |
| **pdf-flow-server** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `88.55%` · 분기 `72.85%` · 종합 `85.38%`** | [`coverage.json`](./raw/pdf-flow-server/coverage.json) |
| **pdf-flow-server** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `86.07%`** (`105/122` 사멸) | [`mutation-preflight.json`](./raw/pdf-flow-server/mutation-preflight.json) |
| **pdf-flow-server** | 보안·인프라·비용 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`·비용 가드) | 위반/유출/취약 `0건` · `Trivy` 통과 `210`건 · `Terraform` `4`건 · `K8s` `10`건 · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/pdf-flow-server/trivy-config.json) · [`terraform-test.jsonl`](./raw/pdf-flow-server/terraform-test.jsonl) · [`cost-guardrails.json`](./raw/pdf-flow-server/cost-guardrails.json) |
| **pdf-flow-server** | 프론트엔드 테스트 (`Vitest`) | **`11/11` 통과** (`6` 스위트) | [`frontend-vitest.json`](./raw/pdf-flow-server/frontend-vitest.json) |
| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`PASS` (`5/5`)** · `gitleaks` `0`건 · `source-header` `exit 0` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |
| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`120,180` bytes) · 릴리스 `v2.0.4` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.4](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) |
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

> 판정: **`11/11` PASS** · 기준 커밋: `c61dda574a` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 523/523 통과 (71 스위트, ArchUnit 49/49, 216.32s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `4034b31681083776...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 92.8% (13154/14174) · 분기 73.98% (4061/5489) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `d4fca98bb2da5cf0...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 83.72% (792/946 사멸, 미커버 20) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `1a1539058da3c5c3...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 307/307 통과 (95 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `ff6b0b3ae19b7eb6...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 303건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `161f03590c876c0b...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `af079bdf1f64a33a...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`71개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `AccountingPeriodAndExternalReconIntegrationTest` | `1/1` | `24.374s` | [`TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml) | `95209a718045e1ad...` |
| `AcquisitionAttributionIntegrationTest` | `1/1` | `7.184s` | [`TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml) | `f9dd8c52a6360734...` |
| `AdminConsoleAndSecretRotationIntegrationTest` | `2/2` | `1.45s` | [`TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml) | `3c02a40e9efbed5a...` |
| `ArchitectureBoundaryTest` | `49/49` | `23.533s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `018a76ab63d3b6a0...` |
| `CachingStrategyIntegrationTest` | `5/5` | `3.789s` | [`TEST-com.settlebook.api.CachingStrategyIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.CachingStrategyIntegrationTest.xml) | `33d41a908f8b24f0...` |
| `ComplianceHardeningIntegrationTest` | `3/3` | `3.856s` | [`TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml) | `de461fbb5ff18f8a...` |
| `ConcurrencyAndReconciliationExperimentTest` | `7/7` | `8.479s` | [`TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml) | `a5adcd4a8511a95d...` |
| `ConcurrencyLabIntegrationTest` | `1/1` | `7.413s` | [`TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml) | `78565bbc61b8668c...` |
| `ConcurrencyStressIntegrationTest` | `13/13` | `11.078s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `3de0c9d3dadb6170...` |
| `DailyBatchVoucherAndYogiyoIntegrationTest` | `2/2` | `6.147s` | [`TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml) | `380d2a435452ea3f...` |
| `DomainModelInvariantTest` | `9/9` | `0.025s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `5be29057517a19ed...` |
| ` AuthResponse Complete 6-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `7/7` | `0.006s` | [`TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml) | `9bb4e60a5399c692...` |
| ` Defensive Copy & Collection Immutability (Code Complete Data-Flow Integrity)` | `1/1` | `0.001s` | [`TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml) | `4574142a9c091a2d...` |
| ` IngestionOutcome Complete 12-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `17/17` | `0.016s` | [`TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml) | `f461e797598b926e...` |
| ` KeysetLedgerPage Complete 8-Row Boolean Decision Table (ISO/IEC/IEEE 29119-4)` | `8/8` | `0.069s` | [`TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml) | `8551501438994bcd...` |
| ` Ledger & DailySettlement Boundary-Value and Balance Guards` | `19/19` | `0.062s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml) | `1d790cadf526e3f6...` |
| ` LoginRequest 3-Value Boundary-Value Analysis (ISO/IEC/IEEE 29119-4)` | `10/10` | `0.009s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml) | `2df0a29bc91bfce4...` |
| ` Lombok Builder, With, Security Redaction, and UtilityClass Guards` | `4/4` | `0.01s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml) | `6e554155add80971...` |
| ` Null-Safety Guard Coverage Across All 26 DTOs (Code Complete Bad-Data Class)` | `122/122` | `0.177s` | [`TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml) | `582746d7aec301b5...` |
| `0 <-> Java Record 1:1 Schema Mapping` | `1/1` | `0.023s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml) | `7d7cec8383e05aa1...` |
| ` Store, Voucher, Reconciliation, CircuitBreaker, and RuleSnapshot Guards` | `23/23` | `0.037s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml) | `c212a0efaf26cb1c...` |
| `ExperimentLabIntegrationTest` | `3/3` | `8.488s` | [`TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml) | `0b069cf83e721d45...` |
| ` 리포트·대사 기간 상한, 대사 오버플로 및 ErpClientProperties 설정 보정` | `4/4` | `0.017s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml) | `339625f1a0dba460...` |
| ` 정산 규칙 계정과목 무결성 (32자 길이·중복·시스템 예약 코드 차단)` | `2/2` | `0.62s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml) | `57a4a61d3d51a748...` |
| ` 웹훅 정규화·수집 경계 (64비트 정수 절삭, 극단 시각, 길이, 빈 본문)` | `4/4` | `0.032s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml) | `5809faf79dc19788...` |
| `FeatureFlagServiceTest` | `2/2` | `0.061s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `8c45e2975bdf7d75...` |
| `M1FoundationIntegrationTest` | `3/3` | `7.134s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `bc3cbcfcebcc8e3d...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `0.789s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `55301ab58cde4533...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `7.885s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `e07689bc3cdaeff5...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `6.07s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `bf9e243c6a81377e...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `10.484s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `0970e3a21bb3916e...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `12.723s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `2aaf787f5ddc7df8...` |
| `ModularMonolithDomainEventTest` | `2/2` | `6.69s` | [`TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml) | `32e99133cb90f2ce...` |
| `OpenApiContractSnapshotTest` | `2/2` | `0.638s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `a0343f5d53337c34...` |
| `OpenFeatureOopTest` | `6/6` | `0.078s` | [`TEST-com.settlebook.api.OpenFeatureOopTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenFeatureOopTest.xml) | `fc9f8252b5abd7ab...` |
| `OrderSearchPartialRefundAndCsvIntegrationTest` | `1/1` | `6.371s` | [`TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml) | `5d34db9d3258fe05...` |
| `P0AndP1HardeningIntegrationTest` | `6/6` | `8.307s` | [`TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml) | `ae0dd0b5c19c1458...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `6.712s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `fc05bc77f4aa3b4f...` |
| `SafeguardLiveVerificationIntegrationTest` | `3/3` | `5.849s` | [`TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml) | `42237f993f9ae2cf...` |
| `ServerlessInlineOutboxListenerTest` | `3/3` | `0.16s` | [`TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml) | `68beced18e282a68...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.009s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `43e8dd163b942e28...` |
| `SettlementIntegrityRegressionTest` | `8/8` | `5.813s` | [`TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml) | `01e7c4c4fd2fbedf...` |
| `Slice1And2ConcurrencyStressIntegrationTest` | `2/2` | `6.691s` | [`TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml) | `245b36de2add4d71...` |
| `TenantUiProfileIntegrationTest` | `1/1` | `0.728s` | [`TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml) | `14ee270c069bd860...` |
| `UxAnalyticsIntegrationTest` | `3/3` | `1.95s` | [`TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml) | `b1553587bd16c2cb...` |
| `WebMvcSliceTest` | `4/4` | `0.5s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `50da161ad9fe294f...` |
| `AccountingPeriodDualApprovalTest` | `1/1` | `0.692s` | [`TEST-com.settlebook.api.accounting.application.AccountingPeriodDualApprovalTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.accounting.application.AccountingPeriodDualApprovalTest.xml) | `c7fc0d843e1559e1...` |
| `AdminSecretMaskerPropertyTest` | `13/13` | `0.062s` | [`TEST-com.settlebook.api.admin.application.AdminSecretMaskerPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.admin.application.AdminSecretMaskerPropertyTest.xml) | `6c5ea25baa13d46a...` |
| `AbExperimentStatisticsTest` | `4/4` | `0.013s` | [`TEST-com.settlebook.api.analytics.application.AbExperimentStatisticsTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.analytics.application.AbExperimentStatisticsTest.xml) | `2237917687a89e47...` |
| `SecurityAuditAnomalyAnalyzerTest` | `3/3` | `0.001s` | [`TEST-com.settlebook.api.audit.application.SecurityAuditAnomalyAnalyzerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.audit.application.SecurityAuditAnomalyAnalyzerTest.xml) | `92681e7b807841a2...` |
| `CacheKeyPolicyTest` | `5/5` | `0.04s` | [`TEST-com.settlebook.api.caching.domain.CacheKeyPolicyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.caching.domain.CacheKeyPolicyTest.xml) | `2c0e3d5955489b9b...` |
| `GlobalExceptionHandlerTest` | `2/2` | `0.002s` | [`TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml) | `7e9f4c930a34d532...` |
| `ExperimentGrpcIntegrationTest` | `1/1` | `7.974s` | [`TEST-com.settlebook.api.experiment.infra.grpc.ExperimentGrpcIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.experiment.infra.grpc.ExperimentGrpcIntegrationTest.xml) | `65fc0571eb11d2d3...` |
| `YogiyoSimNormalizerPropertyAndUnitTest` | `12/12` | `0.026s` | [`TEST-com.settlebook.api.ingestion.infra.YogiyoSimNormalizerPropertyAndUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ingestion.infra.YogiyoSimNormalizerPropertyAndUnitTest.xml) | `c172b086cba66260...` |
| `MaintenanceRetentionWorkerTest` | `3/3` | `0.452s` | [`TEST-com.settlebook.api.maintenance.application.MaintenanceRetentionWorkerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.maintenance.application.MaintenanceRetentionWorkerTest.xml) | `989e6b6fb755c049...` |
| `PartialRefundCalculatorTest` | `5/5` | `0.002s` | [`TEST-com.settlebook.api.order.domain.PartialRefundCalculatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.order.domain.PartialRefundCalculatorTest.xml) | `8a51d60ecc4d85ab...` |
| `OutboxAndSubscriberSafeguardTest` | `7/7` | `0.635s` | [`TEST-com.settlebook.api.outbox.application.OutboxAndSubscriberSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.application.OutboxAndSubscriberSafeguardTest.xml) | `1be9320e7a692cd9...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.011s` | [`TEST-com.settlebook.api.outbox.application.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.application.PubSubVoucherSubscriberTest.xml) | `e1f6369a57d16a6b...` |
| `CsvExportFormatterPropertyTest` | `11/11` | `0.028s` | [`TEST-com.settlebook.api.reconciliation.application.CsvExportFormatterPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.application.CsvExportFormatterPropertyTest.xml) | `9863d28cb33b9196...` |
| `ExternalReconciliationEvaluatorUnitTest` | `4/4` | `0.007s` | [`TEST-com.settlebook.api.reconciliation.application.ExternalReconciliationEvaluatorUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.application.ExternalReconciliationEvaluatorUnitTest.xml) | `877ea5ff5469305e...` |
| `WebhookSecretCipherTest` | `2/2` | `0.023s` | [`TEST-com.settlebook.api.security.application.WebhookSecretCipherTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.application.WebhookSecretCipherTest.xml) | `29352366a4ca9c21...` |
| `JwtKeyConfigTest` | `2/2` | `0.528s` | [`TEST-com.settlebook.api.security.infra.config.JwtKeyConfigTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.infra.config.JwtKeyConfigTest.xml) | `2323bef2bab7e7b4...` |
| `TotpAuthenticatorTest` | `19/19` | `0.018s` | [`TEST-com.settlebook.api.security.infra.crypto.TotpAuthenticatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.infra.crypto.TotpAuthenticatorTest.xml) | `d670e81c71ad383f...` |
| `RateLimitFilterTest` | `3/3` | `0.005s` | [`TEST-com.settlebook.api.security.infra.filter.RateLimitFilterTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.infra.filter.RateLimitFilterTest.xml) | `fcab923281fd27a0...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.005s` | [`TEST-com.settlebook.api.settlement.domain.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.domain.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `2fe5626de984f8bc...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.settlement.domain.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.domain.engine.SettlementCalculationEngineTest.xml) | `948dc6f3c68b09a4...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.063s` | [`TEST-com.settlebook.api.settlement.domain.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.domain.engine.SettlementPropertyBasedTest.xml) | `22144075c8c17209...` |
| `VoucherDispatchSafeguardTest` | `4/4` | `0.438s` | [`TEST-com.settlebook.api.voucher.application.VoucherDispatchSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.voucher.application.VoucherDispatchSafeguardTest.xml) | `3a0fab44d602b841...` |
| `AccountingErpSimulatorTests` | `8/8` | `2.519s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `2fcd5939ad095f58...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.203s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `197f14662d2f44bb...` |
| `ChaosControlStateTest` | `8/8` | `0.029s` | [`TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml) | `d765960a3713170d...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (5/5) | 4/4 정상 · `TLSv1.3` 64일 남음 · `17902.5ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **pdf-flow-server** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) |
