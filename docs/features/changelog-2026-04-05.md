---
title: 최근 한달 changelog (2026-04 ~ 2026-05)
---

# 최근 한달 changelog (2026-04 ~ 2026-05)

> **출처**: [code.claude.com/docs/en/changelog](https://code.claude.com/docs/en/changelog) · 2026-05-22 시점

매주 패치가 나오고 있어서 굵직한 것만 정리. 사소한 버그 fix는 생략.

## :material-star-circle: 큰 마일스톤만 먼저

| 날짜 | 버전 | 무엇 |
|------|------|------|
| 2026-04-15 | v2.1.110 | **Fullscreen TUI** (`/tui fullscreen`), 모바일 push notification 툴 |
| 2026-04-16 | v2.1.111 | **Opus 4.7 출시**, `xhigh` effort, `/ultrareview`, `/less-permission-prompts` |
| 2026-04-17 | v2.1.113 | **Native Binary** — JS 번들 대신 플랫폼별 네이티브 바이너리로 실행 |
| 2026-04-18 | v2.1.118 | **테마 커스터마이즈** — `/theme` UI, `~/.claude/themes/`, 플러그인 themes |
| 2026-04-23 | v2.1.119 | `/config` 설정 영구 저장, `--from-pr` GitLab/Bitbucket/GHE 지원 |
| 2026-04-28 | v2.1.120 | **Windows에서 Git Bash 불필요** — PowerShell이 기본 |
| 2026-04-28 | v2.1.121 | MCP `alwaysLoad`, `claude plugin prune`, `/skills` 검색 박스 |
| 2026-04-29 | v2.1.122 | `claude_code.tool` OTEL span에 `agent_id`/`parent_agent_id` |
| 2026-05-01 | v2.1.126 | `claude project purge` (프로젝트 state 일괄 삭제) |
| 2026-05-04 | v2.1.128 | `--plugin-dir`이 `.zip` 받기 시작 |
| 2026-05-06 | v2.1.129 | **`--plugin-url`** — `.zip` URL에서 플러그인 즉시 로드 |
| 2026-05-11 | v2.1.139 | :material-fire: **Agent View 정식** — `claude agents`, `/goal`, hook `args[]` exec form |
| 2026-05-12 | v2.1.140 | Agent tool `subagent_type` 대소문자·구분자 무시 매칭 |
| 2026-05-13 | v2.1.141 | hook `terminalSequence`, `ANTHROPIC_WORKSPACE_ID` (workload identity federation) |
| 2026-05-14 | v2.1.142 | `claude agents` 플래그 대거 추가 (`--add-dir`, `--mcp-config`, `--plugin-dir`, `--model`, `--effort`...), fast mode 기본을 Opus 4.7로 |
| 2026-05-15 | v2.1.143 | **플러그인 의존성 enforcement**, `/plugin` 마켓플레이스에 token 비용 추정치 |
| 2026-05-19 | v2.1.144 | 백그라운드 세션 `/resume` 지원, `/model` 세션 분리 |
| 2026-05-19 | v2.1.145 | **`claude agents --json`**, Stop/SubagentStop hook에 `background_tasks`·`session_crons` |
| 2026-05-21 | v2.1.147 | :material-rename: **`/simplify` → `/code-review`**, effort 레벨, `--comment`로 GitHub PR 인라인 코멘트 |

## :material-school: 컨셉별 정리

### Subagents / Agent View

새 기능이 가장 활발한 영역.

- **Agent View (`claude agents`)** — 백그라운드 세션을 한 화면에 모은 대시보드. `Ctrl+T`로 pinned, `→`로 attach, `←`로 detach, `s:blocked` 필터.
- **`--bg` / `/bg`** — 인터랙티브 세션을 백그라운드로 보내거나 처음부터 백그라운드로 시작.
- **`claude agents --json`** — 스크립팅용 라이브 세션 목록 (tmux-resurrect, 상태바 등).
- **`CLAUDE_CODE_FORK_SUBAGENT=1`** — non-interactive 세션에서도 forked subagent 사용 가능.
- **OTEL span에 `agent_id`/`parent_agent_id`** — 백그라운드 subagent 트레이스가 dispatcher 아래로 nest.
- **Agent tool `subagent_type` 매칭** — `"Code Reviewer"` → `code-reviewer` 자동 해석.

### Skills

- **`/run`, `/verify`, `/run-skill-generator`** — 앱을 실제로 띄워서 변경 검증하는 번들 skill (v2.1.145+).
- **`/skills` 검색 박스** — skill 많을 때 필터.
- **`${CLAUDE_EFFORT}` substitution** — 현재 effort 레벨 skill 내부에서 참조.
- **Skill `paths` glob** — 매칭되는 파일을 다룰 때만 자동 호출.
- **`Skill(name *)` 권한 룰 prefix 매칭**.

### Hooks

- **`args: string[]` exec form** — 쉘 거치지 않고 직접 spawn. 인자에 따옴표 escape 신경 안 써도 됨.
- **`continueOnBlock` (PostToolUse)** — block을 Claude에 피드로 전달하고 진행 계속.
- **`terminalSequence`** — 터미널 제어 안 되는 환경에서 데스크탑 알림.
- **`effort.level` + `$CLAUDE_EFFORT`** — hook 입력 JSON과 환경변수로 effort 노출.
- **`Stop`/`SubagentStop` 입력에 `background_tasks`·`session_crons` 필드**.
- **`type: "mcp_tool"`** — hook이 MCP 도구 직접 호출.
- **hooks 8-block cap** — stop hook이 무한루프 차단되지 않도록 8회 cap (override: `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`).

### Plugins

- **`--plugin-url`** — `.zip` URL에서 즉시 로드. CI 빌드 아티팩트 검증용.
- **`--plugin-dir` accepts `.zip`** — 압축된 플러그인도 그대로 로드.
- **의존성 enforcement** — `disable`이 의존받는 플러그인 거부, `enable`이 transitive 의존성 자동 설치.
- **`claude plugin prune`** — orphan 의존성 제거. `--prune`으로 cascade.
- **`/plugin` 디스커버리** — commands·agents·skills·hooks·MCP·LSP 인벤토리 설치 전 노출, last-updated, projected context cost.
- **테마/모니터는 `experimental` 하위로 이동**.
- **`bin/`** — 플러그인이 활성화되면 Bash tool `PATH`에 자동 추가.

### 모델·effort

- **Opus 4.7 출시** (2026-04-16) — `xhigh` effort 레벨, Max 구독자 auto 모드.
- **Fast mode 기본을 Opus 4.7로** (2026-05-14). pin: `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE=1`.
- **`/effort` 인터랙티브 슬라이더** — 화살표 키, Enter confirm.
- **`/model` 세션 분리** (2026-05-19) — 현재 세션만 변경. `d`로 새 세션 기본.

### Slash Commands

- **`/code-review`** (← `/simplify`) — effort 레벨, GitHub PR 인라인 코멘트.
- **`/ultrareview`** — 클라우드 병렬 멀티 에이전트 리뷰. PR 번호 인자 가능.
- **`/less-permission-prompts`** — 트랜스크립트 스캔해서 `.claude/settings.json` allowlist 제안.
- **`/goal`** — 완료 조건 선언, Claude가 turn을 넘어 진행.
- **`/usage` 통합** — `/cost`·`/stats` 합쳐짐, 둘은 alias로 유지.
- **`/loop`** — Esc로 idle 시 취소 가능.

### MCP

- **`alwaysLoad`** — 도구가 항상 사용 가능. 검색 deferral 스킵.
- **`CLAUDE_PROJECT_DIR` env** — stdio MCP 서버에 자동 전달.
- **MCP startup 병렬화** — `resources/templates/list`은 `@`-mention 시점까지 지연.
- **OAuth 동시 refresh race fix**.

### Windows·플랫폼

- **PowerShell tool 기본** — Git Bash 의존성 제거 (v2.1.120).
- **`Bash(find:*)` 룰이 `-exec`/`-delete` 자동승인 안 함** — 보안 fix.
- **`/private/{etc,var,tmp,home}`** macOS에서 dangerous rm 타깃으로 처리.

### 환경변수 새로 추가된 것

| 변수 | 효과 |
|------|------|
| `CLAUDE_CODE_FORK_SUBAGENT` | non-interactive에서 fork subagent |
| `CLAUDE_CODE_PLUGIN_PREFER_HTTPS` | 플러그인 HTTPS clone (SSH 키 불필요) |
| `ANTHROPIC_WORKSPACE_ID` | workload identity federation |
| `CLAUDE_CODE_FORCE_SYNC_OUTPUT` | 출력 동기화 강제 |
| `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE` | Homebrew/WinGet 백그라운드 업데이트 |
| `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN` | fullscreen 렌더링 opt-out |
| `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` | `--add-dir`의 CLAUDE.md 로드 |
| `CLAUDE_CODE_SESSION_ID` | Bash tool 서브프로세스에 세션 ID |
| `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` | stop hook 반복 cap override |
| `CLAUDE_CODE_USE_POWERSHELL_TOOL` | PowerShell tool opt in/out |
| `CLAUDE_CODE_DISABLE_AGENT_VIEW` | agent view 비활성화 |

## 출처

- [공식 changelog](https://code.claude.com/docs/en/changelog)
- [Releasebot - Anthropic Claude Code](https://releasebot.io/updates/anthropic/claude-code)
