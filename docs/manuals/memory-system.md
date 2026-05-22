---
title: 메모리 시스템
---

# auto memory 시스템

Claude가 세션 간 정보를 보존하는 **파일 기반 메모리**. CLAUDE.md와는 다른 동작.

## 저장 위치

```text
/Users/anthonybang/.claude/projects/-Users-anthonybang-workspace-my-ai-research-claude-code-base-setting/memory/
├── MEMORY.md       ← 인덱스 (항상 컨텍스트 로드, ~200줄 cap)
├── user_role.md
├── feedback_*.md
├── project_*.md
└── reference_*.md
```

- 디렉토리는 프로젝트별로 자동 생성
- `MEMORY.md`는 한 줄짜리 인덱스: `- [Title](file.md) — 한 줄 hook`
- 각 메모리는 frontmatter + 본문

## 4가지 타입

### user — 누구인가

사용자의 역할·목표·전문성·선호. *이 사람과 어떻게 협업할까*를 결정.

저장 시점: 역할·관심·책임 알게 될 때.

예:
> 데이터 사이언티스트, 현재 observability/logging 조사 중

### feedback — 작업 방식 가이드

사용자가 *교정* 했거나 *확인* 한 접근. **둘 다** 저장 (성공도 실패도).

저장 시점:
- "그렇게 하지 마", "X 하지 마라" — 교정
- "그게 맞아", "계속 그렇게 해" — 검증

본문 구조: 룰 → `**Why:**` → `**How to apply:**`

예:
> 이 프로젝트의 통합 테스트는 실제 DB에 — mock 금지. **Why:** 작년 마이그레이션 실패가 mock에 가렸음. **How to apply:** DB 통합 테스트 작성 시 mock 제안 X.

### project — 진행 중 컨텍스트

코드/git에서 안 보이는 진행 상황·결정·동기.

저장 시점: 누가 뭘 왜 언제까지. **상대 날짜 → 절대 날짜로 변환**.

본문 구조: 사실/결정 → `**Why:**` → `**How to apply:**`

예:
> 2026-03-05부터 머지 freeze. **Why:** 모바일 팀 릴리스 브랜치 cut. **How to apply:** 그 이후 비크리티컬 PR 작업 flag.

### reference — 외부 시스템 포인터

Linear 프로젝트, Grafana dashboard, Slack 채널 등 어디 가면 정보 있는지.

예:
> 파이프라인 버그는 Linear 프로젝트 "INGEST"에서 추적.

## 무엇을 저장하지 않나

- 코드 패턴·컨벤션·아키텍처·파일 경로 → 코드 읽으면 됨
- git 히스토리·blame → `git log`/`git blame`
- 디버깅 해법·fix 레시피 → fix는 코드에, 컨텍스트는 커밋 메시지에
- CLAUDE.md에 이미 있는 것
- 일시적 task 상태·현재 대화 컨텍스트

사용자가 "이거 저장해"라고 명시해도 위 카테고리면 *놀란 부분이 무엇인지* 되묻기.

## 저장 방식 (2단계)

### Step 1 — 메모리 파일

```markdown
---
name: short-kebab-case-slug
description: 미래 세션에서 relevance 판단하는 한 줄 — 구체적으로
metadata:
  type: user | feedback | project | reference
---

본문. feedback/project는 룰/사실 + **Why:** + **How to apply:** 구조.
관련 메모리는 [[name]]으로 링크. (matching name 없어도 OK — 다음에 쓸 거 표시)
```

### Step 2 — MEMORY.md 인덱스

```markdown
- [user role](user_role.md) — Anthony Bang, TypeScript/RN 풀스택
- [feedback testing](feedback_testing.md) — 통합 테스트는 real DB
```

200줄 넘으면 truncate. 간결 유지.

## 메모리 접근 시점

- 관련 보이면 자동
- 사용자가 "기억해 봐", "이전에 어땠지?" 같이 명시할 때 **필수**
- 사용자가 "무시해"하면 사용·인용·비교·언급 모두 금지

## 저장된 메모리 검증

명명된 함수·파일·플래그는 *메모리 작성 시점*의 사실. rename·삭제 가능성:

- 파일 경로 → 존재 확인
- 함수/플래그 → grep
- 사용자가 추천에 기반해 행동하려 함 → 검증 우선

"메모리에 X 있음 ≠ X가 현재도 존재".

## 메모리 vs 다른 persistence

| 용도 | 어디 |
|------|------|
| 미래 세션에 인계 | **memory** |
| 현재 세션의 큰 구현 합의 | Plan |
| 현재 세션의 discrete steps | Task |
| 영구 룰·사실 (사람도 본다) | CLAUDE.md |
| 외부 인계 가능한 흐름·아이디어 | Obsidian vault |

memory는 *AI 인계용*. vault는 *사람 조망용*.
