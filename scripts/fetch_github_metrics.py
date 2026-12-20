#!/usr/bin/env python3
# ---
# title: fetch_github_metrics
# description: GitHub GraphQL API로 공개 저장소 활동·언어 비중·최신 릴리스·코드 병합 요청을 수집해 docs/stats/github-metrics.v1.json 정본으로 저장·검증하는 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
# ---
# [왜] 외부 프로필 통계 서버(github-readme-stats 등) 의존 없이 GitHub GraphQL API 1회 쿼리로 공개 저장소 지표 정본(JSON)을 생성해 오프라인 정적 SVG 렌더러와 분리하기 위해 필요하다.
# [동작] 입력: GitHub GraphQL API(GITHUB_TOKEN/GH_TOKEN 또는 로컬 gh CLI) -> 처리: 공개 저장소 전체 목록(이름·설명·URL·포크·아카이브)·비포크 언어 바이트·16주 스파크라인·최신 릴리스·최근 병합 요청 정규화 및 비공개·프로필 메타 저장소 제외 -> 출력: docs/stats/github-metrics.v1.json 생성 또는 --check 오프라인 스키마·비공개 누출 검증.
# [확인] python3 -B scripts/fetch_github_metrics.py --check 종료 코드 0 및 scripts/test_fetch_github_metrics.py 오프라인 단위 테스트 통과로 확인한다.
# [한계] GitHub Actions 기본 GITHUB_TOKEN은 비공개 저장소 정보를 반환하지 않으므로 공개 저장소 단일 기준으로 수집하며(커서 페이지네이션 최대 20페이지=2,000개 상한), 일일·주간 워크플로(sync-profile-metrics.yml·weekly-hub.yml) 또는 수동 실행 시점에 갱신된다.
"""GitHub GraphQL 공개 지표 수집기(명령형 셸) 및 결정론적 정규화기(함수형 코어)."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any, Callable
import urllib.error
import urllib.request

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = REPO_ROOT / "docs" / "stats" / "github-metrics.v1.json"
DEFAULT_LOGIN = "coralstay"
GRAPHQL_ENDPOINT = "https://api.github.com/graphql"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    publicRepos: repositories(
      first: 100
      ownerAffiliations: OWNER
      privacy: PUBLIC
      orderBy: {field: NAME, direction: ASC}
    ) {
      totalCount
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        description
        url
        isPrivate
        isFork
        isArchived
      }
    }
    publicNonForkRepos: repositories(
      first: 100
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: {field: PUSHED_AT, direction: DESC}
    ) {
      totalCount
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        isPrivate
        isFork
        pushedAt
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
        latestRelease {
          tagName
          publishedAt
          url
        }
      }
    }
    pullRequests(first: 30, states: MERGED, orderBy: {field: UPDATED_AT, direction: DESC}) {
      nodes {
        title
        number
        url
        mergedAt
        repository {
          name
          isPrivate
        }
      }
    }
  }
}
""".strip()

PUBLIC_REPOS_PAGE_QUERY = """
query($login: String!, $cursor: String!) {
  user(login: $login) {
    publicRepos: repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      privacy: PUBLIC
      orderBy: {field: NAME, direction: ASC}
    ) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        description
        url
        isPrivate
        isFork
        isArchived
      }
    }
  }
}
""".strip()

PUBLIC_NON_FORK_PAGE_QUERY = """
query($login: String!, $cursor: String!) {
  user(login: $login) {
    publicNonForkRepos: repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: {field: PUSHED_AT, direction: DESC}
    ) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        isPrivate
        isFork
        pushedAt
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
        latestRelease {
          tagName
          publishedAt
          url
        }
      }
    }
  }
}
""".strip()


def build_metrics_snapshot(
    user_payload: dict[str, Any],
    *,
    login: str = DEFAULT_LOGIN,
    observed_at_utc: str | None = None,
    max_recent_prs: int = 6,
    max_languages: int = 6,
) -> dict[str, Any]:
    """Convert raw GraphQL user object into deterministic public-only metrics snapshot."""
    observed = observed_at_utc or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    observed_date = observed[:10]

    contrib = user_payload.get("contributionsCollection") or {}
    cal = contrib.get("contributionCalendar") or {}
    raw_weeks = cal.get("weeks") or []
    weekly_totals = [
        sum(int(day.get("contributionCount", 0)) for day in (week.get("contributionDays") or []))
        for week in raw_weeks
    ]
    active_weeks = sum(1 for total in weekly_totals if total > 0)
    weekly_last_16 = weekly_totals[-16:] if len(weekly_totals) >= 16 else (
        [0] * (16 - len(weekly_totals)) + weekly_totals
    )

    public_block = user_payload.get("publicRepos") or {}
    raw_public_nodes = public_block.get("nodes")
    public_items_by_name: dict[str, dict[str, Any]] = {}
    if isinstance(raw_public_nodes, list):
        for node in raw_public_nodes:
            if not node or node.get("isPrivate", False):
                continue
            name = str(node.get("name") or "").strip()
            if not name:
                continue
            url = str(node.get("url") or f"https://github.com/{login}/{name}").strip()
            desc = " ".join(str(node.get("description") or "").split())
            public_items_by_name[name] = {
                "name": name,
                "description": desc,
                "url": url,
                "is_fork": bool(node.get("isFork", False)),
                "is_archived": bool(node.get("isArchived", False)),
            }
    public_items = sorted(public_items_by_name.values(), key=lambda item: (item["name"].lower(), item["name"]))
    raw_public_total = int(public_block.get("totalCount", len(public_items)))
    if isinstance(raw_public_nodes, list):
        public_repo_count = len(public_items)
    else:
        public_repo_count = raw_public_total
    public_fork_count = sum(1 for item in public_items if item["is_fork"])

    non_fork_block = user_payload.get("publicNonForkRepos") or {}
    repo_nodes = [
        node
        for node in (non_fork_block.get("nodes") or [])
        if node and not node.get("isPrivate", False) and not node.get("isFork", False)
    ]

    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    releases: list[dict[str, str]] = []

    for node in repo_nodes:
        rel = node.get("latestRelease")
        if rel and rel.get("tagName") and rel.get("url"):
            releases.append(
                {
                    "repo": str(node["name"]),
                    "tag": str(rel["tagName"]),
                    "published_date": str(rel.get("publishedAt") or "")[:10],
                    "url": str(rel["url"]),
                }
            )
        edges = ((node.get("languages") or {}).get("edges")) or []
        for edge in edges:
            size = int(edge.get("size") or 0)
            lang_node = edge.get("node") or {}
            name = str(lang_node.get("name") or "").strip()
            if not name or size <= 0:
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + size
            if name not in lang_colors:
                lang_colors[name] = str(lang_node.get("color") or "#8b949e")

    total_lang_bytes = sum(lang_bytes.values())
    ranked_langs = sorted(lang_bytes.items(), key=lambda kv: (-kv[1], kv[0]))
    top_langs = ranked_langs[:max_languages]
    other_bytes = sum(size for _, size in ranked_langs[max_languages:])

    languages_out: list[dict[str, Any]] = []
    for name, size in top_langs:
        pct = round((size * 100.0 / total_lang_bytes), 2) if total_lang_bytes > 0 else 0.0
        languages_out.append(
            {
                "name": name,
                "bytes": size,
                "percent": pct,
                "color": lang_colors.get(name, "#8b949e"),
            }
        )
    if other_bytes > 0 and total_lang_bytes > 0:
        languages_out.append(
            {
                "name": "Other",
                "bytes": other_bytes,
                "percent": round((other_bytes * 100.0 / total_lang_bytes), 2),
                "color": "#8b949e",
            }
        )

    releases.sort(key=lambda item: (item["published_date"], item["repo"]), reverse=True)

    pr_nodes = ((user_payload.get("pullRequests") or {}).get("nodes")) or []
    recent_prs: list[dict[str, Any]] = []
    for pr in pr_nodes:
        if not pr:
            continue
        repo_info = pr.get("repository") or {}
        repo_name = str(repo_info.get("name") or "").strip()
        if not repo_name or repo_info.get("isPrivate", True):
            continue
        if repo_name == login:
            continue
        recent_prs.append(
            {
                "repo": repo_name,
                "number": int(pr["number"]),
                "title": " ".join(str(pr.get("title") or "").split()),
                "merged_date": str(pr.get("mergedAt") or "")[:10],
                "url": str(pr["url"]),
            }
        )
        if len(recent_prs) >= max_recent_prs:
            break

    return {
        "schema_version": 1,
        "source": "github_graphql_public",
        "login": login,
        "observed_at_utc": observed,
        "observed_date": observed_date,
        "repositories": {
            "public_total": public_repo_count,
            "public_non_fork_total": len(repo_nodes),
            "public_fork_total": public_fork_count,
            "public_items": public_items,
        },
        "contributions_1y": {
            "total": int(cal.get("totalContributions", 0)),
            "commits": int(contrib.get("totalCommitContributions", 0)),
            "pull_requests": int(contrib.get("totalPullRequestContributions", 0)),
            "issues": int(contrib.get("totalIssueContributions", 0)),
            "repositories": int(contrib.get("totalRepositoryContributions", 0)),
            "active_weeks": active_weeks,
            "weekly_last_16": weekly_last_16,
        },
        "languages": {
            "total_bytes": total_lang_bytes,
            "items": languages_out,
        },
        "latest_releases": releases,
        "recent_merged_prs": recent_prs,
    }


def validate_metrics_snapshot(data: dict[str, Any]) -> list[str]:
    """Validate structure and public-only privacy boundaries of github-metrics.v1.json."""
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("source") != "github_graphql_public":
        errors.append("source must be github_graphql_public")
    login = str(data.get("login") or "")
    if not login:
        errors.append("missing login")
    repos = data.get("repositories") or {}
    public_total = int(repos.get("public_total", -1))
    public_non_fork = int(repos.get("public_non_fork_total", -1))
    public_fork = int(repos.get("public_fork_total", -1))
    if public_total < 0 or public_non_fork < 0 or public_fork < 0:
        errors.append("invalid repository counts")
    public_items = repos.get("public_items")
    if not isinstance(public_items, list):
        errors.append("repositories.public_items must be a list")
    else:
        seen_names: set[str] = set()
        counted_forks = 0
        expected_prefix = f"https://github.com/{login}/"
        for item in public_items:
            if not isinstance(item, dict):
                errors.append("repositories.public_items entry must be an object")
                continue
            name = str(item.get("name") or "").strip()
            url = str(item.get("url") or "")
            if not name:
                errors.append("repositories.public_items entry missing name")
            elif name in seen_names:
                errors.append(f"duplicate public repo entry: {name}")
            else:
                seen_names.add(name)
            if not url.startswith(expected_prefix):
                errors.append(f"invalid public repo url: {url}")
            if not isinstance(item.get("is_fork"), bool) or not isinstance(item.get("is_archived"), bool):
                errors.append(f"invalid boolean flags for public repo: {name}")
            elif item["is_fork"]:
                counted_forks += 1
            if not isinstance(item.get("description"), str):
                errors.append(f"invalid description type for public repo: {name}")
        if len(public_items) != public_total:
            errors.append(f"public_items count ({len(public_items)}) != public_total ({public_total})")
        if counted_forks != public_fork:
            errors.append(f"public_fork_total ({public_fork}) != counted forks ({counted_forks})")
    contrib = data.get("contributions_1y") or {}
    weekly = contrib.get("weekly_last_16")
    if not isinstance(weekly, list) or len(weekly) != 16 or any(not isinstance(x, int) or x < 0 for x in weekly):
        errors.append("weekly_last_16 must be a list of 16 non-negative integers")
    langs = data.get("languages") or {}
    if not isinstance(langs.get("items"), list) or int(langs.get("total_bytes", -1)) < 0:
        errors.append("invalid languages block")
    for rel in data.get("latest_releases") or []:
        if not str(rel.get("url", "")).startswith("https://github.com/"):
            errors.append(f"invalid release url: {rel.get('url')}")
    for pr in data.get("recent_merged_prs") or []:
        if pr.get("repo") == login:
            errors.append(f"profile meta repo '{login}' must be excluded from recent_merged_prs")
        if not str(pr.get("url", "")).startswith("https://github.com/"):
            errors.append(f"invalid pr url: {pr.get('url')}")
    return errors


def _execute_graphql_http(token: str, query: str, variables: dict[str, Any]) -> dict[str, Any]:
    """Execute one GitHub GraphQL query using stdlib urllib with Bearer token."""
    body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_ENDPOINT,
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/vnd.github+json",
            "User-Agent": "coralstay-profile-metrics/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if payload.get("errors"):
        raise RuntimeError(f"GraphQL errors: {payload['errors']}")
    user = (payload.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GraphQL response missing data.user for variables={variables}")
    return user


def _execute_graphql_gh(query: str, variables: dict[str, Any]) -> dict[str, Any]:
    """Execute one GitHub GraphQL query via local authenticated gh CLI."""
    cmd = ["gh", "api", "graphql", "-f", f"query={query}"]
    for key, value in variables.items():
        cmd.extend(["-f", f"{key}={value}"])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"gh api graphql failed: {proc.stderr.strip()}")
    payload = json.loads(proc.stdout)
    if payload.get("errors"):
        raise RuntimeError(f"GraphQL errors: {payload['errors']}")
    user = (payload.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GraphQL response missing data.user for variables={variables}")
    return user


def fetch_all_graphql_user(
    login: str,
    execute_query: Callable[[str, dict[str, Any]], dict[str, Any]],
    *,
    max_pages: int = 20,
) -> dict[str, Any]:
    """Fetch initial GraphQL user payload and paginate public repository connections beyond 100 items."""
    user = execute_query(GRAPHQL_QUERY, {"login": login})
    for field_name, page_query in (
        ("publicRepos", PUBLIC_REPOS_PAGE_QUERY),
        ("publicNonForkRepos", PUBLIC_NON_FORK_PAGE_QUERY),
    ):
        block = user.get(field_name)
        if not isinstance(block, dict):
            continue
        nodes = list(block.get("nodes") or [])
        page_info = block.get("pageInfo") or {}
        pages_fetched = 1
        while page_info.get("hasNextPage") and page_info.get("endCursor"):
            if pages_fetched >= max_pages:
                raise RuntimeError(f"Pagination limit ({max_pages}) exceeded for {field_name}")
            next_user = execute_query(
                page_query,
                {"login": login, "cursor": str(page_info["endCursor"])},
            )
            next_block = next_user.get(field_name) or {}
            nodes.extend(next_block.get("nodes") or [])
            page_info = next_block.get("pageInfo") or {}
            pages_fetched += 1
        block["nodes"] = nodes
        block["pageInfo"] = page_info
    return user


def fetch_graphql_via_http(login: str, token: str) -> dict[str, Any]:
    """Fetch paginated GraphQL payload using stdlib urllib with Bearer token."""
    return fetch_all_graphql_user(login, lambda q, v: _execute_graphql_http(token, q, v))


def fetch_graphql_via_gh(login: str) -> dict[str, Any]:
    """Fetch paginated GraphQL payload via local authenticated gh CLI."""
    return fetch_all_graphql_user(login, _execute_graphql_gh)


SEMANTIC_METRIC_KEYS = (
    "schema_version",
    "source",
    "login",
    "repositories",
    "contributions_1y",
    "languages",
    "latest_releases",
    "recent_merged_prs",
)


def preserve_timestamps_if_unchanged(
    snapshot: dict[str, Any],
    previous: dict[str, Any] | None,
) -> dict[str, Any]:
    """Avoid timestamp-only commit churn when all semantic GraphQL metrics are identical."""
    if not previous or validate_metrics_snapshot(previous):
        return snapshot
    if all(snapshot.get(k) == previous.get(k) for k in SEMANTIC_METRIC_KEYS):
        merged = dict(snapshot)
        merged["observed_at_utc"] = previous["observed_at_utc"]
        merged["observed_date"] = previous["observed_date"]
        return merged
    return snapshot


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fetch or validate GitHub GraphQL metrics snapshot.")
    parser.add_argument("--login", default=DEFAULT_LOGIN, help="GitHub account login")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Snapshot JSON output path")
    parser.add_argument("--check", action="store_true", help="Validate committed snapshot JSON offline")
    args = parser.parse_args(argv)

    if args.check:
        if not args.output.is_file():
            print(f"[github-metrics] FAIL: missing snapshot {args.output}", file=sys.stderr)
            return 1
        data = json.loads(args.output.read_text(encoding="utf-8"))
        errors = validate_metrics_snapshot(data)
        if errors:
            print(f"[github-metrics] FAIL: {'; '.join(errors)}", file=sys.stderr)
            return 1
        print(
            f"[github-metrics] PASS: public_repos={data['repositories']['public_total']} "
            f"contrib_1y={data['contributions_1y']['total']} "
            f"langs={len(data['languages']['items'])} prs={len(data['recent_merged_prs'])}"
        )
        return 0

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if token:
        user_payload = fetch_graphql_via_http(args.login, token)
    else:
        user_payload = fetch_graphql_via_gh(args.login)

    snapshot = build_metrics_snapshot(user_payload, login=args.login)
    if args.output.is_file():
        try:
            previous = json.loads(args.output.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            previous = None
        snapshot = preserve_timestamps_if_unchanged(snapshot, previous)
    errors = validate_metrics_snapshot(snapshot)
    if errors:
        print(f"[github-metrics] FAIL: generated invalid snapshot: {'; '.join(errors)}", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[github-metrics] WROTE: {args.output.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
