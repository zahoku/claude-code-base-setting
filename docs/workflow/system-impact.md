---
title: 시스템 영향 작업
---

# 시스템 영향 작업

시스템 전역에 영향을 주는 작업은 **반드시 사전 컨펌 후 진행**. 무단 실행 금지.

## 컨펌 필요

### 시스템 설정 변경

- `pmset` — 전원 관리
- `defaults write` — macOS 시스템 설정
- `launchctl` — 데몬 등록/해제
- `nvram` — NVRAM
- 영구 환경변수 추가 (`~/.zshrc`, `~/.bashrc`)

### 권한/네트워크 설정

- `chmod -R` — 재귀 권한 변경
- `chown`
- 방화벽/DNS/`/etc/hosts` 변경

### 글로벌 설치/제거

- `brew install/uninstall`
- `npm -g` (-g 글로벌 설치)
- `pip install --user`/`--system`

### 백그라운드 데몬

- `launchctl load/unload`
- `sudo`가 필요한 모든 작업

### 다른 프로젝트/워크스페이스

- 다른 프로젝트의 프로세스 종료
- 다른 프로젝트의 파일 변경

## 자유 (컨펌 불필요)

### 읽기 전용 조회

- `ls`, `ps`, `vm_stat`, `pgrep`, `top`, `pmset -g`
- `df`, `du`, `free`, `uptime`

### 현재 프로젝트 디렉토리

- 그 안의 파일 읽기/쓰기/생성

### 일회성 명시 허락

- 사용자가 그 자리에서 즉시 허락한 작업

## 컨펌 양식

```text
다음 작업이 시스템 전역에 영향을 줘. 진행할까?

명령: brew install mkdocs-material
영향: Homebrew prefix에 mkdocs-material + 의존성 설치
되돌리기: brew uninstall mkdocs-material

OK / 다른 방식 / 취소
```

## 안전한 대체 방식 (우선 고려)

| 위험 | 대체 |
|------|------|
| `pip install --user mkdocs` | venv (`python -m venv`) — 시스템 외부 |
| `npm install -g <pkg>` | `npx <pkg>` — 일회성 |
| `brew install <pkg>` | `mise`/`asdf` 같은 user-level 버전 관리 |
| `defaults write` | 일회성이면 GUI에서 |

## 흔한 실수

!!! danger "절대 금지"

    - 무단 `brew install` — 사용자가 모르게 시스템에 새 도구 추가
    - 무단 `chmod -R` — 권한 망가뜨릴 수 있음
    - 무단 `launchctl load` — 백그라운드 데몬 등록되면 다음 부팅에도 살아남음
    - "이거 필요하니까 일단 깔게요" — 컨펌 없이 진행 X

## 관련

- [글로벌 CLAUDE.md §14](../manuals/global-claude-md.md#14)
- [settings.json — deny rules](../manuals/settings-json.md) — 일부 시스템 작업은 deny로 차단
