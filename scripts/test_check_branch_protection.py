#!/usr/bin/env python3
# ---
# title: test_check_branch_protection
# description: scripts/check_branch_protection.py의 GitHub main 브랜치 보호 드리프트 탐지 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-17'
# updated_date: '2026-12-17'
# ---
# [왜] 외부 네트워크 없이도 허브 저장소 브랜치 보호 정책 약화 회귀를 단위 테스트로 차단해야 한다.
# [동작] 모의 브랜치 보호 JSON으로 정상 PASS 및 정책 해제 시 FAIL 판정을 검증한다.
# [확인] python3 -m unittest discover -s scripts -p "test_*.py" -v로 검증한다.
# [한계] 실제 원격 보호 상태는 scripts/check_branch_protection.py 라이브 실행으로 확인한다.
"""scripts/check_branch_protection.py 단위 테스트."""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_branch_protection as cbp  # noqa: E402


def _strict_protection() -> dict:
    return {
        "required_status_checks": {
            "strict": True,
            "contexts": list(cbp.EXPECTED_REQUIRED_CHECKS),
        },
        "enforce_admins": {"enabled": True},
        "required_signatures": {"enabled": True},
        "required_linear_history": {"enabled": True},
        "allow_force_pushes": {"enabled": False},
        "allow_deletions": {"enabled": False},
    }


class HubBranchProtectionUnitTest(unittest.TestCase):
    def test_strict_passes_and_weakened_fails(self) -> None:
        self.assertEqual(cbp.evaluate_branch_protection(_strict_protection())["overall_status"], "PASS")
        weak = copy.deepcopy(_strict_protection())
        weak["enforce_admins"]["enabled"] = False
        weak["required_status_checks"]["contexts"] = []
        report = cbp.evaluate_branch_protection(weak)
        self.assertEqual(report["overall_status"], "FAIL")
        self.assertEqual(len(report["failures"]), 2)


if __name__ == "__main__":
    unittest.main()
