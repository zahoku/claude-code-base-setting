# Claude Code 베이스 세팅 — 진입점
#
# 기본 동작: `make` 만 치면 사용법 출력.

VENV     := .venv
PY       := $(VENV)/bin/python3
PIP      := $(VENV)/bin/pip
MKDOCS   := $(VENV)/bin/mkdocs
PORT     := 9100

# 색상
B := \033[1m
C := \033[36m
G := \033[32m
Y := \033[33m
R := \033[0m

.DEFAULT_GOAL := help
.PHONY: help install serve build sync sync-apply clean reinstall doctor

help: ## 사용법 출력 (이 메시지)
	@printf "$(B)Claude Code 베이스 세팅$(R)\n\n"
	@printf "사용법:\n  $(C)make$(R) $(Y)<target>$(R)\n\n"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  $(C)%-14s$(R) %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@printf "\n빠른 시작:\n"
	@printf "  $(G)make install$(R)      # 처음 한 번\n"
	@printf "  $(G)make serve$(R)        # 서버 (http://127.0.0.1:$(PORT))\n"
	@printf "  $(G)make sync$(R)         # vault sync 미리보기\n"
	@printf "  $(G)make sync-apply$(R)   # vault에 실제 반영\n"

install: $(VENV)/.installed ## venv 생성 + 의존성 설치

$(VENV)/.installed: requirements.txt
	@printf "$(C)🔧 venv 생성...$(R)\n"
	@test -d $(VENV) || python3 -m venv $(VENV)
	@printf "$(C)🔧 의존성 설치...$(R)\n"
	@$(PIP) install --quiet --upgrade pip
	@$(PIP) install --quiet -r requirements.txt
	@touch $@
	@printf "$(G)✅ 설치 완료$(R)\n"

serve: install ## dev 서버 시작 (포트 9100, live reload)
	@printf "$(C)🚀 http://127.0.0.1:$(PORT)$(R)\n"
	@$(MKDOCS) serve

build: install ## 정적 사이트 빌드 → site/
	@printf "$(C)📦 빌드 → site/$(R)\n"
	@$(MKDOCS) build --strict
	@printf "$(G)✅ 빌드 완료. site/index.html 열어보면 됨$(R)\n"

sync: install ## Obsidian vault sync 미리보기 (dry-run)
	@$(PY) scripts/sync-to-obsidian.py

sync-apply: install ## Obsidian vault에 실제 반영
	@printf "$(Y)⚠️  vault에 실제 파일을 씁니다.$(R)\n"
	@$(PY) scripts/sync-to-obsidian.py --apply

doctor: install ## 환경 점검 (mkdocs 버전, vault 존재 등)
	@printf "$(C)🔍 환경 점검$(R)\n"
	@printf "  Python:    "; $(PY) --version
	@printf "  MkDocs:    "; $(MKDOCS) --version
	@printf "  Vault:     "
	@test -d "$$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Zahoku-Studio" \
		&& printf "$(G)found$(R)\n" \
		|| printf "$(R)not found$(R) (iCloud Obsidian 컨테이너 확인)\n"
	@printf "  Port $(PORT): "
	@lsof -i :$(PORT) >/dev/null 2>&1 && printf "$(Y)in use$(R)\n" || printf "$(G)free$(R)\n"

reinstall: clean install ## venv 날리고 다시 설치

clean: ## 빌드 산출물 + venv 제거
	@printf "$(Y)🧹 site/ + $(VENV)/ 제거$(R)\n"
	@rm -rf site $(VENV)
