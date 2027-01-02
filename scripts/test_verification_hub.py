#!/usr/bin/env python3
# ---
# title: test_verification_hub
# description: build_verification_hub.py의 56개 원시 아티팩트 SHA-256 무결성 검증·변조 탐지 및 ci/weekly-hub 워크플로 계약 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-14'
# updated_date: '2026-12-23'
# ---
# [왜] GitHub 프로필 통합 검증 허브의 원시 파일 해시 대조 및 매일 10:00 KST·이벤트 기반 자동 동기화·자동 병합 워크플로가
#   수동 편집이나 설정 드리프트로 깨지지 않도록 표준 라이브러리 단위 테스트로 상시 검증한다.
# [동작] 커밋된 reports/의 56개 원시 파일 무결성 통과, 임시 복사본에서 마크다운·원시 파일 변조 시 실패 반환,
#   그리고 .github/workflows/ci.yml 및 weekly-hub.yml의 스케줄·러너·PR 기반 동기화 계약을 단언한다.
# [확인] python3 -m unittest discover -s scripts -p "test_*.py" -v 및 weekly-hub.yml 실행으로 검증한다.
# [한계] 실제 GitHub 공개 저장소 클론 및 푸시 동작은 weekly-hub.yml 원격 실행으로 병행 검증한다.
"""GitHub 통합 실측 리포트 허브 및 주간 동기화 워크플로 단위 테스트."""
from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PROFILE_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROFILE_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_verification_hub as hub_mod  # noqa: E402


class VerificationHubUnitTest(unittest.TestCase):
    def test_committed_hub_passes_integrity_check(self) -> None:
        self.assertEqual(hub_mod.verify_hub(PROFILE_ROOT / "reports"), 0)

    def test_hub_verify_detects_markdown_and_raw_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_profile = Path(tmp)
            shutil.copytree(PROFILE_ROOT / "reports", fake_profile / "reports")
            orig_root = hub_mod.PROFILE_ROOT
            try:
                hub_mod.PROFILE_ROOT = fake_profile
                reports_dir = fake_profile / "reports"
                self.assertEqual(hub_mod.verify_hub(reports_dir), 0)

                hub_md = reports_dir / "VERIFICATION_HUB.md"
                original_md = hub_md.read_text(encoding="utf-8")
                hub_md.write_text(original_md + "\nmanual edit\n", encoding="utf-8")
                self.assertEqual(hub_mod.verify_hub(reports_dir), 1)

                hub_md.write_text(original_md, encoding="utf-8")
                target_raw = reports_dir / "raw" / "pdf-flow-server" / "ruff.json"
                target_raw.write_text('[{"code":"E999"}]\n', encoding="utf-8")
                self.assertEqual(hub_mod.verify_hub(reports_dir), 1)
            finally:
                hub_mod.PROFILE_ROOT = orig_root

    def test_weekly_hub_workflow_contract(self) -> None:
        sha_re = re.compile(r"^[0-9a-f]{40}$")
        for wf_path in sorted((PROFILE_ROOT / ".github" / "workflows").glob("*.yml")):
            wf_text = wf_path.read_text(encoding="utf-8")
            for used in re.findall(r"uses:\s*([^\s#]+)", wf_text):
                if used.startswith("./"):
                    continue
                self.assertIn("@", used, f"{wf_path.name}: missing ref ({used})")
                _, ref = used.rsplit("@", 1)
                self.assertRegex(ref, sha_re, f"{wf_path.name}: must pin immutable 40-char SHA ({used})")

        ci_path = PROFILE_ROOT / ".github" / "workflows" / "ci.yml"
        self.assertTrue(ci_path.is_file())
        ci_text = ci_path.read_text(encoding="utf-8")
        for token in (
            "runs-on: ubuntu-24.04",
            "actions/checkout@",
            "gitleaks/gitleaks-action@",
            "actionlint",
            "build_verification_hub.py --check",
            "unittest discover",
        ):
            self.assertIn(token, ci_text, f"ci.yml missing {token}")

        wf_path = PROFILE_ROOT / ".github" / "workflows" / "weekly-hub.yml"
        self.assertTrue(wf_path.is_file())
        text = wf_path.read_text(encoding="utf-8")
        for token in (
            'cron: "0 1 * * *"',
            "repository_dispatch:",
            "downstream-metrics-updated",
            "dry_run",
            "runs-on: ubuntu-24.04",
            "actions/checkout@",
            "actions/create-github-app-token@",
            "PR_APP_CLIENT_ID",
            "PR_APP_PRIVATE_KEY",
            "scripts/create_verified_pr_commit.py",
            "https://github.com/coralstay/app-basisbook.git",
            "https://github.com/coralstay/app-settlebook.git",
            "build_verification_hub.py --check",
            "render_hero_svg.py --check",
            "unittest discover",
            "WEEKLY_PR_BOT_TOKEN",
            "gh pr create",
            "gh pr edit",
            "--auto --squash --delete-branch",
        ):
            self.assertIn(token, text, f"weekly-hub.yml missing {token}")

        hub_md = (PROFILE_ROOT / "reports" / "VERIFICATION_HUB.md").read_text(encoding="utf-8")
        for heading in (
            "## 2. `pdf-flow-server` 원시 리포트",
            "## 3. `settlebook` 원시 리포트",
            "## 4. 서비스 운영 기계 리포트 및 주간 코드 리뷰 현황",
            "| **settlebook** |",
            "| **pdf-flow-server** |",
        ):
            self.assertIn(heading, hub_md, f"VERIFICATION_HUB.md missing fixed anchor heading: {heading}")

    def test_collect_service_ops_resolves_toy_project_subpath(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            ws_root = tmp_path / "workspace"
            raw_root = tmp_path / "profile" / "reports" / "raw"
            ops_dir = ws_root / "toy-project" / "settlebook" / "docs" / "ops-reports"
            (ops_dir / "raw").mkdir(parents=True, exist_ok=True)
            check_file = ops_dir / "raw" / "live-probe.json"
            check_file.write_text('{"ok": true}\n', encoding="utf-8")
            (ops_dir / "summary.json").write_text(
                json.dumps(
                    {
                        "repository": "coralstay/settlebook",
                        "overall_status": "PASS",
                        "passed_checks": 1,
                        "total_checks": 1,
                        "checks": [
                            {
                                "id": "live_probe",
                                "title": "Live Probe",
                                "status": "PASS",
                                "metrics": {"endpoints_passed": 2, "endpoints_total": 2},
                                "raw_file": "docs/ops-reports/raw/live-probe.json",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            orig_root = hub_mod.PROFILE_ROOT
            try:
                hub_mod.PROFILE_ROOT = tmp_path / "profile"
                ops = hub_mod._collect_service_ops(raw_root, ws_root, "settlebook")
            finally:
                hub_mod.PROFILE_ROOT = orig_root
            self.assertIsNotNone(ops)
            assert ops is not None
            self.assertEqual(ops["passed_checks"], 1)
            self.assertEqual(len(ops["checks"]), 1)
            self.assertEqual(ops["checks"][0]["raw_file"], "reports/raw/settlebook/ops/live-probe.json")


if __name__ == "__main__":
    unittest.main()
