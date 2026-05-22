---
title: 작업 방식
---

# 작업 방식

코드 짜기보다 *어떻게 일하느냐* 룰들. AI가 매번 같은 mistake 안 하도록 명문화.

| 페이지 | 핵심 |
|--------|------|
| [자율 커밋 룰](commit-workflow.md) | 검증 통과 + 원자 단위 + revert 가능 = 자율 커밋 OK. push·reset --hard 등은 사전 컨펌 |
| [진단 우선 원칙](diagnostic-first.md) | 가설로 fix 시도 X. 콘솔 → 스크린샷 → 단위 테스트 → 정보 요청 순서 |
| [시스템 영향 작업](system-impact.md) | 전역 영향 (brew, sudo, launchctl 등) 사전 컨펌 필수 |
