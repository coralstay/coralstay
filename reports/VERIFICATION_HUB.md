# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)

> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `coverage.py JSON`, `PIT`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Terraform test JSONL`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.

- **생성 시각 (`UTC`)**: `2026-12-14T01:37:13Z`
- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`

---

## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표

| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |
| :--- | :--- | :--- | :--- |
| **settlebook** | 백엔드 전체 테스트 · `ArchUnit` | **`87/87` 통과** (`ArchUnit` **`16/16`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI Run #49191143626](https://github.com/coralstay/settlebook/actions/runs/49191143626) |
| **settlebook** | `PIT` 변이 테스트 (CI 실측) | **변이 `91%`** (`288/316` 사멸 · 변이 대상 줄 커버리지 `98%`) | [`ci-run-49191143626.json`](./raw/settlebook/ci-run-49191143626.json) · [CI Job](https://github.com/coralstay/settlebook/actions/runs/49191143626) |
| **settlebook** | 보안·비용 (`gitleaks` · `Trivy` · 비용 가드) | `gitleaks` **`0`건** · `Trivy` 통과 **`309`건**(`HIGH/CRITICAL 0`) · `$10` 가드 `exit 0` | [`gitleaks-results.sarif`](./raw/settlebook/gitleaks-results.sarif) · [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) |
| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |
| **media-orchestrator** | 파이썬 `L1~L4` 테스트 피라미드 | **`65/65` 통과** | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) |
| **media-orchestrator** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `88.12%` · 분기 `71.75%` · 종합 `84.83%`** | [`coverage.json`](./raw/media-orchestrator/coverage.json) |
| **media-orchestrator** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `100.0%`** (`16/16` 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) |
| **media-orchestrator** | 보안·인프라 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`) | 위반/유출/취약 `0건` · `Trivy` 통과 `186`건 · `Terraform` `4`건 · `K8s` `8`건 | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) · [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) · [`kubeconform.json`](./raw/media-orchestrator/kubeconform.json) |
| **media-orchestrator** | 프론트엔드 테스트 (`Vitest`) | **`9/9` 통과** (`4` 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) |
| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`PASS` (`5/5`)** · `gitleaks` `0`건 · `source-header` `exit 0` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |
| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`119,931` bytes) · 릴리스 `v2.0.3` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.3](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.3) |
| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`39`종** · 프롬프트 **`5,184`건** · 근거 자료(`settlebook` 공식문서 `64`건/OSS `38`종 · `media-orchestrator` 도서 `44`권/공식문서 `35`건/OSS `34`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |

---

## 2. `media-orchestrator` 원시 리포트 (`11/11` PASS · 커밋 `fffef0e4a6`)

> 원본 저장소 리포트: [coralstay/media-orchestrator/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md)

| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | :--- | :--- | :--- |
| **L1~L4 테스트 피라미드 (단위·ArchUnit·슬라이스·계약)** | `PASS` | 65/65 통과 (5.797s) | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) | `6026df52de3711c2...` |
| **L9 줄·분기 커버리지 (coverage.py)** | `PASS` | 줄 88.12% · 분기 71.75% · 종합 84.83% | [`coverage.json`](./raw/media-orchestrator/coverage.json) | `ebb329d08a7d3b03...` |
| **L8 AST 변이 테스트 (preflight.py 보안 경계)** | `PASS` | 변이 점수 100.0% (16/16 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) | `eff8c66aa39754b9...` |
| **정적 분석 · 보안 규칙 (Ruff + Bandit S)** | `PASS` | 위반 0건 (보안 S 0건) | [`ruff.json`](./raw/media-orchestrator/ruff.json) | `37517e5f3dc66819...` |
| **비밀 키 유출 감사 (gitleaks)** | `PASS` | 비밀 유출 0건 | [`gitleaks.json`](./raw/media-orchestrator/gitleaks.json) | `37517e5f3dc66819...` |
| **인프라·Dockerfile 설정 보안 감사 (Trivy config)** | `PASS` | 통과 186건 · CRITICAL/HIGH 0/0 | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) | `5756c7118b2304af...` |
| **Kubernetes 매니페스트 스키마 검증 (kubeconform)** | `PASS` | 유효 8건 · 오류 0건 | [`kubeconform.json`](./raw/media-orchestrator/kubeconform.json) | `6cdc0a5f4e5e9013...` |
| **GCP Terraform 오프라인 단위 테스트 (terraform test)** | `PASS` | 통과 4건 (실패 0) | [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) | `1a5e6e9dcd8105e5...` |
| **GitHub Actions 워크플로 검사 (actionlint)** | `PASS` | 오류 0건 | [`actionlint.json`](./raw/media-orchestrator/actionlint.json) | `37517e5f3dc66819...` |
| **소스·문서 4절 헤더 정합성 (source-header)** | `PASS` | exit 0 (위반 0건) | [`source-header.json`](./raw/media-orchestrator/source-header.json) | `0765c95806b10add...` |
| **프론트엔드 단위·슬라이스 테스트 (Vitest)** | `PASS` | 9/9 통과 (4 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) | `58eadedf6e981bb7...` |

---

## 3. `settlebook` GitHub Actions 원시 리포트 (`87/87` 통과 · 커밋 `9ce535c22e`)

> 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 GitHub Actions 실행: [Continuous Integration #49191143626](https://github.com/coralstay/settlebook/actions/runs/49191143626) · [Cost Gate](https://github.com/coralstay/settlebook/actions/runs/49191143582)

| JUnit 테스트 스위트 (`19개`) | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |
| :--- | :---: | ---: | :--- | :--- |
| `AccountingErpSimulatorTests` | `4/4` | `3.344s` | [`TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.AccountingErpSimulatorTests.xml) | `4c185103f6e98aef...` |
| `ExternalSimulatorApplicationTests` | `1/1` | `0.295s` | [`TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.simulator.ExternalSimulatorApplicationTests.xml) | `b090fc80b8c57d66...` |
| `ArchitectureBoundaryTest` | `16/16` | `3.149s` | [`TEST-com.settlebook.api.ArchitectureBoundaryTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ArchitectureBoundaryTest.xml) | `387c659a5e1b325a...` |
| `ConcurrencyStressIntegrationTest` | `9/9` | `17.614s` | [`TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ConcurrencyStressIntegrationTest.xml) | `56eac092bc4f598f...` |
| `DomainModelInvariantTest` | `8/8` | `0.028s` | [`TEST-com.settlebook.api.DomainModelInvariantTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.DomainModelInvariantTest.xml) | `01d5dd26f5863189...` |
| `M1FoundationIntegrationTest` | `3/3` | `5.045s` | [`TEST-com.settlebook.api.M1FoundationIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M1FoundationIntegrationTest.xml) | `abb825bff37e8e06...` |
| `M2SecurityAndRulesIntegrationTest` | `3/3` | `5.762s` | [`TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M2SecurityAndRulesIntegrationTest.xml) | `fe2ab484bcf610e4...` |
| `M3EndToEndPipelineIntegrationTest` | `2/2` | `5.535s` | [`TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3EndToEndPipelineIntegrationTest.xml) | `9668189634ee8941...` |
| `M3HardeningAndEdgeCaseTest` | `3/3` | `5.337s` | [`TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3HardeningAndEdgeCaseTest.xml) | `bca13a6304e2a0c2...` |
| `M3PubSubEmulatorIntegrationTest` | `1/1` | `24.037s` | [`TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M3PubSubEmulatorIntegrationTest.xml) | `10895a27b88c23de...` |
| `M4ReconciliationAndQueryOptimizationTest` | `3/3` | `9.219s` | [`TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) | `aa6ee3f1c2873cad...` |
| `OpenApiContractSnapshotTest` | `1/1` | `0.173s` | [`TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.OpenApiContractSnapshotTest.xml) | `f07562dcae59a89e...` |
| `ProductionResilienceIntegrationTest` | `10/10` | `7.155s` | [`TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.ProductionResilienceIntegrationTest.xml) | `0e734eb92ce4b35b...` |
| `SettlebookApiApplicationTests` | `1/1` | `0.011s` | [`TEST-com.settlebook.api.SettlebookApiApplicationTests.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.SettlebookApiApplicationTests.xml) | `3013301b4db8e0f3...` |
| `WebMvcSliceTest` | `4/4` | `0.698s` | [`TEST-com.settlebook.api.WebMvcSliceTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.WebMvcSliceTest.xml) | `419a49eb2745ed6c...` |
| `PubSubVoucherSubscriberTest` | `2/2` | `0.27s` | [`TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.outbox.PubSubVoucherSubscriberTest.xml) | `ea1194d2478380a5...` |
| `SettlementCalculationEngineEdgeCaseTest` | `8/8` | `0.067s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineEdgeCaseTest.xml) | `92edb52fd0e10b7b...` |
| `SettlementCalculationEngineTest` | `3/3` | `0.005s` | [`TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementCalculationEngineTest.xml) | `b6957acafc26bc62...` |
| `SettlementPropertyBasedTest` | `5/5` | `0.184s` | [`TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.settlement.engine.SettlementPropertyBasedTest.xml) | `7cd8872109294ed9...` |
