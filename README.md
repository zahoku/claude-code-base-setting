# Claude Code 베이스 세팅

> Claude Code 최근 한 달 기능 + 내 환경 매뉴얼을 한 사이트에 묶어 운영.

## 무엇

두 가지를 같이 담는 정적 사이트:

1. **Claude Code 최근 한 달 기능** (Skills, Subagents, Hooks, Plugins, Agent View, MCP)
2. **내 환경 매뉴얼** (`~/.claude/CLAUDE.md`, `settings.json`, Obsidian vault 전략 등)

기억 안 날 때마다 봐도 불편하지 않도록 만든 외장 메모리.

## 빠른 시작

```bash
make                 # 사용법 출력
make install         # venv + 의존성 (처음 한 번)
make serve           # http://127.0.0.1:9100
```

`make` 만 치면 사용 가능한 명령 목록 + 빠른 시작이 뜬다.

## 명령 목록

| 명령 | 동작 |
|------|------|
| `make` | 사용법 출력 |
| `make install` | venv 생성 + 의존성 설치 |
| `make serve` | dev 서버 (포트 9100, live reload) |
| `make build` | 정적 사이트 빌드 → `site/` |
| `make sync` | Obsidian vault sync 미리보기 (dry-run) |
| `make sync-apply` | vault에 실제 반영 |
| `make doctor` | 환경 점검 (mkdocs 버전, vault 존재, 포트 사용 여부) |
| `make reinstall` | venv 날리고 다시 설치 |
| `make clean` | `site/` + `.venv/` 제거 |

## 폴더 구조

```text
.
├── Makefile                 ← 진입점 (모든 명령은 여기로)
├── mkdocs.yml               ← MkDocs 설정 (포트 9100, Material theme)
├── requirements.txt
├── docs/
│   ├── index.md             ← 홈
│   ├── features/            ← Claude Code 기능
│   ├── manuals/             ← 내 세팅 매뉴얼
│   ├── workflow/            ← 작업 방식 룰
│   ├── glossary/            ← 용어집
│   ├── includes/
│   │   └── abbreviations.md ← 툴팁 사전 (전 페이지 자동 적용)
│   └── stylesheets/
│       └── extra.css        ← 한글 가독성 보강
├── scripts/
│   └── sync-to-obsidian.py  ← features/manuals/workflow → vault sync 로직
└── site/                    ← 빌드 산출물 (gitignore)
```

## 운영 흐름

### 문서 수정 후

1. `make serve` 로 라이브 프리뷰 (저장 시 자동 reload)
2. 만족스러우면 `make sync-apply` 로 vault 반영
3. 옵시디언에서 그래프뷰로 다른 노트와 연결 확인

### 용어 툴팁 추가

`docs/includes/abbreviations.md` 에 한 줄 추가:

```markdown
*[XYZ]: 풀이 — 어원·뉘앙스
```

전 페이지에 자동 적용. 본문에 `XYZ` 가 나오면 점선 밑줄 + 마우스 hover 시 풀이.

### 새 페이지 추가

1. `docs/<카테고리>/<파일명>.md` 생성
2. `mkdocs.yml` 의 `nav:` 에 추가
3. (vault sync 대상이면) `scripts/sync-to-obsidian.py` 의 `MAPPINGS` 에 추가

## 포트 9100 고정 이유

매번 다른 포트면 북마크·기억 안 됨. `mkdocs.yml` 의 `dev_addr: 127.0.0.1:9100` 으로 고정. 충돌 시 일회성으로 override:

```bash
make serve PORT=9101   # ← (TODO: Makefile에 추가하려면 mkdocs serve 인자 처리 필요)
# 또는 직접
.venv/bin/mkdocs serve --dev-addr 127.0.0.1:9101
```

## Obsidian sync 동작

### 매핑

| docs 경로 | vault 경로 | 타입 |
|----------|-----------|------|
| `features/skills.md` | `knowledge/development/claude-code/Claude Code Skills.md` | knowledge |
| `manuals/global-claude-md.md` | `manuals/글로벌 CLAUDE.md 룰.md` | manual |
| `workflow/diagnostic-first.md` | `concepts/진단 우선 원칙.md` | concept |
| ... | ... | ... |

전체 매핑은 `scripts/sync-to-obsidian.py` 의 `MAPPINGS`.

### 동작

- 기본 **dry-run** — `make sync` 는 미리보기만
- `make sync-apply` 가 실제 복사
- 본문 hash 비교로 변경된 것만 업데이트
- vault 파일에 frontmatter 자동 주입 (`type`, `last-reviewed`, `synced-from`, `tags`)
- **`journal/` 은 절대 안 건드림** (HARD RULE — [Obsidian Vault 전략](docs/manuals/obsidian-vault.md))

### vault 위치

`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Zahoku-Studio/`

iCloud Obsidian 컨테이너라 모든 기기에서 자동 sync.

## 기준 시점

이 사이트의 changelog·기능 설명은 **2026-05-22** 기준. Claude Code는 거의 매주 릴리스되므로 [공식 changelog](https://code.claude.com/docs/en/changelog) 에서 최신 같이 확인.

## 라이선스

개인용. 룰·매뉴얼은 내 환경 기준이라 그대로 복사하면 안 맞을 수 있음.
