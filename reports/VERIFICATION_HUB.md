# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-23T07:56:03Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 매일 10:00 및 `downstream-metrics-updated` 이벤트(프로필 허브 `weekly-hub.yml`, 자동 병합) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`500/500` 통과** (`ArchUnit` **`43/43`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `92.15%` · 분기 `72.48%`** · **변이 `84.39%`** (`838/993` 사멸 · 미커버 `21`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`294/294` 통과** (`93` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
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

> 판정: **`11/11` PASS** · 기준 커밋: `a91d27b9c7` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 500/500 통과 (69 스위트, ArchUnit 43/43, 172.99s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `244faabad192c2be...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 92.15% (12170/13207) · 분기 72.48% (4161/5741) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `7d8a018d8c573d94...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 84.39% (838/993 사멸, 미커버 21) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `f1a66d87f0d6eaa5...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 294/294 통과 (93 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `c07814f04acf53d5...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 303건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `b159c2acd2c56197...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `af079bdf1f64a33a...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`69개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `AccountingPeriodAndExternalReconIntegrationTest` | `1/1` | `18.862s` | [`TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml) | `e86643eb23cd6ab3...` |
| `AcquisitionAttributionIntegrationTest` | `1/1` | `6.12s` | [`TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml) | `5034862e48af248e...` |
| `AdminConsoleAndSecretRotationIntegrationTest` | `2/2` | `1.313s` | [`TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml) | `b6153796efb3be6f...` |
| `ArchitectureBoundaryTest` | `43/43` | `5.338s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `4bf909af0bf1aa4b...` |
| `ComplianceHardeningIntegrationTest` | `3/3` | `3.668s` | [`TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml) | `89ccfab9ebc3696c...` |
| `ConcurrencyAndReconciliationExperimentTest` | `7/7` | `7.308s` | [`TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml) | `60a0a4d63f27592f...` |
| `ConcurrencyLabIntegrationTest` | `1/1` | `5.777s` | [`TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml) | `5895b5ab9965fc8a...` |
| `ConcurrencyStressIntegrationTest` | `13/13` | `6.923s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `16ccd03c03e33d83...` |
| `DailyBatchVoucherAndYogiyoIntegrationTest` | `2/2` | `5.432s` | [`TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml) | `68ff5ad42dba6f3f...` |
| `DomainModelInvariantTest` | `9/9` | `0.022s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `e7216800e8e46e99...` |
| ` AuthResponse Complete 6-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `7/7` | `0.004s` | [`TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml) | `edee1c277e0b3fa1...` |
| ` Defensive Copy & Collection Immutability (Code Complete Data-Flow Integrity)` | `1/1` | `0.001s` | [`TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml) | `5a8210d23aedd12c...` |
| ` IngestionOutcome Complete 12-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `17/17` | `0.012s` | [`TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml) | `d858d1c4b73762b3...` |
| ` KeysetLedgerPage Complete 8-Row Boolean Decision Table (ISO/IEC/IEEE 29119-4)` | `8/8` | `0.063s` | [`TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml) | `8f8c5cff419706cb...` |
| ` Ledger & DailySettlement Boundary-Value and Balance Guards` | `19/19` | `0.013s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml) | `fb37fc9346c6713d...` |
| ` LoginRequest 3-Value Boundary-Value Analysis (ISO/IEC/IEEE 29119-4)` | `10/10` | `0.006s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml) | `52de251d561b0d98...` |
| ` Lombok Builder, With, Security Redaction, and UtilityClass Guards` | `4/4` | `0.011s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml) | `ee2429c14f762323...` |
| ` Null-Safety Guard Coverage Across All 26 DTOs (Code Complete Bad-Data Class)` | `115/115` | `0.173s` | [`TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml) | `ebf16d1736def2ad...` |
| `0 <-> Java Record 1:1 Schema Mapping` | `1/1` | `0.028s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml) | `6bb1dcaded5ac6c0...` |
| ` Store, Voucher, Reconciliation, CircuitBreaker, and RuleSnapshot Guards` | `23/23` | `0.023s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml) | `c05f4682da9ab008...` |
| `ExperimentLabIntegrationTest` | `3/3` | `7.043s` | [`TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml) | `a120eddebd714e16...` |
| ` 리포트·대사 기간 상한, 대사 오버플로 및 ErpClientProperties 설정 보정` | `4/4` | `0.011s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml) | `dfaadd69197e85a1...` |
| ` 정산 규칙 계정과목 무결성 (32자 길이·중복·시스템 예약 코드 차단)` | `2/2` | `0.5s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml) | `f1adbdd7c9324e22...` |
| ` 웹훅 정규화·수집 경계 (64비트 정수 절삭, 극단 시각, 길이, 빈 본문)` | `4/4` | `0.126s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml) | `e0a22729f49b55fc...` |
| `FeatureFlagServiceTest` | `2/2` | `0.061s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `dc7fd30629e39617...` |
| `M1FoundationIntegrationTest` | `3/3` | `6.502s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `feec3767ec4a027b...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `0.745s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `414dce668b2b6765...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `8.832s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `e9e97e05ba8f14bf...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `6.951s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `bc64ac8af10e16d6...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `10.515s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `a874bbd66191fb74...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `11.889s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `70090b41a0de75e5...` |
| `ModularMonolithDomainEventTest` | `2/2` | `6.626s` | [`TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml) | `d65f24b9f2cc3361...` |
| `OpenApiContractSnapshotTest` | `2/2` | `0.535s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `4a3a91093060542f...` |
| `OpenFeatureOopTest` | `6/6` | `0.093s` | [`TEST-com.settlebook.api.OpenFeatureOopTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenFeatureOopTest.xml) | `f0668e29197e54b0...` |
| `OrderSearchPartialRefundAndCsvIntegrationTest` | `1/1` | `5.279s` | [`TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml) | `271aa77e5f9f498c...` |
| `P0AndP1HardeningIntegrationTest` | `6/6` | `6.592s` | [`TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml) | `d6eafc578f20ad90...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `7.338s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `cd73579602d7d69e...` |
| `SafeguardLiveVerificationIntegrationTest` | `3/3` | `6.766s` | [`TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml) | `4bd016a1af281d71...` |
| `ServerlessInlineOutboxListenerTest` | `3/3` | `0.283s` | [`TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml) | `75f90fb20392d624...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.03s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `5f32bcc28d6280e4...` |
| `SettlementIntegrityRegressionTest` | `8/8` | `6.232s` | [`TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml) | `8cb52220ffaeba9e...` |
| `Slice1And2ConcurrencyStressIntegrationTest` | `2/2` | `5.181s` | [`TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml) | `bf7898350637a07f...` |
| `TenantUiProfileIntegrationTest` | `1/1` | `0.563s` | [`TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml) | `013ac681f56238df...` |
| `UxAnalyticsIntegrationTest` | `3/3` | `1.973s` | [`TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml) | `ce32897ec1c0d240...` |
| `WebMvcSliceTest` | `4/4` | `0.495s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `e8f421f5c61a882a...` |
| `AccountingPeriodDualApprovalTest` | `1/1` | `0.588s` | [`TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml) | `f2c3e3bc884e74f6...` |
| `AdminSecretMaskerPropertyTest` | `13/13` | `0.056s` | [`TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml) | `7718673e5bb986ac...` |
| `AbExperimentStatisticsTest` | `4/4` | `0.011s` | [`TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml) | `facba0c3f301fd97...` |
| `SecurityAuditAnomalyAnalyzerTest` | `3/3` | `0.003s` | [`TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml) | `ae634babaa9332f9...` |
| `GlobalExceptionHandlerTest` | `2/2` | `0.0s` | [`TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml) | `579029c7a161a958...` |
| `ExperimentGrpcIntegrationTest` | `1/1` | `5.872s` | [`TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml) | `1b2b14ff4d5414d6...` |
| `YogiyoSimNormalizerPropertyAndUnitTest` | `12/12` | `0.017s` | [`TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml) | `a6b7905612246e97...` |
| `MaintenanceRetentionWorkerTest` | `3/3` | `0.332s` | [`TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml) | `bcd5d0c13d6e6e0d...` |
| `PartialRefundCalculatorTest` | `5/5` | `0.002s` | [`TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml) | `54c0634c02e095c0...` |
| `OutboxAndSubscriberSafeguardTest` | `7/7` | `0.387s` | [`TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml) | `66953ee49dd46259...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.009s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `e9d950d992308c11...` |
| `CsvExportFormatterPropertyTest` | `11/11` | `0.011s` | [`TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml) | `263b098fb43f6e29...` |
| `ExternalReconciliationEvaluatorUnitTest` | `4/4` | `0.003s` | [`TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml) | `bd418588d47b6043...` |
| `JwtKeyConfigTest` | `2/2` | `0.51s` | [`TEST-com.settlebook.api.security.JwtKeyConfigTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.JwtKeyConfigTest.xml) | `2ac3f64dcc35d369...` |
| `RateLimitFilterTest` | `3/3` | `0.007s` | [`TEST-com.settlebook.api.security.RateLimitFilterTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.RateLimitFilterTest.xml) | `6efa6ea3eefbb64a...` |
| `TotpAuthenticatorTest` | `19/19` | `0.012s` | [`TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml) | `c7f705c98da79916...` |
| `WebhookSecretCipherTest` | `2/2` | `0.009s` | [`TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml) | `508211e933f31d0e...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.006s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `a61ddef3a366714c...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `5dca1d1ba918d41d...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.069s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `8d58bfd46e10413f...` |
| `VoucherDispatchSafeguardTest` | `4/4` | `0.197s` | [`TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml) | `adc958f8730d9241...` |
| `AccountingErpSimulatorTests` | `8/8` | `2.367s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `d9266fd3b8e8731a...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.229s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `33d11c7baa63886d...` |
| `ChaosControlStateTest` | `8/8` | `0.035s` | [`TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml) | `a8ebf9531ce795e5...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (5/5) | 4/4 정상 · `TLSv1.3` 64일 남음 · `17902.5ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **pdf-flow-server** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) |
