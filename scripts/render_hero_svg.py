#!/usr/bin/env python3
# ---
# title: render_hero_svg
# description: GitHub 프로필 대문용 라이트·다크 테마 대응 정적 SVG 히어로 배너 생성 및 무결성 검증 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
# ---
# [왜] GitHub 프로필 README는 인라인 CSS와 외부 스크립트를 차단하므로 외부 배지 서버 의존 없이 라이트·다크 테마에 자동 대응하는 정적 SVG 히어로 배너를 결정론적으로 생성·검증하기 위해 필요하다.
# [동작] 입력: 테마 팔레트(dark/light)와 프로필 요약 상수 -> 처리: 스크립트·원격 URL 0건의 정적 SVG 문자열 조립 -> 출력: assets/hero-dark.svg 및 assets/hero-light.svg 생성 또는 --check 바이트 일치 검증.
# [확인] python3 scripts/render_hero_svg.py --check 종료 코드 0, scripts/test_render_hero_svg.py 통과 및 rsvg-convert PNG 육안 검수로 확인한다.
# [한계] 히어로 내 저장소·프로젝트·문헌 수치는 선언 상수이므로 구조 변경 시 본 스크립트를 갱신·재실행해야 하며, OS별 한글 글꼴 폭 차이를 고려해 텍스트 폭을 보수적으로 배치한다.
"""GitHub 프로필 대문용 라이트·다크 정적 SVG 히어로 배너 렌더러."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys
from xml.sax.saxutils import escape

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"

WIDTH = 880
HEIGHT = 216

SANS_FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR',sans-serif"
MONO_FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


@dataclass(frozen=True)
class ThemePalette:
    name: str
    bg_start: str
    bg_mid: str
    bg_end: str
    border: str
    dot_grid: str
    dot_opacity: str
    glow_primary: str
    glow_primary_opacity: str
    glow_secondary: str
    glow_secondary_opacity: str
    accent_start: str
    accent_end: str
    eyebrow: str
    title: str
    subtitle_main: str
    subtitle_muted: str
    pill_bg: str
    pill_border: str
    pill_text: str
    chip_bg: str
    chip_border: str
    chip_label: str
    chip_value: str
    node_bg: str
    node_border: str
    node_text: str
    connector: str
    dot_blue: str
    dot_green: str
    dot_amber: str
    dot_purple: str


DARK_THEME = ThemePalette(
    name="dark",
    bg_start="#0d1117",
    bg_mid="#111827",
    bg_end="#0d1117",
    border="#30363d",
    dot_grid="#30363d",
    dot_opacity="0.45",
    glow_primary="#58a6ff",
    glow_primary_opacity="0.14",
    glow_secondary="#3fb950",
    glow_secondary_opacity="0.08",
    accent_start="#58a6ff",
    accent_end="#3fb950",
    eyebrow="#58a6ff",
    title="#f0f6fc",
    subtitle_main="#e6edf3",
    subtitle_muted="#8b949e",
    pill_bg="#132a1c",
    pill_border="#2ea043",
    pill_text="#3fb950",
    chip_bg="#161b22",
    chip_border="#30363d",
    chip_label="#8b949e",
    chip_value="#e6edf3",
    node_bg="#161b22",
    node_border="#30363d",
    node_text="#c9d1d9",
    connector="#484f58",
    dot_blue="#58a6ff",
    dot_green="#3fb950",
    dot_amber="#d29922",
    dot_purple="#bc8cff",
)

LIGHT_THEME = ThemePalette(
    name="light",
    bg_start="#ffffff",
    bg_mid="#f6f8fa",
    bg_end="#ffffff",
    border="#d0d7de",
    dot_grid="#cbd5e1",
    dot_opacity="0.55",
    glow_primary="#0969da",
    glow_primary_opacity="0.07",
    glow_secondary="#1f883d",
    glow_secondary_opacity="0.05",
    accent_start="#0969da",
    accent_end="#1f883d",
    eyebrow="#0969da",
    title="#1f2328",
    subtitle_main="#24292f",
    subtitle_muted="#57606a",
    pill_bg="#dafbe1",
    pill_border="#2da44e",
    pill_text="#1a7f37",
    chip_bg="#ffffff",
    chip_border="#d0d7de",
    chip_label="#57606a",
    chip_value="#1f2328",
    node_bg="#ffffff",
    node_border="#d0d7de",
    node_text="#24292f",
    connector="#8c959f",
    dot_blue="#0969da",
    dot_green="#1a7f37",
    dot_amber="#9a6700",
    dot_purple="#8250df",
)


def render_hero_svg(theme: ThemePalette) -> str:
    """Render a deterministic static SVG hero banner for the given theme."""
    t = theme
    chips = [
        (38, 192, t.dot_blue, "REPOS", "46 (44 public)"),
        (242, 192, t.dot_green, "PROJECTS", "7 · 2 labs"),
        (446, 192, t.dot_amber, "AI LAB", "2 ongoing"),
        (650, 192, t.dot_purple, "CANON", "48 papers"),
    ]
    chip_elements = []
    for x, width, dot_color, label, value in chips:
        chip_elements.append(
            f'  <g transform="translate({x}, 162)">\n'
            f'    <rect width="{width}" height="30" rx="7" fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>\n'
            f'    <circle cx="14" cy="15" r="3.5" fill="{dot_color}"/>\n'
            f'    <text x="25" y="19" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" fill="{t.chip_label}">{escape(label)}</text>\n'
            f'    <text x="{width - 12}" y="19" text-anchor="end" font-family="{MONO_FONT}" font-size="11" font-weight="600" fill="{t.chip_value}">{escape(value)}</text>\n'
            f"  </g>"
        )

    nodes = [
        (36, t.dot_blue, "SPEC · KNOWLEDGE"),
        (80, t.dot_purple, "DETERMINISTIC GATE"),
        (124, t.dot_green, "VERIFIED OUTPUT"),
    ]
    node_elements = []
    for y, dot_color, label in nodes:
        node_elements.append(
            f'  <g transform="translate(666, {y})">\n'
            f'    <rect width="176" height="28" rx="7" fill="{t.node_bg}" stroke="{t.node_border}" stroke-width="1"/>\n'
            f'    <circle cx="15" cy="14" r="3.5" fill="{dot_color}"/>\n'
            f'    <text x="27" y="18" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" fill="{t.node_text}">{escape(label)}</text>\n'
            f"  </g>"
        )

    chips_svg = "\n".join(chip_elements)
    nodes_svg = "\n".join(node_elements)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" '
        f'aria-label="coralstay — 확률적 대형 언어 모델에게 코딩을 맡길 때 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가">\n'
        f"  <title>coralstay — Deterministic Control, Verified Systems, Agent Harness</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="card-clip-{t.name}">\n'
        f'      <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="14"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="bg-grad-{t.name}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.bg_start}"/>\n'
        f'      <stop offset="55%" stop-color="{t.bg_mid}"/>\n'
        f'      <stop offset="100%" stop-color="{t.bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="accent-bar-{t.name}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{t.accent_start}"/>\n'
        f'      <stop offset="45%" stop-color="{t.accent_end}"/>\n'
        f'      <stop offset="100%" stop-color="{t.accent_end}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="glow-a-{t.name}" cx="82%" cy="18%" r="48%">\n'
        f'      <stop offset="0%" stop-color="{t.glow_primary}" stop-opacity="{t.glow_primary_opacity}"/>\n'
        f'      <stop offset="100%" stop-color="{t.glow_primary}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f'    <radialGradient id="glow-b-{t.name}" cx="18%" cy="92%" r="42%">\n'
        f'      <stop offset="0%" stop-color="{t.glow_secondary}" stop-opacity="{t.glow_secondary_opacity}"/>\n'
        f'      <stop offset="100%" stop-color="{t.glow_secondary}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f'    <pattern id="dots-{t.name}" width="24" height="24" patternUnits="userSpaceOnUse">\n'
        f'      <circle cx="2" cy="2" r="1" fill="{t.dot_grid}" fill-opacity="{t.dot_opacity}"/>\n'
        f"    </pattern>\n"
        f"  </defs>\n"
        f'  <g clip-path="url(#card-clip-{t.name})">\n'
        f'    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg-grad-{t.name})"/>\n'
        f'    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#dots-{t.name})"/>\n'
        f'    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow-a-{t.name})"/>\n'
        f'    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow-b-{t.name})"/>\n'
        f'    <rect x="0" y="0" width="{WIDTH}" height="2.5" fill="url(#accent-bar-{t.name})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="14" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <text x="38" y="42" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="{t.eyebrow}">DETERMINISTIC CONTROL · VERIFIED SYSTEMS · AGENT HARNESS</text>\n'
        f'  <text x="38" y="84" font-family="{SANS_FONT}" font-size="34" font-weight="700" letter-spacing="-0.6" fill="{t.title}">coralstay</text>\n'
        f'  <g transform="translate(200, 61)">\n'
        f'    <rect width="128" height="24" rx="12" fill="{t.pill_bg}" stroke="{t.pill_border}" stroke-width="1"/>\n'
        f'    <circle cx="13" cy="12" r="3.5" fill="{t.pill_text}"/>\n'
        f'    <text x="23" y="15.8" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" fill="{t.pill_text}">docsync v2 PASS</text>\n'
        f"  </g>\n"
        f'  <text x="38" y="118" font-family="{SANS_FONT}" font-size="13.5" font-weight="600" fill="{t.subtitle_main}">확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때,</text>\n'
        f'  <text x="38" y="139" font-family="{SANS_FONT}" font-size="13.5" font-weight="400" fill="{t.subtitle_muted}">어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?</text>\n'
        f'  <line x1="754" y1="64" x2="754" y2="77" stroke="{t.connector}" stroke-width="1.2"/>\n'
        f'  <polygon points="750.5,75 757.5,75 754,80" fill="{t.connector}"/>\n'
        f'  <line x1="754" y1="108" x2="754" y2="121" stroke="{t.connector}" stroke-width="1.2"/>\n'
        f'  <polygon points="750.5,119 757.5,119 754,124" fill="{t.connector}"/>\n'
        f"{nodes_svg}\n"
        f"{chips_svg}\n"
        f"</svg>\n"
    )


def expected_outputs() -> dict[Path, str]:
    return {
        ASSETS_DIR / "hero-dark.svg": render_hero_svg(DARK_THEME),
        ASSETS_DIR / "hero-light.svg": render_hero_svg(LIGHT_THEME),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render or check profile hero SVG banners.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs match renderer output.")
    args = parser.parse_args(argv)

    outputs = expected_outputs()
    if args.check:
        mismatches = []
        for path, content in outputs.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                mismatches.append(str(path.relative_to(REPO_ROOT)))
        if mismatches:
            print(f"[hero-svg] DRIFT: {', '.join(mismatches)}", file=sys.stderr)
            return 1
        print("[hero-svg] PASS: hero-dark.svg and hero-light.svg match renderer output")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[hero-svg] WROTE: {path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
