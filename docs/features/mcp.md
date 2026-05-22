---
title: MCP
---

# MCP (Model Context Protocol)

## 한 줄

MCP는 Claude가 **외부 도구·데이터**에 표준화된 방식으로 연결되는 프로토콜. Notion·Slack·GitHub·DB 같은 걸 도구처럼 부르게 해준다.

!!! note "어원·뉘앙스"

    M-C-P = **Model Context Protocol**. 풀이를 모아 읽으면 "모델에게 컨텍스트를 주는 표준 프로토콜". HTTP가 웹의 transport 표준이듯, MCP는 LLM-도구의 통합 표준 layer. Anthropic이 표준 초안을 공개했고 여러 클라이언트가 채택 중.

## 어디 설정하나

| 위치 | 스코프 |
|------|--------|
| `~/.claude.json` / `.mcp.json` | 사용자/프로젝트 |
| 플러그인 `.mcp.json` | 플러그인 활성 시 |
| `--mcp-config <file-or-json>` | 그 세션만 |
| claude.ai 커넥터 | 모든 세션 (계정 단위) |

`--strict-mcp-config`: 다른 MCP 설정 무시하고 `--mcp-config`만.

## 서버 종류

| 종류 | command 예시 |
|------|------------|
| **stdio** | `node ./mcp-server.js` — 가장 일반적 |
| **HTTP/SSE** | URL endpoint |
| **OAuth** | 외부 서비스 OAuth flow |

## 최근 한 달 변화

- **`alwaysLoad: true`** (v2.1.121) — 그 서버의 도구가 검색 deferral 없이 항상 컨텍스트에 노출. 자주 쓰는 도구에 적합.
- **MCP startup 병렬화** (v2.1.116) — 서버 여러 개여도 시작 빠름. `resources/templates/list`는 `@`-mention 시점까지 지연.
- **`CLAUDE_PROJECT_DIR` env** (v2.1.139) — stdio MCP 서버에 자동 전달.
- **OAuth concurrent refresh race fix** (v2.1.136) — 토큰 lost 더 이상.
- **MCP pagination fix** (v2.1.147) — `tools/list` 두 번째 페이지 이상 누락하던 버그 수정.
- **`type: "mcp_tool"` hook** (v2.1.118) — hook이 MCP 도구 직접 호출.

## ToolSearch와의 관계

Claude Code는 MCP 도구가 많아지면 컨텍스트 부담을 줄이려고 **deferred tool** 메커니즘을 쓴다:

- 처음엔 이름만 컨텍스트에 보임
- Claude가 `ToolSearch`로 "select:..." 또는 키워드 검색해서 필요한 tool schema를 로드
- 그제서야 그 tool 호출 가능

`alwaysLoad: true`를 주면 이걸 skip.

## 흔한 패턴

### stdio 서버 등록

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/me/docs"],
      "env": { "FOO": "bar" }
    }
  }
}
```

### OAuth 서버 (Google Drive 등)

`/mcp` 명령으로 OAuth flow 시작. token은 `~/.claude/.credentials.json`에 저장.

## 트러블슈팅

- `/mcp`로 서버 상태·도구 수 확인
- `/clear` 후 MCP 서버 사라짐 → v2.1.136에서 fix
- 검토하려면 `/doctor`
- OAuth 만료 hourly 재요청 → v2.1.118에서 fix (token이 `expires_in` 누락하던 케이스)
