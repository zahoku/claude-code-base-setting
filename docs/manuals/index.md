---
title: 내 세팅 매뉴얼
---

# 내 세팅 매뉴얼

내가 굳혀 둔 환경. 새 머신 셋업하거나 룰 흩어지지 않게 한 곳에 모은다.

## 구성 위치 한눈에

```text
~/.claude/
├── CLAUDE.md                ← 글로벌 룰 (모든 프로젝트에 적용)
├── settings.json            ← permissions / hooks / plugins / marketplaces
├── settings.local.json      ← 로컬 전용 (gitignore 가정)
├── agents/                  ← (사용자 정의 subagent — 현재 비어있음)
├── commands/                ← (사용자 정의 명령 — 비어있음, skills/로 마이그레이트 권장)
├── skills/                  ← (사용자 정의 skill — 비어있음)
├── hooks/                   ← (스크립트 hook — 비어있음, settings.json에 인라인 사용)
├── themes/                  ← 커스텀 테마
├── plugins/                 ← 설치된 플러그인 캐시
└── (기타 daemon·sessions·jobs 등 런타임 디렉토리)

~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Zahoku-Studio/
└── (옵시디언 vault — git X, iCloud로 sync)

~/personal/
└── payments.md              ← 결제 등록처 추적
```

## 페이지

| 파일 | 무엇 |
|------|------|
| [글로벌 CLAUDE.md](global-claude-md.md) | 한국어 반말, 자율 커밋 룰, 진단 우선, MVP 미루기 금지 등 모든 룰 |
| [settings.json](settings-json.md) | permissions, PreCompact hook, plugins, marketplaces |
| [메모리 시스템](memory-system.md) | auto memory 동작 방식, MEMORY.md 구조, 4가지 타입 |
| [Obsidian Vault 전략](obsidian-vault.md) | Zahoku-Studio 폴더 구조, daily-work/knowledge/concepts/ideas 역할 |
| [결제 정보 추적](payment-tracking.md) | `~/personal/payments.md` 운영 |
