---
title: Slash Commands
---

# Slash Commands

빌트인 명령 + 번들 skill을 정리. 사용자 정의 명령은 [Skills](skills.md) 참고 — `commands/`는 deprecated, `skills/`가 권장.

## 자주 쓰는 빌트인

| 명령 | 용도 |
|------|------|
| `/help` | 명령·키 단축키 도움 |
| `/clear` | 대화 컨텍스트 초기화 |
| `/compact` | 대화 압축 |
| `/resume`, `/continue` | 이전 세션 이어가기. `/resume` 백그라운드 세션은 `bg` 태그 (v2.1.144+) |
| `/usage` (← `/cost`+`/stats` 통합) | 사용량·비용 |
| `/usage-credits` (← extra-usage) | 크레딧 |
| `/model` | 모델 변경. `d`로 새 세션 기본 설정 (v2.1.144+) |
| `/effort` | effort 슬라이더 |
| `/config` | 설정 (persistent to `~/.claude/settings.json` since v2.1.119) |
| `/theme` | 테마 선택·커스터마이즈 (v2.1.118+) |
| `/doctor` | 진단·warnings |
| `/skills` | skill 목록 (검색 박스, `t`로 token sort) |
| `/agents` | subagent 목록 |
| `/hooks` | 활성 hook 보기 |
| `/mcp` | MCP 서버 상태·툴 카운트 |
| `/plugin` | plugin 마켓플레이스 UI |
| `/reload-plugins` | plugin 변경 반영 |

## 코드·리뷰

| 명령 | 용도 |
|------|------|
| `/code-review` (← `/simplify`) | 변경 리뷰. effort 레벨 (`/code-review high`), `--comment`로 GitHub PR 인라인 코멘트 (v2.1.147+) |
| `/ultrareview` (v2.1.111+) | 클라우드 병렬 멀티 에이전트 리뷰. `/ultrareview <PR#>` |
| `/review` | 빌트인 PR 리뷰 skill |
| `/security-review` | 보안 리뷰 skill |
| `/run`, `/verify`, `/run-skill-generator` (v2.1.145+) | 앱 빌드·실행 검증 |
| `/debug` | 디버깅 워크플로 |
| `/init` | 새 CLAUDE.md |

## 세션·작업 흐름

| 명령 | 용도 |
|------|------|
| `/goal` (v2.1.139+) | 완료 조건 선언. Claude가 turn 넘어 진행 |
| `/loop` | 주기 또는 dynamic 페이싱으로 task 반복 |
| `/schedule` | cron으로 routine 스케줄 |
| `/background`, `/bg` | 현재 세션을 백그라운드로 |
| `/stop` | (백그라운드 세션 안에서) 그 세션 종료 |
| `/fork` | 세션 fork |
| `/rewind` | 이전 turn으로 되돌리기 |
| `/branch` | 대화 branch |
| `/insights` | 사용 패턴 인사이트 |
| `/feedback` | Anthropic에 피드백 (최근 세션 첨부 가능) |

## 설정·디버깅

| 명령 | 용도 |
|------|------|
| `/permissions` | 권한 룰 |
| `/less-permission-prompts` (v2.1.111+) | 트랜스크립트에서 자주 묻는 권한 스캔 → allowlist 제안 |
| `/setup-vertex`, `/setup-bedrock` | Vertex/Bedrock 셋업 도우미 |
| `/copy` | 응답 복사 (full response 등) |
| `/scroll-speed` (v2.1.139+) | 마우스 휠 스크롤 속도 |
| `/tui fullscreen` (v2.1.110+) | 풀스크린 TUI 모드 |
| `/focus` | 포커스 뷰 토글 |

## 명령 검색·구분

내가 `/ultrareview` 같은 명령을 쳤을 때:
1. 빌트인 → 매치되면 실행
2. skill (사용자/프로젝트/플러그인) → 매치되면 실행
3. legacy `commands/` → 매치되면 실행 (skill과 충돌 시 skill 우선)

오타 시 가장 가까운 명령 제안 (v2.1.111+).

## "/" 메뉴 동작

`/`만 치면 사용 가능한 명령·skill 목록. 마우스 hover로 description 미리보기 (fullscreen, v2.1.145+).

`@`-mention과 명령 suggestions는 같은 UI 쓴다.
