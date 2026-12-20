#!/usr/bin/env python3
# ---
# title: test_render_hero_svg
# description: 라이트·다크 프로필 히어로 SVG 렌더러의 결정론·XML 유효성·보안 경계·드리프트 검사 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
# ---
# [왜] 커밋된 정적 히어로 SVG 자산(assets/hero-dark.svg, assets/hero-light.svg)이 렌더러와 어긋나거나 유효하지 않은 XML·외부 URL·스크립트 태그가 혼입되는 회귀를 CI 단계에서 차단하기 위해 필요하다.
# [동작] 입력: render_hero_svg 모듈과 assets/hero-{dark,light}.svg -> 처리: XML 파싱, <script>/http 외부 참조 차단, --check 종료 코드 검증 -> 출력: unittest 통과/실패 결과.
# [확인] python3 -B -m unittest discover -s scripts -p "test_*.py" -v 실행 결과 통과.
# [한계] 실제 브라우저·운영체제별 픽셀 단위 시각 렌더링 차이는 본 단위 테스트 범위 밖이며 rsvg-convert로 별도 확인한다.
"""라이트·다크 프로필 히어로 SVG 렌더러 단위 테스트."""

from __future__ import annotations

import unittest
import xml.etree.ElementTree as ET

import render_hero_svg


class RenderHeroSvgUnitTest(unittest.TestCase):
    def test_committed_hero_svgs_match_renderer_and_are_valid_static_xml(self) -> None:
        self.assertEqual(render_hero_svg.main(["--check"]), 0)
        outputs = render_hero_svg.expected_outputs()
        self.assertEqual(len(outputs), 2 + len(render_hero_svg.BENTO_CARDS) * 2)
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

    def test_hero_status_reflects_hub_summary_pass_and_fail(self) -> None:
        pass_svg = render_hero_svg.render_hero_svg(render_hero_svg.DARK_THEME, hub_status="PASS")
        fail_svg = render_hero_svg.render_hero_svg(render_hero_svg.DARK_THEME, hub_status="FAIL")
        self.assertIn("docsync v2 PASS", pass_svg)
        self.assertIn("docsync v2 FAIL", fail_svg)
        self.assertIn(render_hero_svg.DARK_THEME.tones["red"][0], fail_svg)
        self.assertEqual(render_hero_svg.load_hub_overall_status(), "PASS")


if __name__ == "__main__":
    unittest.main()
