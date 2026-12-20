#!/usr/bin/env python3
# ---
# title: test_fetch_github_metrics
# description: GitHub GraphQL 공개 지표 정규화기·비공개/프로필 메타 저장소 제외 필터·스키마 검증기 오프라인 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
# ---
# [왜] GraphQL 수집기(fetch_github_metrics.py)가 비공개 저장소나 포크·프로필 메타 저장소 PR을 공개 스냅샷에 혼입시키거나 언어·주간 추세 집계 로직이 깨지는 회귀를 네트워크 없이 차단하기 위해 필요하다.
# [동작] 입력: 합성 GraphQL 페이로드 픽스처 및 커밋된 docs/stats/github-metrics.v1.json -> 처리: 필터링·정렬·백분율·16주 패딩·validate_metrics_snapshot 경계 검증 -> 출력: unittest 통과/실패 결과.
# [확인] python3 -B -m unittest discover -s scripts -p "test_*.py" -v 실행 결과 통과.
# [한계] 실제 GitHub GraphQL API 응답 스키마 변경은 주간 워크플로(weekly-hub.yml) 및 fetch_github_metrics.py 실행으로 별도 검증한다.
"""GitHub GraphQL 공개 지표 수집·정규화기 오프라인 단위 테스트."""

from __future__ import annotations

import copy
import unittest

import fetch_github_metrics as fgm


def _sample_graphql_user() -> dict:
    return {
        "contributionsCollection": {
            "totalCommitContributions": 120,
            "totalPullRequestContributions": 15,
            "totalIssueContributions": 2,
            "totalRepositoryContributions": 4,
            "contributionCalendar": {
                "totalContributions": 141,
                "weeks": [
                    {"contributionDays": [{"date": "2026-12-01", "contributionCount": 10}]},
                    {"contributionDays": [{"date": "2026-12-08", "contributionCount": 0}]},
                    {"contributionDays": [{"date": "2026-12-15", "contributionCount": 25}]},
                ],
            },
        },
        "publicRepos": {
            "totalCount": 3,
            "nodes": [
                {
                    "name": "repo-a",
                    "description": "Public app",
                    "url": "https://github.com/coralstay/repo-a",
                    "isPrivate": False,
                    "isFork": False,
                    "isArchived": False,
                },
                {
                    "name": "secret-leak",
                    "description": "Must be stripped",
                    "url": "https://github.com/coralstay/secret-leak",
                    "isPrivate": True,
                    "isFork": False,
                    "isArchived": False,
                },
                {
                    "name": "fork-repo",
                    "description": "Upstream fork",
                    "url": "https://github.com/coralstay/fork-repo",
                    "isPrivate": False,
                    "isFork": True,
                    "isArchived": False,
                },
            ],
        },
        "publicNonForkRepos": {
            "totalCount": 2,
            "nodes": [
                {
                    "name": "repo-a",
                    "isPrivate": False,
                    "isFork": False,
                    "pushedAt": "2026-12-19T00:00:00Z",
                    "languages": {
                        "edges": [
                            {"size": 700, "node": {"name": "Python", "color": "#3572A5"}},
                            {"size": 300, "node": {"name": "Java", "color": "#b07219"}},
                        ]
                    },
                    "latestRelease": {
                        "tagName": "v1.2.3",
                        "publishedAt": "2026-12-19T12:00:00Z",
                        "url": "https://github.com/coralstay/repo-a/releases/tag/v1.2.3",
                    },
                },
                {
                    "name": "secret-leak",
                    "isPrivate": True,
                    "isFork": False,
                    "pushedAt": "2026-12-20T00:00:00Z",
                    "languages": {"edges": [{"size": 99999, "node": {"name": "Rust", "color": "#dea584"}}]},
                    "latestRelease": {
                        "tagName": "v9.9.9",
                        "publishedAt": "2026-12-20T00:00:00Z",
                        "url": "https://github.com/coralstay/secret-leak/releases/tag/v9.9.9",
                    },
                },
                {
                    "name": "fork-repo",
                    "isPrivate": False,
                    "isFork": True,
                    "pushedAt": "2026-12-18T00:00:00Z",
                    "languages": {"edges": [{"size": 50000, "node": {"name": "Go", "color": "#00ADD8"}}]},
                    "latestRelease": None,
                },
            ],
        },
        "pullRequests": {
            "nodes": [
                {
                    "title": "profile self update",
                    "number": 99,
                    "url": "https://github.com/coralstay/coralstay/pull/99",
                    "mergedAt": "2026-12-20T06:00:00Z",
                    "repository": {"name": "coralstay", "isPrivate": False},
                },
                {
                    "title": "private pr should never leak",
                    "number": 7,
                    "url": "https://github.com/coralstay/infra-cost-radar/pull/7",
                    "mergedAt": "2026-12-20T05:00:00Z",
                    "repository": {"name": "infra-cost-radar", "isPrivate": True},
                },
                {
                    "title": "feat: add | pipe safe title",
                    "number": 12,
                    "url": "https://github.com/coralstay/repo-a/pull/12",
                    "mergedAt": "2026-12-19T10:00:00Z",
                    "repository": {"name": "repo-a", "isPrivate": False},
                },
            ]
        },
    }


class FetchGitHubMetricsUnitTest(unittest.TestCase):
    def test_committed_snapshot_passes_offline_check(self) -> None:
        self.assertEqual(fgm.main(["--check"]), 0)

    def test_build_snapshot_filters_private_forks_and_profile_meta_prs(self) -> None:
        snap = fgm.build_metrics_snapshot(
            _sample_graphql_user(),
            login="coralstay",
            observed_at_utc="2026-12-20T07:00:00Z",
        )
        self.assertEqual(fgm.validate_metrics_snapshot(snap), [])
        self.assertEqual(snap["repositories"]["public_total"], 2)
        self.assertEqual(snap["repositories"]["public_non_fork_total"], 1)
        self.assertEqual(snap["repositories"]["public_fork_total"], 1)
        self.assertEqual([item["name"] for item in snap["repositories"]["public_items"]], ["fork-repo", "repo-a"])
        self.assertEqual(len(snap["contributions_1y"]["weekly_last_16"]), 16)
        self.assertEqual(snap["contributions_1y"]["weekly_last_16"][-3:], [10, 0, 25])
        self.assertEqual(snap["contributions_1y"]["active_weeks"], 2)

        lang_names = [item["name"] for item in snap["languages"]["items"]]
        self.assertEqual(lang_names, ["Python", "Java"])
        self.assertEqual(snap["languages"]["total_bytes"], 1000)

        self.assertEqual(len(snap["latest_releases"]), 1)
        self.assertEqual(snap["latest_releases"][0]["repo"], "repo-a")

        self.assertEqual(len(snap["recent_merged_prs"]), 1)
        self.assertEqual(snap["recent_merged_prs"][0]["repo"], "repo-a")
        self.assertEqual(snap["recent_merged_prs"][0]["number"], 12)

    def test_validate_snapshot_rejects_profile_meta_pr_and_bad_weekly_length(self) -> None:
        snap = fgm.build_metrics_snapshot(
            _sample_graphql_user(),
            login="coralstay",
            observed_at_utc="2026-12-20T07:00:00Z",
        )
        bad = copy.deepcopy(snap)
        bad["recent_merged_prs"].append(
            {
                "repo": "coralstay",
                "number": 1,
                "title": "meta leak",
                "merged_date": "2026-12-20",
                "url": "https://github.com/coralstay/coralstay/pull/1",
            }
        )
        bad["contributions_1y"]["weekly_last_16"] = [1, 2, 3]
        bad["repositories"]["public_items"].append(
            {
                "name": "bad-url",
                "description": "evil",
                "url": "https://evil.example/bad-url",
                "is_fork": False,
                "is_archived": False,
            }
        )
        errors = fgm.validate_metrics_snapshot(bad)
        self.assertTrue(any("coralstay" in e for e in errors))
        self.assertTrue(any("weekly_last_16" in e for e in errors))
        self.assertTrue(any("invalid public repo url" in e for e in errors))
        self.assertTrue(any("public_items count" in e for e in errors))

    def test_preserve_timestamps_if_unchanged_prevents_noop_churn(self) -> None:
        prev = fgm.build_metrics_snapshot(
            _sample_graphql_user(),
            login="coralstay",
            observed_at_utc="2026-12-19T02:00:00Z",
        )
        same_next = fgm.build_metrics_snapshot(
            _sample_graphql_user(),
            login="coralstay",
            observed_at_utc="2026-12-20T02:00:00Z",
        )
        kept = fgm.preserve_timestamps_if_unchanged(same_next, prev)
        self.assertEqual(kept["observed_at_utc"], "2026-12-19T02:00:00Z")
        self.assertEqual(kept["observed_date"], "2026-12-19")

        changed_next = copy.deepcopy(same_next)
        changed_next["contributions_1y"]["total"] += 1
        updated = fgm.preserve_timestamps_if_unchanged(changed_next, prev)
        self.assertEqual(updated["observed_at_utc"], "2026-12-20T02:00:00Z")
        self.assertEqual(updated["observed_date"], "2026-12-20")

    def test_fetch_all_graphql_user_paginates_both_connections(self) -> None:
        calls: list[tuple[str, dict]] = []

        def fake_exec(query: str, variables: dict) -> dict:
            calls.append((query, dict(variables)))
            if query == fgm.GRAPHQL_QUERY:
                base = _sample_graphql_user()
                base["publicRepos"]["pageInfo"] = {"hasNextPage": True, "endCursor": "cur-pub-1"}
                base["publicNonForkRepos"]["pageInfo"] = {"hasNextPage": True, "endCursor": "cur-nf-1"}
                return base
            if query == fgm.PUBLIC_REPOS_PAGE_QUERY:
                self.assertEqual(variables["cursor"], "cur-pub-1")
                return {
                    "publicRepos": {
                        "pageInfo": {"hasNextPage": False, "endCursor": None},
                        "nodes": [
                            {
                                "name": "repo-page2",
                                "description": "Second page public repo",
                                "url": "https://github.com/coralstay/repo-page2",
                                "isPrivate": False,
                                "isFork": False,
                                "isArchived": False,
                            }
                        ],
                    }
                }
            if query == fgm.PUBLIC_NON_FORK_PAGE_QUERY:
                self.assertEqual(variables["cursor"], "cur-nf-1")
                return {
                    "publicNonForkRepos": {
                        "pageInfo": {"hasNextPage": False, "endCursor": None},
                        "nodes": [
                            {
                                "name": "repo-page2",
                                "isPrivate": False,
                                "isFork": False,
                                "pushedAt": "2026-12-20T01:00:00Z",
                                "languages": {"edges": [{"size": 500, "node": {"name": "C", "color": "#555555"}}]},
                                "latestRelease": None,
                            }
                        ],
                    }
                }
            raise AssertionError("Unexpected query")

        merged = fgm.fetch_all_graphql_user("coralstay", fake_exec)
        self.assertEqual(len(calls), 3)
        snap = fgm.build_metrics_snapshot(merged, login="coralstay", observed_at_utc="2026-12-20T07:00:00Z")
        self.assertEqual(fgm.validate_metrics_snapshot(snap), [])
        self.assertEqual(snap["repositories"]["public_total"], 3)
        self.assertEqual(snap["repositories"]["public_non_fork_total"], 2)
        self.assertEqual(
            [item["name"] for item in snap["repositories"]["public_items"]],
            ["fork-repo", "repo-a", "repo-page2"],
        )
        self.assertEqual(snap["languages"]["total_bytes"], 1500)

    def test_daily_sync_workflow_guards_against_open_weekly_hub_pr(self) -> None:
        workflow_path = fgm.REPO_ROOT / ".github" / "workflows" / "sync-profile-metrics.yml"
        text = workflow_path.read_text(encoding="utf-8")
        self.assertIn("chore/weekly-verification-hub", text)
        self.assertIn("steps.check-weekly-pr.outputs.open != 'true'", text)


if __name__ == "__main__":
    unittest.main()
