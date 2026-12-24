# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-24T07:09:56Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 매일 10:00 및 `downstream-metrics-updated` 이벤트(프로필 허브 `weekly-hub.yml`, 자동 병합) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`500/500` 통과** (`ArchUnit` **`43/43`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `92.95%` · 분기 `74.11%`** · **변이 `83.4%`** (`789/946` 사멸 · 미커버 `20`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`296/296` 통과** (`93` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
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

> 판정: **`11/11` PASS** · 기준 커밋: `beddb912f8` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 500/500 통과 (69 스위트, ArchUnit 43/43, 180.52s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `1e892905cb9b4270...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 92.95% (12454/13398) · 분기 74.11% (3892/5252) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `6ee5f4ad28c7714c...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 83.4% (789/946 사멸, 미커버 20) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `cb7d1a688bcc8358...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 296/296 통과 (93 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `2c2fb502da0c43a2...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 303건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `1d31e8444e0f8d49...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `af079bdf1f64a33a...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`69개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `AccountingPeriodAndExternalReconIntegrationTest` | `1/1` | `19.157s` | [`TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml) | `3024b775fb644a3c...` |
| `AcquisitionAttributionIntegrationTest` | `1/1` | `5.753s` | [`TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml) | `ad9c553a3debb3dd...` |
| `AdminConsoleAndSecretRotationIntegrationTest` | `2/2` | `1.384s` | [`TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml) | `a4c2302a0f25eb11...` |
| `ArchitectureBoundaryTest` | `43/43` | `4.684s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `71ac50231abcbe77...` |
| `ComplianceHardeningIntegrationTest` | `3/3` | `3.865s` | [`TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml) | `d014eb0f3911cb96...` |
| `ConcurrencyAndReconciliationExperimentTest` | `7/7` | `7.89s` | [`TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml) | `923f95440a4e02ca...` |
| `ConcurrencyLabIntegrationTest` | `1/1` | `6.393s` | [`TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml) | `7acea0c8fe75dc1f...` |
| `ConcurrencyStressIntegrationTest` | `13/13` | `7.058s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `0ab23419f3777759...` |
| `DailyBatchVoucherAndYogiyoIntegrationTest` | `2/2` | `5.325s` | [`TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml) | `e6a63c716e848652...` |
| `DomainModelInvariantTest` | `9/9` | `0.037s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `451427b127a6a0cd...` |
| ` AuthResponse Complete 6-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `7/7` | `0.006s` | [`TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml) | `d672c03bc8a2b287...` |
| ` Defensive Copy & Collection Immutability (Code Complete Data-Flow Integrity)` | `1/1` | `0.001s` | [`TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml) | `27cbe0e70bbd4d07...` |
| ` IngestionOutcome Complete 12-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `17/17` | `0.009s` | [`TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml) | `da0fec7367553b54...` |
| ` KeysetLedgerPage Complete 8-Row Boolean Decision Table (ISO/IEC/IEEE 29119-4)` | `8/8` | `0.045s` | [`TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml) | `9dfaf397294e536d...` |
| ` Ledger & DailySettlement Boundary-Value and Balance Guards` | `19/19` | `0.012s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml) | `791a838bdb18b8f1...` |
| ` LoginRequest 3-Value Boundary-Value Analysis (ISO/IEC/IEEE 29119-4)` | `10/10` | `0.005s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml) | `f6dcb483c70282bb...` |
| ` Lombok Builder, With, Security Redaction, and UtilityClass Guards` | `4/4` | `0.009s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml) | `2255153aee867369...` |
| ` Null-Safety Guard Coverage Across All 26 DTOs (Code Complete Bad-Data Class)` | `115/115` | `0.123s` | [`TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml) | `d50a06a67e6ad5c4...` |
| `0 <-> Java Record 1:1 Schema Mapping` | `1/1` | `0.022s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml) | `bb5ad7ccef7a8dd3...` |
| ` Store, Voucher, Reconciliation, CircuitBreaker, and RuleSnapshot Guards` | `23/23` | `0.023s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml) | `4ea3f085867f8cd3...` |
| `ExperimentLabIntegrationTest` | `3/3` | `6.95s` | [`TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml) | `3c1ff9090eefdb92...` |
| ` 리포트·대사 기간 상한, 대사 오버플로 및 ErpClientProperties 설정 보정` | `4/4` | `0.02s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml) | `35f0aba690635afa...` |
| ` 정산 규칙 계정과목 무결성 (32자 길이·중복·시스템 예약 코드 차단)` | `2/2` | `0.613s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml) | `4cf7c56f65ad4d05...` |
| ` 웹훅 정규화·수집 경계 (64비트 정수 절삭, 극단 시각, 길이, 빈 본문)` | `4/4` | `0.036s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml) | `f4ac3f0b1152ffa6...` |
| `FeatureFlagServiceTest` | `2/2` | `0.072s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `849fe3c196a535da...` |
| `M1FoundationIntegrationTest` | `3/3` | `7.081s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `8586896b1b0b53fb...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `0.823s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `eff1ef821410de41...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `7.544s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `10928020673ebf72...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `5.453s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `270f6ce165b1c7de...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `10.648s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `9c228aa5cfde2f09...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `14.17s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `ae310296b403366a...` |
| `ModularMonolithDomainEventTest` | `2/2` | `6.668s` | [`TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml) | `327376b799a3d681...` |
| `OpenApiContractSnapshotTest` | `2/2` | `1.006s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `90747f3b4c265fac...` |
| `OpenFeatureOopTest` | `6/6` | `0.107s` | [`TEST-com.settlebook.api.OpenFeatureOopTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenFeatureOopTest.xml) | `b816eebce8087c7c...` |
| `OrderSearchPartialRefundAndCsvIntegrationTest` | `1/1` | `6.193s` | [`TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml) | `dfa9f9446c346e73...` |
| `P0AndP1HardeningIntegrationTest` | `6/6` | `6.872s` | [`TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml) | `a3fa54b5f215ca3d...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `7.056s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `1450bd3c3c6eb24f...` |
| `SafeguardLiveVerificationIntegrationTest` | `3/3` | `6.579s` | [`TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml) | `41e1965306cbb9eb...` |
| `ServerlessInlineOutboxListenerTest` | `3/3` | `0.17s` | [`TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml) | `3f0ff735cf31ab93...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.013s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `f1f7876cd2dcd907...` |
| `SettlementIntegrityRegressionTest` | `8/8` | `6.381s` | [`TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml) | `d5a0b1e1c9c3b6ba...` |
| `Slice1And2ConcurrencyStressIntegrationTest` | `2/2` | `5.765s` | [`TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml) | `42e06a4ba867acdf...` |
| `TenantUiProfileIntegrationTest` | `1/1` | `0.605s` | [`TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml) | `ea608c4173b74734...` |
| `UxAnalyticsIntegrationTest` | `3/3` | `2.112s` | [`TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml) | `679fd3871f26fdd4...` |
| `WebMvcSliceTest` | `4/4` | `0.788s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `4e4276d7f59a8a30...` |
| `AccountingPeriodDualApprovalTest` | `1/1` | `0.861s` | [`TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml) | `2ff3f3846fc93585...` |
| `AdminSecretMaskerPropertyTest` | `13/13` | `0.06s` | [`TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml) | `25b66a80da4643ee...` |
| `AbExperimentStatisticsTest` | `4/4` | `0.015s` | [`TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml) | `5f671ef3324917b0...` |
| `SecurityAuditAnomalyAnalyzerTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml) | `78b8d36663ef67db...` |
| `GlobalExceptionHandlerTest` | `2/2` | `0.0s` | [`TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml) | `4b7374ad4f5a32c2...` |
| `ExperimentGrpcIntegrationTest` | `1/1` | `6.111s` | [`TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml) | `b360158f0ad436fb...` |
| `YogiyoSimNormalizerPropertyAndUnitTest` | `12/12` | `0.037s` | [`TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml) | `4260d66978b07f93...` |
| `MaintenanceRetentionWorkerTest` | `3/3` | `0.439s` | [`TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml) | `d7dca98f38768830...` |
| `PartialRefundCalculatorTest` | `5/5` | `0.003s` | [`TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml) | `cb037caed3fa095f...` |
| `OutboxAndSubscriberSafeguardTest` | `7/7` | `0.473s` | [`TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml) | `3a01b617b27b637c...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.01s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `da306c305cdcf959...` |
| `CsvExportFormatterPropertyTest` | `11/11` | `0.03s` | [`TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml) | `4022a0aec80dd978...` |
| `ExternalReconciliationEvaluatorUnitTest` | `4/4` | `0.002s` | [`TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml) | `131f9cc125c1f661...` |
| `JwtKeyConfigTest` | `2/2` | `0.534s` | [`TEST-com.settlebook.api.security.JwtKeyConfigTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.JwtKeyConfigTest.xml) | `1ff7e205bced27d3...` |
| `RateLimitFilterTest` | `3/3` | `0.005s` | [`TEST-com.settlebook.api.security.RateLimitFilterTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.RateLimitFilterTest.xml) | `439213828fb92f11...` |
| `TotpAuthenticatorTest` | `19/19` | `0.012s` | [`TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml) | `03984658f84ab066...` |
| `WebhookSecretCipherTest` | `2/2` | `0.009s` | [`TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml) | `f68e7d96d09a9e55...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.005s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `80461a4076e58541...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `a81cf01e767c68f3...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.118s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `f212fae988f2b37f...` |
| `VoucherDispatchSafeguardTest` | `4/4` | `0.419s` | [`TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml) | `7c1165c06c6b3f06...` |
| `AccountingErpSimulatorTests` | `8/8` | `5.014s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `2a6eac36680f298a...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.761s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `420d9dddd2cda8aa...` |
| `ChaosControlStateTest` | `8/8` | `0.075s` | [`TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml) | `0628a135b35b92e0...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (5/5) | 4/4 정상 · `TLSv1.3` 64일 남음 · `17902.5ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **pdf-flow-server** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) |
