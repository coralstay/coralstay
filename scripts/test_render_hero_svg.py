#!/usr/bin/env python3
# ---
# title: test_render_hero_svg
# description: 라이트·다크 슬림 헤더 및 GraphQL 활동·언어 정적 SVG 렌더러와 README 슬롯의 결정론·XML 유효성·보안 경계·드리프트 검사 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-28'
# ---
# [왜] 커밋된 슬림 헤더(assets/header-*.svg)·GraphQL 차트(assets/cards/*.svg)와 README 블록·인라인 슬롯(github-metrics, tracked-values)이 렌더러·스냅샷과 어긋나거나 고아 SVG·배지·외부 URL·스크립트 태그가 혼입되는 회귀를 CI 단계에서 차단하기 위해 필요하다.
# [동작] 입력: render_hero_svg 모듈, docs/stats/github-metrics.v1.json, docs/stats/tracked-values.v1.json, assets/*.svg, assets/cards/*.svg, badges/*.svg, README.md -> 처리: XML 파싱, 보안 경계, --check 일치, 동적 PASS/FAIL·인라인 슬롯 치환 및 미선언·미사용·미닫힘 거부, 로컬 원장 재계산, README 자산·배지 1:1 참조 대조 -> 출력: unittest 통과/실패 결과.
# [확인] python3 -B -m unittest discover -s scripts -p "test_*.py" -v 실행 결과 통과.
# [한계] 실제 브라우저·운영체제별 픽셀 단위 시각 렌더링 차이는 본 단위 테스트 범위 밖이며 rsvg-convert PNG 육안 검수로 별도 확인한다.
"""라이트·다크 슬림 헤더, GraphQL 활동·언어 SVG 차트 및 README 슬롯 단위 테스트."""

from __future__ import annotations

import copy
from pathlib import Path
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET

import render_hero_svg


class RenderHeroSvgUnitTest(unittest.TestCase):
    def test_committed_svgs_and_readme_slot_match_renderer_and_are_valid_static_xml(self) -> None:
        self.assertEqual(render_hero_svg.main(["--check"]), 0)
        outputs = render_hero_svg.expected_outputs()
        self.assertEqual(len(outputs), 2 + len(render_hero_svg.all_card_slugs()) * 2)
        for path, content in outputs.items():
            self.assertTrue(path.is_file(), f"Missing SVG asset: {path}")
            self.assertEqual(path.read_text(encoding="utf-8"), content)
            root = ET.fromstring(content)
            self.assertTrue(root.tag.endswith("svg"))
            lowered = content.lower()
            self.assertNotIn("<script", lowered)
            self.assertNotIn("javascript:", lowered)
            self.assertNotIn("https://", lowered)
            self.assertNotIn("http://", lowered.replace("http://www.w3.org/2000/svg", ""))

    def test_slim_header_and_graphql_charts_reflect_dynamic_metrics(self) -> None:
        base_metrics = render_hero_svg.load_github_metrics()
        alt_metrics = copy.deepcopy(base_metrics)
        alt_metrics["repositories"]["public_total"] = 51
        alt_metrics["repositories"]["public_non_fork_total"] = 48
        alt_metrics["contributions_1y"]["total"] = 5432
        alt_metrics["contributions_1y"]["commits"] = 4999
        alt_metrics["contributions_1y"]["pull_requests"] = 421

        pass_header = render_hero_svg.render_slim_header_svg(
            render_hero_svg.DARK_THEME, hub_status="PASS", metrics=alt_metrics
        )
        fail_header = render_hero_svg.render_slim_header_svg(
            render_hero_svg.LIGHT_THEME, hub_status="FAIL", metrics=alt_metrics
        )
        self.assertIn("docsync v2 PASS", pass_header)
        self.assertIn("2 core systems", pass_header)
        self.assertIn("51 public repos", pass_header)
        self.assertIn("docsync v2 FAIL", fail_header)
        self.assertIn(render_hero_svg.LIGHT_THEME.tones["red"][0], fail_header)

        for theme in (render_hero_svg.DARK_THEME, render_hero_svg.LIGHT_THEME):
            activity_svg = render_hero_svg.render_activity_card_svg(theme, alt_metrics)
            self.assertIn("5,432", activity_svg)
            self.assertIn("커밋 4,999 · 병합 요청 421", activity_svg)
            self.assertIn("51 repos", activity_svg)

            lang_svg = render_hero_svg.render_languages_card_svg(theme, alt_metrics)
            self.assertIn("공개 비포크 언어 비중 (상위 6 · 48개)", lang_svg)
            self.assertIn("Release: ", lang_svg)

        self.assertEqual(render_hero_svg.load_hub_overall_status(), "PASS")

    def test_repo_directory_syncs_new_repos_omits_removed_marks_forks_and_escapes_html(self) -> None:
        metrics = {
            "observed_date": "2026-12-20",
            "repositories": {
                "public_total": 4,
                "public_non_fork_total": 2,
                "public_fork_total": 2,
                "public_items": [
                    {
                        "name": "curated-live",
                        "description": "Remote desc ignored when curated",
                        "url": "https://github.com/coralstay/curated-live",
                        "is_fork": False,
                        "is_archived": True,
                    },
                    {
                        "name": "curated-fork",
                        "description": "Forked tool",
                        "url": "https://github.com/coralstay/curated-fork",
                        "is_fork": True,
                        "is_archived": False,
                    },
                    {
                        "name": "brand-new-app",
                        "description": "Contains <script>tag</script>",
                        "url": "https://github.com/coralstay/brand-new-app",
                        "is_fork": False,
                        "is_archived": False,
                    },
                    {
                        "name": "upstream-fork",
                        "description": "Forked library",
                        "url": "https://github.com/coralstay/upstream-fork",
                        "is_fork": True,
                        "is_archived": False,
                    },
                ],
            },
        }
        directory = {
            "schema_version": 1,
            "sections": [
                {
                    "id": "main",
                    "title": "핵심 저장소",
                    "repos": [
                        {"name": "curated-live", "summary": "정리된 한국어 소개입니다."},
                        {"name": "curated-fork", "summary": "큐레이션된 포크 도구입니다."},
                        {"name": "deleted-or-private", "summary": "사라진 저장소는 출력되면 안 됩니다."},
                    ],
                }
            ],
            "fallback_sections": {
                "non_fork_title": "기타 공개 저장소",
                "fork_title": "외부 포크 · 참조 저장소",
            },
        }
        rendered = render_hero_svg.render_repo_directory_markdown(metrics, directory=directory)
        self.assertIn("<code>4 (비포크 2 · 포크 2)</code>", rendered)
        self.assertIn("### 핵심 저장소 (2개)", rendered)
        self.assertIn("정리된 한국어 소개입니다. *(아카이브)*", rendered)
        self.assertIn("큐레이션된 포크 도구입니다. *(포크)*", rendered)
        self.assertNotIn("deleted-or-private", rendered)
        self.assertIn("### 기타 공개 저장소 (1개)", rendered)
        self.assertIn("Contains &lt;script&gt;tag&lt;/script&gt;", rendered)
        self.assertIn("### 외부 포크 · 참조 저장소 (1개)", rendered)
        self.assertIn("[**`upstream-fork`**](https://github.com/coralstay/upstream-fork): Forked library", rendered)

        live_metrics = render_hero_svg.load_github_metrics()
        live_rendered = render_hero_svg.render_repo_directory_markdown(live_metrics)
        bullet_count = len(re.findall(r"^- \[\*\*`[^`]+`\*\*\]", live_rendered, flags=re.MULTILINE))
        self.assertEqual(bullet_count, live_metrics["repositories"]["public_total"])

    def test_recent_activity_markdown_escapes_pipes_and_renders_tables(self) -> None:
        metrics = copy.deepcopy(render_hero_svg.load_github_metrics())
        metrics["recent_merged_prs"][0]["title"] = "fix: handle a | b cleanly"
        rendered = render_hero_svg.render_recent_activity_markdown(metrics)
        self.assertIn("### 최신 태그 릴리스", rendered)
        self.assertIn("### 최근 공개 코드·도구 병합 요청", rendered)
        self.assertIn("handle a \\| b cleanly", rendered)

    def test_readme_cards_and_assets_are_bijective(self) -> None:
        readme_text = (render_hero_svg.REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("./assets/header-dark.svg", readme_text)
        self.assertIn("./assets/header-light.svg", readme_text)
        root_asset_svgs = {p.name for p in render_hero_svg.ASSETS_DIR.glob("*.svg")}
        self.assertEqual(root_asset_svgs, {"header-dark.svg", "header-light.svg"})

        referenced = re.findall(r"\./assets/cards/([a-z0-9-]+)-(dark|light)\.svg", readme_text)
        dark_slugs = {slug for slug, mode in referenced if mode == "dark"}
        light_slugs = {slug for slug, mode in referenced if mode == "light"}
        expected_slugs = render_hero_svg.all_card_slugs()
        self.assertEqual(dark_slugs, expected_slugs)
        self.assertEqual(light_slugs, expected_slugs)

        committed_card_files = {p.name for p in render_hero_svg.CARDS_DIR.glob("*.svg")}
        expected_card_files = {
            f"{slug}-{mode}.svg"
            for slug in expected_slugs
            for mode in ("dark", "light")
        }
        self.assertEqual(committed_card_files, expected_card_files)

    def test_all_badges_in_badges_dir_are_referenced(self) -> None:
        readme_text = (render_hero_svg.REPO_ROOT / "README.md").read_text(encoding="utf-8")
        badges_dir = render_hero_svg.REPO_ROOT / "badges"
        for svg_path in sorted(badges_dir.glob("*.svg")):
            self.assertIn(f"./badges/{svg_path.name}", readme_text, f"Unreferenced badge SVG: {svg_path.name}")

    def test_inline_github_metrics_and_tracked_value_slots_sync_and_reject_drift(self) -> None:
        sample_metrics = {
            "observed_date": "2026-12-28",
            "repositories": {
                "public_total": 46,
                "public_non_fork_total": 43,
                "public_fork_total": 3,
                "public_items": [
                    {
                        "name": "ebpf-wire-to-code-tracer",
                        "description": "tracer",
                        "url": "https://github.com/coralstay/ebpf-wire-to-code-tracer",
                        "is_fork": False,
                        "is_archived": False,
                    }
                ],
            },
            "contributions_1y": {"commits": 4304, "pull_requests": 522},
            "latest_releases": [
                {
                    "repo": "ebpf-wire-to-code-tracer",
                    "tag": "v2.1.0",
                    "published_date": "2026-12-28",
                    "url": "https://github.com/coralstay/ebpf-wire-to-code-tracer/releases/tag/v2.1.0",
                }
            ],
            "recent_merged_prs": [],
        }
        sample_directory = {
            "schema_version": 1,
            "sections": [
                {
                    "id": "core",
                    "title": "핵심",
                    "repos": [
                        {
                            "name": "ebpf-wire-to-code-tracer",
                            "summary": "커널 관측 도구(`kray`, `{latest_release_tag}`)입니다.",
                        }
                    ],
                }
            ],
            "fallback_sections": {"non_fork_title": "기타", "fork_title": "포크"},
        }
        sample_tracked = {
            "schema_version": 1,
            "values": {
                "demo.items": {
                    "fields": {"count": 1234},
                    "template": "`{count:,}`개",
                    "variants": {"short": "{count}"},
                    "source_repo": "coralstay/demo",
                    "source_path": "README.md",
                    "last_verified_date": "2026-12-28",
                    "refresh_mode": "manual",
                }
            },
        }
        sample_markdown = "\n".join(
            [
                "<!-- gm:public.repos -->stale<!-- /gm:public.repos -->",
                "<!-- gm:activity.1y.link -->stale<!-- /gm:activity.1y.link -->",
                "<!-- gm:kray.release.badge -->stale<!-- /gm:kray.release.badge -->",
                "<!-- gm:kray.release.link -->stale<!-- /gm:kray.release.link -->",
                "<!-- tv:demo.items -->stale<!-- /tv:demo.items --> · <!-- tv:demo.items:short -->stale<!-- /tv:demo.items:short -->",
                "예시 코드 스팬: `<!-- tv:undeclared -->raw<!-- /tv:undeclared -->`",
                "```markdown",
                "<!-- gm:undeclared -->raw<!-- /gm:undeclared -->",
                "```",
                render_hero_svg.METRICS_SLOT_START,
                "old",
                render_hero_svg.METRICS_SLOT_END,
                render_hero_svg.REPO_DIRECTORY_SLOT_START,
                "old",
                render_hero_svg.REPO_DIRECTORY_SLOT_END,
            ]
        ) + "\n"

        synced = render_hero_svg.sync_readme_slots(
            sample_markdown,
            sample_metrics,
            directory=sample_directory,
            tracked_values=sample_tracked,
        )
        self.assertIn("<!-- gm:public.repos -->**`46`개**(`비포크 43` · `포크 3`)<!-- /gm:public.repos -->", synced)
        self.assertIn("`4,304`커밋 · `522` 병합 요청", synced)
        self.assertIn("<!-- gm:kray.release.badge -->`릴리스 v2.1.0`<!-- /gm:kray.release.badge -->", synced)
        self.assertIn("(`kray`, `v2.1.0`)", synced)
        self.assertIn("<!-- tv:demo.items -->`1,234`개<!-- /tv:demo.items -->", synced)
        self.assertIn("<!-- tv:demo.items:short -->1234<!-- /tv:demo.items:short -->", synced)
        self.assertIn("`<!-- tv:undeclared -->raw<!-- /tv:undeclared -->`", synced)

        with self.assertRaises(ValueError):
            render_hero_svg._replace_inline_marker_slots(
                "<!-- tv:unknown -->x<!-- /tv:unknown -->\n",
                "tv",
                {"demo.items": "1"},
            )
        with self.assertRaises(ValueError):
            render_hero_svg._replace_inline_marker_slots(
                "<!-- tv:demo.items -->unclosed\n",
                "tv",
                {"demo.items": "1"},
            )
        with self.assertRaises(ValueError):
            render_hero_svg._replace_inline_marker_slots(
                "no slots here\n",
                "tv",
                {"demo.items": "1"},
            )

    def test_refresh_local_tracked_values_and_inventory_report(self) -> None:
        base_tracked = {
            "schema_version": 1,
            "values": {
                "dev_toolchain.registered_repos": {
                    "fields": {"count": 0},
                    "template": "**`{count}`개**",
                    "source_repo": "coralstay/dev-toolchain",
                    "source_path": "workspace/repos.tsv",
                    "last_verified_date": "2026-12-01",
                    "refresh_mode": "local_repos_tsv",
                },
                "bin.tools_total": {
                    "fields": {"count": 0},
                    "template": "`{count}`종",
                    "source_repo": "coralstay/bin",
                    "source_path": "README.md",
                    "last_verified_date": "2026-12-01",
                    "refresh_mode": "local_bin_symlinks",
                },
            },
        }
        with tempfile.TemporaryDirectory() as temp_dir_name:
            workspace_root = Path(temp_dir_name)
            repos_tsv = workspace_root / "dev-tools" / "dev-toolchain" / "workspace" / "repos.tsv"
            repos_tsv.parent.mkdir(parents=True, exist_ok=True)
            repos_tsv.write_text("# comment\nrepo-a\turl-a\tantigravity\nrepo-b\turl-b\tclaude\n", encoding="utf-8")
            bin_dir = workspace_root / "bin"
            bin_dir.mkdir(parents=True, exist_ok=True)
            target_file = workspace_root / "tool.py"
            target_file.write_text("#!/usr/bin/env python3\n", encoding="utf-8")
            (bin_dir / "tool-a").symlink_to(target_file)
            (bin_dir / "tool-b").symlink_to(target_file)
            (bin_dir / "README.md").write_text("not a symlink\n", encoding="utf-8")

            refreshed, updated_keys = render_hero_svg.refresh_local_tracked_values(
                base_tracked,
                workspace_root,
                today_iso="2026-12-28",
            )
            self.assertEqual(refreshed["values"]["dev_toolchain.registered_repos"]["fields"]["count"], 2)
            self.assertEqual(refreshed["values"]["bin.tools_total"]["fields"]["count"], 2)
            self.assertEqual(refreshed["values"]["bin.tools_total"]["last_verified_date"], "2026-12-28")
            self.assertEqual(updated_keys, ["dev_toolchain.registered_repos=2", "bin.tools_total=2"])

        inventory_output = render_hero_svg.format_tracked_inventory(
            render_hero_svg.load_github_metrics(),
            render_hero_svg.load_tracked_values(),
        )
        self.assertIn("[engine=github-metrics (daily GraphQL)]", inventory_output)
        self.assertIn("[engine=tracked-values (docs/stats/tracked-values.v1.json)]", inventory_output)
        self.assertIn("[engine=docsync (daily/weekly hub-summary.v1.json)]", inventory_output)


if __name__ == "__main__":
    unittest.main()
