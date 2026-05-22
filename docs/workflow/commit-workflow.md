---
title: 자율 커밋 룰
---

# 자율 커밋 룰

Claude Code 시스템 디폴트는 "사용자 명시 요청 없이 커밋 금지". 글로벌 CLAUDE.md로 **override**.

## 자율 커밋 허용 (사전 컨펌 X)

다음 둘 다 만족하면 자율 커밋 OK:

1. 검증 게이트 **전부 통과** — tsc / lint / test / code-review
2. **의미 있는 원자 단위 완성** — 한 가지 논리 변경

게이트 미통과 시: 커밋 금지.

### 메시지 포맷

- Conventional Commits: `type(scope): description`
- 본문 한국어 OK
- **AI 표시 금지** (`Co-Authored-By: Claude` 같은 거 X)
- pre-commit hook 건너뛰기 금지 (`--no-verify` X)

## 판단 기준 — "적절한 시점"

1. **검증 통과** (필수)
2. **원자성** — 무관 변경 섞이면 분리
3. **revert 가능성** — 깔끔하게 빠지는 단위
4. **break point** — todo/phase 완료 시점이거나 다음 작업 자연스러운 break

## 사전 컨펌 필수 (HARD)

| 작업 | 이유 |
|------|------|
| `git push`, `git push --force` | 외부 영향 |
| `git reset --hard`, `git rebase`, `--amend` (이미 push된) | 히스토리 파괴 |
| `.env`, 키, 자격증명, `.pem`, `keystore` 포함 커밋 | 보안 |
| `.github/workflows/`, `Dockerfile`, `docker-compose*` | CI/CD |
| `package.json` dependency 추가/제거 | 영향 큼 |
| 브랜치 삭제, force checkout | 파괴적 |

## 커밋 후 행동

1. **결과 한 줄 보고** — 해시 + 메시지
   ```
   ✅ abc1234 — feat(auth): add OAuth callback handler
   ```
2. **일시 정지** — 다음 작업 들어가기 전. 사용자가 방향 변경할 수 있게.

## 흔한 실수

!!! danger "절대 금지"

    - **`--amend` 후 force push** — 협업자 히스토리 깨짐. 이미 push된 커밋 amend X
    - **테스트 실패한 채로 커밋** — pre-commit hook 우회 X. 우회 = 다음 사람이 그 실패 떠안음
    - **여러 무관 변경 한 커밋** — revert 시 같이 빠져나옴. 분리
    - **`Co-Authored-By: Claude <...>`** — 글로벌 룰에서 명시 금지

## 흐름 예시

```text
사용자: "OAuth 콜백 핸들러 추가해줘"

AI: [구현]
    ├─ tsc ✓
    ├─ lint ✓
    ├─ test ✓
    └─ 자율 커밋

    ✅ a1b2c3d — feat(auth): add OAuth callback handler

    다음 작업: 토큰 refresh 로직. 진행해도 될까?

사용자: "응" 또는 "잠깐, 그 전에 X 먼저"
```

## 관련

- [글로벌 CLAUDE.md §9 Git 커밋](../manuals/global-claude-md.md)
- 시스템 디폴트는 [Claude Code committing guidelines](https://code.claude.com/docs/) 참조
