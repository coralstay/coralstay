#!/usr/bin/env python3
# ---
# title: render_hero_svg
# description: GitHub 프로필 대문용 라이트·다크 테마 대응 정적 SVG 히어로 배너 및 14종 클릭 가능 Bento 카드 생성·검증 스크립트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-20'
# updated_date: '2026-12-20'
# ---
# [왜] GitHub 프로필 README는 인라인 CSS와 외부 스크립트를 차단하므로 외부 배지 서버 의존 없이 라이트·다크 테마에 자동 대응하는 정적 SVG 히어로와 2열 Bento 카드 세트를 단일 디자인 시스템으로 결정론적 생성·검증하기 위해 필요하다.
# [동작] 입력: 테마 팔레트(dark/light), docs/docsync/hub-summary.v1.json(overall_status) 및 히어로·14종 Bento 카드 선언 목록 -> 처리: 스크립트·원격 URL 0건의 순수 정적 SVG 30장(히어로 2 + 카드 28) 조립 -> 출력: assets/hero-*.svg 및 assets/cards/*.svg 생성 또는 --check 바이트 일치 검증.
# [확인] python3 scripts/render_hero_svg.py --check 종료 코드 0, scripts/test_render_hero_svg.py 통과(PASS/FAIL 상태 전환 포함) 및 rsvg-convert PNG 육안 검수로 확인한다.
# [한계] docsync 종합 판정은 hub-summary.v1.json에서 동적으로 읽으나, 히어로 내 저장소 수·프로젝트 수·문헌 수는 선언 상수이므로 구조 변경 시 본 스크립트를 갱신·재실행해야 한다.
"""GitHub 프로필 대문용 라이트·다크 정적 SVG 히어로 및 Bento 카드 렌더러."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import sys
from xml.sax.saxutils import escape

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
CARDS_DIR = ASSETS_DIR / "cards"
HUB_SUMMARY_PATH = REPO_ROOT / "docs" / "docsync" / "hub-summary.v1.json"

HERO_WIDTH = 880
HERO_HEIGHT = 216

CARD_WIDTH = 432
CARD_HEIGHT = 140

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
    BentoCardSpec(
        slug="must-read-papers",
        category="READING CANON",
        badge="48 PAPERS",
        tone="purple",
        title="읽어야 할 문서 · must-read-papers",
        line1="무중복 문헌 48편 · 19대 방법론 · 11개 기업 사례",
        line2="실무 하네스(affaan-m/ECC · 로렌 탄 @poteto) 비교",
        stack="Canon 48 · 10 Harnesses · Audit 42 · Hypotheses H1~H4",
    ),
)


def load_hub_overall_status(summary_path: Path = HUB_SUMMARY_PATH) -> str:
    """Read docsync hub overall_status dynamically from committed hub-summary JSON."""
    if not summary_path.is_file():
        return "UNKNOWN"
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    raw = str(data.get("overall_status", "UNKNOWN")).strip().upper()
    return raw if raw else "UNKNOWN"


def render_hero_svg(theme: ThemePalette, hub_status: str | None = None) -> str:
    """Render a deterministic static SVG hero banner for the given theme."""
    t = theme
    status = (hub_status or load_hub_overall_status()).strip().upper()
    status_tone = "green" if status == "PASS" else ("red" if status == "FAIL" else "amber")
    pill_text_color, pill_bg_color, pill_border_color = t.tones[status_tone]
    pill_label = f"docsync v2 {status}"
    pill_width = max(128, int(len(pill_label) * 6.8 + 30))

    dot_blue = t.tones["blue"][0]
    dot_green = t.tones["green"][0]
    dot_amber = t.tones["amber"][0]
    dot_purple = t.tones["purple"][0]

    chips = [
        (38, 192, dot_blue, "REPOS", "46 (44 public)"),
        (242, 192, dot_green, "PROJECTS", "7 · 2 labs"),
        (446, 192, dot_amber, "AI LAB", "2 ongoing"),
        (650, 192, dot_purple, "CANON", "48 papers"),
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


def render_card_svg(card: BentoCardSpec, theme: ThemePalette) -> str:
    """Render a deterministic clickable Bento card SVG matching the hero design system."""
    t = theme
    tone_fg, tone_bg, tone_border = t.tones[card.tone]
    cid = f"{card.slug}-{t.name}"
    badge_width = max(54, int(len(card.badge) * 7.0 + 20))
    badge_x = CARD_WIDTH - 22 - 18 - badge_width

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_WIDTH}" height="{CARD_HEIGHT}" '
        f'viewBox="0 0 {CARD_WIDTH} {CARD_HEIGHT}" role="img" '
        f'aria-label="{escape(card.title)} — {escape(card.line1)}">\n'
        f"  <title>{escape(card.title)} ({escape(card.badge)})</title>\n"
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
        f"  </defs>\n"
        f'  <g clip-path="url(#clip-{cid})">\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cbg-{cid})"/>\n'
        f'    <rect width="{CARD_WIDTH}" height="{CARD_HEIGHT}" fill="url(#cglow-{cid})"/>\n'
        f'    <rect x="0" y="0" width="{CARD_WIDTH}" height="2" fill="url(#cbar-{cid})"/>\n'
        f"  </g>\n"
        f'  <rect x="0.5" y="0.5" width="{CARD_WIDTH - 1}" height="{CARD_HEIGHT - 1}" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>\n'
        f'  <circle cx="26" cy="24" r="3.2" fill="{tone_fg}"/>\n'
        f'  <text x="36" y="27.5" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" letter-spacing="1.0" fill="{tone_fg}">{escape(card.category)}</text>\n'
        f'  <g transform="translate({badge_x}, 14)">\n'
        f'    <rect width="{badge_width}" height="20" rx="10" fill="{tone_bg}" stroke="{tone_border}" stroke-width="1"/>\n'
        f'    <text x="{badge_width / 2:.1f}" y="13.5" text-anchor="middle" font-family="{MONO_FONT}" font-size="9.5" font-weight="600" fill="{tone_fg}">{escape(card.badge)}</text>\n'
        f"  </g>\n"
        f'  <text x="{CARD_WIDTH - 22}" y="28" text-anchor="end" font-family="{SANS_FONT}" font-size="13" font-weight="600" fill="{t.arrow_color}">&#x2197;</text>\n'
        f'  <text x="22" y="56" font-family="{SANS_FONT}" font-size="16" font-weight="700" letter-spacing="-0.2" fill="{t.title}">{escape(card.title)}</text>\n'
        f'  <text x="22" y="77" font-family="{SANS_FONT}" font-size="11.5" font-weight="500" fill="{t.subtitle_main}">{escape(card.line1)}</text>\n'
        f'  <text x="22" y="95" font-family="{SANS_FONT}" font-size="11.5" font-weight="400" fill="{t.subtitle_muted}">{escape(card.line2)}</text>\n'
        f'  <line x1="22" y1="109" x2="{CARD_WIDTH - 22}" y2="109" stroke="{t.divider}" stroke-width="1"/>\n'
        f'  <text x="22" y="126" font-family="{MONO_FONT}" font-size="9.8" font-weight="500" fill="{t.footer_text}">{escape(card.stack)}</text>\n'
        f"</svg>\n"
    )


def expected_outputs(hub_status: str | None = None) -> dict[Path, str]:
    status = hub_status or load_hub_overall_status()
    outputs: dict[Path, str] = {
        ASSETS_DIR / "hero-dark.svg": render_hero_svg(DARK_THEME, hub_status=status),
        ASSETS_DIR / "hero-light.svg": render_hero_svg(LIGHT_THEME, hub_status=status),
    }
    for card in BENTO_CARDS:
        outputs[CARDS_DIR / f"{card.slug}-dark.svg"] = render_card_svg(card, DARK_THEME)
        outputs[CARDS_DIR / f"{card.slug}-light.svg"] = render_card_svg(card, LIGHT_THEME)
    return outputs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render or check profile hero and Bento card SVG assets.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs match renderer output.")
    args = parser.parse_args(argv)

    outputs = expected_outputs()
    if args.check:
        mismatches = []
        for path, content in outputs.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                mismatches.append(str(path.relative_to(REPO_ROOT)))
        if mismatches:
            print(f"[hero-svg] DRIFT ({len(mismatches)}): {', '.join(mismatches)}", file=sys.stderr)
            return 1
        print(f"[hero-svg] PASS: {len(outputs)} SVG assets match renderer output")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    print(f"[hero-svg] WROTE: {len(outputs)} SVG assets under assets/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
