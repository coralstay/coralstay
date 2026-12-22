#!/usr/bin/env python3
# ---
# title: render_hero_svg
# description: GitHub 프로필 대문용 라이트·다크 테마 대응 GraphQL 활동·언어 차트 SVG 2종 생성 및 README 최근 활동·공개 저장소 디렉터리 슬롯 동기화·검증 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-22'
# ---
# [왜] GitHub 프로필 대문을 마크다운 기술 명세서 구조로 유지하되, 텍스트만으로 표현하기 어려운 16주 활동 스파크라인과 언어 바이트 비중 막대 차트 2종을 외부 통계 서버 의존 없이 라이트·다크 정적 SVG로 생성하고 README 자동 슬롯과 바이트 단위로 동기화하기 위해 필요하다.
# [동작] 입력: 테마 팔레트(dark/light), docs/stats/github-metrics.v1.json(GraphQL 공개 스냅샷), docs/stats/repo-directory.json(공개 저장소 소개 사전) -> 처리: 스크립트·원격 URL 0건의 GraphQL 활동·언어 정적 SVG 4장(다크 2 + 라이트 2) 및 README 최근 활동·공개 저장소 디렉터리 슬롯 조립 -> 출력: assets/cards/github-activity-*.svg, assets/cards/github-languages-*.svg, README.md 슬롯 갱신 또는 --check 바이트 일치 검증.
# [확인] python3 -B scripts/render_hero_svg.py --check 종료 코드 0, unittest 통과(XML 유효성·보안 경계·동적 수치·신규 포크 자동 편입·README 카드·배지 1:1 대조) 및 헤드리스 Chrome PNG 육안 검수로 확인한다.
# [한계] 활동·언어·릴리스·병합 요청·공개 저장소 목록은 커밋된 GraphQL JSON 스냅샷 기준이며, 스냅샷 기준일 이후 신규 공개된 저장소는 다음 일일 자동 동기화 실행 시 자동 편입된다.
"""GitHub 프로필 대문용 라이트·다크 GraphQL 활동·언어 차트 SVG 및 README 슬롯 렌더러."""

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
    },
)


def all_card_slugs() -> set[str]:
    """Return every chart SVG slug managed by this renderer."""
    return set(GRAPHQL_CARD_SLUGS)


def load_hub_overall_status(summary_path: Path = HUB_SUMMARY_PATH) -> str:
    """Read overall docsync hub verdict from committed JSON summary."""
    if not summary_path.is_file():
        return "UNKNOWN"
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    verdict = str(data.get("overall_status", "UNKNOWN")).strip().upper()
    return verdict if verdict in {"PASS", "FAIL", "WARN"} else "UNKNOWN"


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
            f"공개 비포크 저장소 {non_fork_total}개 언어 비중 ({mb_badge})",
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
    metrics: dict[str, Any] | None = None,
) -> dict[Path, str]:
    metrics_data = metrics if metrics is not None else load_github_metrics()
    return {
        CARDS_DIR / "github-activity-dark.svg": render_activity_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-activity-light.svg": render_activity_card_svg(LIGHT_THEME, metrics_data),
        CARDS_DIR / "github-languages-dark.svg": render_languages_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-languages-light.svg": render_languages_card_svg(LIGHT_THEME, metrics_data),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render or check GraphQL chart SVGs and README managed slots.")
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
        print(f"[hero-svg] PASS: {len(outputs)} GraphQL SVG charts and README github-metrics slots match renderer output")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    if current_readme != expected_readme:
        README_PATH.write_text(expected_readme, encoding="utf-8")
    print(f"[hero-svg] WROTE: {len(outputs)} GraphQL SVG charts and synced README github-metrics slots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
