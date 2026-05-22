---
title: Obsidian Vault 전략
---

# Obsidian Vault — Zahoku-Studio

작업 데이터를 **두 곳으로 분리**한다. 역할이 다르므로 절대 혼합 X.

| 영역 | 위치 | 누가 본다 | 무엇 | git |
|------|------|----------|------|-----|
| **todo + history** | 프로젝트 내 `.claude/todo/`, `.claude/history/` | AI (다음 세션 컨텍스트 인계) | 진행중/완료된 작업의 **데이터** | ✅ 커밋 |
| **Zahoku-Studio vault** | `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Zahoku-Studio/` | **사람** (조회·정리·영감) | 흐름/아이디어/사고망의 **인터페이스** | ❌ 미커밋 |

축: AI 친화 (코드 vault) ↔ 사람 친화 (사고 vault). sync 여부도 같이 갈라짐 (전자는 데스크탑만, 후자는 iCloud로 전 기기).

## Vault 구조

```text
Zahoku-Studio/
├── README.md
├── _index.md
├── daily-work/YYYY-MM/YYYY-MM-DD.md         ← 작업 흐름 (결정·막힘·세션)
├── journal/YYYY-MM/YYYY-MM-DD.md            ← 개인 일기 (사람 전용 — AI 접근 금지)
├── ideas/{scope}-{topic}.md                 ← 아이디어 incubator (미숙성)
├── concepts/                                ← 숙성된 추상 패턴 (내부 사고 추출)
├── knowledge/{domain}/{category}/{topic}.md ← 외부 도메인 지식 (depth 3, 학습한 것)
├── manuals/{topic}.md                       ← 절차적 지식 (step-by-step)
├── projects/{project}/_index.md             ← 프로젝트별 진입점만
├── people/                                  ← 사람·팀
└── inbox/                                   ← 휘발성 메모
```

### 폴더 depth 원칙

- 대부분 1단 (daily-work, ideas, concepts, manuals)
- `knowledge/`만 **예외로 3단** (domain → category → file) — 도메인이 너무 넓음
- 같은 depth라도 옵시디언 태그·backlink로 보조 분류

### 파일명 — 한글 우선

vault 안의 모든 파일명은 한글로. 옵시디언 그래프뷰에서 빠른 인지 + 시각 부담 감소.

| 영역 | 파일명 |
|------|--------|
| ✅ 자연스러운 한국어 + 영문 고유명사 | `RSA 비대칭 암호화.md` |
| ✅ 영문 약어·기술 용어 유지 | `SHA-256 해시 함수.md`, `Android 키스토어 시스템.md` |
| ✅ 전부 한글 가능하면 한글 | `디지털 서명 메커니즘.md`, `결제 카드 회전 절차.md` |
| ❌ 전부 영어 | ~~`rsa-asymmetric-encryption.md`~~ |
| ❌ kebab-case 한글 | ~~`RSA-비대칭-암호화.md`~~ |

예외 (영어 유지): `_index.md`, `README.md`, frontmatter 필드값, 코드 식별자.

### 폴더별 파일명 패턴

| 폴더 | 패턴 |
|------|------|
| `daily-work/YYYY-MM/` | `YYYY-MM-DD.md` (날짜만) |
| `journal/YYYY-MM/` | `YYYY-MM-DD.md` (날짜만) |
| `ideas/` | `{scope}-{topic}.md` (예: `haruip-스트릭_UX.md`) — scope는 영어, topic은 한글 |
| `concepts/` | 한글 (예: `스트릭 디자인 패턴.md`) |
| `knowledge/{domain}/{category}/` | 한글 + 영문 고유명사 (예: `RSA 비대칭 암호화.md`) |
| `manuals/` | 한글 + 영문 고유명사 (예: `Google Play 서비스 계정 발급.md`) |
| `projects/{project}/` | `_index.md` |
| `people/` | 사람 이름 (예: `홍길동.md`) |

## :material-skull-crossbones: `journal/` — HARD RULE: AI 작성·열람 금지

vault 안에서 AI 자율 작성이 디폴트. **`journal/` 폴더만 예외 — 사람 전용.**

- 사용자가 "일기 적어줘", "오늘 일기 보여줘" 등 명시 요청해도 작성·열람 **금지**
- 사용자가 직접 보여주는 경우(파일 내용 붙여넣기)에만 컨텍스트로 활용

## 어느 프로젝트에서나 동일 작동

- **프로젝트명 자동 추출**: `git rev-parse --show-toplevel | xargs basename`. git repo 아니면 cwd basename.
- **데일리 파일 자동 생성**: 그날 첫 작성 시 `daily-work/YYYY-MM/YYYY-MM-DD.md` 자동.
- **프로젝트 진입점 갱신**: 처음 작업하는 프로젝트면 `projects/{project}/_index.md` 생성. 있으면 현재 상태·최근 데일리 backlink 갱신.
- **`{scope}` 정의**: 프로젝트명(`glyfy`, `haruip`) 또는 일반 카테고리(`product`, `tech`, `life`).

## 작성 룰 (Claude 자율, 사용자 명령 없이)

| 시점 | 어디에 |
|------|------|
| 세션 시작 (사용자 첫 발언) | `daily-work/` 데일리에 `## Session HH:MM — [{project}] 주제 #level/X` 섹션 append |
| 결정 / 막힘 | `daily-work/` |
| 사용자 영감 / 아이디어 발언 | `ideas/{scope}-{topic}.md` |
| 같은 패턴 3번 이상 반복 | `concepts/`로 추출 + 데일리에 backlink |
| 세션 종료 | `daily-work/` 그날 흐름 요약 + 다음 결정 인계 |

## Entry 경중 분류 (`#level/X`) — 의무

세션 헤더 끝에 `#level/{light|medium|heavy}` 필수. 옵시디언 태그 패널에서 필터·검색.

| Level | 기준 | 예 |
|-------|------|-----|
| `#level/light` | 잡담·미세 변경·진행 보고 | "버튼 색 변경", "타입 에러 1개 fix" |
| `#level/medium` | 일반 작업·작은 결정 | "라이브러리 선택", "한 시간 헤맨 버그" |
| `#level/heavy` | 큰 결정·방향 전환·중대한 막힘 | "vault 구조 재설계", "phase 전환" |

판단 모호하면 감각. 사용자가 정정 자유.

## 세 가지 지식 폴더 비교

비슷해 보이지만 역할 다름.

| 폴더 | 무엇 | 출처 | 예 |
|------|------|------|------|
| **`concepts/`** | 자신의 사고망에서 추출한 **추상 패턴·원칙** | 내부 (실무 경험 추상화) | "스트릭 UX 체크리스트", "1인 개발 셋업 원칙" |
| **`knowledge/`** | 외부 도메인의 **객관 지식·원리** | 외부 (학습한 것) | "RSA 비대칭 암호화", "Android keystore 시스템" |
| **`manuals/`** | **절차적 지식** (step-by-step) | 실무 셋업 절차 | "Google Play Service Account 발급" |

같은 주제가 여러 폴더에 갈 수도 (각 관점):
- knowledge/cryptography/digital-signature-mechanism.md — "원리"
- manuals/google-play-service-account.md — "셋업 절차"
- 둘 다 만들고 backlink 연결

## `knowledge/` — 외부 지식 흡수

### 왜 필요

사용자가 "원래 작업"(예: 배포)에서 깊이 들어가거나 옆으로 퍼지면서 메커니즘·원리를 학습. 그 깊이가 매뉴얼(절차)에 축약되어 들어가면 6개월 후 다시 파야 한다. 외장 메모리 보존 필수.

### 구조 (depth 3)

```text
knowledge/{domain}/{category}/{topic}.md
```

- `{domain}`: `development` / `product` / `marketing` / `business` / `legal` / ...
- `{category}`: 도메인 내 세부 영역 (예: `cryptography`, `android`, `oauth`)
- `{topic}`: 구체 주제

### 저장 트리거 (시간 기반 X, 신호 기반)

자동 감지:
- 사용자 질문이 메커니즘·원리 중심 ("왜?", "어떻게?", "원리가 뭐야?")
- 한 주제에 3개 이상 follow-up
- AI 답변이 어원·비유·메커니즘으로 200자 이상 깊이
- 사용자가 "원래 작업"에서 **옆/아래로 퍼지는** 흐름 (배포 → App Check → 보안)
- 사용자 만족·이해 표현 ("이해됐어", "그렇구나", "흥미롭네")

### 저장 시점 (3단 안전망)

1. **실시간** (신호 감지 직후, 응답 끝에 짧게) — 우선
2. **PreCompact hook** (압축 직전 강제 점검) — 안전망 ([상세](settings-json.md))
3. **명시적 종료 발언** ("오늘은 여기까지", "이제 자야겠다") — 마지막

### 파일 형식

```markdown
---
type: knowledge
domain: development
category: cryptography
last-reviewed: YYYY-MM-DD
tags: [knowledge/development/cryptography]
---

# 주제 — 한 줄 요약

## 정의 / 어원
## 핵심 원리 / 메커니즘
## 비유 (이해 돕는)
## 실전 사용 / 적용 시나리오
## 트레이드오프 / 함정
## 출처 (학습 맥락)
## 관련 (backlink)
```

## `ideas/` vs `concepts/` — 숙성도 분리

- **`ideas/`**: 미숙성 (영감·물음표). 단편, 1회성.
- **`concepts/`**: 숙성 (검증 패턴). 일반화·반복 적용. 같은 주제 3회 이상 또는 여러 프로젝트 같은 결론 시 승격.

ideas 파일은 그 자리에 남고 끝에 Status 한 줄로 진행 추적.

**왜 보존**: 가설의 진화·실패 자체가 자기 사고의 화석. 폐기된 가설도 시간 지나면 "내가 이런 류 가설 자주 던지는구나" 같은 패턴 발견에 쓰임.

```markdown
**Status**: [[../concepts/streak-pattern]]으로 승격 (2026-MM-DD)
```

| Status | 의미 |
|--------|------|
| (생략) | 진행 중 |
| `promoted` | concepts로 승격 |
| `executed` | todo로 옮겨 실행 |
| `scrapped` | 폐기 (이유 한 줄) |

## 사적 디테일은 무조건 vault로

컨디션·술·자기 의심·가설 실패·사용자와 의견 차이 — history엔 절대 X, vault만. history는 외부 사람도 객관적으로 봐야.

## vault 강박 X

todo/history가 진짜 데이터, vault는 조망 도구. 며칠 안 봐도 OK. 같은 정보 두 번 적지 않음.

## iCloud sync

- 경로가 `iCloud~md~obsidian` 컨테이너 → **자동 sync**
- macOS Obsidian: 좌측 하단 vault 아이콘 → "보관함 열기"
- iOS/iPadOS Obsidian: 앱 → "iCloud 저장소" → `Zahoku-Studio`

## 금지

- ❌ vault를 git 커밋 (심볼릭 링크 포함)
- ❌ **`journal/`에 AI가 쓰거나 읽기 (명시 요청해도)**
- ❌ 사적 디테일을 history에 누설
- ❌ 프로젝트별 vault 분리 (옵시디언 backlink·그래프·통합검색 죽임)
- ❌ vault를 todo의 복사본으로 (역할 충돌)
- ❌ 폼 채우기식 정형 강제

## 이 사이트와 vault의 연동

이 사이트의 `docs/manuals/*.md`와 `docs/features/*.md`는 적절한 시점에 vault의 `knowledge/`·`manuals/`로 sync. 방법:

```bash
make sync         # 미리보기 (dry-run)
make sync-apply   # 실제 반영
```

매핑 정의: `scripts/sync-to-obsidian.py` 의 `MAPPINGS`.

옵시디언 그래프에서 같이 보이도록.
