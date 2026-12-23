# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-23T07:43:14Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 매일 10:00 및 `downstream-metrics-updated` 이벤트(프로필 허브 `weekly-hub.yml`, 자동 병합) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`494/494` 통과** (`ArchUnit` **`43/43`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `91.9%` · 분기 `72.67%`** · **변이 `82.43%`** (`802/973` 사멸 · 미커버 `19`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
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

> 판정: **`11/11` PASS** · 기준 커밋: `a467a0fb9b` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 494/494 통과 (69 스위트, ArchUnit 43/43, 162.5s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `49850abda275ddaf...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 91.9% (11803/12844) · 분기 72.67% (4100/5642) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `5ec868b45f26fdc8...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 82.43% (802/973 사멸, 미커버 19) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `b8fa929f95c6e248...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 294/294 통과 (93 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `23983b1c7d8a976e...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 303건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `1f4c00722daa89ad...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `af079bdf1f64a33a...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`69개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `AccountingPeriodAndExternalReconIntegrationTest` | `1/1` | `15.527s` | [`TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AccountingPeriodAndExternalReconIntegrationTest.xml) | `cce0a207e09990d4...` |
| `AcquisitionAttributionIntegrationTest` | `1/1` | `5.205s` | [`TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AcquisitionAttributionIntegrationTest.xml) | `6d95fbaf2a8a368f...` |
| `AdminConsoleAndSecretRotationIntegrationTest` | `2/2` | `1.285s` | [`TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.AdminConsoleAndSecretRotationIntegrationTest.xml) | `be5766dca3089ae4...` |
| `ArchitectureBoundaryTest` | `43/43` | `4.025s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `46a84fc98f636ce8...` |
| `ComplianceHardeningIntegrationTest` | `3/3` | `4.089s` | [`TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ComplianceHardeningIntegrationTest.xml) | `a90b160a45f661f9...` |
| `ConcurrencyAndReconciliationExperimentTest` | `7/7` | `10.027s` | [`TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyAndReconciliationExperimentTest.xml) | `c79455de6183a412...` |
| `ConcurrencyLabIntegrationTest` | `1/1` | `5.697s` | [`TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyLabIntegrationTest.xml) | `500e831eadef3b19...` |
| `ConcurrencyStressIntegrationTest` | `13/13` | `6.447s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `11f07afad225c54f...` |
| `DailyBatchVoucherAndYogiyoIntegrationTest` | `2/2` | `5.398s` | [`TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DailyBatchVoucherAndYogiyoIntegrationTest.xml) | `0b9b38fe873b397d...` |
| `DomainModelInvariantTest` | `9/9` | `0.017s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `849780077e62737d...` |
| ` AuthResponse Complete 6-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `7/7` | `0.006s` | [`TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$AuthResponseDecisionTable.xml) | `c63d608353398010...` |
| ` Defensive Copy & Collection Immutability (Code Complete Data-Flow Integrity)` | `1/1` | `0.002s` | [`TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$DefensiveCopyImmutability.xml) | `7ad7a55d37d9f961...` |
| ` IngestionOutcome Complete 12-Row Decision Table (ISO/IEC/IEEE 29119-4)` | `17/17` | `0.007s` | [`TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$IngestionOutcomeDecisionTable.xml) | `dcc4e0ea4de24ca0...` |
| ` KeysetLedgerPage Complete 8-Row Boolean Decision Table (ISO/IEC/IEEE 29119-4)` | `8/8` | `0.06s` | [`TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$KeysetLedgerPageDecisionTable.xml) | `f84201b0126b11e4...` |
| ` Ledger & DailySettlement Boundary-Value and Balance Guards` | `19/19` | `0.011s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LedgerAndDailySettlementBoundaries.xml) | `bd85670013b76bcf...` |
| ` LoginRequest 3-Value Boundary-Value Analysis (ISO/IEC/IEEE 29119-4)` | `10/10` | `0.004s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LoginRequestBoundaryValueAnalysis.xml) | `60006231755eaa77...` |
| ` Lombok Builder, With, Security Redaction, and UtilityClass Guards` | `4/4` | `0.008s` | [`TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$LombokBuilderSecurityAndUtilityGuards.xml) | `25114e93caebc691...` |
| ` Null-Safety Guard Coverage Across All 26 DTOs (Code Complete Bad-Data Class)` | `115/115` | `0.173s` | [`TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$NullSafetyAcrossAll26Dtos.xml) | `9ff19e94f931fa83...` |
| `0 <-> Java Record 1:1 Schema Mapping` | `1/1` | `0.014s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OpenApiOneToOneSchemaMapping.xml) | `263854ba8e7b2c28...` |
| ` Store, Voucher, Reconciliation, CircuitBreaker, and RuleSnapshot Guards` | `23/23` | `0.024s` | [`TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DtoContractGuardTest$OperationalDtoBoundaries.xml) | `c9f3fa1b82f90e5b...` |
| `ExperimentLabIntegrationTest` | `3/3` | `7.335s` | [`TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ExperimentLabIntegrationTest.xml) | `4d7408d6ba33ed95...` |
| ` 리포트·대사 기간 상한, 대사 오버플로 및 ErpClientProperties 설정 보정` | `4/4` | `0.008s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$ReportReconciliationAndConfigGuards.xml) | `8067da057027571c...` |
| ` 정산 규칙 계정과목 무결성 (32자 길이·중복·시스템 예약 코드 차단)` | `2/2` | `0.516s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$SettlementRuleAccountGuards.xml) | `47c04034f9e1e15f...` |
| ` 웹훅 정규화·수집 경계 (64비트 정수 절삭, 극단 시각, 길이, 빈 본문)` | `4/4` | `0.113s` | [`TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FailurePointSafeguardTest$WebhookIngestionSafeguards.xml) | `93af34c3afd49bfd...` |
| `FeatureFlagServiceTest` | `2/2` | `0.05s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `90c171268aa19c7e...` |
| `M1FoundationIntegrationTest` | `3/3` | `5.964s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `245531c71d81aa88...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `0.822s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `ecab5864fd374f58...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `7.61s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `4dc3cd9491d57b35...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `7.033s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `c7972d189cb160bf...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `11.607s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `aa68baf1d0bbce63...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `10.898s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `38512c0ff7eb42d0...` |
| `ModularMonolithDomainEventTest` | `2/2` | `6.035s` | [`TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ModularMonolithDomainEventTest.xml) | `ac2a04fba881a024...` |
| `OpenApiContractSnapshotTest` | `2/2` | `0.849s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `79005760d432b4de...` |
| `OpenFeatureOopTest` | `6/6` | `0.069s` | [`TEST-com.settlebook.api.OpenFeatureOopTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenFeatureOopTest.xml) | `d553f5ecee628632...` |
| `OrderSearchPartialRefundAndCsvIntegrationTest` | `1/1` | `5.443s` | [`TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OrderSearchPartialRefundAndCsvIntegrationTest.xml) | `a77c65bc3a0bc309...` |
| `P0AndP1HardeningIntegrationTest` | `6/6` | `6.413s` | [`TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.P0AndP1HardeningIntegrationTest.xml) | `ecebe8602dee2465...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `5.845s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `6e74dcf3d2d4b5fc...` |
| `SafeguardLiveVerificationIntegrationTest` | `3/3` | `5.345s` | [`TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SafeguardLiveVerificationIntegrationTest.xml) | `e54f4bbda0b5963e...` |
| `ServerlessInlineOutboxListenerTest` | `3/3` | `0.137s` | [`TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ServerlessInlineOutboxListenerTest.xml) | `8f3e1774b3ee4b01...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.006s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `b011005a4d1a8faa...` |
| `SettlementIntegrityRegressionTest` | `4/4` | `4.968s` | [`TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlementIntegrityRegressionTest.xml) | `4e437eb4c79e8dfd...` |
| `Slice1And2ConcurrencyStressIntegrationTest` | `2/2` | `4.853s` | [`TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.Slice1And2ConcurrencyStressIntegrationTest.xml) | `f9eb7b219f39efa5...` |
| `TenantUiProfileIntegrationTest` | `1/1` | `0.562s` | [`TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.TenantUiProfileIntegrationTest.xml) | `d05b984a76fea886...` |
| `UxAnalyticsIntegrationTest` | `3/3` | `1.777s` | [`TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.UxAnalyticsIntegrationTest.xml) | `32713c53b16b468b...` |
| `WebMvcSliceTest` | `4/4` | `0.43s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `e10c76512feab9ec...` |
| `AccountingPeriodDualApprovalTest` | `1/1` | `0.549s` | [`TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.accounting.AccountingPeriodDualApprovalTest.xml) | `a18c59c564002afd...` |
| `AdminSecretMaskerPropertyTest` | `13/13` | `0.052s` | [`TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.admin.AdminSecretMaskerPropertyTest.xml) | `44235451185f420a...` |
| `AbExperimentStatisticsTest` | `4/4` | `0.007s` | [`TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.analytics.AbExperimentStatisticsTest.xml) | `2a1838275a46f041...` |
| `SecurityAuditAnomalyAnalyzerTest` | `3/3` | `0.002s` | [`TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.audit.SecurityAuditAnomalyAnalyzerTest.xml) | `eec592eea00beae7...` |
| `GlobalExceptionHandlerTest` | `2/2` | `0.001s` | [`TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.config.GlobalExceptionHandlerTest.xml) | `58273594e1c4f153...` |
| `ExperimentGrpcIntegrationTest` | `1/1` | `5.186s` | [`TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.experiment.ExperimentGrpcIntegrationTest.xml) | `ef7b15ac2c954ff4...` |
| `YogiyoSimNormalizerPropertyAndUnitTest` | `12/12` | `0.019s` | [`TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ingestion.YogiyoSimNormalizerPropertyAndUnitTest.xml) | `d24fd254567e4217...` |
| `MaintenanceRetentionWorkerTest` | `3/3` | `0.332s` | [`TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.maintenance.MaintenanceRetentionWorkerTest.xml) | `56ec75a1a4df889a...` |
| `PartialRefundCalculatorTest` | `4/4` | `0.002s` | [`TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.order.PartialRefundCalculatorTest.xml) | `1449a6583f291f27...` |
| `OutboxAndSubscriberSafeguardTest` | `7/7` | `0.394s` | [`TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.OutboxAndSubscriberSafeguardTest.xml) | `c2de16dcae8e3c5a...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.007s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `c6c6eb43084c8346...` |
| `CsvExportFormatterPropertyTest` | `11/11` | `0.011s` | [`TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.CsvExportFormatterPropertyTest.xml) | `74f6ca3756ec9c79...` |
| `ExternalReconciliationEvaluatorUnitTest` | `4/4` | `0.002s` | [`TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.reconciliation.ExternalReconciliationEvaluatorUnitTest.xml) | `2ea3aff23d5b03b8...` |
| `JwtKeyConfigTest` | `2/2` | `0.262s` | [`TEST-com.settlebook.api.security.JwtKeyConfigTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.JwtKeyConfigTest.xml) | `d9f9a735a72ca460...` |
| `RateLimitFilterTest` | `3/3` | `0.008s` | [`TEST-com.settlebook.api.security.RateLimitFilterTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.RateLimitFilterTest.xml) | `17c412cd5ae72e35...` |
| `TotpAuthenticatorTest` | `19/19` | `0.014s` | [`TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.TotpAuthenticatorTest.xml) | `4619f17c1e0c105b...` |
| `WebhookSecretCipherTest` | `2/2` | `0.015s` | [`TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.security.WebhookSecretCipherTest.xml) | `45bf059e304256e8...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.006s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `c596dab4cf8430e7...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.003s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `81b3fedc0b47cc5c...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.117s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `8f4129f69ec8a5b7...` |
| `VoucherDispatchSafeguardTest` | `4/4` | `0.212s` | [`TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.voucher.VoucherDispatchSafeguardTest.xml) | `2dcbb414911a9934...` |
| `AccountingErpSimulatorTests` | `7/7` | `2.301s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `7fda48b242119a82...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.251s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `c20e43e674ee7ec5...` |
| `ChaosControlStateTest` | `8/8` | `0.034s` | [`TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.chaos.ChaosControlStateTest.xml) | `84a69150ffb02a54...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (5/5) | 4/4 정상 · `TLSv1.3` 64일 남음 · `17902.5ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **pdf-flow-server** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/pdf-flow-server/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reviews/LATEST.md) |
