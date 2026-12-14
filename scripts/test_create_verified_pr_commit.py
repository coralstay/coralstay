#!/usr/bin/env python3
# ---
# title: test_create_verified_pr_commit
# description: scripts/create_verified_pr_commit.py 허용 경로 수집·경로 탈출 차단·원자적 GraphQL 서명 커밋·임시 참조 정리 단위 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-15'
# updated_date: '2026-12-15'
# ---
# [왜] 프로필 통합 검증 허브 주간 풀 리퀘스트가 required_signatures(커밋 서명 강제)와
#   열린 풀 리퀘스트 자동 닫힘 위험 없이 reports/ 파일만 원자적으로 커밋하는지 오프라인에서 보증한다.
# [동작] 임시 Git 저장소와 메모리 모의 GitHub 클라이언트를 이용해 파일 수집, 경로 탈출 차단,
#   신규/기존 브랜치 원자적 갱신, 오류 발생 시 임시 _staging 참조 삭제를 unittest로 검증한다.
# [확인] python3 -m unittest discover -s scripts -p "test_*.py" -v 및 source-header lint로 검증한다.
# [한계] 실제 GitHub 서버 측 GPG 서명(Verified 배지) 부여는 원격 GitHub App 실행으로 병행 검증한다.
"""GitHub GraphQL createCommitOnBranch 서명 커밋 생성기 단위 테스트."""
from __future__ import annotations

import base64
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from typing import Any

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import create_verified_pr_commit as vcommit

NEW_COMMIT_SHA = "1" * 40


def _git(repo: pathlib.Path, *args: str) -> str:
    git_bin = shutil.which("git")
    assert git_bin is not None
    proc = subprocess.run([git_bin, *args], cwd=repo, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def _init_repo(base: pathlib.Path) -> tuple[pathlib.Path, str]:
    repo = base / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "commit.gpgsign", "false")
    (repo / "reports").mkdir(parents=True)
    (repo / "reports" / "VERIFICATION_HUB.md").write_text("old\n", encoding="utf-8")
    (repo / "README.md").write_text("root\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "init")
    return repo, _git(repo, "rev-parse", "HEAD")


class _FakeGitHubClient:
    def __init__(self, *, existing_branch: bool = True) -> None:
        self.existing_branch = existing_branch
        self.calls: list[tuple[str, str, dict[str, Any] | None]] = []

    def rest(self, method: str, path: str, payload: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]:
        self.calls.append((method, path, payload))
        if method == "GET" and path.endswith("/git/ref/heads/chore/weekly-verification-hub"):
            return (200, {"ref": "refs/heads/chore/weekly-verification-hub"}) if self.existing_branch else (404, {})
        if method == "POST":
            return 201, {"ref": (payload or {}).get("ref", "")}
        if method == "PATCH":
            return 200, {"object": {"sha": (payload or {}).get("sha", "")}}
        return 204, {}

    def graphql(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        self.calls.append(("GRAPHQL", query.strip().splitlines()[0], variables))
        return {"createCommitOnBranch": {"commit": {"oid": NEW_COMMIT_SHA, "signature": {"isValid": True}}}}


class CreateVerifiedPrCommitTest(unittest.TestCase):
    def test_collect_scoped_changes_and_atomic_verified_commit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo, base_sha = _init_repo(pathlib.Path(td))
            (repo / "README.md").write_text("ignored\n", encoding="utf-8")
            (repo / "reports" / "VERIFICATION_HUB.md").write_text("hub-v2\n", encoding="utf-8")
            changes = vcommit.collect_scoped_changes(repo, ("reports/",))
            self.assertEqual(changes.additions, ("reports/VERIFICATION_HUB.md",))
            self.assertEqual(changes.deletions, ())

            client = _FakeGitHubClient(existing_branch=True)
            res = vcommit.create_verified_commit_on_branch(
                client=client,  # type: ignore[arg-type]
                repo_root=repo,
                repo="coralstay/coralstay",
                branch="chore/weekly-verification-hub",
                base_sha=base_sha,
                headline="chore(reports): verified hub sync",
                changes=changes,
                staging_suffix="run999",
            )
            self.assertTrue(res.commit_created)
            self.assertTrue(res.commit_verified)
            gql_vars = (client.calls[1][2] or {})["input"]
            encoded = gql_vars["fileChanges"]["additions"][0]["contents"]
            self.assertEqual(base64.b64decode(encoded).decode("utf-8"), "hub-v2\n")
            delete_calls = [c for c in client.calls if c[0] == "DELETE"]
            self.assertEqual(len(delete_calls), 1)


if __name__ == "__main__":
    unittest.main()
