# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-14T15:08:01Z`
- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 10:00(프로필 허브 `weekly-hub.yml`) 한국 표준시
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`87/87` 통과** (`ArchUnit` **`16/16`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI](https://github.com/coralstay/settlebook/actions/runs/49195375236) |
| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `85.64%` · 분기 `67.88%`** · **변이 `91.14%`** (`288/316` 사멸 · 미커버 `0`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |
| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`9/9` 통과** (`6` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |
| **settlebook** | 보안·인프라·비용 (`gitleaks`·`Trivy`·`Terraform`·`Helm`·비용 가드) | `gitleaks` **`0`건** · `Trivy` 통과 **`309`건**(`HIGH/CRITICAL 0`) · `Helm` **`3/3`** · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`helm-lint.json`](./raw/settlebook/helm-lint.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) · [Security](https://github.com/coralstay/settlebook/actions/runs/49195375185) |
| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |
| **media-orchestrator** | 파이썬 `L1~L4` 테스트 피라미드 | **`84/84` 통과** | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) |
| **media-orchestrator** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `88.32%` · 분기 `72.34%` · 종합 `85.12%`** | [`coverage.json`](./raw/media-orchestrator/coverage.json) |
| **media-orchestrator** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `86.07%`** (`105/122` 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) |
| **media-orchestrator** | 보안·인프라·비용 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`·비용 가드) | 위반/유출/취약 `0건` · `Trivy` 통과 `210`건 · `Terraform` `4`건 · `K8s` `10`건 · `$10` 가드 `exit 0` | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) · [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) · [`cost-guardrails.json`](./raw/media-orchestrator/cost-guardrails.json) |
| **media-orchestrator** | 프론트엔드 테스트 (`Vitest`) | **`9/9` 통과** (`4` 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) |
| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`PASS` (`5/5`)** · `gitleaks` `0`건 · `source-header` `exit 0` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |
| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`119,931` bytes) · 릴리스 `v2.0.3` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.3](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.3) |
| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`39`종** · 프롬프트 **`5,184`건** · 근거 자료(`settlebook` 공식문서 `64`건/OSS `38`종 · `media-orchestrator` 도서 `44`권/공식문서 `35`건/OSS `34`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |

---

## 2. `media-orchestrator` 원시 리포트

> 판정: **`12/12` PASS** · 기준 커밋: `e41c4b8e38` · 원본 저장소 리포트: [coralstay/media-orchestrator/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **L1~L4 테스트 피라미드 (단위·ArchUnit·슬라이스·계약)** | `PASS` | 84/84 통과 (12.853s) | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) | `c9b08cdeb754479c...` |
| **L9 줄·분기 커버리지 (coverage.py)** | `PASS` | 줄 88.32% · 분기 72.34% · 종합 85.12% | [`coverage.json`](./raw/media-orchestrator/coverage.json) | `65d130de9264c4a4...` |
| **L8 AST 변이 테스트 (코어 3종: preflight·portable_markdown·text_normalization)** | `PASS` | 변이 점수 86.07% (105/122 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) | `0517f981110cfe12...` |
| **정적 분석 · 보안 규칙 (Ruff + Bandit S)** | `PASS` | 위반 0건 (보안 S 0건) | [`ruff.json`](./raw/media-orchestrator/ruff.json) | `37517e5f3dc66819...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/media-orchestrator/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Dockerfile 설정 보안 감사 (Trivy config)** | `PASS` | 통과 210건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) | `6b0998de751fb91e...` |
| **Kubernetes 매니페스트 스키마 검증 (kubeconform)** | `PASS` | 유효 10건 · 오류 0건 | [`kubeconform.json`](./raw/media-orchestrator/kubeconform.json) | `72bbc804cca34e80...` |
| **GCP Terraform 오프라인 단위 테스트 (terraform test)** | `PASS` | 통과 4건 (실패 0) | [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) | `1e3b951f014575c5...` |
| **오프라인 $10 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/media-orchestrator/cost-guardrails.json) | `ee23a3f5805638df...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/media-orchestrator/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/media-orchestrator/source-header.json) | `0765c95806b10add...` |
| **프론트엔드 단위·슬라이스 테스트 (Vitest)** | `PASS` | 9/9 통과 (4 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) | `fe473dc053a47f98...` |

---

## 3. `settlebook` 원시 리포트

> 판정: **`11/11` PASS** · 기준 커밋: `2826666d55` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration](https://github.com/coralstay/settlebook/actions/runs/49195375236) · [Security & Supply Chain](https://github.com/coralstay/settlebook/actions/runs/49195375185) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49195375162)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/settlebook/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Helm·Dockerfile 보안 감사 (Trivy config)** | `PASS` | 통과 309건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/settlebook/trivy-config.json) | `59c42c8050de17dd...` |
| **GCP Terraform 구성 검증 (terraform validate)** | `PASS` | valid=True (오류 0건, 경고 0건) | [`terraform-validate.json`](./raw/settlebook/terraform-validate.json) | `4cd9eddc4d07c5af...` |
| **Helm 프로덕션 차트 린트 (helm lint)** | `PASS` | 3/3 차트 통과 (실패 0) | [`helm-lint.json`](./raw/settlebook/helm-lint.json) | `76ef0a55e431fff5...` |
| **오프라인 $10 실부담 비용 가드레일 (check_cost_guardrails.py)** | `PASS` | exit 0 ($10 오프라인 비용 가드레일 통과) | [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) | `06fea0cad99e4896...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/settlebook/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/settlebook/source-header.json) | `0765c95806b10add...` |
| **백엔드 9계층 JUnit·ArchUnit·Testcontainers 테스트** | `PASS` | 87/87 통과 (19 스위트, ArchUnit 16/16, 85.34s) | [`junit-summary.json`](./raw/settlebook/junit-summary.json) | `6721e98b0226c944...` |
| **L9 줄·분기 커버리지 (JaCoCo XML)** | `PASS` | 줄 85.64% (2404/2807) · 분기 67.88% (486/716) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) | `eb399d224492f15c...` |
| **L8 변이 테스트 (PIT mutations.xml)** | `PASS` | 변이 91.14% (288/316 사멸, 미커버 0) | [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) | `8a53c304d966135c...` |
| **프론트엔드 단위·컴포넌트 테스트 (Vitest)** | `PASS` | 9/9 통과 (6 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) | `3c4fc22ee7b72a52...` |

### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`19개`)

| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `ArchitectureBoundaryTest` | `16/16` | `3.289s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `29c5cf01b4b982ea...` |
| `ConcurrencyStressIntegrationTest` | `9/9` | `16.845s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `3a6f545c68d1f9ee...` |
| `DomainModelInvariantTest` | `8/8` | `0.049s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `fd6feb2bac0bf01c...` |
| `M1FoundationIntegrationTest` | `3/3` | `4.72s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `d26ff19ec1cec7fc...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `5.336s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `6a43f5052a5cb4f9...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `5.61s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `ed6de2bc1b10159a...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `4.982s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `4dcbc342cbde6a78...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `23.937s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `44168d64064b464b...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `8.923s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `b8a646e433159ae8...` |
| `OpenApiContractSnapshotTest` | `1/1` | `0.196s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `df880f1c3fa8f5c5...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `7.103s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `106654438cbbe5fa...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.01s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `92c908748df0fce0...` |
| `WebMvcSliceTest` | `4/4` | `0.598s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `925b99a4ec20de4b...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.253s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `339215e3704966fe...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.069s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `0d18ecf57dc59b57...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.004s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `6cafb50815bc8aa2...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.166s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `492215b95f5661c9...` |
| `AccountingErpSimulatorTests` | `4/4` | `2.958s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `8e8e28f32a980bf4...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.288s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `0854dbc8072b7842...` |

---

## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황

> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).

| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **settlebook** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 44일 남음 · `57.9ms` | 월 정가 `$148.9` · 실부담 `$0.0` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/settlebook/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 초기 대기 (`LATEST.md`)](https://github.com/coralstay/settlebook/blob/main/docs/reviews/LATEST.md) |
| **media-orchestrator** | `PASS` (4/4) | 4/4 정상 · `TLSv1.3` 69일 남음 · `184.6ms` | 월 `$1.2975` · 1만 건 `$2.265` | npm CRITICAL `0` / HIGH `0` · Dependabot `5`생태계 | [OPS_REPORT](https://github.com/coralstay/media-orchestrator/blob/main/docs/ops-reports/OPS_REPORT.md) · [주간 리뷰 초기 대기 (`LATEST.md`)](https://github.com/coralstay/media-orchestrator/blob/main/docs/reviews/LATEST.md) |
