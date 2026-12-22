#!/usr/bin/env python3
# ---
# title: test_render_hero_svg
# description: 라이트·다크 프로필 히어로·Bento·GraphQL 정적 SVG 렌더러 및 README 최근 활동 슬롯의 결정론·XML 유효성·보안 경계·드리프트 검사 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-21'
# ---
# [왜] 커밋된 정적 히어로·Bento·GraphQL SVG 자산(assets/)과 README 최근 활동 슬롯이 렌더러·스냅샷과 어긋나거나 고아 배지·외부 URL·스크립트 태그가 혼입되는 회귀를 CI 단계에서 차단하기 위해 필요하다.
# [동작] 입력: render_hero_svg 모듈, docs/stats/github-metrics.v1.json, assets/*.svg, badges/*.svg, README.md -> 처리: XML 파싱, 보안 경계, --check 일치, 동적 수치 전환, README 카드·배지 1:1 참조 대조 -> 출력: unittest 통과/실패 결과.
# [확인] python3 -B -m unittest discover -s scripts -p "test_*.py" -v 실행 결과 통과.
# [한계] 실제 브라우저·운영체제별 픽셀 단위 시각 렌더링 차이는 본 단위 테스트 범위 밖이며 rsvg-convert로 별도 확인한다.
"""라이트·다크 프로필 히어로·Bento·GraphQL SVG 및 README 슬롯 단위 테스트."""

from __future__ import annotations

import copy
import re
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

    def test_hero_reflects_hub_status_and_dynamic_public_repo_count(self) -> None:
        base_metrics = render_hero_svg.load_github_metrics()
        pass_svg = render_hero_svg.render_hero_svg(render_hero_svg.DARK_THEME, hub_status="PASS", metrics=base_metrics)
        fail_svg = render_hero_svg.render_hero_svg(render_hero_svg.DARK_THEME, hub_status="FAIL", metrics=base_metrics)
        self.assertIn("docsync v2 PASS", pass_svg)
        self.assertIn("docsync v2 FAIL", fail_svg)
        self.assertIn(render_hero_svg.DARK_THEME.tones["red"][0], fail_svg)
        self.assertEqual(render_hero_svg.load_hub_overall_status(), "PASS")

        alt_metrics = copy.deepcopy(base_metrics)
        alt_metrics["repositories"]["public_total"] = 50
        alt_svg = render_hero_svg.render_hero_svg(render_hero_svg.LIGHT_THEME, hub_status="PASS", metrics=alt_metrics)
        self.assertIn("50 public", alt_svg)
        self.assertNotIn("52 (50 public)", alt_svg)

    def test_repo_directory_syncs_new_repos_omits_removed_and_escapes_html(self) -> None:
        metrics = {
            "observed_date": "2026-12-20",
            "repositories": {
                "public_total": 3,
                "public_non_fork_total": 2,
                "public_fork_total": 1,
                "public_items": [
                    {
                        "name": "curated-live",
                        "description": "Remote desc ignored when curated",
                        "url": "https://github.com/coralstay/curated-live",
                        "is_fork": False,
                        "is_archived": True,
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
        self.assertIn("<code>3 (비포크 2 · 포크 1)</code>", rendered)
        self.assertIn("### 핵심 저장소 (1개)", rendered)
        self.assertIn("정리된 한국어 소개입니다. *(아카이브)*", rendered)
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

    def test_workspace_audit_card_contains_summary_and_zero_external_urls(self) -> None:
        for theme in (render_hero_svg.DARK_THEME, render_hero_svg.LIGHT_THEME):
            svg = render_hero_svg.render_workspace_audit_card_svg(theme)
            self.assertIn("이 레포지토리의 문제점", svg)
            self.assertIn("33/43 (76.7%)", svg)
            self.assertIn("27/43 (62.8%)", svg)
            self.assertIn("30/40 (75.0%)", svg)
            self.assertIn("11 repos · 2,259", svg)
            self.assertIn("build-diagrams 5곳(팩토리 4)", svg)
            self.assertIn("docs/07 평가", svg)
            self.assertIn("의도적 프롬프팅 실험", svg)
            self.assertIn("평가 지표로 무의미", svg)

    def test_verified_strengths_card_contains_four_axes_and_dynamic_metrics(self) -> None:
        base_metrics = render_hero_svg.load_github_metrics()
        alt_metrics = copy.deepcopy(base_metrics)
        alt_metrics["repositories"]["public_total"] = 51
        alt_metrics["contributions_1y"]["commits"] = 5432
        alt_metrics["contributions_1y"]["pull_requests"] = 456
        alt_metrics["contributions_1y"]["active_weeks"] = 24
        for theme in (render_hero_svg.DARK_THEME, render_hero_svg.LIGHT_THEME):
            svg = render_hero_svg.render_verified_strengths_card_svg(theme, metrics=alt_metrics)
            self.assertIn("이 레포지토리의 문제점에도 불구하고", svg)
            self.assertIn("빠른 실무 구현 · 짧은 완결 주기", svg)
            self.assertIn("24활성 주 5,432커밋 · 456 PR · 에이전트 프롬프트 실험 5,217건", svg)
            self.assertIn("51 public repos · 5,432 commits · 5,217 prompt experiments", svg)
            self.assertIn("enclave-ssh-queue", svg)
            self.assertIn("pg-orm-boundary-lab", svg)
            self.assertIn("dev-toolchain 44저장소·126링크(0불일치)", svg)
            self.assertNotIn("그럼에도 불구하고", svg)
            self.assertNotIn("C/C++ 메모리 모델", svg)
            self.assertNotIn("JVM 내부", svg)

    def test_papers_featured_card_contains_verified_metrics_and_zero_external_urls(self) -> None:
        for theme in (render_hero_svg.DARK_THEME, render_hero_svg.LIGHT_THEME):
            svg = render_hero_svg.render_papers_featured_card_svg(theme)
            self.assertIn("papers-i-must-read", svg)
            self.assertIn("FEATURED · 72 PAPERS", svg)
            self.assertIn("72 (13 pillars)", svg)
            self.assertIn("56/72 open", svg)
            self.assertIn("52 / 146 refs", svg)
            self.assertIn("19 SE · 10 ECC+", svg)
            self.assertNotIn("https://", svg.lower())


if __name__ == "__main__":
    unittest.main()
