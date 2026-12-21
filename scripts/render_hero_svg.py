#!/usr/bin/env python3
# ---
# title: render_hero_svg
# description: GitHub 프로필 대문용 라이트·다크 테마 대응 정적 SVG 히어로 배너, 와이드 강조 카드 3종(papers-i-must-read·문제점·검증된 강점), 13종 Bento 카드, GraphQL 활동·언어 카드 2종 생성 및 README 최근 활동 슬롯 동기화·검증 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-21'
# ---
# [왜] GitHub 프로필 README는 인라인 CSS와 외부 스크립트를 차단하므로 외부 배지·통계 서버 의존 없이 라이트·다크 테마에 자동 대응하는 정적 SVG 히어로·문제점·검증된 강점 와이드 카드·Bento 카드·GraphQL 활동·언어 카드와 최근 활동 표를 단일 디자인 시스템으로 결정론적 생성·검증하기 위해 필요하다.
# [동작] 입력: 테마 팔레트(dark/light), docs/docsync/hub-summary.v1.json(overall_status), docs/stats/github-metrics.v1.json(GraphQL 공개 스냅샷), docs/stats/repo-directory.json(공개 저장소 소개 사전), 13종 Bento 카드 선언 -> 처리: 스크립트·원격 URL 0건의 순수 정적 SVG 38장(히어로 2 + 와이드 강조 카드 6 + 프로젝트·랩 카드 26 + GraphQL 카드 4) 및 README 최근 활동·공개 저장소 디렉터리 슬롯 조립 -> 출력: assets/hero-*.svg, assets/cards/*.svg, README.md 슬롯 갱신 또는 --check 바이트 일치 검증.
# [확인] python3 -B scripts/render_hero_svg.py --check 종료 코드 0, unittest 통과(PASS/FAIL·공개 저장소 단일 기준 동적 수치·신규 포크 자동 편입·README 카드 1:1 대조) 및 rsvg-convert PNG 육안 검수로 확인한다.
# [한계] docsync 종합 판정과 공개 저장소 수·목록·활동·언어·릴리스·병합 요청은 커밋된 JSON 스냅샷에서 동적으로 읽으나, 프로젝트 수·문헌 수는 선언 상수이고 신규 저장소의 맞춤 한국어 분류는 docs/stats/repo-directory.json 갱신 전까지 원격 설명으로 자동 편입된다.
"""GitHub 프로필 대문용 라이트·다크 정적 SVG 히어로, Bento·GraphQL 카드 및 최근 활동 슬롯 렌더러."""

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

HERO_WIDTH = 880
HERO_HEIGHT = 216

AUDIT_CARD_WIDTH = 880
AUDIT_CARD_HEIGHT = 228

STRENGTHS_CARD_WIDTH = 880
STRENGTHS_CARD_HEIGHT = 368

PAPERS_CARD_WIDTH = 880
PAPERS_CARD_HEIGHT = 186

CARD_WIDTH = 432
CARD_HEIGHT = 140

METRICS_SLOT_START = '<!-- github-metrics:start id="recent.activity" -->'
METRICS_SLOT_END = '<!-- github-metrics:end id="recent.activity" -->'
REPO_DIRECTORY_SLOT_START = '<!-- github-metrics:start id="repo.directory" -->'
REPO_DIRECTORY_SLOT_END = '<!-- github-metrics:end id="repo.directory" -->'

SANS_FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR',sans-serif"
MONO_FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


@dataclass(frozen=True)
class ThemePalette:
    name: str
    bg_start: str
    bg_mid: str
    bg_end: str
    card_bg_start: str
    card_bg_end: str
    border: str
    divider: str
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
    footer_text: str
    arrow_color: str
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
    tones: dict[str, tuple[str, str, str]]


DARK_THEME = ThemePalette(
    name="dark",
    bg_start="#0d1117",
    bg_mid="#111827",
    bg_end="#0d1117",
    card_bg_start="#121822",
    card_bg_end="#0d1117",
    border="#30363d",
    divider="#21262d",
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
    footer_text="#8b949e",
    arrow_color="#6e7681",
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
    tones={
        "green": ("#3fb950", "#132a1c", "#2ea043"),
        "blue": ("#58a6ff", "#122136", "#388bfd"),
        "purple": ("#bc8cff", "#231938", "#8957e5"),
        "amber": ("#e3b341", "#2c220f", "#bb8009"),
        "cyan": ("#39c5cf", "#11282e", "#2b8a97"),
        "gray": ("#8b949e", "#1c2128", "#484f58"),
        "red": ("#f85149", "#341517", "#da3633"),
    },
)

LIGHT_THEME = ThemePalette(
    name="light",
    bg_start="#ffffff",
    bg_mid="#f6f8fa",
    bg_end="#ffffff",
    card_bg_start="#ffffff",
    card_bg_end="#f6f8fa",
    border="#d0d7de",
    divider="#e5e9ef",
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
    footer_text="#57606a",
    arrow_color="#8c959f",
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
    tones={
        "green": ("#1a7f37", "#dafbe1", "#2da44e"),
        "blue": ("#0969da", "#ddf4ff", "#54aeff"),
        "purple": ("#8250df", "#fbefff", "#a475f9"),
        "amber": ("#9a6700", "#fff8c5", "#d4a72c"),
        "cyan": ("#0e7490", "#e0f7fa", "#22a6b3"),
        "gray": ("#57606a", "#f3f4f6", "#afb8c1"),
        "red": ("#cf222e", "#ffebe9", "#fa4549"),
    },
)


@dataclass(frozen=True)
class BentoCardSpec:
    slug: str
    category: str
    badge: str
    tone: str
    title: str
    line1: str
    line2: str
    stack: str


BENTO_CARDS: tuple[BentoCardSpec, ...] = (
    BentoCardSpec(
        slug="settlebook",
        category="TOY PROJECT",
        badge="LIVE WEB",
        tone="green",
        title="Settlebook",
        line1="외식 프랜차이즈·다점포 배달 매출 통합 정산",
        line2="불변 복식부기 원장 · 회계 전표 자동 발행 및 대사",
        stack="Java 25 · Spring Boot · PostgreSQL RLS · Cloud Run v2",
    ),
    BentoCardSpec(
        slug="pdf-flow-server",
        category="TOY PROJECT",
        badge="LIVE WEB",
        tone="green",
        title="pdf-flow-server",
        line1="PDF 검증·추출 및 포터블 마크다운·JSON 변환",
        line2="순수 코어 · 악성 PDF 차단 · 월 $10 비용 가드레일",
        stack="FastAPI · Celery · RabbitMQ · PostgreSQL · Cloud Run",
    ),
    BentoCardSpec(
        slug="kray",
        category="EBPF SHOWCASE · TRACER",
        badge="SHOWCASE",
        tone="blue",
        title="kray · eBPF 쇼케이스",
        line1="L2 XDP~L7 Uprobe 단일 요청 나노초 지연 실측",
        line2="54 BPF · 정적 musl 데몬 · 3단계 학습 라이브 허브",
        stack="eBPF · libbpf · C static · v2.0.4 · GitHub Pages",
    ),
    BentoCardSpec(
        slug="enclave-ssh-queue",
        category="DEV APPROVAL APP",
        badge="IN PROGRESS",
        tone="purple",
        title="enclave-ssh-queue",
        line1="AI가 수정한 범위·영향을 보고 누르는 개발자 승인 버튼",
        line2="macOS 다운로드·설치형 메뉴바 앱 (미완성 · 개발 중)",
        stack="macOS App · Brew / Download · Secure Enclave · WIP",
    ),
    BentoCardSpec(
        slug="erp-toy",
        category="TOY PROJECT · SPEC",
        badge="DESIGN",
        tone="cyan",
        title="erp-toy",
        line1="전사적 자원 관리(ERP) 학습·검증 프로젝트",
        line2="16테이블 설계·API 계약 완료 (코드 구현 전 단계)",
        stack="C# .NET 8 · Oracle 23ai · Blazor · Terraform · GCP",
    ),
    BentoCardSpec(
        slug="pdf-flow-markdown",
        category="SPEC & BENCHMARK",
        badge="SPEC",
        tone="cyan",
        title="pdf-flow-markdown",
        line1="이미지 PDF 사람 기준 읽기 흐름 보존 표준 규격",
        line2="flow.ir.v1 · pmd.v2 · 통제 비교 실험 설계 완료",
        stack="JSON Schema 2020-12 · 12 Invariants · OmniDocBench",
    ),
    BentoCardSpec(
        slug="canary-rollout-lab",
        category="DELIVERY LAB",
        badge="OPS",
        tone="green",
        title="canary-rollout-lab",
        line1="Cloud Run v2 점진적 카나리 배포 제어 엔진",
        line2="30분 자동 롤백 · 14대 시나리오 · SQL 정적 차단",
        stack="Python 3 · Cloud Run v2 · S01~S14 · Commit-Pinned",
    ),
    BentoCardSpec(
        slug="pg-orm-boundary-lab",
        category="PERSISTENCE LAB",
        badge="ARCHIVED",
        tone="gray",
        title="pg-orm-boundary-lab",
        line1="PostgreSQL 18 × Hibernate 7 6축 영속성 경계 랩",
        line2="클라우드 비용 부담으로 1계층 중단 · 감사 공개",
        stack="Java 25 · Spring Boot 4.2 · $0.00/mo Guard",
    ),
    BentoCardSpec(
        slug="refactoring-mechanical",
        category="MECHANICAL REFACTORING",
        badge="NEW",
        tone="cyan",
        title="refactoring-mechanical",
        line1="행위 100% 보존 기계적 리팩토링 순서 강제·검증 CLI",
        line2="13언어·8프레임워크 · L0~L3 준비도 · PG 3-릴리스 락",
        stack="Python 3.9+ · 27 Strategies · SHA-256 · Zero Deps",
    ),
    BentoCardSpec(
        slug="refactoring-domain",
        category="DOMAIN REFACTORING",
        badge="NEW",
        tone="purple",
        title="refactoring-domain",
        line1="반례 주도 이중 진화 루프 도메인 리팩토링 검증 CLI",
        line2="비결정성 5요소 · 시드 JSON 차분 · TLA+·Lean4·Z3 연계",
        stack="Python 3.9+ · Alloy 6 · Human Approval · CONV-01~06",
    ),
    BentoCardSpec(
        slug="experiment-1",
        category="AI DEVELOPMENT · EXP 1",
        badge="ONGOING",
        tone="amber",
        title="지식 검증 · 검색 주입 · 훅·백로그 제어",
        line1="도서·문맥 분할(doctree) · 사람 검증 평가셋 구성",
        line2="검색 주입 · 훅과 Backlog.md 명세 기반 결함 축소",
        stack="doctree · freeride · agile-hooks · Backlog.md · Lucene",
    ),
    BentoCardSpec(
        slug="experiment-2",
        category="AI EXP 2 · CLI SHOWCASE",
        badge="ONGOING",
        tone="amber",
        title="명령줄 제어 평면 · CLI 쇼케이스",
        line1="단일 카탈로그·타입 그래프·JSON·파이프 제어 평면",
        line2="도구 자율 조합 · cli-showcase 라이브 · cli-matrix 계측",
        stack="cli-showcase · bin · engineering-baselines · GitHub Pages",
    ),
    BentoCardSpec(
        slug="governance",
        category="GOVERNANCE",
        badge="RULESETS",
        tone="blue",
        title="저장소 거버넌스 · coralstay/.github",
        line1="계정 전역 커뮤니티 건강 파일 · 규칙 집합 정본",
        line2="Strict·Standard·Baseline 3단계 보호 및 리뷰 폴백",
        stack="Rulesets · ADR-0001/0002 · Drift Audit · Fail-Closed",
    ),
)

METRIC_CARD_SLUGS: tuple[str, ...] = ("github-activity", "github-languages")
WIDE_CARD_SLUGS: tuple[str, ...] = ("workspace-audit", "verified-strengths", "papers-i-must-read")


def all_card_slugs() -> set[str]:
    return {card.slug for card in BENTO_CARDS} | set(METRIC_CARD_SLUGS) | set(WIDE_CARD_SLUGS)


def load_hub_overall_status(summary_path: Path = HUB_SUMMARY_PATH) -> str:
    """Read docsync hub overall_status dynamically from committed hub-summary JSON."""
    if not summary_path.is_file():
        return "UNKNOWN"
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    raw = str(data.get("overall_status", "UNKNOWN")).strip().upper()
    return raw if raw else "UNKNOWN"


def load_github_metrics(metrics_path: Path = GITHUB_METRICS_PATH) -> dict[str, Any]:
    """Read committed GitHub GraphQL public metrics snapshot JSON."""
    if not metrics_path.is_file():
        raise FileNotFoundError(f"Missing GitHub metrics snapshot: {metrics_path}")
    return json.loads(metrics_path.read_text(encoding="utf-8"))


def load_repo_directory(directory_path: Path = REPO_DIRECTORY_PATH) -> dict[str, Any]:
    """Read curated public repository directory metadata JSON."""
    if not directory_path.is_file():
        raise FileNotFoundError(f"Missing repository directory catalog: {directory_path}")
    return json.loads(directory_path.read_text(encoding="utf-8"))


def _card_frame_prefix(cid: str, theme: ThemePalette, tone_fg: str, aria_label: str, title: str) -> str:
    t = theme
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_WIDTH}" height="{CARD_HEIGHT}" '
        f'viewBox="0 0 {CARD_WIDTH} {CARD_HEIGHT}" role="img" aria-label="{escape(aria_label)}">\n'
        f"  <title>{escape(title)}</title>\n"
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
        f'      <stop offset="65%" stop-color="{tone_fg}" stop-opacity="0.25"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="cglow-{cid}" cx="95%" cy="10%" r="55%">\n'
        f'      <stop offset="0%" stop-color="{tone_fg}" stop-opacity="{"0.10" if t.name == "dark" else "0.06"}"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
    )


def _card_frame_shell(cid: str, theme: ThemePalette, tone_fg: str, tone_bg: str, tone_border: str, category: str, badge: str) -> str:
    t = theme
    badge_width = max(54, int(len(badge) * 7.0 + 20))
    badge_x = CARD_WIDTH - 22 - 18 - badge_width
    return (
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{CARD_WIDTH}" height="2" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{CARD_WIDTH - 1}" height="{CARD_HEIGHT - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="26" cy="24" r="3.2" fill="{tone_fg}"/>\n'
        f'  <text x="36" y="27.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" letter-spacing="1.0" fill="{tone_fg}">{escape(category)}</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_width}" height="20" rx="10" fill="{tone_bg}" stroke="{tone_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_width / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{tone_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{CARD_WIDTH - 22}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
    )


def render_hero_svg(
    theme: ThemePalette,
    hub_status: str | None = None,
    metrics: dict[str, Any] | None = None,
) -> str:
    """Render a deterministic static SVG hero banner for the given theme."""
    t = theme
    status = (hub_status or load_hub_overall_status()).strip().upper()
    metrics_data = metrics if metrics is not None else load_github_metrics()
    public_total = int((metrics_data.get("repositories") or {}).get("public_total", 0))

    status_tone = "green" if status == "PASS" else ("red" if status == "FAIL" else "amber")
    pill_text_color, pill_bg_color, pill_border_color = t.tones[status_tone]
    pill_label = f"docsync v2 {status}"
    pill_width = max(128, int(len(pill_label) * 6.8 + 30))

    dot_blue = t.tones["blue"][0]
    dot_green = t.tones["green"][0]
    dot_amber = t.tones["amber"][0]
    dot_purple = t.tones["purple"][0]

    chips = [
        (38, 192, dot_blue, "REPOS", f"{public_total} public"),
        (242, 192, dot_green, "PROJECTS", "7 · 2 labs"),
        (446, 192, dot_amber, "AI LAB", "2 ongoing"),
        (650, 192, dot_purple, "CANON", "72 papers"),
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
        (36, dot_blue, "SPEC · KNOWLEDGE"),
        (80, dot_purple, "DETERMINISTIC GATE"),
        (124, dot_green, "VERIFIED OUTPUT"),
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
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{HERO_WIDTH}" height="{HERO_HEIGHT}" '
        f'viewBox="0 0 {HERO_WIDTH} {HERO_HEIGHT}" role="img" '
        f'aria-label="coralstay — 확률적 대형 언어 모델에게 프로그래밍을 맡길 때 어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가">\n'
        f"  <title>coralstay — Deterministic Control, Verified Systems, Agent Harness</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="card-clip-{t.name}">\n'
        f'      <rect x="0.5" y="0.5" width="{HERO_WIDTH - 1}" height="{HERO_HEIGHT - 1}" rx="14"/>\n'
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
        f'    <rect width="{HERO_WIDTH}" height="{HERO_HEIGHT}" fill="url(#bg-grad-{t.name})"/>\n'
        f'    <rect width="{HERO_WIDTH}" height="{HERO_HEIGHT}" fill="url(#dots-{t.name})"/>\n'
        f'    <rect width="{HERO_WIDTH}" height="{HERO_HEIGHT}" fill="url(#glow-a-{t.name})"/>\n'
        f'    <rect width="{HERO_WIDTH}" height="{HERO_HEIGHT}" fill="url(#glow-b-{t.name})"/>\n'
        f'    <rect x="0" y="0" width="{HERO_WIDTH}" height="2.5" fill="url(#accent-bar-{t.name})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{HERO_WIDTH - 1}" height="{HERO_HEIGHT - 1}" rx="14" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <text x="38" y="42" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="{t.eyebrow}">DETERMINISTIC CONTROL · VERIFIED SYSTEMS · AGENT HARNESS</text>\n'
        f'  <text x="38" y="84" font-family="{SANS_FONT}" font-size="34" font-weight="700" letter-spacing="-0.6" fill="{t.title}">coralstay</text>\n'
        f'  <g transform="translate(200, 61)">\n'
        f'    <rect width="{pill_width}" height="24" rx="12" fill="{pill_bg_color}" stroke="{pill_border_color}" stroke-width="1"/>\n'
        f'    <circle cx="13" cy="12" r="3.5" fill="{pill_text_color}"/>\n'
        f'    <text x="23" y="15.8" font-family="{MONO_FONT}" font-size="10.5" font-weight="600" fill="{pill_text_color}">{escape(pill_label)}</text>\n'
        f"  </g>\n"
        f'  <text x="38" y="118" font-family="{SANS_FONT}" font-size="13.5" font-weight="600" fill="{t.subtitle_main}">확률적 대형 언어 모델(Large Language Model)에게 프로그래밍을 맡길 때,</text>\n'
        f'  <text x="38" y="139" font-family="{SANS_FONT}" font-size="13.5" font-weight="400" fill="{t.subtitle_muted}">어디까지를 결정론적으로 통제해야 실제 품질과 효율이 높아지는가?</text>\n'
        f'  <line x1="754" y1="64" x2="754" y2="77" stroke="{t.connector}" stroke-width="1.2"/>\n'
        f'  <polygon points="750.5,75 757.5,75 754,80" fill="{t.connector}"/>\n'
        f'  <line x1="754" y1="108" x2="754" y2="121" stroke="{t.connector}" stroke-width="1.2"/>\n'
        f'  <polygon points="750.5,119 757.5,119 754,124" fill="{t.connector}"/>\n'
        f"{nodes_svg}\n"
        f"{chips_svg}\n"
        f"</svg>\n"
    )


def render_papers_featured_card_svg(theme: ThemePalette) -> str:
    """Render full-width featured spotlight card for coralstay/papers-i-must-read."""
    t = theme
    purple_fg, purple_bg, purple_border = t.tones["purple"]
    blue_fg = t.tones["blue"][0]
    green_fg = t.tones["green"][0]
    amber_fg = t.tones["amber"][0]
    cid = f"papers-i-must-read-{t.name}"
    w = PAPERS_CARD_WIDTH
    h = PAPERS_CARD_HEIGHT

    badge = "FEATURED · 72 PAPERS"
    badge_w = max(124, int(len(badge) * 6.8 + 20))
    badge_x = w - 24 - 18 - badge_w

    chips = (
        (24, 196, purple_fg, "CANON", "72 (13 pillars)"),
        (232, 196, blue_fg, "DIRECT PDF", "56/72 open"),
        (440, 206, green_fg, "CODE LINKS", "72 / 187 refs"),
        (658, 198, amber_fg, "PLAYBOOK", "19 SE · 10 ECC+"),
    )
    chip_elements = []
    for x, cw, dot_color, label, value in chips:
        chip_elements.append(
            f'  <g transform="translate({x}, 72)">\n'
            f'    <rect width="{cw}" height="26" rx="6" fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>\n'
            f'    <circle cx="12" cy="13" r="3" fill="{dot_color}"/>\n'
            f'    <text x="22" y="16.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{t.chip_label}">{escape(label)}</text>\n'
            f'    <text x="{cw - 10}" y="16.5" text-anchor="end" font-family="{MONO_FONT}" font-size="10" font-weight="600" fill="{t.chip_value}">{escape(value)}</text>\n'
            f"  </g>"
        )
    chips_svg = "\n".join(chip_elements)

    line1 = "우선 읽기 12선(P1~P8) + 실전 공학 24편(P9~P13): 원문·공개 PDF 직통과 origin/main 실제 소스 코드 링크 1:1 대조"
    line2 = "과장·미구현 경계 투명 분리(직접 구현 2 · 부분·변형 36 · 규격·테스트 8 · 반증·대조 26) · 20저장소 42건 인용 감사 원장"
    footer = "Peer-Reviewed 56 (77.8%) · Preprint 16 · Direct PDF 56 · origin/main Code Links 187 (72/72) · Zero Hallucinated Citations"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="papers-i-must-read — 13대 기둥 72편 필독 문헌, 56편 공개 PDF 직통 및 72편 전수 origin/main 실제 코드 대조">\n'
        f"  <title>papers-i-must-read — Featured Reading Canon &amp; Code Evidence (coralstay)</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="clip-{cid}">\n'
        f'      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="cbg-{cid}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.card_bg_start}"/>\n'
        f'      <stop offset="100%" stop-color="{t.card_bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="cbar-{cid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{purple_fg}"/>\n'
        f'      <stop offset="55%" stop-color="{blue_fg}" stop-opacity="0.8"/>\n'
        f'      <stop offset="100%" stop-color="{green_fg}" stop-opacity="0.25"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="cglow-{cid}" cx="92%" cy="10%" r="52%">\n'
        f'      <stop offset="0%" stop-color="{purple_fg}" stop-opacity="{"0.16" if t.name == "dark" else "0.09"}"/>\n'
        f'      <stop offset="100%" stop-color="{purple_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f'    <pattern id="dots-{cid}" width="24" height="24" patternUnits="userSpaceOnUse">\n'
        f'      <circle cx="2" cy="2" r="0.9" fill="{t.dot_grid}" fill-opacity="{"0.30" if t.name == "dark" else "0.36"}"/>\n'
        f"    </pattern>\n"
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{w}" height="{h}" fill="url(#dots-{cid})"/>\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{w}" height="3" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.6" y="0.6" width="{w - 1.2}" height="{h - 1.2}" rx="12" fill="none" stroke="{purple_border}" stroke-width="1.2"/>\n'
        f'  <circle cx="28" cy="24" r="3.6" fill="{purple_fg}"/>\n'
        f'  <text x="39" y="27.5" font-family="{MONO_FONT}" font-size="9.8" font-weight="600" letter-spacing="1.0" fill="{purple_fg}">FEATURED READING CANON · 13 PILLARS · 44 REPOS MAPPED · CODE-VERIFIED</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_w}" height="20" rx="10" fill="{purple_bg}" stroke="{purple_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_w / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.5" font-weight="700" fill="{purple_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{w - 24}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{purple_fg}">&#x2197;</text>\n'
        f'  <text x="24" y="57" font-family="{SANS_FONT}" font-size="19" font-weight="700" letter-spacing="-0.3" fill="{t.title}">읽어야 할 문서 · papers-i-must-read</text>\n'
        f'  <text x="{w - 24}" y="56" text-anchor="end" font-family="{SANS_FONT}" font-size="10.4" font-weight="500" fill="{t.subtitle_muted}">필독 문헌 72편 · 공개 PDF 56편 · origin/main 실제 코드 대조 72편 전수</text>\n'
        f"{chips_svg}\n"
        f'  <text x="24" y="121" font-family="{SANS_FONT}" font-size="11.2" font-weight="600" fill="{t.subtitle_main}">{escape(line1)}</text>\n'
        f'  <text x="24" y="140" font-family="{SANS_FONT}" font-size="10.8" font-weight="400" fill="{t.subtitle_muted}">{escape(line2)}</text>\n'
        f'  <line x1="24" y1="154" x2="{w - 24}" y2="154" stroke="{t.divider}" stroke-width="1"/>\n'
        f'  <text x="24" y="172" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(footer)}</text>\n'
        f"</svg>\n"
    )


def render_workspace_audit_card_svg(theme: ThemePalette) -> str:
    """Render full-width self-audit summary card placed between the hero banner and main projects."""
    t = theme
    tone_fg, tone_bg, tone_border = t.tones["red"]
    amber_fg = t.tones["amber"][0]
    cid = f"workspace-audit-{t.name}"
    w = AUDIT_CARD_WIDTH
    h = AUDIT_CARD_HEIGHT

    badge = "AUDIT · 6 ISSUES"
    badge_w = max(96, int(len(badge) * 6.8 + 20))
    badge_x = w - 24 - 18 - badge_w

    chips = [
        (24, 194, amber_fg, "META · LEARN", "33/43 (76.7%)"),
        (230, 194, tone_fg, "NO WORKFLOW", "27/43 (62.8%)"),
        (436, 194, amber_fg, "DOCSYNC 0/0", "30/40 (75.0%)"),
        (642, 214, tone_fg, "UNCOMMITTED", "11 repos · 2,259"),
    ]
    chip_elements = []
    for x, cw, dot_color, label, value in chips:
        chip_elements.append(
            f'  <g transform="translate({x}, 72)">\n'
            f'    <rect width="{cw}" height="26" rx="6" fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>\n'
            f'    <circle cx="12" cy="13" r="3" fill="{dot_color}"/>\n'
            f'    <text x="22" y="16.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{t.chip_label}">{escape(label)}</text>\n'
            f'    <text x="{cw - 10}" y="16.5" text-anchor="end" font-family="{MONO_FONT}" font-size="10" font-weight="600" fill="{t.chip_value}">{escape(value)}</text>\n'
            f"  </g>"
        )
    chips_svg = "\n".join(chip_elements)

    issues = (
        (24, 122, "1. 수단·목적 역전", "메타·학습 45.6만 줄(50.9%) · 빈 트랙 16/17 · 풀이 0/151"),
        (450, 122, "4. 파편화·중복", "3중 잠금 수정 · build-diagrams 5곳(팩토리 4) · 중복 쌍"),
        (24, 146, "2. 통과(PASS) 착시", "스텁 4/10 · 보안 우회 7건 · erp-toy 코드 0줄 · 실측 0회"),
        (450, 146, "5. 미커밋·문서 모순", "2,259건 방치 · .gitignore 훼손 · 911줄 README · 10브랜치"),
        (24, 170, "3. 핵심 가설 미실증", "실험 1 2단 파이프라인 중단 · 실험 2 모델 호출 0회"),
        (450, 170, "6. 종속·내구 평가", "단일 머신 종속 · docs/07 평가 고위험 29/43 · 핵심 7"),
    )
    issue_elements = []
    for x, y, label, detail in issues:
        issue_elements.append(
            f'  <circle cx="{x + 4}" cy="{y - 3.5}" r="2.6" fill="{tone_fg}"/>\n'
            f'  <text x="{x + 13}" y="{y}" font-family="{SANS_FONT}" font-size="11.2" font-weight="700" fill="{t.subtitle_main}">{escape(label)}</text>\n'
            f'  <text x="{x + 122}" y="{y}" font-family="{SANS_FONT}" font-size="10.8" font-weight="400" fill="{t.subtitle_muted}">{escape(detail)}</text>'
        )
    issues_svg = "\n".join(issue_elements)

    footer = "43 audited repos · 895,800 tracked LOC · Core: enclave-ssh-queue · settlebook · ebpf · canary-rollout-lab · docsync"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="이 레포지토리의 문제점 — 43개 등록 저장소 전수 감사 요약 및 6대 구조적 문제">\n'
        f"  <title>이 레포지토리의 문제점 (coralstay/workspace-audit)</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="clip-{cid}">\n'
        f'      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="cbg-{cid}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.card_bg_start}"/>\n'
        f'      <stop offset="100%" stop-color="{t.card_bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="cbar-{cid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{tone_fg}"/>\n'
        f'      <stop offset="55%" stop-color="{amber_fg}" stop-opacity="0.55"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="cglow-{cid}" cx="92%" cy="10%" r="48%">\n'
        f'      <stop offset="0%" stop-color="{tone_fg}" stop-opacity="{"0.11" if t.name == "dark" else "0.06"}"/>\n'
        f'      <stop offset="100%" stop-color="{tone_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="28" cy="24" r="3.4" fill="{tone_fg}"/>\n'
        f'  <text x="39" y="27.5" font-family="{MONO_FONT}" font-size="9.8" font-weight="600" letter-spacing="1.0" fill="{tone_fg}">WORKSPACE SELF-AUDIT · 43 REPOS · 2026-12-20</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_w}" height="20" rx="10" fill="{tone_bg}" stroke="{tone_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_w / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{tone_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{w - 24}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
        f'  <text x="24" y="57" font-family="{SANS_FONT}" font-size="18.5" font-weight="700" letter-spacing="-0.3" fill="{t.title}">이 레포지토리의 문제점</text>\n'
        f'  <text x="{w - 24}" y="56" text-anchor="end" font-family="{SANS_FONT}" font-size="10.2" font-weight="500" fill="{t.subtitle_muted}">의도적 프롬프팅 실험 저장소를 상용 기준으로 집계(평가 지표로 무의미) · workspace-audit</text>\n'
        f"{chips_svg}\n"
        f'  <line x1="436" y1="109" x2="436" y2="177" stroke="{t.divider}" stroke-width="1"/>\n'
        f"{issues_svg}\n"
        f'  <line x1="24" y1="191" x2="{w - 24}" y2="191" stroke="{t.divider}" stroke-width="1"/>\n'
        f'  <text x="24" y="211" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(footer)}</text>\n'
        f"</svg>\n"
    )


def render_verified_strengths_card_svg(theme: ThemePalette, metrics: dict[str, Any] | None = None) -> str:
    """Render full-width 4-axis fact-checked engineering strengths and delivery style banner."""
    t = theme
    metrics_data = metrics if metrics is not None else load_github_metrics()
    public_total = int((metrics_data.get("repositories") or {}).get("public_total", 46))
    contrib = metrics_data.get("contributions_1y") or {}
    commits = int(contrib.get("commits", 4157))
    pull_requests = int(contrib.get("pull_requests", 399))
    active_weeks = int(contrib.get("active_weeks", 20))

    blue_fg = t.tones["blue"][0]
    green_fg, green_bg, green_border = t.tones["green"]
    cid = f"verified-strengths-{t.name}"
    w = STRENGTHS_CARD_WIDTH
    h = STRENGTHS_CARD_HEIGHT

    badge = "VERIFIED · 4 AXES"
    badge_w = max(100, int(len(badge) * 6.8 + 20))
    badge_x = w - 24 - 18 - badge_w

    axes = (
        (
            24,
            74,
            "01",
            "blue",
            "FAST DELIVERY",
            "빠른 실무 구현 · 짧은 완결 주기",
            "이론 연구보다 설계·구현·테스트·배포를 빠르게 쳐내는 실행력",
            "Settlebook 7일(97커밋) · pdf-flow 8일(63커밋) · enclave 5일",
            f"최근 {active_weeks}활성 주 {commits:,}커밋 · {pull_requests:,} PR · 에이전트 프롬프트 실험 5,217건",
            "settlebook (7d) · pdf-flow-server (8d) · prompt experiments (5,217)",
        ),
        (
            446,
            74,
            "02",
            "purple",
            "AI CONTROL",
            "비결정적 AI를 통제하는 안전장치",
            '"AI는 확률적으로 실수한다"는 전제로 승인·검증 경계를 직접 개발',
            "폭발 반경·Diff 확인 후 Touch ID 승인 macOS 앱(enclave v0.5.2)",
            "39개 커밋·테스트 훅(agile-hooks) · 반례 차분 검증기(refactoring-domain)",
            "enclave-ssh-queue · agile-hooks (39) · refactoring-domain",
        ),
        (
            24,
            205,
            "03",
            "green",
            "VERIFIED OPS",
            "실측 검증 · 미검증 한계 투명 공개",
            "핵심 서비스에 복식부기·RLS·변이·아키텍처·카나리 자동 롤백 적용",
            "Settlebook(JUnit 287·PIT 84.2%) · pdf-flow(pytest 93·86.1%)",
            '비용 중단 pg-orm-boundary-lab도 "1계층 미검증" 감사 리포트 공개',
            "settlebook · pdf-flow · canary-rollout-lab · pg-orm-boundary-lab",
        ),
        (
            446,
            205,
            "04",
            "cyan",
            "SYSTEMS & OPS",
            "실커널 실측 · 코드 기반 운영 표준화",
            "kray eBPF L2~L7 나노초 실커널 추적(54 BPF · 100/100 랩 · v2.0.4)",
            "dev-toolchain 44저장소·126링크(0불일치) · bin 60종 CLI 단일 정본",
            "Rulesets 11보호·29위생 · docsync 원시 파싱 10곳 · 문헌 72/서재 234",
            "kray (eBPF) · dev-toolchain (170 OK) · .github Rulesets · docsync",
        ),
    )

    panel_w = 410
    panel_h = 119
    panel_elements: list[str] = []
    for px, py, num, tone, tag, heading, l1, l2, l3, evidence in axes:
        p_fg, p_bg, p_border = t.tones[tone]
        panel_elements.append(
            f'  <g transform="translate({px}, {py})">\n'
            f'    <rect width="{panel_w}" height="{panel_h}" rx="9" fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>\n'
            f'    <rect x="1" y="14" width="3" height="91" rx="1.5" fill="{p_fg}"/>\n'
            f'    <rect x="14" y="13" width="24" height="17" rx="5" fill="{p_bg}" stroke="{p_border}" stroke-width="1"/>\n'
            f'    <text x="26" y="24.8" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.2" font-weight="700" fill="{p_fg}">{escape(num)}</text>\n'
            f'    <text x="46" y="25.5" font-family="{SANS_FONT}" font-size="12.2" font-weight="700" letter-spacing="-0.2" fill="{t.title}">{escape(heading)}</text>\n'
            f'    <text x="{panel_w - 14}" y="24.5" text-anchor="end" font-family="{MONO_FONT}" font-size="8.6" font-weight="600" letter-spacing="0.6" fill="{p_fg}">{escape(tag)}</text>\n'
            f'    <text x="15" y="46" font-family="{SANS_FONT}" font-size="10.4" font-weight="600" fill="{t.subtitle_main}">{escape(l1)}</text>\n'
            f'    <text x="15" y="63" font-family="{SANS_FONT}" font-size="10.2" font-weight="400" fill="{t.subtitle_muted}">{escape(l2)}</text>\n'
            f'    <text x="15" y="80" font-family="{SANS_FONT}" font-size="10.2" font-weight="400" fill="{t.subtitle_muted}">{escape(l3)}</text>\n'
            f'    <line x1="15" y1="92" x2="{panel_w - 15}" y2="92" stroke="{t.divider}" stroke-width="1"/>\n'
            f'    <text x="15" y="108" font-family="{MONO_FONT}" font-size="9.2" font-weight="500" fill="{t.footer_text}">{escape(evidence)}</text>\n'
            f"  </g>"
        )
    panels_svg = "\n".join(panel_elements)

    footer_left = f"{public_total} public repos · {commits:,} commits · 5,217 prompt experiments · 63 sessions"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="실제 검증된 강점과 작업 방식 — 빠른 실무 구현, 비결정적 AI 통제 안전장치, 실측 검증, 실커널·운영 표준화 4축">\n'
        f"  <title>실제 검증된 강점과 작업 방식 (coralstay)</title>\n"
        f"  <defs>\n"
        f'    <clipPath id="clip-{cid}">\n'
        f'      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/>\n'
        f"    </clipPath>\n"
        f'    <linearGradient id="cbg-{cid}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{t.card_bg_start}"/>\n'
        f'      <stop offset="100%" stop-color="{t.card_bg_end}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="cbar-{cid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{blue_fg}"/>\n'
        f'      <stop offset="55%" stop-color="{green_fg}" stop-opacity="0.75"/>\n'
        f'      <stop offset="100%" stop-color="{green_fg}" stop-opacity="0"/>\n'
        f"    </linearGradient>\n"
        f'    <radialGradient id="cglow-{cid}" cx="92%" cy="8%" r="48%">\n'
        f'      <stop offset="0%" stop-color="{blue_fg}" stop-opacity="{"0.11" if t.name == "dark" else "0.06"}"/>\n'
        f'      <stop offset="100%" stop-color="{blue_fg}" stop-opacity="0"/>\n'
        f"    </radialGradient>\n"
        f'    <pattern id="dots-{cid}" width="24" height="24" patternUnits="userSpaceOnUse">\n'
        f'      <circle cx="2" cy="2" r="0.9" fill="{t.dot_grid}" fill-opacity="{"0.28" if t.name == "dark" else "0.35"}"/>\n'
        f"    </pattern>\n"
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{w}" height="{h}" fill="url(#dots-{cid})"/>\n'
        f'    <rect width="{w}" height="{h}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="28" cy="24" r="3.4" fill="{blue_fg}"/>\n'
        f'  <text x="39" y="27.5" font-family="{MONO_FONT}" font-size="9.8" font-weight="600" letter-spacing="1.0" fill="{blue_fg}">FACT-CHECKED PROFILE · FAST DELIVERY · AI CONTROL · EVIDENCE</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_w}" height="20" rx="10" fill="{green_bg}" stroke="{green_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_w / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{green_fg}">{escape(badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{w - 24}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
        f'  <text x="24" y="57" font-family="{SANS_FONT}" font-size="18.5" font-weight="700" letter-spacing="-0.3" fill="{t.title}">실제 검증된 강점과 작업 방식</text>\n'
        f'  <text x="{w - 24}" y="56" text-anchor="end" font-family="{SANS_FONT}" font-size="10.5" font-weight="500" fill="{t.subtitle_muted}">연구자형 아키텍트가 아닌 빠른 실무 전달 · AI 통제 · 실측 근거 4축</text>\n'
        f"{panels_svg}\n"
        f'  <line x1="24" y1="338" x2="{w - 24}" y2="338" stroke="{t.divider}" stroke-width="1"/>\n'
        f'  <text x="24" y="356" font-family="{MONO_FONT}" font-size="9.6" font-weight="500" fill="{t.footer_text}">{escape(footer_left)}</text>\n'
        f'  <text x="{w - 24}" y="356" text-anchor="end" font-family="{SANS_FONT}" font-size="9.6" font-weight="500" fill="{t.subtitle_muted}">아래 프롬프트 실험 · 1차 근거 링크 보기</text>\n'
        f"</svg>\n"
    )


def render_card_svg(card: BentoCardSpec, theme: ThemePalette) -> str:
    """Render a deterministic clickable Bento card SVG matching the hero design system."""
    t = theme
    tone_fg, tone_bg, tone_border = t.tones[card.tone]
    cid = f"{card.slug}-{t.name}"
    return (
        _card_frame_prefix(cid, t, tone_fg, f"{card.title} — {card.line1}", f"{card.title} ({card.badge})")
        + _card_frame_shell(cid, t, tone_fg, tone_bg, tone_border, card.category, card.badge)
        + f'  <text x="22" y="56" font-family="{SANS_FONT}" font-size="16" font-weight="700" letter-spacing="-0.2" fill="{t.title}">{escape(card.title)}</text>\n'
        + f'  <text x="22" y="77" font-family="{SANS_FONT}" font-size="11.5" font-weight="500" fill="{t.subtitle_main}">{escape(card.line1)}</text>\n'
        + f'  <text x="22" y="95" font-family="{SANS_FONT}" font-size="11.5" font-weight="400" fill="{t.subtitle_muted}">{escape(card.line2)}</text>\n'
        + f'  <line x1="22" y1="109" x2="{CARD_WIDTH - 22}" y2="109" stroke="{t.divider}" stroke-width="1"/>\n'
        + f'  <text x="22" y="126" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(card.stack)}</text>\n'
        + "</svg>\n"
    )


def render_activity_card_svg(theme: ThemePalette, metrics: dict[str, Any]) -> str:
    """Render GraphQL 1-year contribution summary and 16-week sparkline SVG card."""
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
    """Render GraphQL public non-fork repository language breakdown SVG card."""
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
        footer = f"Latest Release: {latest['repo']} {latest['tag']}{extra} · {observed_date}"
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
        + f'  <text x="22" y="51" font-family="{SANS_FONT}" font-size="14.5" font-weight="700" letter-spacing="-0.2" fill="{t.title}">공개 비포크 저장소 언어 비중 ({non_fork_total}개)</text>\n'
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
            archived_suffix = " *(아카이브)*" if live.get("is_archived") else ""
            bullets.append(f"- [**`{name}`**]({url}): {summary}{archived_suffix}")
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
        f"> GitHub `GraphQL` 공개 스냅샷([`docs/stats/github-metrics.v1.json`](./docs/stats/github-metrics.v1.json), 기준일 `{observed}`) 기준 공개 저장소 **`{public_total}`개**(`비포크 {public_non_fork}` · `포크 {public_fork}`)를 자동 집계했습니다 *(비공개 저장소는 제외하며, 신규 공개 저장소·포크는 일일 자동 동기화로 자동 편입됩니다)*.",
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
    status = hub_status or load_hub_overall_status()
    metrics_data = metrics if metrics is not None else load_github_metrics()
    outputs: dict[Path, str] = {
        ASSETS_DIR / "hero-dark.svg": render_hero_svg(DARK_THEME, hub_status=status, metrics=metrics_data),
        ASSETS_DIR / "hero-light.svg": render_hero_svg(LIGHT_THEME, hub_status=status, metrics=metrics_data),
        CARDS_DIR / "workspace-audit-dark.svg": render_workspace_audit_card_svg(DARK_THEME),
        CARDS_DIR / "workspace-audit-light.svg": render_workspace_audit_card_svg(LIGHT_THEME),
        CARDS_DIR / "verified-strengths-dark.svg": render_verified_strengths_card_svg(DARK_THEME, metrics=metrics_data),
        CARDS_DIR / "verified-strengths-light.svg": render_verified_strengths_card_svg(LIGHT_THEME, metrics=metrics_data),
        CARDS_DIR / "papers-i-must-read-dark.svg": render_papers_featured_card_svg(DARK_THEME),
        CARDS_DIR / "papers-i-must-read-light.svg": render_papers_featured_card_svg(LIGHT_THEME),
        CARDS_DIR / "github-activity-dark.svg": render_activity_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-activity-light.svg": render_activity_card_svg(LIGHT_THEME, metrics_data),
        CARDS_DIR / "github-languages-dark.svg": render_languages_card_svg(DARK_THEME, metrics_data),
        CARDS_DIR / "github-languages-light.svg": render_languages_card_svg(LIGHT_THEME, metrics_data),
    }
    for card in BENTO_CARDS:
        outputs[CARDS_DIR / f"{card.slug}-dark.svg"] = render_card_svg(card, DARK_THEME)
        outputs[CARDS_DIR / f"{card.slug}-light.svg"] = render_card_svg(card, LIGHT_THEME)
    return outputs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render or check profile hero, Bento/GraphQL SVGs, and README recent slot.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs and README slot match renderer output.")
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
        print(f"[hero-svg] PASS: {len(outputs)} SVG assets and README github-metrics slots match renderer output")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    if current_readme != expected_readme:
        README_PATH.write_text(expected_readme, encoding="utf-8")
    print(f"[hero-svg] WROTE: {len(outputs)} SVG assets and synced README github-metrics slots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
