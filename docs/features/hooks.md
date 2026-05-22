---
title: Hooks
---

# Hooks

## 한 줄

Hooks는 Claude Code 라이프사이클의 특정 시점에 **자동으로 실행되는 명령·HTTP·프롬프트**. 프롬프트 의존 없이 결정적으로 정책을 강제할 때 쓴다.

!!! example "예시 시나리오"

    - `rm -rf` 패턴 보면 무조건 차단
    - `Edit`/`Write` 후 자동 lint
    - 컨텍스트 압축 직전에 knowledge vault 점검 알림 *(내 ~/.claude/settings.json에 적용되어 있음 — [내 settings.json](../manuals/settings-json.md))*
    - 세션 종료 시 한 줄 보고

## 이벤트 종류

### Per-session
- `SessionStart` — 세션 시작
- `SessionEnd` — 세션 종료
- `Setup` — 초기화

### Per-turn
- `UserPromptSubmit` — 사용자가 프롬프트 submit 직후
- `UserPromptExpansion` — `@`-mention 등 확장 후
- `Stop`, `StopFailure` — turn 끝

### Per tool call
- `PreToolUse` — 도구 호출 직전 (블록 가능)
- `PostToolUse`, `PostToolUseFailure` — 후
- `PermissionRequest`, `PermissionDenied`
- `PostToolBatch` — 묶음 끝

### Async
- `Notification`
- `SubagentStart`, `SubagentStop`
- `TaskCreated`, `TaskCompleted`
- `TeammateIdle`
- `CwdChanged`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`
- `PreCompact`, `PostCompact`
- `InstructionsLoaded`, `ConfigChange`
- `Elicitation`, `ElicitationResult`

## 구성 위치

| 위치 | 스코프 | 공유 |
|------|--------|------|
| `~/.claude/settings.json` | 전체 프로젝트 | ✗ |
| `.claude/settings.json` | 한 프로젝트 | ✓ (git) |
| `.claude/settings.local.json` | 한 프로젝트 | ✗ (gitignore) |
| managed policy | 조직 전체 | ✓ (admin) |
| 플러그인 `hooks/hooks.json` | 활성 시 | ✓ |
| skill/agent frontmatter `hooks:` | 컴포넌트 라이프 | ✓ |

## JSON 구조 (settings.json)

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh",
            "args": [],
            "timeout": 600,
            "statusMessage": "명령 검증 중..."
          }
        ]
      }
    ]
  }
}
```

3단 중첩: 이벤트 → matcher → 핸들러 목록.

## 핸들러 type

| type | 용도 |
|------|------|
| `command` | 쉘 명령. `args[]` 있으면 exec form (쉘 없이 spawn), 없으면 shell form |
| `http` | HTTP endpoint POST |
| `mcp_tool` | MCP 도구 직접 호출 |
| `prompt` | LLM 프롬프트 평가 |
| `agent` | subagent 평가 |

### command (exec form, 권장)

```json
{
  "type": "command",
  "command": "node",
  "args": ["${CLAUDE_PLUGIN_ROOT}/script.js", "--fix"]
}
```

쉘 메타문자 escape 신경 안 써도 됨.

### command (shell form)

```json
{
  "type": "command",
  "command": "echo 'foo' | grep bar && do-something"
}
```

파이프·체이닝 필요할 때.

### http

```json
{
  "type": "http",
  "url": "http://localhost:8080/hooks",
  "headers": { "Authorization": "Bearer $MY_TOKEN" },
  "allowedEnvVars": ["MY_TOKEN"],
  "timeout": 30
}
```

### mcp_tool

```json
{
  "type": "mcp_tool",
  "server": "my_server",
  "tool": "security_scan",
  "input": { "file_path": "${tool_input.file_path}" }
}
```

### prompt

```json
{
  "type": "prompt",
  "prompt": "이 명령 안전한가? $ARGUMENTS",
  "model": "claude-haiku-4-5"
}
```

## matcher 패턴

| 패턴 | 평가 |
|------|------|
| `"*"` 또는 생략 | 모두 |
| 영숫자/`_`/`\|` | 정확 매치 또는 OR (`Edit\|Write`) |
| 기타 | 정규식 (`^Notebook`, `mcp__memory__.*`) |

도구 이름 기준. MCP는 `mcp__<server>__<tool>` 형식.

## hook 입력 (stdin JSON)

모든 hook이 받는 공통 필드:

```json
{
  "session_id": "abc123",
  "transcript_path": "/path/.../transcript.jsonl",
  "cwd": "/current/dir",
  "permission_mode": "default|plan|acceptEdits|auto|dontAsk|bypassPermissions",
  "hook_event_name": "PreToolUse",
  "effort": { "level": "medium" },
  "agent_id": "optional_subagent_id",
  "agent_type": "optional_agent_name"
}
```

이벤트별로 추가 필드:
- `PreToolUse` → `tool_name`, `tool_input`, `tool_use_id`
- `UserPromptSubmit` → `prompt`
- `Stop`/`SubagentStop` → `background_tasks`, `session_crons` (v2.1.145+)

## hook 출력 (stdout JSON)

```json
{
  "continue": true,
  "stopReason": "선택적 stop 메시지",
  "suppressOutput": false,
  "systemMessage": "사용자에게 보일 경고",
  "terminalSequence": "]777;notify;Title;Message",
  "decision": "block",
  "reason": "차단 이유",
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "허용 안 됨",
    "additionalContext": "Claude에 줄 컨텍스트",
    "sessionTitle": "세션 이름"
  }
}
```

### exit code 의미

| code | 의미 | 효과 |
|------|------|------|
| 0 | 성공 | stdout JSON 처리 |
| 2 | 블로킹 에러 | 액션 차단, stderr를 Claude에 전달 |
| 그 외 | 비블로킹 에러 | 첫 줄만 트랜스크립트에 |

## 공통 옵션

| 필드 | 효과 |
|------|------|
| `if` | permission rule 문법으로 hook 발동 조건 좁힘 (tool event만) |
| `timeout` | 초. 기본 600 (command/http/mcp), 30 (prompt), 60 (agent) |
| `statusMessage` | 커스텀 스피너 메시지 |
| `once` | skill용. 세션 1회 후 자동 제거 |

## 패스 플레이스홀더

| 변수 | 값 |
|------|---|
| `${CLAUDE_PROJECT_DIR}` | 프로젝트 root |
| `${CLAUDE_PLUGIN_ROOT}` | 플러그인 설치 디렉토리 |
| `${CLAUDE_PLUGIN_DATA}` | 플러그인 영구 데이터 디렉토리 |

## skill·agent 내부 hooks

frontmatter에 적으면 그 컴포넌트의 라이프타임에만 활성:

```yaml
---
name: secure-operations
hooks:
  PreToolUse:
    - matcher: Bash
      hooks:
        - type: command
          command: ./scripts/security-check.sh
---
```

subagent의 `Stop` hook은 자동으로 `SubagentStop`으로 변환.

## 자주 쓰는 예시

### 1. 위험 명령 차단

```bash
#!/bin/bash
command=$(jq -r '.tool_input.command')
if echo "$command" | grep -q 'rm -rf'; then
  jq -n '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: "Destructive command blocked"
    }
  }'
else
  exit 0
fi
```

### 2. Edit 후 자동 lint

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.file_path' | xargs npm run lint:fix"
          }
        ]
      }
    ]
  }
}
```

### 3. Stop 시 검증 강제

```json
{
  "decision": "block",
  "reason": "테스트 통과 필요"
}
```

`Stop` hook이 이 JSON 반환하면 turn 종료 차단. **반복 8회 cap** (override: `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`, v2.1.143+).

### 4. PreCompact 알림 — 내 vault 정리

내 `~/.claude/settings.json`에 들어있는 hook 형태 ([상세](../manuals/settings-json.md)):

```json
{
  "hooks": {
    "PreCompact": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "echo '=== PreCompact 알림: knowledge/ vault 정리 점검 ===\n...'"
          }
        ]
      }
    ]
  }
}
```

압축 직전 시스템 메시지로 떠서, Claude가 vault 저장 여부 self-check.

## 트러블슈팅

- **hook이 안 fire** → `/hooks` 명령으로 currently active hooks 확인
- **`if` 조건 매칭 안 됨** → permission rule 문법인지 확인. `PowerShell(git push*)` 같은 PowerShell 룰도 v2.1.147부터 정상 작동
- **hook이 hang** → `timeout` 명시
