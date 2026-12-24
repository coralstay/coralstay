---
title: profile-docs-index
description: coralstay GitHub 프로필 저장소(coralstay/coralstay) 상세 문서 및 통합 검증 허브 색인
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-20'
updated_date: '2026-12-24'
---

# coralstay 프로필 문서 색인

<!-- [왜] 프로필 대문(README.md)의 ./docs/ 링크가 단순 파일 목록 대신 실험 설계와 통합 검증 허브로 바로 연결되는 안내 문서를 제공하기 위해 필요하다. -->
<!-- [동작] AI-native Software Engineering 근거 원장, AI 개발 실험 1·2 상세 문서, docsync v2 통합 검증 허브(docs/docsync/HUB.md), 원시 아티팩트 SHA-256 허브(reports/VERIFICATION_HUB.md)의 역할과 경로를 표로 색인한다. -->
<!-- [확인] docsync check --strict 및 source-header lint --strict 통과로 상대 링크와 문서 정합성을 확인한다. -->
<!-- [한계] 하위 저장소별 세부 설계 문서는 각 저장소의 docs/에 분산 관리하며 본 색인은 프로필 저장소 내부 문서만 다룬다. -->

| 문서 | 역할 | 비고 |
| :--- | :--- | :--- |
| [프로필 대문 (`../README.md`)](../README.md) | 슬림 헤더·GraphQL 카드, 접힘 상세 탐색, 공개 저장소 자동 집계 디렉터리 | 라이트·다크 테마 정적 SVG |
| [이해 · 검증 중심 개발 근거 원장 (`AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md`)](./AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md) | 1972 고전 원전 16 · 2022–2026 논문 24 · 산업·Anthropic 리포트 9 · 프레임워크 3 · 글로벌 기업 11 (총 63건) | Crossref DOI·arXiv·HTTP 200 검증 |
| [실험 1 동작 흐름 · 저장소 카탈로그 (`EXPERIMENT_1_ARCHIVE_AND_CATALOG.md`)](./EXPERIMENT_1_ARCHIVE_AND_CATALOG.md) | 지식 분할·사람 검증 평가셋·검색 주입과 훅·백로그 기반 프로그래밍(실험 1) | 계속 진행 중 |
| [실험 2 상세 설계 및 선행 근거 (`EXPERIMENT_2_CLI_CONTROL_PLANE.md`)](./EXPERIMENT_2_CLI_CONTROL_PLANE.md) | 명령줄 인터페이스(Command-Line Interface) 제어 평면 기반 자율 도구 활용(실험 2) | 계속 진행 중 |
| [GitHub GraphQL 공개 지표 스냅샷 (`stats/github-metrics.v1.json`)](./stats/github-metrics.v1.json) | 최근 1년 공개 기여·16주 추세·언어 비중·공개 저장소 목록·최신 릴리스·코드 병합 요청 정본 | `fetch_github_metrics.py` 일일·주간 자동 갱신 |
| [공개 저장소 소개 사전 (`stats/repo-directory.json`)](./stats/repo-directory.json) | `README.md` 공개 저장소 디렉터리 슬롯용 주제 분류 및 한국어 소개 사전 | 신규 공개 저장소·포크 자동 편입 |
| [통합 문서일치 검증 허브 (`docsync/HUB.md`)](./docsync/HUB.md) | 12개 공개 저장소의 `facts.v1.json` 제로 트러스트 집계 결과 | `docsync v2` 자동 생성 |
| [허브 집계 데이터 (`docsync/hub-summary.v1.json`)](./docsync/hub-summary.v1.json) | 히어로 배너 상태 배지 및 `README.md` 슬롯 주입 원천 JSON | 주간 자동 동기화 |
| [원시 아티팩트 검증 허브 (`../reports/VERIFICATION_HUB.md`)](../reports/VERIFICATION_HUB.md) | 원시 XML·JSON·SARIF 리포트 `SHA-256` 대조표 | `build_verification_hub.py --check` |
