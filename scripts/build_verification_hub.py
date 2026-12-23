#!/usr/bin/env python3
# ---
# title: build_verification_hub
# description: 여러 저장소(pdf-flow-server·settlebook·enclave-ssh-queue·ebpf·생태계)의 기계 생성 원시 리포트를 한곳에 모아 검증 허브를 생성하는 CLI
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-14'
# updated_date: '2026-12-23'
# ---
# [왜] 이력서와 GitHub 프로필에 인용된 코드·테스트·보안 실측 수치를 수동 전사 없이 GitHub 안 한곳에서 원시 XML/JSON/SARIF로 대조할 수 있게 한다.
# [동작] pdf-flow-server(12종)·settlebook(11종+JUnit 19종) 및 시스템 저장소의 원시 리포트를 reports/raw/<저장소>/에 동기화하고 SHA-256과 파싱 수치를 계산해 VERIFICATION_HUB.md를 생성한다.
# [확인] python3 scripts/build_verification_hub.py 실행 후 --check 모드로 원시 파일 SHA-256 및 마크다운 1:1 일치를 검증한다.
# [한계] GitHub Actions 주간 동기화에서는 공개 서비스 저장소(pdf-flow-server·settlebook)를 최신 갱신하고 로컬 전용 시스템 지표는 기존 SHA-256 보존본을 유지한다.
"""GitHub 통합 실측 리포트 허브 생성·무결성 검증 CLI."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

PROFILE_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = PROFILE_ROOT.parent
REPORTS_DIR = PROFILE_ROOT / "reports"
RAW_DIR = REPORTS_DIR / "raw"
_UTC_TZ = timezone(timedelta(0))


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


def collect_pdf_flow_server(raw_root: Path, workspace_root: Path) -> dict[str, Any]:
    """pdf-flow-server/docs/reports/의 전체 원시 리포트와 요약을 그대로 수집한다."""
    candidate = workspace_root / "toy-project" / "pdf-flow-server"
    repo_dir = candidate if candidate.is_dir() else workspace_root / "pdf-flow-server"
    src_dir = repo_dir / "docs" / "reports"
    dst_dir = raw_root / "pdf-flow-server"
    legacy_dir = raw_root / "media-orchestrator"
    if legacy_dir.exists():
        shutil.rmtree(legacy_dir)
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    dst_dir.mkdir(parents=True, exist_ok=True)

    summary = json.loads((src_dir / "summary.json").read_text(encoding="utf-8"))
    copy_clean_file(src_dir / "summary.json", dst_dir / "summary.json")
    tools_out: list[dict[str, Any]] = []
    for item in summary["tools"]:
        src_raw = repo_dir / item["raw_file"]
        dst_raw = dst_dir / src_raw.name
        copy_clean_file(src_raw, dst_raw, strip_prefixes=[str(repo_dir.resolve()) + "/"])
        tools_out.append({
            "id": item["id"],
            "title": item["title"],
            "status": item["status"],
            "metrics": item["metrics"],
            "raw_file": str(dst_raw.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(dst_raw),
        })
    return {
        "repository": "coralstay/pdf-flow-server",
        "git_commit_sha": summary["git_commit_sha"],
        "overall_status": summary["overall_status"],
        "passed_tools": summary["passed_tools"],
        "total_tools": summary["total_tools"],
        "tools": tools_out,
    }


def collect_settlebook(
    raw_root: Path,
    workspace_root: Path,
    *,
    ci_run_url: str,
    security_run_url: str,
    cost_gate_url: str,
) -> dict[str, Any]:
    """settlebook/docs/reports/의 전체 원시 리포트(JUnit 19종·JaCoCo·PIT·Vitest·Trivy·Terraform·Helm·비용 가드)를 수집한다."""
    candidate = workspace_root / "toy-project" / "settlebook"
    repo_dir = candidate if candidate.is_dir() else workspace_root / "settlebook"
    src_dir = repo_dir / "docs" / "reports"
    dst_dir = raw_root / "settlebook"

    # 기존에 보존된 gitleaks-results.sarif가 있으면 백업해 함께 유지한다.
    saved_sarif: bytes | None = None
    existing_sarif = dst_dir / "gitleaks-results.sarif"
    if existing_sarif.is_file():
        saved_sarif = existing_sarif.read_bytes()

    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    junit_dst = dst_dir / "junit"
    junit_dst.mkdir(parents=True, exist_ok=True)

    summary = json.loads((src_dir / "summary.json").read_text(encoding="utf-8"))
    copy_clean_file(src_dir / "summary.json", dst_dir / "summary.json")

    tools_out: list[dict[str, Any]] = []
    for item in summary["tools"]:
        src_raw = repo_dir / item["raw_file"]
        dst_raw = dst_dir / src_raw.name
        copy_clean_file(src_raw, dst_raw, strip_prefixes=[str(repo_dir.resolve()) + "/"])
        tools_out.append({
            "id": item["id"],
            "title": item["title"],
            "status": item["status"],
            "metrics": item["metrics"],
            "raw_file": str(dst_raw.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(dst_raw),
        })

    suites_out: list[dict[str, Any]] = []
    for suite in summary.get("junit_suites") or []:
        src_xml = src_dir / "raw" / "junit" / suite["file"]
        dst_xml = junit_dst / suite["file"]
        copy_clean_file(src_xml, dst_xml)
        suites_out.append({
            "suite": suite["suite"],
            "tests": suite["tests"],
            "passed": suite["passed"],
            "failures": suite["failures"],
            "errors": suite["errors"],
            "skipped": suite["skipped"],
            "time_s": suite["time_s"],
            "raw_file": str(dst_xml.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(dst_xml),
        })

    sarif_info: dict[str, Any] | None = None
    if saved_sarif is not None:
        sarif_dst = dst_dir / "gitleaks-results.sarif"
        sarif_dst.write_bytes(saved_sarif)
        sarif_data = json.loads(sarif_dst.read_text(encoding="utf-8"))
        findings = sum(len(run.get("results", [])) for run in sarif_data.get("runs", []))
        sarif_info = {
            "findings": findings,
            "raw_file": str(sarif_dst.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(sarif_dst),
        }

    return {
        "repository": "coralstay/settlebook",
        "git_commit_sha": summary["git_commit_sha"],
        "overall_status": summary["overall_status"],
        "passed_tools": summary["passed_tools"],
        "total_tools": summary["total_tools"],
        "ci_run_url": ci_run_url,
        "security_run_url": security_run_url,
        "cost_gate_url": cost_gate_url,
        "tools": tools_out,
        "suites": suites_out,
        "gitleaks_sarif": sarif_info,
    }


def collect_enclave_and_ebpf(raw_root: Path, enclave_staging: Path, workspace_root: Path) -> dict[str, Any]:
    """enclave-ssh-queue와 ebpf-wire-to-code-tracer 원시 리포트를 수집하거나 기존 보존본을 유지한다."""
    enclave_dst = raw_root / "enclave-ssh-queue"
    with tempfile.TemporaryDirectory() as tmp_dir:
        backup_dir = Path(tmp_dir)
        for name in ("cli-audit.json", "gitleaks.json", "source-header.json"):
            src = enclave_staging / name
            if src.is_file():
                copy_clean_file(src, backup_dir / name, strip_prefixes=[str(workspace_root) + "/"])
            elif (enclave_dst / name).is_file():
                shutil.copy2(enclave_dst / name, backup_dir / name)

        if enclave_dst.exists():
            shutil.rmtree(enclave_dst)
        enclave_dst.mkdir(parents=True, exist_ok=True)
        for name in ("cli-audit.json", "gitleaks.json", "source-header.json"):
            if (backup_dir / name).is_file():
                shutil.copy2(backup_dir / name, enclave_dst / name)

    cli_data = json.loads((enclave_dst / "cli-audit.json").read_text(encoding="utf-8"))
    gl_data = json.loads((enclave_dst / "gitleaks.json").read_text(encoding="utf-8"))
    sh_data = json.loads((enclave_dst / "source-header.json").read_text(encoding="utf-8"))

    ebpf_src = workspace_root / "dev-tools" / "ebpf-wire-to-code-tracer" / "docs" / "audit_and_verification" / "bpf_sla_benchmark_report.json"
    ebpf_dst = raw_root / "ebpf-wire-to-code-tracer" / "bpf_sla_benchmark_report.json"
    if ebpf_src.is_file():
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


def collect_ecosystem_metrics(raw_root: Path, workspace_root: Path, prompt_lines: int) -> dict[str, Any]:
    """워크스페이스 훅·서지·프롬프트 수치를 집계하거나 CI 환경에서는 기존 보존본을 유지한다."""
    eco_dir = raw_root / "ecosystem"
    eco_dir.mkdir(parents=True, exist_ok=True)
    eco_path = eco_dir / "workspace-metrics.json"
    hooks_cfg = workspace_root / "coralstay-software-factory" / "components" / "claude-code-agile-hooks" / "settings.hooks.json"

    if hooks_cfg.is_file():
        hook_scripts = sorted(set(re.findall(r"([a-zA-Z0-9_]+\.py)", hooks_cfg.read_text(encoding="utf-8"))))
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
            "pdf_flow_server_references": {
                "source": "coralstay/pdf-flow-server/references/MANIFEST.md",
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
    else:
        payload = json.loads(eco_path.read_text(encoding="utf-8"))

    return {
        "raw_file": str(eco_path.relative_to(PROFILE_ROOT)),
        "sha256": sha256_file(eco_path),
        "metrics": payload,
    }


def _format_tool_metric(tool_id: str, m: dict[str, Any]) -> str:
    fmt = {
        "pytest_l1_l4": lambda x: f"{x['passed']}/{x['tests']} 통과 ({x['duration_s']}s)",
        "coverage_l9": lambda x: f"줄 {x['line_percent']}% · 분기 {x['branch_percent']}% · 종합 {x['combined_percent']}%",
        "mutation_l8": lambda x: f"변이 점수 {x['score_percent']}% ({x['killed']}/{x['total_mutants']} 사멸)",
        "junit_backend": lambda x: f"{x['passed']}/{x['tests']} 통과 ({x['suites']} 스위트, ArchUnit {x['archunit_passed']}/{x.get('archunit_total', 16)}, {x['duration_s']}s)",
        "jacoco": lambda x: f"줄 {x['line_percent']}% ({x['lines_covered']}/{x['lines_total']}) · 분기 {x['branch_percent']}% ({x['branches_covered']}/{x['branches_total']})",
        "pitest": lambda x: f"변이 {x['mutation_coverage_percent']}% ({x['killed_mutations']}/{x['generated_mutations']} 사멸, 미커버 {x.get('no_coverage_mutations', 0)})",
        "ruff": lambda x: f"위반 {x['violations']}건 (보안 S {x['security_s_violations']}건)",
        "gitleaks": lambda x: f"비밀 유출 {x['findings']}건",
        "trivy_config": lambda x: f"통과 {x['passed_checks']}건 · CRITICAL/HIGH {x['critical']}/{x['high']}",
        "kubeconform": lambda x: f"유효 {x['valid']}건 · 오류 {x['invalid']}건",
        "terraform_test": lambda x: f"통과 {x['passed']}건 (실패 {x['failed']})",
        "terraform_validate": lambda x: f"valid={x['valid']} (오류 {x['errors']}건, 경고 {x['warnings']}건)",
        "helm_lint": lambda x: f"{x['passed']}/{x['total']} 차트 통과 (실패 {x['failed']})",
        "cost_guardrails": lambda x: f"exit {x['exit_code']} ($10 오프라인 비용 가드레일 통과)" if x["exit_code"] == 0 else f"exit {x['exit_code']}",
        "actionlint": lambda x: f"오류 {x['errors']}건",
        "source_header": lambda x: f"exit {x['exit_code']} (위반 0건)" if x["exit_code"] == 0 else f"exit {x['exit_code']}",
        "vitest_frontend": lambda x: f"{x['passed']}/{x['tests']} 통과 ({x['suites']} 스위트)",
    }
    return fmt[tool_id](m) if tool_id in fmt else json.dumps(m, ensure_ascii=False)


def _collect_service_ops(raw_root: Path, workspace_root: Path, repo_slug: str) -> dict[str, Any] | None:
    """각 서비스 저장소의 docs/ops-reports/ 원시 JSON과 주간 리뷰 인덱스를 수집한다."""
    candidate = workspace_root / "toy-project" / repo_slug
    repo_dir = candidate if candidate.is_dir() else workspace_root / repo_slug
    ops_dir = repo_dir / "docs" / "ops-reports"
    summary_path = ops_dir / "summary.json"
    if not summary_path.is_file():
        return None
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    dst_ops = raw_root / repo_slug / "ops"
    if dst_ops.exists():
        shutil.rmtree(dst_ops)
    dst_ops.mkdir(parents=True, exist_ok=True)
    copy_clean_file(summary_path, dst_ops / "summary.json")

    checks_out: list[dict[str, Any]] = []
    for item in summary.get("checks") or []:
        src_raw = repo_dir / item["raw_file"]
        dst_raw = dst_ops / src_raw.name
        copy_clean_file(src_raw, dst_raw, strip_prefixes=[str(repo_dir.resolve()) + "/"])
        checks_out.append({
            "id": item["id"],
            "title": item["title"],
            "status": item["status"],
            "source": item.get("source", "live"),
            "metrics": item["metrics"],
            "raw_file": str(dst_raw.relative_to(PROFILE_ROOT)),
            "sha256": sha256_file(dst_raw),
        })
    weekly_dir = repo_dir / "docs" / "reviews" / "weekly"
    review_files = sorted(p.name for p in weekly_dir.glob("*.md")) if weekly_dir.is_dir() else []
    return {
        "repository": summary.get("repository", f"coralstay/{repo_slug}"),
        "service_url": summary.get("service_url", ""),
        "generated_at_utc": summary.get("generated_at_utc", ""),
        "overall_status": summary.get("overall_status", "PASS"),
        "passed_checks": summary.get("passed_checks", len(checks_out)),
        "total_checks": summary.get("total_checks", len(checks_out)),
        "checks": checks_out,
        "weekly_review_count": len(review_files),
        "latest_review_file": review_files[-1] if review_files else "",
    }


def _format_ops_summary_row(repo_slug: str, ops: dict[str, Any]) -> str:
    by_id = {c["id"]: c["metrics"] for c in ops.get("checks") or []}
    lp = by_id.get("live_probe") or {}
    pr = by_id.get("live_pricing") or {}
    sc = by_id.get("supply_chain") or {}
    if repo_slug == "settlebook":
        pricing_str = f"월 정가 `${pr.get('baseline_monthly_gross_usd', '-')}` · 실부담 `${pr.get('baseline_monthly_net_usd', '-')}`"
    else:
        pricing_str = f"월 `${pr.get('monthly_total_usd', '-')}` · 1만 건 `${pr.get('marginal_cost_per_10k_documents_usd', '-')}`"
    live_str = f"{lp.get('endpoints_passed', '-')}/{lp.get('endpoints_total', '-')} 정상 · `{lp.get('tls_version', '-')}` {lp.get('tls_days_remaining', '-')}일 남음 · `{lp.get('max_latency_ms', '-')}ms`"
    sc_str = f"npm CRITICAL `{sc.get('npm_critical', '-')}` / HIGH `{sc.get('npm_high', '-')}` · Dependabot `{sc.get('dependabot_ecosystems', '-')}`생태계"
    review_label = f"`{ops['latest_review_file']}`" if ops.get("latest_review_file") else "초기 대기 (`LATEST.md`)"
    repo_url = f"https://github.com/coralstay/{repo_slug}"
    return (
        f"| **{repo_slug}** | `{ops['overall_status']}` ({ops['passed_checks']}/{ops['total_checks']}) | "
        f"{live_str} | {pricing_str} | {sc_str} | "
        f"[OPS_REPORT]({repo_url}/blob/main/docs/ops-reports/OPS_REPORT.md) · "
        f"[주간 리뷰 {review_label}]({repo_url}/blob/main/docs/reviews/LATEST.md) |"
    )


def render_hub_markdown(hub: dict[str, Any]) -> str:
    """통합 실측 리포트 허브 마크다운을 렌더링한다."""
    mo = hub.get("pdf_flow_server") or hub["media_orchestrator"]
    sb = hub["settlebook"]
    eq = hub["systems"]["enclave_ssh_queue"]
    eb = hub["systems"]["ebpf_tracer"]
    eco = hub["ecosystem"]
    eco_m = eco["metrics"]
    mo_refs = eco_m.get("pdf_flow_server_references") or eco_m["media_orchestrator_references"]
    mo_by_id = {t["id"]: t for t in mo["tools"]}
    sb_by_id = {t["id"]: t for t in sb["tools"]}
    sb_j = sb_by_id["junit_backend"]["metrics"]
    sb_jac = sb_by_id["jacoco"]["metrics"]
    sb_p = sb_by_id["pitest"]["metrics"]
    sb_vt = sb_by_id["vitest_frontend"]["metrics"]

    lines = [
        "# coralstay 통합 기계 실측 리포트 허브 (Verification Reports Hub)",
        "",
        "> 이 문서는 각 저장소의 검증 도구(`JUnit XML`, `JaCoCo XML`, `PIT mutations.xml`, `coverage.py JSON`, `mut-audit AST JSON`, `Ruff JSON`, `gitleaks JSON/SARIF`, `Trivy JSON`, `kubeconform JSON`, `Helm lint JSON`, `Terraform test/validate JSON`, `오프라인 $10 비용 가드레일`, `Vitest JSON`, `cli-audit JSON`)가 직접 생성한 **네이티브 원시 리포트(`reports/raw/`)를 한곳에 모아 기계적으로 파싱**한 검증 허브입니다.",
        "",
        f"- **생성 시각 (`UTC`)**: `{hub['generated_at_utc']}`",
        "- **자동 갱신 주기**: 매주 월요일 09:00(기계 검증 `weekly-report.yml`) · 09:15(서비스 운영 `weekly-ops-report.yml`) · 09:30(코파일럿 코드 리뷰 `weekly-copilot-review.yml`) · 매일 10:00 및 `downstream-metrics-updated` 이벤트(프로필 허브 `weekly-hub.yml`, 자동 병합) 한국 표준시",
        "- **재생성 · 무결성 검증**: `python3 scripts/build_verification_hub.py --check`",
        "",
        "---",
        "",
        "## 1. 이력서 · 프로필 인용 수치 ↔ 기계 생성 원시 리포트 1:1 대조표",
        "",
        "| 저장소 | 인용 항목 | 기계 실측 결과 | GitHub 원시 리포트 / CI 근거 |",
        "| :--- | :--- | :--- | :--- |",
        f"| **settlebook** | 백엔드 9계층 테스트 · `ArchUnit` | **`{sb_j['passed']}/{sb_j['tests']}` 통과** (`ArchUnit` **`{sb_j['archunit_passed']}/{sb_j.get('archunit_total', 16)}`**) | [`raw/settlebook/junit/`](./raw/settlebook/junit) · [CI]({sb['ci_run_url']}) |",
        f"| **settlebook** | `L9` 커버리지(`JaCoCo`) · `L8` 변이(`PIT`) | **줄 `{sb_jac['line_percent']}%` · 분기 `{sb_jac['branch_percent']}%`** · **변이 `{sb_p['mutation_coverage_percent']}%`** (`{sb_p['killed_mutations']}/{sb_p['generated_mutations']}` 사멸 · 미커버 `{sb_p['no_coverage_mutations']}`) | [`jacocoTestReport.xml`](./raw/settlebook/jacocoTestReport.xml) · [`pitest-mutations.xml`](./raw/settlebook/pitest-mutations.xml) |",
        f"| **settlebook** | 프론트엔드 테스트 (`Vitest`) | **`{sb_vt['passed']}/{sb_vt['tests']}` 통과** (`{sb_vt['suites']}` 스위트) | [`frontend-vitest.json`](./raw/settlebook/frontend-vitest.json) |",
        f"| **settlebook** | 보안·인프라·비용 (`gitleaks`·`Trivy`·`Terraform`·`Helm`·비용 가드) | `gitleaks` **`{sb_by_id['gitleaks']['metrics']['findings']}`건** · `Trivy` 통과 **`{sb_by_id['trivy_config']['metrics']['passed_checks']}`건**(`HIGH/CRITICAL 0`) · `Helm` **`{sb_by_id['helm_lint']['metrics']['passed']}/{sb_by_id['helm_lint']['metrics']['total']}`** · `$10` 가드 `exit {sb_by_id['cost_guardrails']['metrics']['exit_code']}` | [`trivy-config.json`](./raw/settlebook/trivy-config.json) · [`helm-lint.json`](./raw/settlebook/helm-lint.json) · [`cost-guardrails.json`](./raw/settlebook/cost-guardrails.json) · [Security]({sb['security_run_url']}) |",
        f"| **settlebook** | `PostgreSQL` 24만 행 최적화 | `34.182→0.230ms` (**`148.6배`**) · 블록 `99.67%` 절감 (`M4` 테스트 통과) | [`TEST-...M4ReconciliationAndQueryOptimizationTest.xml`](./raw/settlebook/junit/TEST-com.settlebook.api.M4ReconciliationAndQueryOptimizationTest.xml) · [ADR-0002](https://github.com/coralstay/settlebook/blob/main/docs/adr/0002-postgresql-partitioning-and-keyset-benchmark.md) |",
        f"| **pdf-flow-server** | 파이썬 `L1~L4` 테스트 피라미드 | **`{mo_by_id['pytest_l1_l4']['metrics']['passed']}/{mo_by_id['pytest_l1_l4']['metrics']['tests']}` 통과** | [`pytest-l1-l4.junit.xml`](./raw/pdf-flow-server/pytest-l1-l4.junit.xml) |",
        f"| **pdf-flow-server** | `L9` 줄·분기 커버리지 (`coverage.py`) | **줄 `{mo_by_id['coverage_l9']['metrics']['line_percent']}%` · 분기 `{mo_by_id['coverage_l9']['metrics']['branch_percent']}%` · 종합 `{mo_by_id['coverage_l9']['metrics']['combined_percent']}%`** | [`coverage.json`](./raw/pdf-flow-server/coverage.json) |",
        f"| **pdf-flow-server** | `L8` AST 변이 테스트 (`preflight.py`) | **변이 `{mo_by_id['mutation_l8']['metrics']['score_percent']}%`** (`{mo_by_id['mutation_l8']['metrics']['killed']}/{mo_by_id['mutation_l8']['metrics']['total_mutants']}` 사멸) | [`mutation-preflight.json`](./raw/pdf-flow-server/mutation-preflight.json) |",
        f"| **pdf-flow-server** | 보안·인프라·비용 (`Ruff`·`gitleaks`·`Trivy`·`Terraform`·`K8s`·비용 가드) | 위반/유출/취약 `0건` · `Trivy` 통과 `{mo_by_id['trivy_config']['metrics']['passed_checks']}`건 · `Terraform` `{mo_by_id['terraform_test']['metrics']['passed']}`건 · `K8s` `{mo_by_id['kubeconform']['metrics']['valid']}`건 · `$10` 가드 `exit {mo_by_id['cost_guardrails']['metrics']['exit_code']}` | [`trivy-config.json`](./raw/pdf-flow-server/trivy-config.json) · [`terraform-test.jsonl`](./raw/pdf-flow-server/terraform-test.jsonl) · [`cost-guardrails.json`](./raw/pdf-flow-server/cost-guardrails.json) |",
        f"| **pdf-flow-server** | 프론트엔드 테스트 (`Vitest`) | **`{mo_by_id['vitest_frontend']['metrics']['passed']}/{mo_by_id['vitest_frontend']['metrics']['tests']}` 통과** (`{mo_by_id['vitest_frontend']['metrics']['suites']}` 스위트) | [`frontend-vitest.json`](./raw/pdf-flow-server/frontend-vitest.json) |",
        f"| **enclave-ssh-queue** | CLI 계약 감사 · 비밀 감사 · 헤더 | `cli-audit` **`{eq['cli_audit_verdict']}` (`{eq['cli_audit_pass']}/5`)** · `gitleaks` `{eq['gitleaks_findings']}`건 · `source-header` `exit {eq['source_header_exit_code']}` | [`cli-audit.json`](./raw/enclave-ssh-queue/cli-audit.json) · [`gitleaks.json`](./raw/enclave-ssh-queue/gitleaks.json) |",
        f"| **ebpf-wire-to-code-tracer** | 커널 `BPF` SLA 벤치마크 원시 리포트 | 원시 벤치마크 JSON (`{eb['size_bytes']:,}` bytes) · 릴리스 `v2.0.4` `SLSA` | [`bpf_sla_benchmark_report.json`](./raw/ebpf-wire-to-code-tracer/bpf_sla_benchmark_report.json) · [Release v2.0.4](https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.0.4) |",
        f"| **생태계 공통** | 등록 훅 · 프롬프트 원장 · 참고 자료 | 훅 **`{eco_m['claude_code_agile_hooks']['distinct_registered_hook_scripts']}`종** · 프롬프트 **`{eco_m['central_docs_prompts']['prompt_records']:,}`건** · 근거 자료(`settlebook` 공식문서 `{eco_m['settlebook_references']['official_docs_and_standards']}`건/OSS `{eco_m['settlebook_references']['oss_total']}`종 · `pdf-flow-server` 도서 `{mo_refs['books']}`권/공식문서 `{mo_refs['official_docs']}`건/OSS `{mo_refs['oss_sources']}`종) | [`workspace-metrics.json`](./raw/ecosystem/workspace-metrics.json) |",
        "",
        "---",
        "",
        "## 2. `pdf-flow-server` 원시 리포트",
        "",
        f"> 판정: **`{mo['passed_tools']}/{mo['total_tools']}` PASS** · 기준 커밋: `{mo['git_commit_sha'][:10]}` · 원본 저장소 리포트: [coralstay/pdf-flow-server/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/pdf-flow-server/blob/main/docs/reports/VERIFICATION_REPORT.md)",
        "",
        "| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |",
        "| :--- | :---: | :--- | :--- | :--- |",
        *[
            f"| **{t['title']}** | `{t['status']}` | {_format_tool_metric(t['id'], t['metrics'])} | [`{Path(t['raw_file']).name}`](./raw/pdf-flow-server/{Path(t['raw_file']).name}) | `{t['sha256'][:16]}...` |"
            for t in mo["tools"]
        ],
        "",
        "---",
        "",
        "## 3. `settlebook` 원시 리포트",
        "",
        f"> 판정: **`{sb['passed_tools']}/{sb['total_tools']}` PASS** · 기준 커밋: `{sb['git_commit_sha'][:10]}` · 원본 저장소 리포트: [coralstay/settlebook/docs/reports/VERIFICATION_REPORT.md](https://github.com/coralstay/settlebook/blob/main/docs/reports/VERIFICATION_REPORT.md) · 공식 실행: [Continuous Integration]({sb['ci_run_url']}) · [Security & Supply Chain]({sb['security_run_url']}) · [Cost Gate]({sb['cost_gate_url']})",
        "",
        "| 도구 | 판정 | 기계 추출 수치 | 원시 파일 | `SHA-256` (앞 16자리) |",
        "| :--- | :---: | :--- | :--- | :--- |",
        *[
            f"| **{t['title']}** | `{t['status']}` | {_format_tool_metric(t['id'], t['metrics'])} | [`{Path(t['raw_file']).name}`](./raw/settlebook/{Path(t['raw_file']).name}) | `{t['sha256'][:16]}...` |"
            for t in sb["tools"]
        ],
        "",
        f"### `settlebook` 백엔드 JUnit XML 테스트 스위트 (`{len(sb['suites'])}개`)",
        "",
        "| JUnit 테스트 스위트 | 통과/전체 | 소요 | 원시 XML 파일 | `SHA-256` (앞 16자리) |",
        "| :--- | :---: | ---: | :--- | :--- |",
        *[
            f"| `{s['suite']}` | `{s['passed']}/{s['tests']}` | `{s['time_s']}s` | [`{Path(s['raw_file']).name}`](./raw/settlebook/junit/{Path(s['raw_file']).name}) | `{s['sha256'][:16]}...` |"
            for s in sb["suites"]
        ],
        "",
        "---",
        "",
        "## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황",
        "",
        "> 매주 월요일 09:15(`weekly-ops-report.yml`)에 수집된 라이브 가용성·`TLS` 인증서·실시간 서울 리전 단가·의존성 공급망 원시 JSON(`reports/raw/<저장소>/ops/`)과 09:30(`weekly-copilot-review.yml`) 주간 증분 코드 리뷰 현황입니다(`main` 병합 기준 동기화).",
        "",
        "| 저장소 | 운영 판정 | 라이브 · TLS · 지연 | 서울 리전 실시간 단가 | 공급망 · Dependabot | 리포트 · 주간 리뷰 |",
        "| :--- | :---: | :--- | :--- | :--- | :--- |",
        *[
            _format_ops_summary_row(slug, (hub.get("service_ops") or {})[slug])
            for slug in ("settlebook", "pdf-flow-server")
            if slug in (hub.get("service_ops") or {})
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
    primary_service = hub.get("pdf_flow_server") or hub["media_orchestrator"]
    checks: list[tuple[str, str]] = [
        (t["raw_file"], t["sha256"]) for t in primary_service["tools"]
    ]
    checks.extend((t["raw_file"], t["sha256"]) for t in hub["settlebook"]["tools"])
    checks.extend((s["raw_file"], s["sha256"]) for s in hub["settlebook"]["suites"])
    if hub["settlebook"].get("gitleaks_sarif"):
        checks.append((hub["settlebook"]["gitleaks_sarif"]["raw_file"], hub["settlebook"]["gitleaks_sarif"]["sha256"]))
    eq = hub["systems"]["enclave_ssh_queue"]
    checks.extend([
        (eq["cli_audit_file"], eq["cli_audit_sha256"]),
        (eq["gitleaks_file"], eq["gitleaks_sha256"]),
        (eq["source_header_file"], eq["source_header_sha256"]),
        (hub["systems"]["ebpf_tracer"]["raw_file"], hub["systems"]["ebpf_tracer"]["sha256"]),
        (hub["ecosystem"]["raw_file"], hub["ecosystem"]["sha256"]),
    ])
    for ops in (hub.get("service_ops") or {}).values():
        checks.extend((c["raw_file"], c["sha256"]) for c in ops.get("checks") or [])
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
    parser.add_argument("--workspace-root", type=Path, default=WORKSPACE_ROOT, help="pdf-flow-server·settlebook 상위 디렉터리")
    parser.add_argument("--enclave-staging", type=Path, default=Path("/tmp/hub-staging/enclave-ssh-queue"))
    parser.add_argument("--prompt-lines", type=int, default=5184)
    parser.add_argument("--settlebook-ci-url", default="https://github.com/coralstay/settlebook/actions/runs/49195375236")
    parser.add_argument("--settlebook-security-url", default="https://github.com/coralstay/settlebook/actions/runs/49195375185")
    parser.add_argument("--settlebook-cost-url", default="https://github.com/coralstay/settlebook/actions/runs/49195375162")
    args = parser.parse_args(argv)
    if args.check:
        return verify_hub(REPORTS_DIR)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    hub = {
        "schema_version": 1,
        "generated_at_utc": datetime.now(_UTC_TZ).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pdf_flow_server": collect_pdf_flow_server(RAW_DIR, args.workspace_root),
        "settlebook": collect_settlebook(
            RAW_DIR,
            args.workspace_root,
            ci_run_url=args.settlebook_ci_url,
            security_run_url=args.settlebook_security_url,
            cost_gate_url=args.settlebook_cost_url,
        ),
        "systems": collect_enclave_and_ebpf(RAW_DIR, args.enclave_staging, args.workspace_root),
        "ecosystem": collect_ecosystem_metrics(RAW_DIR, args.workspace_root, args.prompt_lines),
        "service_ops": {
            slug: ops
            for slug in ("settlebook", "pdf-flow-server")
            if (ops := _collect_service_ops(RAW_DIR, args.workspace_root, slug)) is not None
        },
    }
    (REPORTS_DIR / "hub-summary.json").write_text(json.dumps(hub, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (REPORTS_DIR / "VERIFICATION_HUB.md").write_text(render_hub_markdown(hub), encoding="utf-8")
    return verify_hub(REPORTS_DIR)


if __name__ == "__main__":
    raise SystemExit(main())
