---
title: Subagents
---

# Subagents

## 한 줄

Subagent는 **자기 컨텍스트 윈도우**를 가진 보조 Claude. 검색·읽기·테스트 같이 메인 대화에 다시 안 볼 결과가 쏟아질 작업을 따로 시키고 **요약만** 받아온다.

!!! note "왜 필요한가"

    메인 컨텍스트 윈도우가 거대해도 결국 한계 있다. 50개 파일을 grep해서 3개만 골라야 하면, 그 50개를 메인이 다 읽지 말고 subagent가 처리한 뒤 "이 3개"만 돌려주는 식. **컨텍스트 절약 + 시스템 프롬프트 분리 + 툴 권한 제한**.

## 어디 사는가

| 위치 | 경로 |
|------|------|
| 빌트인 | `Explore`, `Plan`, `general-purpose`, `code-reviewer` 등 |
| 개인 | `~/.claude/agents/<name>.md` |
| 프로젝트 | `.claude/agents/<name>.md` |
| 플러그인 | `<plugin>/agents/<name>.md` |

이름은 케밥 케이스 (`code-reviewer`, `build-validator`). Agent tool의 `subagent_type` 매칭은 case·구분자 insensitive (`"Code Reviewer"` → `code-reviewer`, v2.1.140부터).

## frontmatter

```yaml
---
description: 이 agent를 언제 쓰는가 (Claude가 보고 delegate 결정)
tools: Read, Grep, Glob, Bash  # 화이트리스트. 생략하면 모든 도구 사용
disallowedTools: Write, Edit   # 블랙리스트
model: haiku                    # 또는 'inherit'
effort: low
color: blue                     # /agents UI 색
mcpServers: [github]           # 메인 agent 세션용 (--agent로 띄울 때)
isolation: worktree            # subagent를 항상 자기 worktree에서
skills: [my-team-conventions]  # subagent 시작 시 preload할 skills
permissionMode: plan
---

당신은 ... 이런 역할의 전문 agent다. 다음 절차를 따른다:
1. ...
2. ...
```

본문이 그 agent의 **system prompt**.

## 호출 방식

| 방식 | 어디서 | 결과 |
|------|--------|------|
| Agent tool | Claude가 내부적으로 | 결과를 메인에 단일 메시지로 반환 |
| `@<name>` mention | 사용자가 프롬프트 안에 | 그 agent를 main agent로 |
| `claude --agent <name>` | shell | 그 agent로 새 세션 시작 |
| `claude --bg --agent <name>` | shell | 백그라운드 세션을 그 agent로 |
| Skill `context: fork` + `agent: <name>` | skill 본문이 task prompt |

## subagent와 skill의 두 방향 결합

| 방식 | system prompt | task |
|------|--------------|------|
| **Skill with `context: fork`** | agent type에서 | SKILL.md 본문 |
| **Subagent with `skills:` field** | subagent 본문 | Claude의 delegation 메시지 |

agent의 `skills:` 필드는 시작 시 **그 skill 본문이 통째로 주입**된다 (description만 노출되는 일반 세션과 다름).

## 빌트인 agent들

| 이름 | 용도 | 특이점 |
|------|------|--------|
| `Explore` | 코드베이스 빠른 탐색 (Glob, Grep, Read 등) | CLAUDE.md/git status 안 읽음 |
| `Plan` | 구현 계획 수립 | CLAUDE.md/git status 안 읽음 |
| `general-purpose` | 다목적 (모든 툴) | 기본값 |
| `code-reviewer` | 변경 리뷰 | (옵션) |
| `statusline-setup` | status line 설정 | Read, Edit만 |

`/agents` 명령으로 현재 사용 가능한 목록 확인.

## 사용 패턴

### 1. 컨텍스트 보호 — 큰 탐색

```
Agent({
  subagent_type: "Explore",
  description: "API endpoints 찾기",
  prompt: "Hono 서버의 모든 API endpoint를 찾는다. route 정의 패턴: app.get/post/put/delete. 결과는 파일:라인 + handler 이름 + 메서드. 200자 이내."
})
```

수십 개 파일 grep + read를 subagent가 처리, 메인은 정리된 리스트만 받음.

### 2. 격리된 큰 일

```bash
claude --bg --agent code-reviewer --name "pr-1234-review" \
  "PR 1234를 보안·테스트 누락·성능 관점에서 리뷰. inline 코멘트 형식."
```

백그라운드 세션 + 특정 agent. `claude agents`에서 진행 추적.

### 3. 도구 권한 제한

`code-reviewer`가 Write/Edit 못하게 막아두면 "리뷰만" 하도록 강제됨. agent에 `disallowedTools: Write, Edit, MultiEdit`.

### 4. 모델 다운그레이드 (비용 절약)

요약·grep 같은 단순 작업은 Haiku로:
```yaml
model: haiku
effort: low
```

## worktree isolation

`isolation: worktree`를 주면, 백그라운드든 인라인이든 그 agent가 invoke되면 자동으로 `.claude/worktrees/<id>/`에 git worktree 생성해서 거기서 일한다. 메인 working copy 안 건드림.

opt-out: `worktree.bgIsolation: "none"` (settings.json).

## 자주 헷갈리는 것

!!! question "subagent vs skill"

    - **skill**: 메인 대화에 인라인으로 본문이 들어간다. context fork 안 하면 같은 윈도우.
    - **subagent**: 항상 별도 윈도우. 작은 결과만 메인으로 돌아옴.
    - skill의 `context: fork`로 subagent처럼 쓸 수 있고, subagent의 `skills:`로 skill 통째로 주입할 수 있어서 둘 다 가능해 보이지만 출발점이 다름.

!!! question "subagent vs agent view 백그라운드"

    - **subagent**: 한 세션 *안에서* 분기.
    - **agent view 백그라운드 세션**: 독립된 *세션 자체*. supervisor가 관리, 다른 터미널에서도 attach 가능.
