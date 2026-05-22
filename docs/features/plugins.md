---
title: Plugins
---

# Plugins

## 한 줄

Plugin은 **skills + agents + hooks + commands + MCP + LSP + themes + monitors** 를 한 묶음으로 배포하는 단위. 팀원이 일일이 파일 복사 안 하고 한 줄로 install.

## 언제 plugin, 언제 standalone?

| | Standalone (`.claude/`) | Plugin |
|---|------------------------|--------|
| skill 이름 | `/hello` | `/plugin-name:hello` |
| 적합 | 개인·프로젝트 한정, 실험 | 팀·커뮤니티 공유, 버전 릴리스 |
| 분배 | 수동 복사 | `/plugin install` |

처음엔 `.claude/`에서 빠르게 만들고, 공유할 가치 생기면 plugin으로 변환.

## 디렉토리 구조

```text
my-plugin/
├── .claude-plugin/
│   └── plugin.json          ← manifest (필수)
├── skills/
│   └── code-review/
│       └── SKILL.md
├── agents/
│   └── reviewer.md
├── hooks/
│   └── hooks.json
├── commands/                 ← legacy. 새 plugin은 skills/ 권장
├── .mcp.json                 ← MCP 서버
├── .lsp.json                 ← LSP 서버
├── monitors/
│   └── monitors.json         ← 백그라운드 모니터
├── themes/                   ← 테마
├── bin/                      ← 활성 시 PATH에 추가될 실행파일
└── settings.json             ← 기본 설정 (agent, subagentStatusLine만 지원)
```

!!! warning "흔한 실수"

    `commands/`, `agents/`, `skills/`, `hooks/` 는 **plugin 루트**에. `.claude-plugin/` 안이 아니다. 그 폴더는 `plugin.json` 전용.

## plugin.json (manifest)

```json
{
  "name": "my-plugin",
  "description": "한 줄 설명",
  "version": "1.0.0",
  "author": { "name": "Anthony Bang" },
  "homepage": "https://...",
  "repository": "https://github.com/...",
  "license": "MIT"
}
```

| 필드 | 효과 |
|------|------|
| `name` | unique id + skill namespace. skill은 `/my-plugin:<name>` |
| `description` | plugin manager에 표시 |
| `version` | 생략하면 git commit SHA가 버전. 명시하면 그 값 bump 시에만 업데이트 |
| `author` | 표기용 |

## 설치 방식

### 1. 마켓플레이스 install

```bash
/plugin install <plugin>@<marketplace>
```

공식 마켓플레이스 두 개:
- `claude-plugins-official` — Anthropic 큐레이션. 모든 설치본에 자동 가용
- `claude-community` — 커뮤니티 마켓플레이스. `/plugin marketplace add anthropics/claude-plugins-community` 후 `@claude-community`로 설치

### 2. 로컬 디렉토리 (개발용)

```bash
claude --plugin-dir ./my-plugin
claude --plugin-dir ./my-plugin.zip   # v2.1.128+
```

여러 개:
```bash
claude --plugin-dir ./plugin-one --plugin-dir ./plugin-two
```

같은 이름의 마켓플레이스 plugin이 있으면 로컬이 우선 (managed force-enable/disable은 예외).

### 3. URL 로드 (v2.1.129+)

```bash
claude --plugin-url https://example.com/my-plugin.zip
```

CI 빌드 아티팩트 검증 등. 신뢰하는 URL만.

## 컴포넌트 확장

### Skills 추가

`skills/<name>/SKILL.md` 만들면 `/plugin-name:<name>`로 호출.

### Agents 추가

`agents/<name>.md`. [Subagents](subagents.md) 참고.

### Hooks 추가

`hooks/hooks.json` — settings.json의 `hooks` 객체와 같은 형식.

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [{ "type": "command", "command": "jq -r '.tool_input.file_path' | xargs npm run lint:fix" }]
      }
    ]
  }
}
```

### MCP 서버

`.mcp.json` — `claude_desktop_config.json`의 `mcpServers` 객체와 동일 형식.

### LSP 서버

`.lsp.json`:
```json
{
  "go": {
    "command": "gopls",
    "args": ["serve"],
    "extensionToLanguage": { ".go": "go" }
  }
}
```

언어 서버 바이너리는 사용자 머신에 설치되어 있어야 함.

### 모니터 (background)

`monitors/monitors.json`:
```json
[
  {
    "name": "error-log",
    "command": "tail -F ./logs/error.log",
    "description": "Application error log"
  }
]
```

각 stdout line이 Claude에 notification으로 전달. plugin 활성 시 자동 시작.

### 테마

`themes/<name>.json`에 hand-written JSON. `/theme`에서 선택 가능.

### 기본 설정 (settings.json)

```json
{ "agent": "security-reviewer" }
```

plugin이 enable되면 그 agent가 main thread로. 시스템 프롬프트·툴 제한·모델까지 같이 적용.

## 의존성 (v2.1.143+)

```json
{
  "name": "my-plugin",
  "dependencies": {
    "base-plugin@marketplace": "^1.0.0"
  }
}
```

- `enable`이 transitive 의존성 자동 enable
- `disable`은 다른 plugin이 의존하는 plugin 거부
- `claude plugin prune` — orphan 의존성 제거

## 개발 워크플로

```bash
# 1. 로컬에서 띄움
claude --plugin-dir ./my-plugin

# 2. 변경 후
/reload-plugins   # 재시작 없이 반영

# 3. 검증
claude plugin validate

# 4. tag/release
claude plugin tag
```

## 커뮤니티 마켓플레이스 제출

- 양식: [claude.ai/settings/plugins/submit](https://claude.ai/settings/plugins/submit) 또는 [platform.claude.com/plugins/submit](https://platform.claude.com/plugins/submit)
- 검토 통과 시 `anthropics/claude-plugins-community` 카탈로그에 특정 SHA로 핀.
- 카탈로그는 nightly sync.

공식 마켓플레이스는 Anthropic 큐레이션. 신청 양식 X.

## standalone → plugin 변환

```bash
mkdir -p my-plugin/.claude-plugin
# plugin.json 작성
cp -r .claude/commands my-plugin/
cp -r .claude/agents my-plugin/
cp -r .claude/skills my-plugin/
# settings.json의 hooks 객체를 my-plugin/hooks/hooks.json으로
claude --plugin-dir ./my-plugin
```

## 트러블슈팅

- **구조 문제** → `.claude-plugin/` 안에 components 두지 않았는지
- **컴포넌트 동작 안 함** → 하나씩 분리해서 테스트
- **CLI 디버그** → `claude plugin validate`, `/plugin` UI
