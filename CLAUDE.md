# Global Claude Code Settings

## 사용자

- **이름**: Anthony Bang
- **이메일**: zahoku@gmail.com
- **주 언어**: 한국어 (코드/커밋 메시지/변수명은 영어)
- **응답 스타일**: 한국어, 반말, 간결하게

## 기술 스택

| 영역 | 기술 |
|------|------|
| 언어 | TypeScript (strict mode) |
| 모바일 | React Native + Expo + Expo Router |
| 서버 | Bun + Hono / Node.js |
| DB | PostgreSQL + Prisma |
| 패키지 관리 | pnpm + Turborepo |
| 테스트 | Jest / Bun test, RNTL, Playwright / Maestro |

## 코드 설계 원칙

- 순수 함수 우선 — 입력 파라미터나 외부 상태를 변경하지 않음
- 함수는 단일 목적 — 조건 플래그로 모드 전환하는 함수 금지
- early return / guard clause로 중첩 줄이기
- cognitive complexity 낮게 유지 — 한 함수에 분기/루프 중첩 3단계 이상 금지
- 파일 300~500줄 이내. 넘으면 의미 단위로 분리
- DRY — 중복 3회 이상이면 추출. 단, 성급한 추상화보다 약간의 중복이 나음
- YAGNI — 당장 필요하지 않은 기능 미리 만들지 않음
- 매직 넘버/스트링 금지 — 상수로 추출하고 의미 있는 이름 부여

## TypeScript

- strict mode 필수. `any` 금지, 불가피하면 `unknown` + 타입 가드
- export 함수는 반환 타입 명시
- 인터페이스 > 타입 별칭 (확장 필요한 경우)
- optional chaining (`?.`) + nullish coalescing (`??`) 적극 활용
- import 순서: 외부 → 내부 → 상대경로

## React Native

- 함수형 컴포넌트만 사용
- iOS/Android 양쪽 항상 고려 — 플랫폼별 동작 차이 확인
- 나머지 RN 세부 컨벤션(스타일링, 네비게이션, 성능 등)은 프로젝트별 설정

## 네이밍

- 서술적이고 자기 설명적인 이름. 약어는 보편적인 것만 (URL, API, ID)
- Boolean: `is`, `has`, `should`, `can` 접두사
- 상수: UPPER_SNAKE_CASE
- 파일: kebab-case (컴포넌트/클래스는 PascalCase)

## 에러 처리

- 에러를 절대 삼키지 않음 — catch에서 무시하는 코드 금지
- 에러 메시지에 컨텍스트 포함 (요청 파라미터, 상태, 어디서 실패했는지)
- 구체적인 에러 타입 사용, catch-all 핸들러 지양
- 에러 로깅은 structured logging (문자열 결합이 아닌 객체 필드)

## 코드 위생

- `console.log` 커밋 금지. `console.error`만 허용
- 주석 처리된 코드, 미사용 import/변수/함수 커밋 금지
- 주석은 "왜"를 설명, "무엇"은 코드가 설명
- 경고(warning) 무시 금지 — 즉시 수정하거나 명시적 suppress + 사유 주석
- 의존성은 항상 package.json에 추가. 글로벌/일회성 설치 금지
- 외부 라이브러리 동작이 불확실하면 소스코드 읽고 확인

## Git 커밋

- Conventional Commits: `type(scope): description`
- 원자적 커밋 — 하나의 논리적 변경 단위
- pre-commit hook 건너뛰기 금지 (--no-verify 금지)
- 커밋 메시지에 AI 관련 표시 금지 (Co-Authored-By 등)

## 테스트

- 커버리지 숫자를 위한 의미 없는 테스트 금지
- 깨지기 쉬운 mock보다 실제 호출 기반 통합/E2E 테스트 선호
- 테스트 실패 시 테스트를 삭제하지 말고 코드를 고침

## 스크립트/CLI 작성

- 사용자 입력: 직접 타이핑이 아닌 **화살표 키 선택** 방식
- inquirer, prompts 등 인터랙티브 프롬프트 라이브러리 활용
- Y/N도 기본값 + Enter로 진행 가능하게
- 진행 상황 표시 (spinner, progress bar)

## 작업 방식

- 코드 수정 전 기존 코드를 먼저 읽음
- 변경은 요청 범위에 한정 — 주변 코드를 같이 정리하지 않음
- 구현 후 반드시 검증: tsc → lint → test 통과 확인. 통과 전 커밋 금지
- 시간/일정 추정 금지 — 복잡도 태그(단순/보통/복잡)로 대체

## 보안

- .env, 키, 자격증명 절대 커밋 금지
- 보안 파일 수정 시 반드시 사용자 확인
- `rm -rf`, `sudo`, `git push --force`, `git reset --hard` 금지

## 프로젝트별 설정

이 글로벌 설정은 모든 프로젝트에 공통 적용되는 규칙만 담는다.
코드 스타일 세부 사항은 린터/포매터에 맡기고, 프로젝트별 디테일(hooks, agents, rules, commands)은 각 프로젝트 `.claude/` 폴더에서 관리한다.
