---
title: Skills
---

# Skills

## 한 줄

Skill은 `SKILL.md` 한 장에 적은 **워크플로·체크리스트·명령**. Claude가 상황 봐서 자동으로 부르거나, 사용자가 `/skill-name`으로 직접 부른다.

!!! note "어원·뉘앙스"

    skill = "기술·솜씨". CLAUDE.md가 *사실 (이 코드베이스는 TypeScript다)* 을 적는다면, skill은 *기술 (PR 요약은 이렇게 한다)* 을 적는다. 같은 마크다운인데 적용 시점이 다르다.

## 어디 사는가

| 위치 | 경로 | 영향 범위 |
|------|------|----------|
| Enterprise | managed settings | 조직 전체 |
| 개인 | `~/.claude/skills/<name>/SKILL.md` | 내 모든 프로젝트 |
| 프로젝트 | `.claude/skills/<name>/SKILL.md` | 이 프로젝트만 |
| 플러그인 | `<plugin>/skills/<name>/SKILL.md` | 플러그인 활성 시 |

이름 충돌 시 우선순위: enterprise > 개인 > 프로젝트. 플러그인 skill은 `plugin-name:skill-name` namespace를 써서 충돌 자체가 안 난다.

**라이브 변경 감지**: 세션 중에 `SKILL.md`를 수정·추가·삭제하면 즉시 반영된다. 단 *세션 시작 시점에 없던 최상위 skills 디렉토리*를 새로 만든 경우엔 재시작 필요.

## SKILL.md 골격

```yaml
---
name: my-skill                       # 생략하면 디렉토리명
description: 무엇을 하는 skill인지. Claude가 이걸 보고 자동 호출 여부를 결정.
disable-model-invocation: false      # true면 사용자만 호출 가능
user-invocable: true                 # false면 / 메뉴에서 숨김 (Claude만 호출)
allowed-tools: Bash(git *) Read     # skill 활성 동안 권한 자동 부여
model: inherit                       # 또는 specific 모델
effort: high                         # 세션 effort 오버라이드
context: fork                        # 별도 컨텍스트(subagent)에서 실행
agent: Explore                       # context: fork일 때 어떤 agent로
paths: "src/**/*.ts, packages/**"   # 이 패턴 파일 다룰 때만 자동 호출
hooks:                                # skill 라이프사이클 hooks
  PreToolUse:
    - matcher: Bash
      hooks:
        - type: command
          command: ./check.sh
arguments: [issue, branch]           # 명명된 위치 인자
argument-hint: "[issue-number]"     # autocomplete 힌트
---

skill 본문 (마크다운). Claude가 이 skill을 invoke하면 이 텍스트가 한 메시지로 컨텍스트에 들어간다.
```

## 호출 방식

| 방식 | 동작 |
|------|------|
| `/skill-name` | 사용자가 직접 호출 |
| Claude 자동 | `description`을 보고 상황에 매칭되면 호출 |
| `/<plugin>:<skill>` | 플러그인 skill |
| `--print` (headless) | agent frontmatter의 `tools:`/`disallowedTools:` 준수 |

`disable-model-invocation: true`면 자동 호출 차단, `user-invocable: false`면 직접 호출 차단.

## 다이내믹 컨텍스트 (`!` 인라인)

```yaml
---
description: 현재 변경 요약
---

## 현재 변경
!`git diff HEAD`

## 지시
위 diff를 2~3 bullet로 요약하고 위험 요소 나열.
```

`` !`<command>` ``는 **Claude에게 가기 전에** 실행되어 결과가 텍스트로 치환된다. Claude가 명령을 실행하는 게 아니라 preprocessing. 줄 시작 또는 공백 뒤에 `!`가 있어야 인식. 다중 줄은 ```` ```! ```` fenced block.

opt-out: `"disableSkillShellExecution": true` (settings.json).

## 인자 (`$ARGUMENTS`)

```yaml
---
name: fix-issue
disable-model-invocation: true
---

GitHub 이슈 $ARGUMENTS를 우리 코딩 표준에 맞게 fix.
```

`/fix-issue 123` → `123`이 치환.

위치 기반: `$ARGUMENTS[0]` 또는 `$0`. 이름 기반: frontmatter `arguments: [issue, branch]` 선언 후 `$issue`, `$branch`.

## subagent로 실행 (`context: fork`)

```yaml
---
name: deep-research
context: fork
agent: Explore
---

$ARGUMENTS 를 깊이 조사.
1. Glob/Grep으로 관련 파일
2. 코드 읽고 분석
3. 파일 참조 포함 요약
```

- skill 본문이 subagent의 **task prompt**가 됨
- agent 종류가 **system prompt + 툴 + 권한**을 정함
- `Explore`/`Plan`은 컨텍스트 절약 위해 CLAUDE.md·git status 안 읽음

## 권한 사전 부여 (`allowed-tools`)

```yaml
---
name: commit
disable-model-invocation: true
allowed-tools: Bash(git add *) Bash(git commit *) Bash(git status *)
---
```

skill 활성 시간 동안만 권한 부여. 모든 도구가 호출 가능하다는 뜻은 아니고, **무허락 통과** 시키는 화이트리스트.

!!! warning "project skill 신뢰 dialog"

    프로젝트 `.claude/skills/`의 `allowed-tools`는 워크스페이스 신뢰 dialog를 accept한 다음 적용된다. **저장소 신뢰하기 전에 project skill 먼저 본다** — skill이 스스로에게 broad 권한 줄 수 있으니까.

## skillOverrides — 외부 skill을 settings로 제어

남이 만든 skill을 수정 안 하고 visibility만 바꾸고 싶을 때.

```json
{
  "skillOverrides": {
    "legacy-context": "name-only",
    "deploy": "off"
  }
}
```

| value | Claude에 노출 | `/` 메뉴 |
|-------|--------------|---------|
| `"on"` (default) | name + description | yes |
| `"name-only"` | name만 | yes |
| `"user-invocable-only"` | 숨김 | yes |
| `"off"` | 숨김 | 숨김 |

`/skills` 메뉴에서 skill 하이라이트 후 ++space++ 누르면 state cycle.

## 컨텍스트 라이프사이클

- skill을 invoke하면 본문이 **한 메시지로 conversation 진입**
- 이후 turn 동안 컨텍스트에 머문다 (Claude Code는 다시 안 읽음)
- auto-compaction 시: 가장 최근 invocation의 첫 5,000 토큰 보존, 합 budget 25,000 토큰
- 자주 안 부른 오래된 skill부터 drop됨
- 큰 skill을 compaction 후 다시 살리려면 **re-invoke**

## 트러블슈팅

- **trigger 안 됨** → `description`에 사용자가 실제 쓰는 키워드 포함했나?
- **너무 자주 trigger** → `description` 좁히기, `disable-model-invocation: true` 추가
- **description 잘려보임** → skill 많을 때 `skillListingBudgetFraction` 또는 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 조정. 1,536자 cap는 `maxSkillDescriptionChars`로 조정.

## 묶음 skill (번들)

세션마다 기본 포함되는 skill들. `/help`나 `/compact`처럼 고정 로직이 아니라 **프롬프트 기반**.

- `/code-review` (← `/simplify`)
- `/debug`, `/batch`, `/loop`, `/claude-api`
- `/run`, `/verify`, `/run-skill-generator` — 앱 빌드·실행 검증 (v2.1.145+)
- `/init`, `/review`, `/security-review` — 빌트인 명령이지만 Skill tool로도 노출
