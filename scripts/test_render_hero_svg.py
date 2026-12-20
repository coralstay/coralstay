#!/usr/bin/env python3
# ---
# title: test_render_hero_svg
# description: 라이트·다크 프로필 히어로·Bento·GraphQL 정적 SVG 렌더러 및 README 최근 활동 슬롯의 결정론·XML 유효성·보안 경계·드리프트 검사 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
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
        self.assertIn("52 (50 public)", alt_svg)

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


if __name__ == "__main__":
    unittest.main()
