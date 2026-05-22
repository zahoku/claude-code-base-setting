---
title: 진단 우선 원칙
---

# 진단 우선 원칙

> **가설로 fix 시도 금지**. 분명한 원인 파악이 먼저.

## 왜

"이거 같은데..." 패치는 **회귀 위험 + 신뢰 깨짐**. 사용자가 같은 버그를 두 번 보고하게 만든다.

## 진단 순서

### 1. 콘솔 / 로그

- `console.log` 임시 추가
- 디버그 모드 활성화 (예: `localStorage` 플래그)
- 이벤트 발생 시퀀스 캡처

### 2. 스크린샷 / 영상

- Playwright `page.screenshot()` 으로 자동 캡처
- multimodal Read로 시각 상태 직접 확인

### 3. 단위 테스트로 격리

- 의심되는 코드 경로를 단위 테스트로 좁혀 reproduce

### 4. 그래도 안 되면 사용자에게 추가 정보 요청

- 콘솔 로그, 스크린샷, 영상, 환경 정보

## 예외 — 명백한 단순 케이스

다음은 진단 단계 생략 가능:

- 타이포 (변수명 오탈자)
- 명백한 누락 (null 체크 빠짐, import 없음)
- 컴파일 에러로 라인 + 원인 명시

## 흔한 안티패턴

!!! danger "이런 거 금지"

    - 에러 메시지 안 읽고 비슷한 케이스 fix 패턴 적용
    - 한 가지 fix 시도 후 안 되니까 다른 fix 또 시도 (눈먼 try-and-error)
    - "race condition일 수도 있으니 setTimeout 추가" — 원인 모르면서 증상만 완화
    - 테스트 실패하면 테스트를 수정 (반대 — 코드를 고침)

## 사용자에게 정보 요청 시 양식

```text
재현 안 됨. 다음 중 가능한 것 알려줘:

1. 콘솔 로그 (브라우저 DevTools → Console)
2. 발생 환경 (브라우저·OS·디바이스, dev vs prod)
3. 마지막 정상 동작 시점
4. 재현 단계 step-by-step
5. 스크린샷 또는 영상

가능한 것만이라도 OK.
```

## 디버그 모드 패턴

### Web (React)

```ts
// 어디서나
if (typeof window !== 'undefined' && localStorage.getItem('debug') === '1') {
  console.log('[debug]', { foo, bar, state })
}
```

브라우저에서 `localStorage.setItem('debug', '1')` 후 새로고침.

### Node

```ts
const debug = process.env.DEBUG === '1'
if (debug) console.log('[debug]', { /* ... */ })
```

### React Native

```ts
if (__DEV__ && /* 조건 */) {
  console.log('[debug]', { /* ... */ })
}
```

## 관련

- [글로벌 CLAUDE.md §13](../manuals/global-claude-md.md#13)
