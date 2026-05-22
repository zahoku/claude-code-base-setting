---
title: Agent View
---

# Agent View

> `claude agents` — 백그라운드 세션 통합 대시보드. v2.1.139부터 정식 (research preview).

## 한 줄

여러 작업을 **동시에 백그라운드로** 굴리고, 한 화면에서 누가 입력 기다리는지·끝났는지·실패했는지 본다. attach해서 직접 대화하다가 ++left++ 한 번으로 다시 빠져나옴.

```text
Pinned
  ✽ clawd walk cycle          Write assets/sprites/clawd-walk.png        3m

Ready for review
  ∙ jump physics              github.com/example/game/pull/2048       ●  2h

Needs input
  ✻ power-up design           needs input: double jump or wall climb?    1m

Working
  ✽ collision detection       Edit src/physics/CollisionSystem.ts        2m
  ✢ playtest level 3          run 12 · all checkpoints cleared        in 4m

Completed
  ✻ title screen              result: menu, options, and credits done    9m
```

## 핵심 keybinding

| Key | 동작 |
|-----|------|
| ++up++ / ++down++ | 행 이동 |
| ++space++ | 선택 행 peek panel 열기 (요약·답장) |
| ++enter++ / ++right++ | attach (전체 대화로) |
| ++left++ (빈 input) | detach해서 agent view로 |
| ++shift+enter++ | dispatch + 즉시 attach |
| ++ctrl+t++ | pin (idle해도 프로세스 살아있음) |
| ++ctrl+s++ | state vs directory 그룹핑 토글 |
| ++ctrl+r++ | 세션 rename |
| ++ctrl+x++ | stop (2초 내 다시 누르면 delete) |
| ++ctrl+g++ | `$VISUAL`/`$EDITOR`에서 프롬프트 작성 |
| ++tab++ | (빈 input) 모든 subagent 브라우즈 |
| ++alt+1++ ~ ++alt+9++ | 해당 번호 세션 attach |
| ++question++ | 모든 단축키 보기 |

## state icon

| 모양 | 의미 |
|-----|------|
| `✽` (애니메이션) | 작업 중 |
| `✻` (정적) | 프로세스 살아있고 대기 |
| `∙` | 프로세스 종료. 다음 attach 시 재시작 |
| `✢` | `/loop` 세션이 sleep 중 |

색:
- :material-circle-outline: 노랑 → 입력 대기
- :material-circle-outline: 회색 (dim) → idle
- :material-circle-outline: 초록 → 완료
- :material-circle-outline: 빨강 → 실패

PR 옆 ● 점은 PR 상태:
- 노랑: checks 대기/실패 또는 리뷰 대기
- 초록: checks pass, 리뷰 블록 없음
- 보라: merged
- 회색: draft/closed

## dispatch (새 세션 시작)

agent view 안의 input에 프롬프트 쳐서 Enter. 또는 shell에서:

```bash
# 그냥 백그라운드 새 세션
claude --bg "flaky SettingsChangeDetector test 조사"

# 특정 agent로
claude --bg --agent code-reviewer "PR 1234 리뷰"

# 이름 지정
claude --bg --name "flaky-test-fix" "..."
```

dispatch 시 prefix 활용:

| 입력 | 효과 |
|------|------|
| `<agent-name> <prompt>` | 첫 단어가 subagent명이면 그 agent로 |
| `@<agent-name>` | mention으로 명시 |
| `@<repo>` | 부모 디렉토리의 sibling repo에서 실행 |
| `/<skill>` | skill을 dispatch |
| `#<번호>` 또는 PR URL | 이미 그 PR 작업 중인 세션 선택 |

## filter

dispatch input에서:
- `a:<name>` — 그 agent 쓰는 세션
- `s:working` / `s:blocked` / `s:completed` — 상태 필터
- `#1234` 또는 PR URL — 해당 PR 세션

## directory scope

```bash
claude agents --cwd ~/projects/my-app
```

기본은 **모든 프로젝트 세션** 표시. `--cwd`로 그 디렉토리 아래에서 시작한 세션만.

## 추가 플래그 (v2.1.142+)

```bash
claude agents \
  --permission-mode plan \
  --model opus \
  --effort high \
  --add-dir ../shared-lib \
  --plugin-dir ./my-plugin \
  --mcp-config ./mcp.json \
  --settings ./ci-settings.json
```

agent view 자체 + dispatch되는 모든 세션에 적용.

`bypassPermissions`/`auto` 모드는 한 번 인터랙티브로 accept한 적 있어야만 사용 가능. 보지 않을 세션에 무허락 위임 못 하도록.

## `claude agents --json` (v2.1.145+)

스크립팅용:

```bash
claude agents --json | jq '.[] | select(.status == "blocked")'
```

각 엔트리: `pid`, `cwd`, `kind`, `startedAt`, `sessionId`, `name`, `status`.

tmux-resurrect나 상태바 통합 같은 데 쓰기 좋음.

## shell 명령들

| 명령 | 용도 |
|------|------|
| `claude agents` | 뷰 열기 |
| `claude agents --cwd <path>` | 디렉토리 스코프 |
| `claude agents --json` | 라이브 세션 JSON |
| `claude attach <id>` | 그 세션에 attach |
| `claude logs <id>` | 최근 출력 |
| `claude stop <id>` | 세션 중단 |
| `claude respawn <id>` | conversation 유지하고 프로세스 재시작 |
| `claude respawn --all` | 전체 (업그레이드 후) |
| `claude rm <id>` | 목록에서 제거 |
| `claude daemon status` | supervisor 상태 |

## supervisor 프로세스

백그라운드 세션은 터미널이 아니라 **사용자별 supervisor 프로세스**가 호스팅. 어디서 처음 백그라운드 세션 만들거나 `claude agents` 열면 자동 기동.

- 인터랙티브 세션과 같은 credential 사용. 추가 네트워크 X.
- 끝나고 attach 없이 ~1시간 지나면 idle 세션 프로세스 중단 (state는 디스크에 남음).
- 다음 attach/peek/reply 때 재시작해서 이어감.
- ++ctrl+t++ pinned 세션은 idle해도 안 죽음.
- 메모리 부족 시 non-pinned idle 먼저 중단.
- Claude Code 바이너리 업데이트되면 supervisor가 새 버전으로 재시작 + 백그라운드 세션 재연결.

상태 저장:

| 경로 | 내용 |
|------|------|
| `~/.claude/daemon.log` | supervisor 로그 |
| `~/.claude/daemon/roster.json` | 라이브 세션 목록 |
| `~/.claude/jobs/<id>/state.json` | 세션별 state |

## 파일 편집 isolation

백그라운드 세션은 파일 편집 직전에 자동으로 `.claude/worktrees/<id>/`에 **git worktree** 만들어서 거기서 작업. parallel 세션 충돌 방지.

skip되는 경우:
- 이미 linked worktree 안에 있을 때
- working dir이 git repo 아니고 `WorktreeCreate` hook도 없을 때
- write가 working dir 바깥일 때

opt-out:
```json
{ "worktree": { "bgIsolation": "none" } }
```

세션을 agent view에서 delete하면 Claude가 만든 worktree는 같이 제거 (커밋 안 한 변경 사라짐). 자기가 만든 worktree는 보존.

## limitation

- **rate limit 적용** — 10개 병렬이면 quota 10배 빨리 소진
- **로컬 머신에 묶임** — sleep은 유지되지만 shutdown 시 실패로 표시 (attach하면 재시작)
- **agent view에서 delete = Claude가 만든 worktree 같이 삭제** — 커밋 먼저

## 끄기

```json
{ "disableAgentView": true }
```
또는 환경변수 `CLAUDE_CODE_DISABLE_AGENT_VIEW=1`.

## 트러블슈팅

- **`claude agents`가 subagent 목록만 출력하고 종료** → 환경에서 agent view 미지원. `claude update`.
- **세션 모두 failed로 표시** → 머신 shutdown 후. attach하면 재시작.
- **`.claude/worktrees/`가 쌓임** → `claude rm <id>` 또는 `git worktree list` + `git worktree remove`.
