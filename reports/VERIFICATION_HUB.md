# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-19T08:39:17Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 10:00(프로필 허브 `weekly-hub.yml`) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`89/89` 통과** (`ArchUnit` **`16/16`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `86.06%` · 분기 `68.29%`** · **변이 `91.14%`** (`288/316` 사멸 · 미커버 `0`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`72/72` 통과** (`36` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
| **settlebook** | 보안·인프라·비용 (`gitleaks`·`Trivy`·`Terraform`·`Helm`·비용 가드) | `gitleaks` **`0`건** · `Trivy` 통과 **`309`건**(`HIGH/CRITICAL 0`) · `Helm` **`3/3`** · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`helm-lint.json`](./raw/settlebook/helm-lint.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) · [Security](https://github.com/coralstay/settlebook/actions/runs/49195375185) |
| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |
| **media-orchestrator** | 파이썬 `L1~L4` 테스트 피라미드 | **`93/93` 통과** | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) |
| **media-orchestrator** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `88.55%` · 분기 `72.85%` · 종합 `85.38%`** | [`coverage.json`](./raw/media-orchestrator/coverage.json) |
| **media-orchestrator** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `86.07%`** (`105/122` 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) |
| **media-orchestrator** | 보안·인프라·비용 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`·비용 가드) | 위반/유출/취약 `0건` · `Trivy` 통과 `210`건 · `Terraform` `4`건 · `K8s` `10`건 · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) · [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) · [`cost-guardrails.json`](./raw/media-orchestrator/cost-guardrails.json) |
| **media-orchestrator** | 프론트엔드 테스트 (`Vitest`) | **`11/11` 통과** (`6` 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) |
| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`PASS` (`5/5`)** · `gitleaks` `0`건 · `source-header` `exit 0` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |
| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`119,931` bytes) · 릴리스 `v2.0.3` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.3](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.3) |
| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`39`종** · 프롬프트 **`5,184`건** · 근거 자료(`settlebook` 공식문서 `64`건/OSS `38`종 · `media-orchestrator` 도서 `44`권/공식문서 `35`건/OSS `34`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |

---

## 2. `media-orchestrator` 원시 리포트

> 판정: **`12/12` PASS** · 기준 커밋: `0638fb927e` · 원본 저장소 리포트: [coralstay/media-orchestrator/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **L1~L4 테스트 피라미드 (단위·ArchUnit·슬라이스·계약)** | `PASS` | 93/93 통과 (14.535s) | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) | `a7e685d86b245fbf...` |
| **L9 줄·분기 커버리지 (coverage.py)** | `PASS` | 줄 88.55% · 분기 72.85% · 종합 85.38% | [`coverage.json`](./raw/media-orchestrator/coverage.json) | `45d8bea840db3d78...` |
| **L8 AST 변이 테스트 (코어 3종: preflight·portable_markdown·text_normalization)** | `PASS` | 변이 점수 86.07% (105/122 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) | `c3caa23f382877e4...` |
| **정적 분석 · 보안 규칙 (Ruff + Bandit S)** | `PASS` | 위반 0건 (보안 S 0건) | [`ruff.json`](./raw/media-orchestrator/ruff.json) | `37517e5f3dc66819...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/media-orchestrator/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Dockerfile 설정 보안 감사 (Trivy config)** | `PASS` | 통과 210건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) | `290113448bc093d4...` |
| **Kubernetes 매니페스트 스키마 검증 (kubeconform)** | `PASS` | 유효 10건 · 오류 0건 | [`kubeconform.json`](./raw/media-orchestrator/kubeconform.json) | `410d770e880043cd...` |
| **GCP Terraform 오프라인 단위 테스트 (terraform test)** | `PASS` | 통과 4건 (실패 0) | [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) | `0f519bd78eed9e47...` |
| **오프라인 $10 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/media-orchestrator/cost-guardrails.json) | `ee23a3f5805638df...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/media-orchestrator/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/media-orchestrator/source-header.json) | `0765c95806b10add...` |
| **프론트엔드 단위·슬라이스 테스트 (Vitest)** | `PASS` | 11/11 통과 (6 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) | `3cdee6e84b89ccef...` |

---

## 3. `settlebook` 원시 리포트

> 판정: **`11/11` PASS** · 기준 커밋: `9e3743a1e7` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 89/89 통과 (20 스위트, ArchUnit 16/16, 111.18s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `973286dce844a291...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 86.06% (2526/2935) · 분기 68.29% (534/782) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `5e1460c39ea0fa88...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 91.14% (288/316 사멸, 미커버 0) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `72a809da3b8b8959...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 72/72 통과 (36 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `2f8346f457a9bb85...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 309건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `e8ce6726452b357e...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `06fea0cad99e4896...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`20개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `ArchitectureBoundaryTest` | `16/16` | `4.857s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `1ebdb492a0fddb86...` |
| `ConcurrencyStressIntegrationTest` | `9/9` | `21.931s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `d7fff02ec6befdb1...` |
| `DomainModelInvariantTest` | `8/8` | `0.032s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `f4ee8324337ca42e...` |
| `FeatureFlagServiceTest` | `2/2` | `0.15s` | [`TEST-com.settlebook.api.FeatureFlagServiceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.FeatureFlagServiceTest.xml) | `db030478c82b843d...` |
| `M1FoundationIntegrationTest` | `3/3` | `5.561s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `69e1d3f052295d3f...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `6.52s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `1c8baefb6cb047bf...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `6.644s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `13ae389aacd6420b...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `6.416s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `b029cddf70b8c03e...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `32.764s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `ddfdb8172a888ebd...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `11.032s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `f9f108163882d02f...` |
| `OpenApiContractSnapshotTest` | `1/1` | `0.346s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `b8eea25459fca72e...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `8.575s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `7d0702af9c302ed0...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.013s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `ae41f4e6e9d56981...` |
| `WebMvcSliceTest` | `4/4` | `0.675s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `493a8511e8e99fee...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.308s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `4e7c1cd1517d2122...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.096s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `f4473f2640e642ce...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.006s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `90f40b1c4eac990c...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.23s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `7fac45e5a79ac64f...` |
| `AccountingErpSimulatorTests` | `4/4` | `4.593s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `1f5358b702da69db...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.432s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `43d5c7213e06f0ee...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `27599.8ms` | 월 정가 `$15.04` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **media-orchestrator** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 66일 남음 · `8971.0ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/media-orchestrator/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 `2026-12-14.md`](https://github.com/coralstay/media-orchestrator/blob/main/docs/reviews/LATEST.md) |
