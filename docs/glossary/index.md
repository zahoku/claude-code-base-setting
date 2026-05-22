---
title: 용어집
---

# 용어집

본문 어디서나 점선 밑줄이 있는 단어는 마우스 올리면 풀이가 뜬다. 여기는 그 풀이가 어디서 왔는지·왜 그렇게 부르는지 같이 정리.

!!! tip "툴팁 추가 방법"

    `docs/includes/abbreviations.md`에 `*[XYZ]: 풀이` 줄을 추가하면 사이트 전역에 자동 적용. MkDocs Material의 `pymdownx.snippets.auto_append` 기능.

## A–M

### Agent / Subagent

같은 단어가 두 가지 의미로 쓰임. 헷갈리기 쉬움.

- **Agent** (포괄적) — Claude Code 안에서 일하는 모든 "독립 단위 Claude". 메인 세션 자체도 포함.
- **Subagent** (좁은 의미) — 메인 대화와 분리된 컨텍스트 윈도우에서 일하는 보조 Claude. Agent tool로 호출.

별도 [Subagents](../features/subagents.md) 페이지.

### Agent View

`claude agents` 명령으로 여는 백그라운드 세션 통합 대시보드. supervisor 프로세스가 호스팅.

### CLI

Command Line Interface. *옛 의미*: 그래픽 인터페이스(GUI) 등장 전엔 모든 컴퓨터 사용이 CLI. *현재 의미*: 개발자가 자주 쓰는 텍스트 기반 도구. Claude Code의 `claude` 명령이 CLI.

### CLAUDE.md

Claude가 세션 시작 시 자동으로 읽는 컨텍스트 마크다운. 두 종류:
- 글로벌: `~/.claude/CLAUDE.md` — 사용자별 룰
- 프로젝트: `.claude/CLAUDE.md` 또는 루트 `CLAUDE.md` — 그 코드베이스의 사실

### Effort

Claude의 reasoning 깊이 레벨. `low` / `medium` / `high` / `xhigh` / `max`. 모델별 가용 레벨 다름. `/effort`로 슬라이더.

### Hook

Claude Code 라이프사이클의 특정 이벤트(PreToolUse, PostToolUse, Stop, PreCompact 등)에 자동 실행되는 명령·HTTP·프롬프트.

별도 [Hooks](../features/hooks.md) 페이지.

### MCP (Model Context Protocol)

LLM이 외부 도구·데이터에 연결되는 **표준 프로토콜**. Anthropic이 표준 초안 공개. HTTP가 웹의 transport 표준이듯, MCP는 LLM-도구 통합 표준 layer.

별도 [MCP](../features/mcp.md) 페이지.

## N–Z

### OAuth

Open Authorization. *어원*: 자격증명을 노출하지 않고 권한을 위임하는 표준. "내 비밀번호 안 주고 X 권한만 줄게"가 핵심. 1.0 → 2.0 → 2.1 진화.

### Plugin

skills + agents + hooks + commands + MCP + LSP + themes + monitors를 한 묶음으로 배포하는 단위.

별도 [Plugins](../features/plugins.md) 페이지.

### Skill

`SKILL.md` 한 장에 적은 워크플로·체크리스트·명령. `/skill-name`으로 직접 또는 Claude가 자동 호출.

별도 [Skills](../features/skills.md) 페이지.

### Slash Command

`/`로 시작하는 명령. 빌트인(`/help`, `/clear` 등) + 사용자 skill(`/my-skill`) + 플러그인(`/plugin:skill`).

### Subagent

→ [Agent / Subagent](#agent-subagent)

### TUI

Text User Interface. *어원*: GUI(graphical)에 대비한 텍스트 기반 풀스크린 UI. `htop`, `vim`, `tmux`, `claude agents` 같은 풀스크린 텍스트 인터페이스가 TUI. **CLI ⊂ TUI** 아니라 *겹치는 영역*: CLI는 보통 줄 단위 입출력, TUI는 화면 전체 제어.

### Vault

옵시디언의 "보관함". *영어 의미*: 금고·납골당. 옵시디언이 *folder* 라 부르지 않고 *vault* 라 부른 이유는 마케팅적 선택 — 사용자 메모를 "귀중품"으로 프레임. 같은 디렉토리 구조라도 "vault"라는 말 듣는 순간 사용자가 다르게 행동함.

### Worktree

git의 한 기능. 같은 저장소를 **여러 디렉토리**에 동시에 체크아웃. 브랜치 두 개를 동시에 작업할 때 stash·checkout 안 하고 그냥 다른 폴더 열기. Claude Code 백그라운드 세션이 충돌 방지로 자동 사용.

### YAML / JSON

데이터 직렬화 포맷. YAML이 들여쓰기 기반·사람 친화, JSON이 중괄호 기반·기계 친화. **YAML은 JSON의 superset** — 모든 valid JSON은 valid YAML.
