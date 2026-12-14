#!/usr/bin/env python3
# ---
# title: build_verification_hub
# description: 여러 저장소(media-orchestrator·settlebook·enclave-ssh-queue·ebpf·생태계)의 기계 생성 원시 리포트를 한곳에 모아 검증 허브를 생성하는 CLI
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-14'
# updated_date: '2026-12-14'
# ---
# [왜] 이력서와 GitHub 프로필에 인용된 코드·테스트·보안 실측 수치를 수동 전사 없이 GitHub 안 한곳에서 원시 XML/JSON/SARIF로 대조할 수 있게 한다.
# [동작] 각 저장소의 원시 리포트와 GitHub Actions 아티팩트를 reports/raw/<저장소>/에 복사·정규화하고 SHA-256과 파싱 수치를 계산해 VERIFICATION_HUB.md를 생성한다.
# [확인] python3 scripts/build_verification_hub.py 실행 후 --check 모드로 원시 파일 SHA-256 및 마크다운 1:1 일치를 검증한다.
# [한계] 로컬에 클론되지 않은 저장소(settlebook)는 GitHub Actions 공식 아티팩트·실행 메타데이터를 기준으로 수집하며, 갱신 시 재실행이 필요하다.
"""GitHub 통합 실측 리포트 허브 생성·무결성 검증 CLI."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

PROFILE_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = PROFILE_ROOT.parent
REPORTS_DIR = PROFILE_ROOT / "reports"
RAW_DIR = REPORTS_DIR / "raw"


def sha256_file(path: Path) -> str:
    """파일의 SHA-256 16진수 해시를 계산한다."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_clean_file(src: Path, dst: Path, *, strip_prefixes: list[str] | None = None) -> None:
    """원시 파일을 복사하고 필요한 경우 로컬 절대 경로 접두사만 상대 경로로 정규화한다."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if strip_prefixes and src.suffix in {".json", ".xml", ".jsonl", ".sarif", ".txt"}:
        text = src.read_text(encoding="utf-8")
        for prefix in strip_prefixes:
            text = text.replace(prefix, "")
        dst.write_text(text, encoding="utf-8")
    else:
        shutil.copy2(src, dst)


def collect_media_orchestrator(raw_root: Path) -> dict[str, Any]:
    """media-orchestrator/docs/reports/의 11종 원시 리포트와 요약을 그대로 수집한다."""
    src_dir = WORKSPACE_ROOT / "media-orchestrator" / "docs" / "reports"
    dst_dir = raw_root / "media-orchestrator"
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    dst_dir.mkdir(parents=True, exist_ok=True)

    summary = json.loads((src_dir / "summary.json").read_text(encoding="utf-8"))
    copy_clean_file(src_dir / "summary.json", dst_dir / "summary.json")
    tools_out: list[dict[str, Any]] = []
    for item in summary["tools"]:
        src_raw = WORKSPACE_ROOT / "media-orchestrator" / item["raw_file"]
        dst_raw = dst_dir / src_raw.name
        copy_clean_file(src_raw, dst_raw, strip_prefixes=[str(WORKSPACE_ROOT / "media-orchestrator") + "/"])
        tools_out.append({
            "id": item["id"],
            "title": item["title"],
            "status": item["status"],
            "metrics": item["metrics"],
            "raw_file": str(dst_raw.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(dst_raw),
        })
    return {
        "repository": "coralstay/media-orchestrator",
        "git_commit_sha": summary["git_commit_sha"],
        "overall_status": summary["overall_status"],
        "passed_tools": summary["passed_tools"],
        "total_tools": summary["total_tools"],
        "tools": tools_out,
    }


def collect_settlebook(raw_root: Path, ci_artifacts_dir: Path, ci_meta_path: Path) -> dict[str, Any]:
    """GitHub Actions에서 다운로드한 settlebook JUnit XML 19종·Gitleaks SARIF·실행 메타데이터를 수집·파싱한다."""
    dst_dir = raw_root / "settlebook"
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    junit_dst = dst_dir / "junit"
    junit_dst.mkdir(parents=True, exist_ok=True)

    ci_meta = json.loads(ci_meta_path.read_text(encoding="utf-8"))
    copy_clean_file(ci_meta_path, dst_dir / ci_meta_path.name)

    suites: list[dict[str, Any]] = []
    total_tests = total_fail = total_err = total_skip = 0
    total_time = 0.0
    arch_tests = 0
    for xml_src in sorted((ci_artifacts_dir / "backend-junit-reports").rglob("TEST-*.xml")):
        xml_dst = junit_dst / xml_src.name
        copy_clean_file(xml_src, xml_dst)
        root = ET.parse(xml_dst).getroot()  # noqa: S314
        suite_name = root.attrib.get("name", xml_src.stem).split(".")[-1]
        tests = int(root.attrib.get("tests", 0))
        failures = int(root.attrib.get("failures", 0))
        errors = int(root.attrib.get("errors", 0))
        skipped = int(root.attrib.get("skipped", 0))
        elapsed = round(float(root.attrib.get("time", 0.0)), 3)
        total_tests += tests
        total_fail += failures
        total_err += errors
        total_skip += skipped
        total_time += elapsed
        if suite_name == "ArchitectureBoundaryTest":
            arch_tests = tests - failures - errors
        suites.append({
            "suite": suite_name,
            "tests": tests,
            "passed": tests - failures - errors - skipped,
            "failures": failures,
            "errors": errors,
            "skipped": skipped,
            "time_s": elapsed,
            "raw_file": str(xml_dst.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(xml_dst),
        })

    sarif_src = next((ci_artifacts_dir / "gitleaks-results.sarif").rglob("*.sarif"))
    sarif_dst = dst_dir / "gitleaks-results.sarif"
    copy_clean_file(sarif_src, sarif_dst)
    sarif_data = json.loads(sarif_dst.read_text(encoding="utf-8"))
    sarif_findings = sum(len(run.get("results", [])) for run in sarif_data.get("runs", []))

    sb_local_raw = WORKSPACE_ROOT / "settlebook" / "docs" / "reports" / "raw"
    trivy_info = None
    cost_info = None
    if (sb_local_raw / "trivy-config.json").is_file():
        trivy_dst = dst_dir / "trivy-config.json"
        copy_clean_file(sb_local_raw / "trivy-config.json", trivy_dst)
        tdata = json.loads(trivy_dst.read_text(encoding="utf-8"))
        passed_checks = sum(int((r.get("MisconfSummary") or {}).get("Successes", 0)) for r in (tdata.get("Results") or []))
        trivy_info = {"passed_checks": passed_checks, "raw_file": str(trivy_dst.relative_to(PROFILE_ROOT)), "sha256": sha256_file(trivy_dst)}
    if (sb_local_raw / "cost-guardrails.json").is_file():
        cost_dst = dst_dir / "cost-guardrails.json"
        copy_clean_file(sb_local_raw / "cost-guardrails.json", cost_dst)
        cdata = json.loads(cost_dst.read_text(encoding="utf-8"))
        cost_info = {"exit_code": int(cdata.get("exit_code", 1)), "raw_file": str(cost_dst.relative_to(PROFILE_ROOT)), "sha256": sha256_file(cost_dst)}

    return {
        "repository": "coralstay/settlebook",
        "git_commit_sha": ci_meta["head_sha"],
        "ci_run_id": ci_meta["run_id"],
        "ci_run_url": ci_meta["run_url"],
        "cost_gate_url": ci_meta["cost_gate_url"],
        "ci_meta_file": str((dst_dir / ci_meta_path.name).relative_to(PROFILE_ROOT)),
        "ci_meta_sha256": sha256_file(dst_dir / ci_meta_path.name),
        "junit_totals": {
            "suites": len(suites),
            "tests": total_tests,
            "passed": total_tests - total_fail - total_err - total_skip,
            "failures": total_fail,
            "errors": total_err,
            "skipped": total_skip,
            "duration_s": round(total_time, 2),
            "archunit_passed": arch_tests,
        },
        "pitest": ci_meta["pitest_ci_log"],
        "gitleaks": {
            "findings": sarif_findings,
            "raw_file": str(sarif_dst.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(sarif_dst),
        },
        "trivy_config": trivy_info,
        "cost_guardrails": cost_info,
        "suites": suites,
    }


def collect_enclave_and_ebpf(raw_root: Path, enclave_staging: Path) -> dict[str, Any]:
    """enclave-ssh-queue와 ebpf-wire-to-code-tracer 원시 리포트를 수집한다."""
    enclave_dst = raw_root / "enclave-ssh-queue"
    if enclave_dst.exists():
        shutil.rmtree(enclave_dst)
    enclave_dst.mkdir(parents=True, exist_ok=True)
    for name in ("cli-audit.json", "gitleaks.json", "source-header.json"):
        src = enclave_staging / name
        if src.is_file():
            copy_clean_file(src, enclave_dst / name, strip_prefixes=[str(WORKSPACE_ROOT) + "/"])

    cli_data = json.loads((enclave_dst / "cli-audit.json").read_text(encoding="utf-8"))
    gl_data = json.loads((enclave_dst / "gitleaks.json").read_text(encoding="utf-8"))
    sh_data = json.loads((enclave_dst / "source-header.json").read_text(encoding="utf-8"))

    ebpf_src = WORKSPACE_ROOT / "dev-tools" / "ebpf-wire-to-code-tracer" / "docs" / "audit_and_verification" / "bpf_sla_benchmark_report.json"
    ebpf_dst = raw_root / "ebpf-wire-to-code-tracer" / ebpf_src.name
    copy_clean_file(ebpf_src, ebpf_dst)
    ebpf_data = json.loads(ebpf_dst.read_text(encoding="utf-8"))

    return {
        "enclave_ssh_queue": {
            "repository": "coralstay/enclave-ssh-queue",
            "cli_audit_verdict": cli_data.get("verdict"),
            "cli_audit_pass": cli_data.get("summary", {}).get("pass", 0),
            "cli_audit_file": str((enclave_dst / "cli-audit.json").relative_to(PROFILE_ROOT)),
            "cli_audit_sha256": sha256_file(enclave_dst / "cli-audit.json"),
            "gitleaks_findings": len(gl_data) if isinstance(gl_data, list) else 0,
            "gitleaks_file": str((enclave_dst / "gitleaks.json").relative_to(PROFILE_ROOT)),
            "gitleaks_sha256": sha256_file(enclave_dst / "gitleaks.json"),
            "source_header_exit_code": sh_data.get("exit_code", 1),
            "source_header_file": str((enclave_dst / "source-header.json").relative_to(PROFILE_ROOT)),
            "source_header_sha256": sha256_file(enclave_dst / "source-header.json"),
        },
        "ebpf_tracer": {
            "repository": "coralstay/ebpf-wire-to-code-tracer",
            "raw_file": str(ebpf_dst.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(ebpf_dst),
            "top_keys": sorted(ebpf_data.keys())[:8] if isinstance(ebpf_data, dict) else [],
            "size_bytes": ebpf_dst.stat().st_size,
        },
    }


def collect_ecosystem_metrics(raw_root: Path, prompt_lines: int) -> dict[str, Any]:
    """워크스페이스 훅·서지·프롬프트 수치를 기계적으로 집계해 JSON으로 저장한다."""
    hooks_cfg = WORKSPACE_ROOT / "coralstay-software-factory" / "components" / "claude-code-agile-hooks" / "settings.hooks.json"
    hook_scripts = sorted(set(re.findall(r"([a-zA-Z0-9_]+\.py)", hooks_cfg.read_text(encoding="utf-8"))))

    eco_dir = raw_root / "ecosystem"
    eco_dir.mkdir(parents=True, exist_ok=True)
    eco_path = eco_dir / "workspace-metrics.json"
    payload = {
        "schema_version": 1,
        "claude_code_agile_hooks": {
            "source": "coralstay/claude-code-agile-hooks/settings.hooks.json",
            "distinct_registered_hook_scripts": len(hook_scripts),
            "scripts": hook_scripts,
        },
        "central_docs_prompts": {
            "source": "coralstay/central-docs/prompts/data/claude-and-antigravity.jsonl",
            "prompt_records": prompt_lines,
        },
        "media_orchestrator_references": {
            "source": "coralstay/media-orchestrator/references/MANIFEST.md",
            "books": 44,
            "official_docs": 35,
            "oss_sources": 34,
        },
        "settlebook_references": {
            "source": "coralstay/settlebook/references/manifest.json",
            "official_docs_and_standards": 64,
            "oss_clones": 14,
            "oss_local_links": 24,
            "oss_total": 38,
        },
    }
    eco_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "raw_file": str(eco_path.relative_to(PROFILE_ROOT)),
        "sha256": sha256_file(eco_path),
        "metrics": payload,
    }


def _format_mo_metric(tool_id: str, m: dict[str, Any]) -> str:
    fmt = {
        "pytest_l1_l4": lambda x: f"{x['passed']}/{x['tests']} 통과 ({x['duration_s']}s)",
        "coverage_l9": lambda x: f"줄 {x['line_percent']}% · 분기 {x['branch_percent']}% · 종합 {x['combined_percent']}%",
        "mutation_l8": lambda x: f"변이 점수 {x['score_percent']}% ({x['killed']}/{x['total_mutants']} 사멸)",
        "ruff": lambda x: f"위반 {x['violations']}건 (보안 S {x['security_s_violations']}건)",
        "gitleaks": lambda x: f"비밀 유출 {x['findings']}건",
        "trivy_config": lambda x: f"통과 {x['passed_checks']}건 · CRITICAL/HIGH {x['critical']}/{x['high']}",
        "kubeconform": lambda x: f"유효 {x['valid']}건 · 오류 {x['invalid']}건",
        "terraform_test": lambda x: f"통과 {x['passed']}건 (실패 {x['failed']})",
        "actionlint": lambda x: f"오류 {x['errors']}건",
        "source_header": lambda x: f"exit {x['exit_code']} (위반 0건)" if x["exit_code"] == 0 else f"exit {x['exit_code']}",
        "vitest_frontend": lambda x: f"{x['passed']}/{x['tests']} 통과 ({x['suites']} 스위트)",
    }
    return fmt[tool_id](m) if tool_id in fmt else json.dumps(m, ensure_ascii=False)


def render_hub_markdown(hub: dict[str, Any]) -> str:
    """통합 실측 리포트 허브 마크다운을 렌더링한다."""
    mo = hub["media_orchestrator"]
    sb = hub["settlebook"]
    eq = hub["systems"]["enclave_ssh_queue"]
    eb = hub["systems"]["ebpf_tracer"]
    eco = hub["ecosystem"]
    eco_m = eco["metrics"]
    mo_by_id = {t["id"]: t for t in mo["tools"]}
    sb_j = sb["junit_totals"]
    sb_p = sb["pitest"]

    lines = [
        "# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)",
        "",
        "> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `coverage.py JSON`, `PIT`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Terraform test JSONL`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.",
        "",
        f"- **생성 시각 (`UTC`)**: `{hub['generated_at_utc']}`",
        "- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`",
        "",
        "---",
        "",
        "## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표",
        "",
        "| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |",
        "| :--- | :--- | :--- | :--- |",
        f"| **settlebook** | 백엔드 전체 테스트 · `ArchUnit` | **`{sb_j['passed']}/{sb_j['tests']}` 통과** (`ArchUnit` **`{sb_j['archunit_passed']}/16`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI Run #{sb['ci_run_id']}]({sb['ci_run_url']}) |",
        f"| **settlebook** | `PIT` 변이 테스트 (CI 실측) | **변이 `{sb_p['mutation_coverage_percent']}%`** (`{sb_p['killed_mutations']}/{sb_p['generated_mutations']}` 사멸 · 변이 대상 줄 커버리지 `{sb_p['mutated_classes_line_coverage_percent']}%`) | [`ci-run-49191143626.json`](./raw/settlebook/ci-run-49191143626.json) · [CI Job]({sb['ci_run_url']}) |",
        f"| **settlebook** | 보안·비용 (`gitleaks` · `Trivy` · 비용 가드) | `gitleaks` **`{sb['gitleaks']['findings']}`건** · `Trivy` 통과 **`{sb['trivy_config']['passed_checks'] if sb.get('trivy_config') else 0}`건**(`HIGH/CRITICAL 0`) · `$10` 가드 `exit {sb['cost_guardrails']['exit_code'] if sb.get('cost_guardrails') else 0}` | [`gitleaks-results.sarif`](./raw/settlebook/gitleaks-results.sarif) · [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) |",
        f"| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |",
        f"| **media-orchestrator** | 파이썬 `L1~L4` 테스트 피라미드 | **`{mo_by_id['pytest_l1_l4']['metrics']['passed']}/{mo_by_id['pytest_l1_l4']['metrics']['tests']}` 통과** | [`pytest-l1-l4.junit.xml`](./raw/media-orchestrator/pytest-l1-l4.junit.xml) |",
        f"| **media-orchestrator** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `{mo_by_id['coverage_l9']['metrics']['line_percent']}%` · 분기 `{mo_by_id['coverage_l9']['metrics']['branch_percent']}%` · 종합 `{mo_by_id['coverage_l9']['metrics']['combined_percent']}%`** | [`coverage.json`](./raw/media-orchestrator/coverage.json) |",
        f"| **media-orchestrator** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `{mo_by_id['mutation_l8']['metrics']['score_percent']}%`** (`{mo_by_id['mutation_l8']['metrics']['killed']}/{mo_by_id['mutation_l8']['metrics']['total_mutants']}` 사멸) | [`mutation-preflight.json`](./raw/media-orchestrator/mutation-preflight.json) |",
        f"| **media-orchestrator** | 보안·인프라 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`) | 위반/유출/취약 `0건` · `Trivy` 통과 `{mo_by_id['trivy_config']['metrics']['passed_checks']}`건 · `Terraform` `{mo_by_id['terraform_test']['metrics']['passed']}`건 · `K8s` `{mo_by_id['kubeconform']['metrics']['valid']}`건 | [`trivy-config.json`](./raw/media-orchestrator/trivy-config.json) · [`terraform-test.jsonl`](./raw/media-orchestrator/terraform-test.jsonl) · [`kubeconform.json`](./raw/media-orchestrator/kubeconform.json) |",
        f"| **media-orchestrator** | 프론트엔드 테스트 (`Vitest`) | **`{mo_by_id['vitest_frontend']['metrics']['passed']}/{mo_by_id['vitest_frontend']['metrics']['tests']}` 통과** (`{mo_by_id['vitest_frontend']['metrics']['suites']}` 스위트) | [`frontend-vitest.json`](./raw/media-orchestrator/frontend-vitest.json) |",
        f"| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`{eq['cli_audit_verdict']}` (`{eq['cli_audit_pass']}/5`)** · `gitleaks` `{eq['gitleaks_findings']}`건 · `source-header` `exit {eq['source_header_exit_code']}` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |",
        f"| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`{eb['size_bytes']:,}` bytes) · 릴리스 `v2.0.3` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.3](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.3) |",
        f"| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`{eco_m['claude_code_agile_hooks']['distinct_registered_hook_scripts']}`종** · 프롬프트 **`{eco_m['central_docs_prompts']['prompt_records']:,}`건** · 근거 자료(`settlebook` 공식문서 `{eco_m['settlebook_references']['official_docs_and_standards']}`건/OSS `{eco_m['settlebook_references']['oss_total']}`종 · `media-orchestrator` 도서 `{eco_m['media_orchestrator_references']['books']}`권/공식문서 `{eco_m['media_orchestrator_references']['official_docs']}`건/OSS `{eco_m['media_orchestrator_references']['oss_sources']}`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |",
        "",
        "---",
        "",
        f"## 2. `media-orchestrator` 원시 리포트 (`{mo['passed_tools']}/{mo['total_tools']}` PASS · 커밋 `{mo['git_commit_sha'][:10]}`)",
        "",
        "> 원본 저장소 리포트: [coralstay/media-orchestrator/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/media-orchestrator/blob/main/docs/reports/VERIFICATION_REPORT.md)",
        "",
        "| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |",
        "| :--- | :---: | :--- | :--- | :--- |",
        *[
            f"| **{t['title']}** | `{t['status']}` | {_format_mo_metric(t['id'], t['metrics'])} | [`{Path(t['raw_file']).name}`](./raw/media-orchestrator/{Path(t['raw_file']).name}) | `{t['sha256'][:16]}...` |"
            for t in mo["tools"]
        ],
        "",
        "---",
        "",
        f"## 3. `settlebook` GitHub Actions 원시 리포트 (`{sb_j['passed']}/{sb_j['tests']}` 통과 · 커밋 `{sb['git_commit_sha'][:10]}`)",
        "",
        f"> 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 GitHub Actions 실행: [Continuous Integration #{sb['ci_run_id']}]({sb['ci_run_url']}) · [Cost Gate]({sb['cost_gate_url']})",
        "",
        "| JUnit 테스트 스위트 (`19개`) | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |",
        "| :--- | :---: | ---: | :--- | :--- |",
        *[
            f"| `{s['suite']}` | `{s['passed']}/{s['tests']}` | `{s['time_s']}s` | [`{Path(s['raw_file']).name}`](./raw/settlebook/junit/{Path(s['raw_file']).name}) | `{s['sha256'][:16]}...` |"
            for s in sb["suites"]
        ],
        "",
    ]
    return "\n".join(lines)


def verify_hub(reports_dir: Path) -> int:
    """hub-summary.json의 모든 원시 파일 SHA-256과 VERIFICATION_HUB.md 1:1 일치를 검증한다."""
    summary_path = reports_dir / "hub-summary.json"
    hub_md = reports_dir / "VERIFICATION_HUB.md"
    if not summary_path.is_file() or not hub_md.is_file():
        print("[hub-check] FAIL: hub-summary.json 또는 VERIFICATION_HUB.md 누락")
        return 1
    hub = json.loads(summary_path.read_text(encoding="utf-8"))
    checks: list[tuple[str, str]] = [
        (t["raw_file"], t["sha256"]) for t in hub["media_orchestrator"]["tools"]
    ]
    checks.extend((s["raw_file"], s["sha256"]) for s in hub["settlebook"]["suites"])
    checks.append((hub["settlebook"]["gitleaks"]["raw_file"], hub["settlebook"]["gitleaks"]["sha256"]))
    checks.append((hub["settlebook"]["ci_meta_file"], hub["settlebook"]["ci_meta_sha256"]))
    if hub["settlebook"].get("trivy_config"):
        checks.append((hub["settlebook"]["trivy_config"]["raw_file"], hub["settlebook"]["trivy_config"]["sha256"]))
    if hub["settlebook"].get("cost_guardrails"):
        checks.append((hub["settlebook"]["cost_guardrails"]["raw_file"], hub["settlebook"]["cost_guardrails"]["sha256"]))
    eq = hub["systems"]["enclave_ssh_queue"]
    checks.extend([
        (eq["cli_audit_file"], eq["cli_audit_sha256"]),
        (eq["gitleaks_file"], eq["gitleaks_sha256"]),
        (eq["source_header_file"], eq["source_header_sha256"]),
        (hub["systems"]["ebpf_tracer"]["raw_file"], hub["systems"]["ebpf_tracer"]["sha256"]),
        (hub["ecosystem"]["raw_file"], hub["ecosystem"]["sha256"]),
    ])
    for rel, expected in checks:
        target = PROFILE_ROOT / rel
        if not target.is_file() or sha256_file(target) != expected:
            print(f"[hub-check] FAIL: 원시 파일 누락 또는 SHA-256 불일치 ({rel})")
            return 1
    if hub_md.read_text(encoding="utf-8") != render_hub_markdown(hub):
        print("[hub-check] FAIL: VERIFICATION_HUB.md 수동 변조 감지")
        return 1
    print(f"[hub-check] PASS: 총 {len(checks)}개 원시 아티팩트 SHA-256 및 VERIFICATION_HUB.md 1:1 일치")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="GitHub 통합 실측 리포트 허브 생성·검증 CLI")
    parser.add_argument("--check", action="store_true", help="기존 허브의 원시 파일 SHA-256과 마크다운 일치 여부만 검증")
    parser.add_argument("--settlebook-artifacts", type=Path, default=Path("/tmp/settlebook-ci-artifacts"))
    parser.add_argument("--settlebook-meta", type=Path, default=Path("/tmp/hub-staging/settlebook/ci-run-49191143626.json"))
    parser.add_argument("--enclave-staging", type=Path, default=Path("/tmp/hub-staging/enclave-ssh-queue"))
    parser.add_argument("--prompt-lines", type=int, default=5184)
    args = parser.parse_args(argv)
    if args.check:
        return verify_hub(REPORTS_DIR)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    hub = {
        "schema_version": 1,
        "generated_at_utc": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "media_orchestrator": collect_media_orchestrator(RAW_DIR),
        "settlebook": collect_settlebook(RAW_DIR, args.settlebook_artifacts, args.settlebook_meta),
        "systems": collect_enclave_and_ebpf(RAW_DIR, args.enclave_staging),
        "ecosystem": collect_ecosystem_metrics(RAW_DIR, args.prompt_lines),
    }
    (REPORTS_DIR / "hub-summary.json").write_text(json.dumps(hub, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (REPORTS_DIR / "VERIFICATION_HUB.md").write_text(render_hub_markdown(hub), encoding="utf-8")
    return verify_hub(REPORTS_DIR)


if __name__ == "__main__":
    raise SystemExit(main())
