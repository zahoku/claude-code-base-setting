---
title: Claude 기능 개요
---

# Claude Code 기능 지도

Claude Code의 확장·확장 기능을 한 장에 정리. 비슷한 단어가 많아서 처음엔 헷갈리는데 **역할이 다 다르다**.

## 한 장 비교

| 개념 | 무엇 | 어디 사는가 | 호출 방식 | 컨텍스트 |
|------|------|-----------|---------|---------|
| **Skill** | 마크다운에 적은 워크플로·체크리스트 (`SKILL.md`) | `~/.claude/skills/`, `.claude/skills/`, 플러그인 내부 | `/skill-name` 또는 Claude가 자동 | 메인 대화에 인라인 (혹은 `context: fork`) |
| **Subagent** | 독립 시스템 프롬프트·툴 권한을 가진 보조 Claude | `~/.claude/agents/`, `.claude/agents/`, 플러그인 내부 | Agent tool / `@<name>` / `--agent` | **별도** 컨텍스트 윈도우 |
| **Slash Command** | 사용자가 `/<name>` 으로 직접 부르는 명령 | 빌트인 + skills | `/<name> [args]` | skill 규칙 따름 |
| **Hook** | 이벤트마다 자동 실행되는 명령·HTTP·프롬프트 | `settings.json`, 플러그인의 `hooks/hooks.json` | 라이프사이클이 트리거 | 컨텍스트 외부, JSON으로 신호 전달 |
| **MCP** | 외부 도구·데이터를 표준 프로토콜로 연결 | `.mcp.json`, 플러그인 `.mcp.json` | Claude가 도구처럼 호출 | 도구 결과만 컨텍스트로 |
| **Plugin** | 위 모두를 한 묶음으로 배포 | git repo / 로컬 디렉토리 / `.zip` | `/plugin install`, `--plugin-dir`, `--plugin-url` | 활성화되면 components 노출 |
| **Agent View** | 백그라운드 세션 대시보드 | 별도 supervisor 프로세스 | `claude agents` | 각 세션이 독립 |

## 언제 무엇을 쓰나

- **반복 입력하는 워크플로** → Skill. CLAUDE.md가 사실보다 절차로 부풀면 Skill로 빼낸다.
- **컨텍스트를 더럽힐 큰 탐색·읽기 작업** → Subagent. 결과 요약만 메인으로 돌아온다.
- **결정적으로 강제할 정책 (예: 위험 명령 차단)** → Hook. 프롬프트 의존 X.
- **외부 서비스 연동 (DB, Notion, GitHub API 등)** → MCP.
- **남에게 통째로 나눠줄 묶음** → Plugin.
- **여러 작업 병렬로 굴리고 모니터링** → Agent View + `claude --bg`.

## 최근 한 달 핵심 변화

- :material-star: **Opus 4.7 출시 (2026-04-16)** — `xhigh` effort, Max 구독자 auto 모드, fast 모드 default
- :material-monitor-dashboard: **Agent View 정식 (2026-05-11)** — `claude agents` 백그라운드 세션 통합 대시보드
- :material-tools: **`/ultrareview` 추가** — 클라우드 병렬 멀티 에이전트 코드 리뷰
- :material-rename-box: **`/simplify` → `/code-review`** — effort 레벨, GitHub PR 인라인 코멘트
- :material-link-variant: **플러그인 의존성 enforcement** — `disable` 거부, `enable` 자동 전이 설치
- :material-cog-sync: **Hooks 강화** — `args[]` exec form, `continueOnBlock`, `terminalSequence`, `effort.level`

전체 목록 → [최근 한달 changelog](changelog-2026-04-05.md).
