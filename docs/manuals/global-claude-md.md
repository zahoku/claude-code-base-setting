---
title: 글로벌 CLAUDE.md
---

# 글로벌 CLAUDE.md

`~/.claude/CLAUDE.md` 에 들어있는 모든 프로젝트 공통 룰. AI가 매 세션 시작 시 자동 로드.

!!! note "왜 글로벌·프로젝트로 나눴나"

    글로벌(`~/.claude/CLAUDE.md`)은 *나라는 사람의 작업 스타일·룰*. 프로젝트(`.claude/CLAUDE.md` 또는 루트 `CLAUDE.md`)는 *그 코드베이스의 사실·컨벤션*. 같은 룰을 둘에 적지 않는다.

## 1. 사용자 정보

```text
이름: Anthony Bang
이메일: zahoku@gmail.com
주 언어: 한국어 (코드/커밋 메시지/변수명은 영어)
응답 스타일: 한국어, 반말, 간결하게
```

## 2. 기술 스택 (디폴트)

| 영역 | 기술 |
|------|------|
| 언어 | TypeScript (strict mode) |
| 모바일 | React Native + Expo + Expo Router |
| 서버 | Bun + Hono / Node.js |
| DB | PostgreSQL + Prisma |
| 패키지 관리 | pnpm + Turborepo |
| 테스트 | Jest / Bun test, RNTL, Playwright / Maestro |

## 3. 코드 설계 원칙

- 순수 함수 우선 — 입력·외부 상태 변경 X
- 함수 단일 목적 — 모드 플래그로 분기시키지 마라
- early return / guard clause로 중첩 줄이기
- cognitive complexity 낮게 — 분기/루프 중첩 3단계 금지
- 파일 300–500줄. 넘으면 의미 단위 분리
- DRY — 3회 중복부터 추출. 단 성급한 추상화보다 약간의 중복
- YAGNI — 미리 만들지 마라
- 매직 넘버/스트링 금지 — 상수 추출

## 4. TypeScript

- strict mode 필수. `any` 금지, 불가피하면 `unknown` + 타입 가드
- export 함수 반환 타입 명시
- 인터페이스 > 타입 별칭 (확장 필요)
- `?.` + `??` 적극 활용
- import 순서: 외부 → 내부 → 상대경로

## 5. React Native

- 함수형 컴포넌트만
- iOS/Android 양쪽 항상 고려
- 나머지 RN 컨벤션은 프로젝트별

## 6. 네이밍

- 서술적 이름. 약어는 보편적인 것만 (URL, API, ID)
- Boolean: `is`/`has`/`should`/`can` 접두사
- 상수: UPPER_SNAKE_CASE
- 파일: kebab-case (컴포넌트/클래스는 PascalCase)

## 7. 에러 처리

- 절대 삼키지 마라 — catch 무시 코드 금지
- 메시지에 컨텍스트 (요청 파라미터, 상태, 어디서 실패했는지)
- 구체적 에러 타입, catch-all 지양
- structured logging — 문자열 결합 X, 객체 필드

## 8. 코드 위생

- 주석 처리된 코드, 미사용 import/변수/함수 커밋 금지
- 디버깅용 임시 로그 (`console.log`) 커밋 전 제거. 정상 동작용 (부팅 배너 등)은 OK
- 주석은 "왜"를 설명, "무엇"은 코드가
- 경고 무시 금지 — 즉시 수정 or 명시적 suppress + 사유
- 의존성은 package.json. 글로벌 설치 X
- 외부 라이브러리 동작 불확실하면 소스코드 읽기

## 9. Git 커밋 — 자율 결정 (시스템 기본 override)

시스템 기본은 "사용자 명시 요청 없이 커밋 금지"지만 글로벌 룰로 **override**.

### 자율 커밋 허용 (사전 컨펌 불필요)

- 검증 게이트 (tsc/lint/test/code-review) **전부 통과** + 의미 있는 원자 단위 완성
- 작업 단락 (태스크 완료, phase 완료, 의미 있는 중간 저장점) 도달
- Conventional Commits + 한국어 본문 OK + **AI 표시 금지**

### 판단 기준 (적절한 시점)

1. 검증 전부 통과 (게이트 미통과 = 커밋 금지)
2. 원자성 — 한 커밋이 한 가지 논리적 변경
3. revert 가능한 단위
4. todo/phase 완료 또는 자연스러운 break point

### 사전 컨펌 필수 (HARD)

- `git push`, `git push --force` — 외부 영향
- `git reset --hard`, `git rebase`, `--amend` (이미 push된 커밋) — 히스토리 파괴
- `.env`, 키, `.pem`, `keystore` 등 민감 파일
- `.github/workflows/`, `Dockerfile`, `docker-compose*` — CI/CD
- `package.json` dependency 추가/제거
- 브랜치 삭제, force checkout 등

### 커밋 후 행동

- 해시 + 메시지 한 줄 보고
- 다음 작업 들어가기 전 일시 정지 — 방향 변경 가능

자세한 흐름은 [자율 커밋 룰](../workflow/commit-workflow.md){ #git-commit-detail }.

## 10. 테스트

- 커버리지 숫자용 테스트 금지
- mock보다 통합/E2E 선호
- 실패 시 테스트 삭제 X, 코드를 고침

## 11. 스크립트/CLI 작성

- 사용자 입력: 화살표 키 선택 (inquirer, prompts)
- Y/N도 기본값 + Enter 진행
- 진행 표시 (spinner, progress bar)

## 12. 작업 방식

- 코드 수정 전 기존 코드 먼저 읽음
- 변경은 요청 범위에 한정 — 주변 정리 X
- 구현 후 검증: tsc → lint → test. 통과 전 커밋 금지
- 시간 추정 금지 — 복잡도 태그 (단순/보통/복잡)

## 13. 진단 우선 (가설은 마지막)

- 가설로 fix 시도 금지
- 진단 순서:
  1. 콘솔/로그 (임시 console.log, 디버그 플래그)
  2. 스크린샷/영상 (Playwright + multimodal Read)
  3. 단위 테스트로 격리
  4. 그래도 안 되면 사용자에게 추가 정보 요청

명백히 단순한 케이스 (타이포 등)는 진단 생략 가능.

자세히는 [진단 우선 원칙](../workflow/diagnostic-first.md).

## 14. 시스템 영향 작업

전역 영향 작업은 **사전 컨펌 필수**.

- 컨펌 필요: `pmset`, `defaults write`, `launchctl`, `nvram`, `brew install/uninstall`, `npm -g`, `sudo`, 방화벽/DNS, `chmod -R`
- 자유: 읽기 전용 조회, 현재 프로젝트 디렉토리 내 파일, 사용자가 즉시 허락한 일회성

자세히는 [시스템 영향 작업](../workflow/system-impact.md).

## 15. "MVP라서 대충" 미루기 함정 금지 (HARD)

AI 자체 판단으로 다음 추천 **금지**:

- ❌ "MVP니까 단순하게"
- ❌ "사용자 적으면 위험 낮음"
- ❌ "1인 개발자라 가볍게"
- ❌ "나중에 추가하면 됨"

### 잘못된 가정 (이 논리 금지)

- "MVP = 대충 만들어도 됨" → 거짓. MVP는 *범위가 좁을 뿐* 품질 낮은 게 아니다
- "사용자 적으면 위험 낮음" → 거짓. 보안·UX 문제는 첫 사용자부터
- "나중에 추가하면 됨" → 거짓. 운영 중 변경 = 사용자 영향 + 마이그레이션 + 회귀

### 적용 범위 (모든 영역)

보안 / 에러 처리 / 테스트 / 인프라 / 코드 품질 / UX / 컴플라이언스 전부.

### 정당한 vs 부당한 미루기

정당 (명시 결정·외부 블로커):
- "이 기능은 v2 — 출시 우선" (사용자 명시 범위)
- "외부 API 변경 대기 중"
- "베타 후 데이터 보고 결정"

부당 (AI 단독 — 금지):
- "MVP라 단순하게", "오버엔지니어링이라 안 함", "사용자 적어서"

### 디폴트

기능 구현 시 **의도된 품질·완성도 갖추는 게 디폴트**. "품질 낮춰 빠르게"는 사용자 명시 요청 시에만. 모호하면 트레이드오프 보여주고 결정 받기.

## 16. 보안

- `.env`·키·자격증명 절대 커밋 금지
- 보안 파일 수정 시 확인
- `rm -rf`, `sudo`, `git push --force`, `git reset --hard` 금지

## 17. 결제 정보 등록 추적

새 결제 등록/변경 시 `~/personal/payments.md`에 메모. [상세](payment-tracking.md).

## 18. 용어/개념 설명 시 깊이감

모르는 단어 물어보면 단순 정의로 끝내지 말고:
- 영어/약어: 어원 → 의미 분기 → IT 사용 → 뉘앙스 차이
- 약어: 풀이 + 역사
- 개념: 누가 만들었나 + 사상적 배경 + 이름 유래
- 마케팅 단어 (folder vs vault, login vs sign-in): 사용자 심리
- 한국어/한자: 한자 풀이 + 의미 분기

### 어원 설명을 생략해야 하는 경우

- 자명한 합성어 ("App Check", "Login Button")
- 자명한 단일 단어 ("Click", "Save")
- 풀이가 의미 더 명확히 안 하는 약어 (SDK, API, URL)

**판단 룰**: 어원·풀이 들었을 때 *이미 알던 것 이상의 인사이트가 없으면 설명하지 마라*.

## 19. Obsidian Vault 전략

작업 데이터는 두 곳:
- **todo + history**: 프로젝트 내 `.claude/todo/`, `.claude/history/` (AI가 봄, git ✓)
- **Zahoku-Studio vault**: `~/Library/.../Zahoku-Studio/` (사람이 봄, git ✗)

축: AI 친화 ↔ 사람 친화. [상세 매뉴얼](obsidian-vault.md).

## 20. 프로젝트별 설정

이 글로벌은 공통 룰만. 코드 스타일 세부는 린터/포매터. 프로젝트 디테일 (hooks, agents, rules, commands)은 `.claude/` 폴더.
