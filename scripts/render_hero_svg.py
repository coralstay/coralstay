#!/usr/bin/env python3
# ---
# title: render_hero_svg
# description: GitHub 프로필 대문용 라이트·다크 슬림 헤더 SVG 1종(880×110)과 GraphQL 활동·언어 차트 SVG 2종 생성 및 README 슬롯 동기화·검증 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-22'
# ---
# [왜] 표와 2열 Bento 격자를 제거한 1열 에디토리얼 대문에서 상단 정체성 요약(슬림 헤더 880×110)과 텍스트만으로 표현하기 어려운 16주 활동 스파크라인·언어 비중 차트 2종을 외부 통계 서버 의존 없이 라이트·다크 정적 SVG로 생성하고 README 자동 슬롯과 바이트 단위로 동기화하기 위해 필요하다.
# [동작] 입력: 테마 팔레트(dark/light), docs/docsync/hub-summary.v1.json(overall_status·스냅샷 수), docs/stats/github-metrics.v1.json(GraphQL 공개 스냅샷), docs/stats/repo-directory.json(공개 저장소 소개 사전) -> 처리: 스크립트·원격 URL 0건의 슬림 헤더 2장 + GraphQL 활동·언어 차트 4장(총 6장) 및 README 최근 활동·공개 저장소 디렉터리 슬롯 조립 -> 출력: assets/header-*.svg, assets/cards/github-*.svg, README.md 슬롯 갱신 또는 --check 바이트 일치 검증.
# [확인] python3 -B scripts/render_hero_svg.py --check 종료 코드 0, unittest 통과(XML 유효성·보안 경계·PASS/FAIL 동적 수치·신규 포크 자동 편입·README 자산·배지 1:1 대조) 및 rsvg-convert PNG 육안 검수로 확인한다.
# [한계] docsync 판정·스냅샷 수와 활동·언어·릴리스·병합 요청·공개 저장소 목록은 커밋된 JSON 스냅샷 기준이며, 스냅샷 기준일 이후 신규 공개 저장소는 다음 일일 자동 동기화 실행 시 자동 편입된다.
"""GitHub 프로필 대문용 라이트·다크 슬림 헤더, GraphQL 활동·언어 차트 SVG 및 README 슬롯 렌더러."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import sys
from typing import Any
from xml.sax.saxutils import escape

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
CARDS_DIR = ASSETS_DIR / "cards"
README_PATH = REPO_ROOT / "README.md"
HUB_SUMMARY_PATH = REPO_ROOT / "docs" / "docsync" / "hub-summary.v1.json"
GITHUB_METRICS_PATH = REPO_ROOT / "docs" / "stats" / "github-metrics.v1.json"
REPO_DIRECTORY_PATH = REPO_ROOT / "docs" / "stats" / "repo-directory.json"

HEADER_WIDTH = 880
HEADER_HEIGHT = 110
CARD_WIDTH = 432
CARD_HEIGHT = 140

METRICS_SLOT_START = '<!-- github-metrics:start id="recent.activity" -->'
METRICS_SLOT_END = '<!-- github-metrics:end id="recent.activity" -->'
REPO_DIRECTORY_SLOT_START = '<!-- github-metrics:start id="repo.directory" -->'
REPO_DIRECTORY_SLOT_END = '<!-- github-metrics:end id="repo.directory" -->'

SANS_FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR',sans-serif"
MONO_FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

GRAPHQL_CARD_SLUGS: tuple[str, ...] = ("github-activity", "github-languages")


@dataclass(frozen=True)
class ThemePalette:
    name: str
    card_bg_start: str
    card_bg_end: str
    border: str
    divider: str
    title: str
    subtitle_main: str
    subtitle_muted: str
    footer_text: str
    arrow_color: str
    tones: dict[str, tuple[str, str, str]]


DARK_THEME = ThemePalette(
    name="dark",
    card_bg_start="#121822",
    card_bg_end="#0d1117",
    border="#30363d",
    divider="#21262d",
    title="#f0f6fc",
    subtitle_main="#e6edf3",
    subtitle_muted="#8b949e",
    footer_text="#8b949e",
    arrow_color="#6e7681",
    tones={
        "green": ("#3fb950", "#132a1c", "#2ea043"),
        "blue": ("#58a6ff", "#122136", "#388bfd"),
        "amber": ("#e3b341", "#2c220f", "#bb8009"),
        "red": ("#f85149", "#341517", "#da3633"),
    },
)

LIGHT_THEME = ThemePalette(
    name="light",
    card_bg_start="#ffffff",
    card_bg_end="#f6f8fa",
    border="#d0d7de",
    divider="#e5e9ef",
    title="#1f2328",
    subtitle_main="#24292f",
    subtitle_muted="#57606a",
    footer_text="#57606a",
    arrow_color="#8c959f",
    tones={
        "green": ("#1a7f37", "#dafbe1", "#2da44e"),
        "blue": ("#0969da", "#ddf4ff", "#54aeff"),
        "amber": ("#9a6700", "#fff8c5", "#d4a72c"),
        "red": ("#cf222e", "#ffebe9", "#fa4549"),
    },
)


def all_card_slugs() -> set[str]:
    """Return every chart SVG slug managed under assets/cards/."""
    return set(GRAPHQL_CARD_SLUGS)


def load_hub_summary(summary_path: Path = HUB_SUMMARY_PATH) -> dict[str, Any]:
    """Read docsync hub verdict and snapshot totals from committed JSON summary."""
    if not summary_path.is_file():
        return {"overall_status": "UNKNOWN", "repository_count": 0, "passed_snapshots": 0, "total_snapshots": 0}
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    verdict = str(data.get("overall_status", "UNKNOWN")).strip().upper()
    if verdict not in {"PASS", "FAIL", "WARN"}:
        verdict = "UNKNOWN"
    repos = data.get("repositories")
    repo_count = len(repos) if isinstance(repos, (dict, list)) else int(data.get("repository_count", 0))
    passed = int(data.get("passed_snapshots", 0))
    total = int(data.get("total_snapshots", 0))
    if isinstance(repos, dict) and total == 0:
        for entry in repos.values():
            if isinstance(entry, dict):
                passed += int(entry.get("passed_snapshots", 0))
                total += int(entry.get("total_snapshots", 0))
    return {
        "overall_status": verdict,
        "repository_count": repo_count,
        "passed_snapshots": passed,
        "total_snapshots": total,
    }


def load_hub_overall_status(summary_path: Path = HUB_SUMMARY_PATH) -> str:
    """Read overall docsync hub verdict from committed JSON summary."""
    return str(load_hub_summary(summary_path)["overall_status"])


def load_github_metrics(metrics_path: Path = GITHUB_METRICS_PATH) -> dict[str, Any]:
    """Load committed GitHub GraphQL public profile metrics snapshot."""
    if not metrics_path.is_file():
        raise FileNotFoundError(f"Missing GitHub metrics snapshot: {metrics_path}")
    return json.loads(metrics_path.read_text(encoding="utf-8"))


def load_repo_directory(directory_path: Path = REPO_DIRECTORY_PATH) -> dict[str, Any]:
    """Load curated public repository directory metadata."""
    if not directory_path.is_file():
        raise FileNotFoundError(f"Missing repo directory catalog: {directory_path}")
    return json.loads(directory_path.read_text(encoding="utf-8"))


def render_slim_header_svg(
    theme: ThemePalette,
    hub_status: str | None = None,
    metrics: dict[str, Any] | None = None,
    hub_summary: dict[str, Any] | None = None,
) -> str:
    """Render compact 880x110 profile header SVG for the table-free editorial layout."""
    t = theme
    summary = hub_summary if hub_summary is not None else load_hub_summary()
    verdict = (hub_status or str(summary.get("overall_status") or "UNKNOWN")).upper()
    metrics_data = metrics if metrics is not None else load_github_metrics()
    repos = metrics_data.get("repositories") or {}
    public_total = int(repos.get("public_total", 46))
    observed_date = str(metrics_data.get("observed_date") or "")

    hub_repos = int(summary.get("repository_count", 12))
    hub_passed = int(summary.get("passed_snapshots", 41))
    hub_total = int(summary.get("total_snapshots", 41))

    blue_fg = t.tones["blue"][0]
    green_fg = t.tones["green"][0]
    pill_tone = "green" if verdict == "PASS" else ("red" if verdict == "FAIL" else "amber")
    pill_fg, pill_bg, pill_border = t.tones[pill_tone]

    cid = f"slim-header-{t.name}"
    badge = f"docsync v2 {verdict}"
    badge_w = max(112, int(len(badge) * 6.8 + 20))
    badge_x = HEADER_WIDTH - 24 - 18 - badge_w
    footer_left = (
        f"4 core systems · {hub_repos} hub repos ({hub_passed}/{hub_total} {verdict})"
        f" · {public_total} public repos · 5,217 prompt experiments"
    )
    footer_right = f"snapshot {observed_date}" if observed_date else "docs/docsync/HUB.md"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{HEADER_WIDTH}" height="{HEADER_HEIGHT}" '
        f'viewBox="0 0 {HEADER_WIDTH} {HEADER_HEIGHT}" role="img" '
        f'aria-label="coralstay — 실무 백엔드·커널 계측·AI 제어 실험 워크스페이스 ({escape(badge)})">\n'
        f"  <title>coralstay ({escape(badge)})</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="clip-{cid}">\n'
        f'      <rect x="0.5" y="0.5" width="{HEADER_WIDTH - 1}" height="{HEADER_HEIGHT - 1}" rx="12"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="bg-{cid}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.card_bg_start}"/>\n'
        f'      <stop offset="100%" stop-color="{t.card_bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="bar-{cid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{blue_fg}"/>\n'
        f'      <stop offset="55%" stop-color="{green_fg}" stop-opacity="0.75"/>\n'
        f'      <stop offset="100%" stop-color="{green_fg}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="glow-{cid}" cx="95%" cy="10%" r="48%">\n'
        f'      <stop offset="0%" stop-color="{blue_fg}" stop-opacity="{"0.11" if t.name == "dark" else "0.06"}"/>\n'
        f'      <stop offset="100%" stop-color="{blue_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{HEADER_WIDTH}" height="{HEADER_HEIGHT}" fill="url(#bg-{cid})"/>\n'
        f'    <rect width="{HEADER_WIDTH}" height="{HEADER_HEIGHT}" fill="url(#glow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{HEADER_WIDTH}" height="2.5" fill="url(#bar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{HEADER_WIDTH - 1}" height="{HEADER_HEIGHT - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="26" cy="24" r="3.2" fill="{blue_fg}"/>\n'
        f'  <text x="36" y="27.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{blue_fg}">BACKEND · KERNEL TRACING · DETERMINISTIC AI CONTROL</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_w}" height="20" rx="10" fill="{pill_bg}" stroke="{pill_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_w / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.3" font-weight="600" fill="{pill_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{HEADER_WIDTH - 24}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
        f'  <text x="24" y="60" font-family="{SANS_FONT}" font-size="22" font-weight="800" letter-spacing="-0.4" fill="{t.title}">coralstay</text>\n'
        f'  <text x="136" y="59" font-family="{SANS_FONT}" font-size="11.8" font-weight="500" fill="{t.subtitle_muted}">실무 백엔드·시스템 도구 · 대형 언어 모델 제어·검증 실험 워크스페이스</text>\n'
        f'  <line x1="24" y1="75" x2="{HEADER_WIDTH - 24}" y2="75" stroke="{t.divider}" stroke-width="1"/>\n'
        f'  <text x="24" y="94" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(footer_left)}</text>\n'
        f'  <text x="{HEADER_WIDTH - 24}" y="94" text-anchor="end" font-family="{MONO_FONT}" font-size="9.5" font-weight="500" fill="{t.subtitle_muted}">{escape(footer_right)}</text>\n'
        f"</svg>\n"
    )


def _card_frame_prefix(cid: str, t: ThemePalette, tone_fg: str, aria_label: str, title_text: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_WIDTH}" height="{CARD_HEIGHT}" '
        f'viewBox="0 0 {CARD_WIDTH} {CARD_HEIGHT}" role="img" aria-label="{escape(aria_label)}">\n'
        f"  <title>{escape(title_text)}</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="clip-{cid}">\n'
        f'      <rect x="0.5" y="0.5" width="{CARD_WIDTH - 1}" height="{CARD_HEIGHT - 1}" rx="12"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="cbg-{cid}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.card_bg_start}"/>\n'
        f'      <stop offset="100%" stop-color="{t.card_bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="cbar-{cid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{tone_fg}"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="cglow-{cid}" cx="95%" cy="5%" r="55%">\n'
        f'      <stop offset="0%" stop-color="{tone_fg}" stop-opacity="{"0.12" if t.name == "dark" else "0.06"}"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
    )


def _card_frame_shell(
    cid: str,
    t: ThemePalette,
    tone_fg: str,
    tone_bg: str,
    tone_border: str,
    category: str,
    badge: str,
) -> str:
    badge_w = max(58, int(len(badge) * 6.8 + 18))
    badge_x = CARD_WIDTH - 22 - 18 - badge_w
    return (
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{CARD_WIDTH}" height="2.5" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{CARD_WIDTH - 1}" height="{CARD_HEIGHT - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="24" cy="24" r="3.2" fill="{tone_fg}"/>\n'
        f'  <text x="34" y="27.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{tone_fg}">{escape(category)}</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_w}" height="20" rx="10" fill="{tone_bg}" stroke="{tone_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_w / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.2" font-weight="600" fill="{tone_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{CARD_WIDTH - 22}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
    )


def render_activity_card_svg(theme: ThemePalette, metrics: dict[str, Any]) -> str:
    """Render GraphQL 1-year contribution summary and 16-week sparkline SVG chart."""
    t = theme
    tone_fg, tone_bg, tone_border = t.tones["green"]
    cid = f"github-activity-{t.name}"
    contrib = metrics["contributions_1y"]
    repos = metrics["repositories"]
    observed_date = str(metrics["observed_date"])

    total_str = f"{int(contrib['total']):,}"
    commits_str = f"{int(contrib['commits']):,}"
    prs_str = f"{int(contrib['pull_requests']):,}"
    active_weeks = int(contrib["active_weeks"])
    weekly = [int(v) for v in contrib["weekly_last_16"]]
    max_val = max(weekly) if weekly else 1
    scale_max = max(max_val, 1)

    chart_x0 = 218
    chart_y_bottom = 100
    chart_h = 46.0
    bar_w = 8
    slot_w = 12

    bars: list[str] = []
    for idx, val in enumerate(weekly):
        ratio = val / scale_max
        bar_h = max(3.0, round(ratio * chart_h, 1)) if val > 0 else 2.0
        bx = chart_x0 + idx * slot_w
        by = round(chart_y_bottom - bar_h, 1)
        opacity = "0.95" if (val == max_val or idx == len(weekly) - 1) else f"{0.32 + ratio * 0.50:.2f}"
        bars.append(
            f'  <rect x="{bx}" y="{by}" width="{bar_w}" height="{bar_h}" rx="2" fill="{tone_fg}" fill-opacity="{opacity}"/>'
        )
    bars_svg = "\n".join(bars)

    footer = f"GraphQL Public Snapshot · {int(repos['public_total'])} repos · {observed_date}"
    return (
        _card_frame_prefix(
            cid,
            t,
            tone_fg,
            f"GitHub 최근 1년 공개 활동 — 기여 {total_str}건, 커밋 {commits_str}건, 병합 요청 {prs_str}건",
            f"GitHub Activity ({total_str} contributions)",
        )
        + _card_frame_shell(cid, t, tone_fg, tone_bg, tone_border, "GITHUB ACTIVITY · GRAPHQL", "PUBLIC 1Y")
        + f'  <text x="22" y="64" font-family="{SANS_FONT}" font-size="22" font-weight="700" letter-spacing="-0.4" fill="{t.title}">{escape(total_str)}'
        + f'<tspan dx="6" font-size="11" font-weight="500" fill="{t.subtitle_muted}">기여 (1년)</tspan></text>\n'
        + f'  <text x="22" y="83" font-family="{SANS_FONT}" font-size="11" font-weight="500" fill="{t.subtitle_main}">커밋 {escape(commits_str)} · 병합 요청 {escape(prs_str)}</text>\n'
        + f'  <text x="22" y="99" font-family="{MONO_FONT}" font-size="9.5" font-weight="500" fill="{t.subtitle_muted}">{active_weeks}w active · peak {max_val}/wk</text>\n'
        + f'  <text x="{CARD_WIDTH - 22}" y="47" text-anchor="end" font-family="{MONO_FONT}" font-size="8.5" font-weight="600" fill="{t.subtitle_muted}">16W WEEKLY TREND</text>\n'
        + f'  <line x1="{chart_x0}" y1="54" x2="{CARD_WIDTH - 22}" y2="54" stroke="{t.divider}" stroke-width="1" stroke-dasharray="2,3"/>\n'
        + f'  <line x1="{chart_x0}" y1="77" x2="{CARD_WIDTH - 22}" y2="77" stroke="{t.divider}" stroke-width="1" stroke-dasharray="2,3"/>\n'
        + f'  <line x1="{chart_x0}" y1="{chart_y_bottom}" x2="{CARD_WIDTH - 22}" y2="{chart_y_bottom}" stroke="{t.divider}" stroke-width="1"/>\n'
        + f"{bars_svg}\n"
        + f'  <line x1="22" y1="109" x2="{CARD_WIDTH - 22}" y2="109" stroke="{t.divider}" stroke-width="1"/>\n'
        + f'  <text x="22" y="126" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(footer)}</text>\n'
        + "</svg>\n"
    )


def render_languages_card_svg(theme: ThemePalette, metrics: dict[str, Any]) -> str:
    """Render GraphQL public non-fork repository language breakdown SVG chart."""
    t = theme
    tone_fg, tone_bg, tone_border = t.tones["blue"]
    cid = f"github-languages-{t.name}"
    repos = metrics["repositories"]
    langs_block = metrics["languages"]
    items = langs_block["items"]
    total_bytes = int(langs_block["total_bytes"])
    mb_badge = f"{total_bytes / 1_000_000:.1f} MB"
    non_fork_total = int(repos["public_non_fork_total"])

    bar_x = 22.0
    bar_y = 61
    bar_total_w = 388.0
    bar_h = 10

    segments: list[str] = []
    cursor = bar_x
    for idx, item in enumerate(items):
        if idx == len(items) - 1:
            seg_w = max(0.0, (bar_x + bar_total_w) - cursor)
        else:
            raw_w = bar_total_w * (int(item["bytes"]) / max(total_bytes, 1))
            seg_w = max(2.0, round(raw_w, 1)) if int(item["bytes"]) > 0 else 0.0
            if cursor + seg_w > bar_x + bar_total_w:
                seg_w = max(0.0, (bar_x + bar_total_w) - cursor)
        color = str(item.get("color") or "#8b949e")
        segments.append(
            f'    <rect x="{cursor:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{escape(color)}"/>'
        )
        cursor += seg_w
    segments_svg = "\n".join(segments)

    legend_items = [item for item in items if item["name"] != "Other"][:6]
    legend_svg_lines: list[str] = []
    col_bounds = ((22, 140), (156, 274), (290, 410))
    row_ys = (86, 101)
    for idx, item in enumerate(legend_items):
        col = idx % 3
        row = idx // 3
        lx, rx = col_bounds[col]
        ly = row_ys[row]
        color = str(item.get("color") or "#8b949e")
        pct_text = f"{float(item['percent']):.1f}%"
        legend_svg_lines.append(
            f'  <circle cx="{lx + 4}" cy="{ly - 3.5}" r="3.2" fill="{escape(color)}"/>\n'
            f'  <text x="{lx + 12}" y="{ly}" font-family="{MONO_FONT}" font-size="9.8" font-weight="600" fill="{t.subtitle_main}">{escape(str(item["name"]))}</text>\n'
            f'  <text x="{rx}" y="{ly}" text-anchor="end" font-family="{MONO_FONT}" font-size="9.5" font-weight="500" fill="{t.subtitle_muted}">{escape(pct_text)}</text>'
        )
    legend_svg = "\n".join(legend_svg_lines)

    releases = metrics.get("latest_releases") or []
    observed_date = str(metrics["observed_date"])
    if releases:
        latest = releases[0]
        extra = f" (+{len(releases) - 1})" if len(releases) > 1 else ""
        rel_date = str(latest.get("published_date") or observed_date)
        footer = f"Release: {latest['repo']} {latest['tag']}{extra} · {rel_date}"
    else:
        footer = f"Public Non-Fork Languages · {non_fork_total} repos · {observed_date}"

    return (
        _card_frame_prefix(
            cid,
            t,
            tone_fg,
            f"공개 비포크 언어 비중 상위 6 ({non_fork_total}개 · {mb_badge})",
            f"Language Mix ({mb_badge})",
        )
        + f'    <clipPath id="bar-clip-{cid}">\n'
        + f'      <rect x="{int(bar_x)}" y="{bar_y}" width="{int(bar_total_w)}" height="{bar_h}" rx="5"/>\n'
        + "    </clipPath>\n"
        + _card_frame_shell(cid, t, tone_fg, tone_bg, tone_border, "LANGUAGE MIX · GRAPHQL", mb_badge)
        + f'  <text x="22" y="51" font-family="{SANS_FONT}" font-size="14.5" font-weight="700" letter-spacing="-0.2" fill="{t.title}">공개 비포크 언어 비중 (상위 6 · {non_fork_total}개)</text>\n'
        + f'  <g clip-path="url(#bar-clip-{cid})">\n'
        + f'    <rect x="{int(bar_x)}" y="{bar_y}" width="{int(bar_total_w)}" height="{bar_h}" fill="{t.divider}"/>\n'
        + f"{segments_svg}\n"
        + "  </g>\n"
        + f"{legend_svg}\n"
        + f'  <line x1="22" y1="109" x2="{CARD_WIDTH - 22}" y2="109" stroke="{t.divider}" stroke-width="1"/>\n'
        + f'  <text x="22" y="126" font-family="{MONO_FONT}" font-size="9.5" font-weight="500" fill="{t.footer_text}">{escape(footer)}</text>\n'
        + "</svg>\n"
    )


def _md_escape(text: str, max_len: int = 76) -> str:
    cleaned = " ".join(text.split()).replace("|", "\\|")
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 1].rstrip() + "…"
    return cleaned


def render_recent_activity_markdown(metrics: dict[str, Any]) -> str:
    """Render deterministic Markdown tables for latest releases and recent public code PRs."""
    observed = str(metrics["observed_date"])
    releases = metrics.get("latest_releases") or []
    prs = metrics.get("recent_merged_prs") or []

    lines: list[str] = [
        f"> **기준일**: `{observed}` · GitHub GraphQL 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json)) 기준이며, 비공개 저장소와 프로필 메타 저장소(`coralstay`) 자체 문서 병합 요청은 제외했습니다.",
        "",
        "### 최신 태그 릴리스",
        "",
        "| 저장소 | 최신 태그 | 배포일 |",
        "| :--- | :---: | :---: |",
    ]
    if releases:
        for rel in releases:
            repo = _md_escape(str(rel["repo"]), 40)
            tag = _md_escape(str(rel["tag"]), 24)
            date = _md_escape(str(rel["published_date"]), 16)
            url = str(rel["url"])
            lines.append(f"| [**`{repo}`**](https://github.com/coralstay/{repo}) | [`{tag}`]({url}) | `{date}` |")
    else:
        lines.append("| — | 릴리스 없음 | — |")

    lines.extend(
        [
            "",
            "### 최근 공개 코드·도구 병합 요청",
            "",
            "| 저장소 | 병합 요청 | 병합일 |",
            "| :--- | :--- | :---: |",
        ]
    )
    if prs:
        for pr in prs:
            repo = _md_escape(str(pr["repo"]), 36)
            num = int(pr["number"])
            title = _md_escape(str(pr["title"]), 72)
            date = _md_escape(str(pr["merged_date"]), 16)
            url = str(pr["url"])
            lines.append(f"| **`{repo}`** | [#{num} {title}]({url}) | `{date}` |")
    else:
        lines.append("| — | 최근 병합 요청 없음 | — |")

    return "\n".join(lines)


def _sanitize_remote_description(text: str, fallback: str) -> str:
    cleaned = " ".join(text.split()).replace("<", "&lt;").replace(">", "&gt;")
    return cleaned if cleaned else fallback


def render_repo_directory_markdown(
    metrics: dict[str, Any],
    directory: dict[str, Any] | None = None,
) -> str:
    """Render deterministic public repository directory <details> from GraphQL snapshot + curated catalog."""
    catalog = directory if directory is not None else load_repo_directory()
    repos_block = metrics.get("repositories") or {}
    public_items = repos_block.get("public_items") or []
    public_total = int(repos_block.get("public_total", len(public_items)))
    public_non_fork = int(repos_block.get("public_non_fork_total", 0))
    public_fork = int(repos_block.get("public_fork_total", 0))
    observed = str(metrics["observed_date"])

    live_by_name: dict[str, dict[str, Any]] = {
        str(item["name"]): item for item in public_items if isinstance(item, dict) and item.get("name")
    }
    assigned: set[str] = set()
    rendered_sections: list[tuple[str, list[str]]] = []

    for section in catalog.get("sections") or []:
        title = str(section.get("title") or "").strip()
        bullets: list[str] = []
        for entry in section.get("repos") or []:
            name = str(entry.get("name") or "").strip()
            if not name or name not in live_by_name or name in assigned:
                continue
            live = live_by_name[name]
            assigned.add(name)
            url = str(live.get("url") or f"https://github.com/coralstay/{name}")
            summary = str(entry.get("summary") or "").strip()
            if not summary:
                summary = _sanitize_remote_description(str(live.get("description") or ""), "공개 저장소입니다.")
            tags: list[str] = []
            if live.get("is_fork"):
                tags.append("포크")
            if live.get("is_archived"):
                tags.append("아카이브")
            suffix = f" *({' · '.join(tags)})*" if tags else ""
            bullets.append(f"- [**`{name}`**]({url}): {summary}{suffix}")
        if bullets:
            rendered_sections.append((title, bullets))

    fallback = catalog.get("fallback_sections") or {}
    unassigned_non_forks: list[str] = []
    unassigned_forks: list[str] = []
    for item in public_items:
        name = str(item.get("name") or "").strip()
        if not name or name in assigned:
            continue
        url = str(item.get("url") or f"https://github.com/coralstay/{name}")
        archived_suffix = " *(아카이브)*" if item.get("is_archived") else ""
        if item.get("is_fork"):
            desc = _sanitize_remote_description(str(item.get("description") or ""), "공개 포크 저장소입니다.")
            unassigned_forks.append(f"- [**`{name}`**]({url}): {desc}{archived_suffix}")
        else:
            desc = _sanitize_remote_description(str(item.get("description") or ""), "공개 저장소입니다.")
            unassigned_non_forks.append(f"- [**`{name}`**]({url}): {desc}{archived_suffix}")

    if unassigned_non_forks:
        rendered_sections.append((str(fallback.get("non_fork_title") or "기타 공개 저장소"), unassigned_non_forks))
    if unassigned_forks:
        rendered_sections.append((str(fallback.get("fork_title") or "외부 포크 · 참조 저장소"), unassigned_forks))

    lines: list[str] = [
        "<details>",
        f"<summary><strong>공개 저장소 전체 목록</strong> · <code>{public_total} (비포크 {public_non_fork} · 포크 {public_fork})</code> — 주제별 coralstay 공개 저장소 디렉터리</summary>",
        "",
        f"> GitHub `GraphQL` 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json), 기준일 `{observed}`) 기준 공개 저장소 **`{public_total}`개**(`비포크 {public_non_fork}` · `포크 {public_fork}`, `Backlog.md` 포크 1개는 AI 개발 실험 1에 포함)를 자동 집계했습니다 *(비공개 저장소는 제외하며, 스냅샷 기준일 이후 공개된 `workspace-audit` 등 신규 저장소는 다음 일일 자동 동기화에서 자동 편입됩니다)*.",
    ]
    for title, bullets in rendered_sections:
        lines.extend(["", f"### {title} ({len(bullets)}개)", *bullets])
    lines.extend(["", "</details>"])
    return "\n".join(lines)


def inject_recent_activity_slot(readme_text: str, metrics: dict[str, Any]) -> str:
    """Replace the github-metrics recent.activity marker block in README.md deterministically."""
    pattern = re.compile(
        re.escape(METRICS_SLOT_START) + r".*?" + re.escape(METRICS_SLOT_END),
        flags=re.DOTALL,
    )
    if not pattern.search(readme_text):
        raise ValueError(f"Missing marker slot {METRICS_SLOT_START} ... {METRICS_SLOT_END} in README.md")
    rendered = render_recent_activity_markdown(metrics)
    replacement = f"{METRICS_SLOT_START}\n{rendered}\n{METRICS_SLOT_END}"
    return pattern.sub(lambda _: replacement, readme_text, count=1)


def inject_repo_directory_slot(
    readme_text: str,
    metrics: dict[str, Any],
    directory: dict[str, Any] | None = None,
) -> str:
    """Replace the github-metrics repo.directory marker block in README.md deterministically."""
    pattern = re.compile(
        re.escape(REPO_DIRECTORY_SLOT_START) + r".*?" + re.escape(REPO_DIRECTORY_SLOT_END),
        flags=re.DOTALL,
    )
    if not pattern.search(readme_text):
        raise ValueError(f"Missing marker slot {REPO_DIRECTORY_SLOT_START} ... {REPO_DIRECTORY_SLOT_END} in README.md")
    rendered = render_repo_directory_markdown(metrics, directory=directory)
    replacement = f"{REPO_DIRECTORY_SLOT_START}\n{rendered}\n{REPO_DIRECTORY_SLOT_END}"
    return pattern.sub(lambda _: replacement, readme_text, count=1)


def sync_readme_slots(
    readme_text: str,
    metrics: dict[str, Any],
    directory: dict[str, Any] | None = None,
) -> str:
    """Apply all github-metrics managed README.md marker slots deterministically."""
    updated = inject_recent_activity_slot(readme_text, metrics)
    return inject_repo_directory_slot(updated, metrics, directory=directory)


def expected_outputs(
    hub_status: str | None = None,
    metrics: dict[str, Any] | None = None,
) -> dict[Path, str]:
    summary = load_hub_summary()
    status = hub_status or str(summary["overall_status"])
    metrics_data = metrics if metrics is not None else load_github_metrics()
    return {
        ASSETS_DIR / "header-dark.svg": render_slim_header_svg(
            DARK_THEME, hub_status=status, metrics=metrics_data, hub_summary=summary
        ),
        ASSETS_DIR / "header-light.svg": render_slim_header_svg(
            LIGHT_THEME, hub_status=status, metrics=metrics_data, hub_summary=summary
        ),
        CARDS_DIR / "github-activity-dark.svg": render_activity_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-activity-light.svg": render_activity_card_svg(LIGHT_THEME, metrics_data),
        CARDS_DIR / "github-languages-dark.svg": render_languages_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-languages-light.svg": render_languages_card_svg(LIGHT_THEME, metrics_data),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render or check slim header, GraphQL chart SVGs, and README slots.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs and README slots match renderer output.")
    args = parser.parse_args(argv)

    metrics = load_github_metrics()
    directory = load_repo_directory()
    outputs = expected_outputs(metrics=metrics)
    current_readme = README_PATH.read_text(encoding="utf-8")
    expected_readme = sync_readme_slots(current_readme, metrics, directory=directory)

    if args.check:
        mismatches = []
        for path, content in outputs.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                mismatches.append(str(path.relative_to(REPO_ROOT)))
        if current_readme != expected_readme:
            mismatches.append("README.md (github-metrics slots)")
        if mismatches:
            print(f"[hero-svg] DRIFT ({len(mismatches)}): {', '.join(mismatches)}", file=sys.stderr)
            return 1
        print(f"[hero-svg] PASS: {len(outputs)} SVG assets (slim header + 2 GraphQL charts) and README slots match renderer")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    if current_readme != expected_readme:
        README_PATH.write_text(expected_readme, encoding="utf-8")
    print(f"[hero-svg] WROTE: {len(outputs)} SVG assets (slim header + 2 GraphQL charts) and synced README slots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
