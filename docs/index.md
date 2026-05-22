---
title: 홈
hide:
  - navigation
---

# Claude Code 베이스 세팅

> 매번 기억 안 날 때마다 다시 봐도 불편하지 않도록.

---

## :material-keyboard: 매일 쓰는 단축키 — `claude agents`

> 익숙해질 때까지 맨 위에서 보고 또 본다. 이거 한 화면이 백그라운드 세션 운영의 90%.

먼저 터미널에서:

```bash
claude agents          # 백그라운드 세션 통합 뷰
claude --bg "프롬프트"  # 새 백그라운드 세션 dispatch
```

뷰 안에서 자주 쓰는 키:

| Key | 동작 |
|-----|------|
| ++up++ ++down++ | 행 이동 |
| ++space++ | **peek** — 최근 출력 / 입력 대기 질문 / 답장 |
| ++enter++ · ++right++ | **attach** — 전체 대화로 진입 |
| ++left++ (빈 input) | detach 후 다시 목록으로 |
| ++shift+enter++ | dispatch + 즉시 attach |
| ++ctrl+t++ | **pin** — idle해도 프로세스 살아있음 |
| ++ctrl+s++ | state ↔ directory 그룹핑 토글 |
| ++ctrl+r++ | 세션 rename |
| ++ctrl+x++ | stop (2초 내 다시 = delete) |
| ++alt+1++ ~ ++alt+9++ | 해당 번호 세션 attach |
| ++tab++ | (빈 input) 모든 subagent 브라우즈 |
| ++question++ | 모든 단축키 보기 |

빠른 필터 — dispatch input에 그대로 입력:

| 입력 | 의미 |
|------|------|
| `s:working` · `s:blocked` · `s:completed` | 상태 필터 |
| `a:<name>` | 그 agent 쓰는 세션만 |
| `#1234` 또는 PR URL | 해당 PR 세션 |

[→ Agent View 전체 매뉴얼 (상태·dispatch·supervisor·worktree isolation)](features/agent-view.md)

---

## :material-update: 최신 업뎃 — 놓치지 말 것 (2026-04 ~ 2026-05)

굵직한 것만 한 줄로. 전체는 [최근 한달 changelog →](features/changelog-2026-04-05.md)

- :material-fire: **Opus 4.7 + `xhigh` effort** (2026-04-16, v2.1.111) — Max 구독자 auto 모드, fast 모드 기본
- :material-monitor-dashboard: **Agent View 정식** (2026-05-11, v2.1.139) — `claude agents` 통합 대시보드 → [상세](features/agent-view.md)
- :material-tools: **`/ultrareview`** (v2.1.111) — 클라우드 병렬 멀티 에이전트 코드 리뷰 → [Slash Commands](features/slash-commands.md)
- :material-rename-box: **`/simplify` → `/code-review`** (v2.1.147) — effort 레벨, `--comment`로 GitHub PR 인라인 코멘트
- :material-cogs: **Hooks 강화** — `args: string[]` exec form, `continueOnBlock`, `terminalSequence`, `effort.level` → [Hooks](features/hooks.md)
- :material-link-variant: **플러그인 의존성 enforcement** (v2.1.143) — `disable` 거부, `enable` 자동 전이 설치 → [Plugins](features/plugins.md)
- :material-rocket-launch: **`claude agents --json` + 플래그 대거 추가** (v2.1.142/145) — `--add-dir`, `--mcp-config`, `--plugin-dir`, `--model`, `--effort`, 스크립팅용 JSON 출력
- :material-microsoft-windows: **Windows에서 Git Bash 불필요** (v2.1.120) — PowerShell tool이 기본

---

## :material-map: 가이드 — 빠른 진입

<div class="grid cards" markdown>

-   :material-puzzle:{ .lg .middle } **Skills**

    ---

    `SKILL.md`로 정의하는 명령·워크플로 단위. 슬래시 커맨드와 통합되어 자동 호출도 가능.

    [→ Skills](features/skills.md)

-   :material-account-group:{ .lg .middle } **Subagents**

    ---

    독립 컨텍스트로 일하는 보조 Claude. 메인 대화 안 더럽히고 큰 탐색·읽기 위임.

    [→ Subagents](features/subagents.md)

-   :material-hook:{ .lg .middle } **Hooks**

    ---

    PreToolUse·PostToolUse·PreCompact 등 라이프사이클 이벤트에 명령·HTTP·프롬프트 묶어 자동화.

    [→ Hooks](features/hooks.md)

-   :material-book-cog:{ .lg .middle } **글로벌 CLAUDE.md**

    ---

    한국어 반말, 자율 커밋 룰, 진단 우선, MVP 미루기 금지 등 내가 굳혀 둔 룰.

    [→ 글로벌 룰](manuals/global-claude-md.md)

-   :material-cog:{ .lg .middle } **settings.json**

    ---

    permissions allow/deny, PreCompact hook, 플러그인 마켓플레이스 등 내 글로벌 설정.

    [→ settings.json](manuals/settings-json.md)

-   :material-notebook-edit:{ .lg .middle } **Obsidian Vault 전략**

    ---

    `daily-work`·`knowledge`·`concepts`·`ideas` 폴더 역할 분리. AI는 `journal/` 손대지 않음.

    [→ Vault 전략](manuals/obsidian-vault.md)

</div>

---

## 이 사이트는 어떻게 동작하나

- **MkDocs Material** 기반의 정적 사이트. Python으로 빌드·서빙.
- 로컬에서 `127.0.0.1:9100`에서 항상 같은 포트로 띄움.
- 마크다운 파일을 직접 수정하면 그대로 페이지에 반영 (live reload).
- 적절한 파일은 `make sync-apply`로 vault의 `knowledge/`·`manuals/` 폴더에 동기화해서 옵시디언 그래프에서도 함께 본다.

자세한 운영은 [README](https://github.com/) — 사이트 진입점 외에는 모두 이 폴더 내부에서 관리.

!!! tip "용어 툴팁"

    본문에 점선 밑줄이 있는 단어는 마우스 올리면 풀이가 뜬다. `docs/includes/abbreviations.md`에 단어를 추가하면 사이트 전역에 자동 적용된다.

!!! note "기준 시점"

    이 사이트의 changelog·기능 설명은 **2026-05-22** 기준이다. Claude Code는 거의 매주 릴리스되므로 [공식 changelog](https://code.claude.com/docs/en/changelog)에서 최신 버전을 같이 확인.
