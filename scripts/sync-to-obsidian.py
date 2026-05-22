#!/usr/bin/env python3
"""
docs/ 마크다운을 Zahoku-Studio vault의 적절한 폴더로 sync.

- vault 위치는 iCloud Obsidian 컨테이너
- features/* → knowledge/development/claude-code/
- manuals/*, workflow/* → manuals/ 또는 concepts/ (룰 따라)
- journal/ 절대 X (HARD RULE — Obsidian vault 전략 참조)

기본 dry-run. --apply 줘야 실제 복사.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
VAULT_ROOT = Path.home() / (
    "Library/Mobile Documents/iCloud~md~obsidian/Documents/Zahoku-Studio"
)

# docs 상대 경로 → vault 상대 경로 매핑.
# vault 파일명은 한글 우선 룰 적용.
MAPPINGS: dict[str, tuple[str, str]] = {
    # source path : (vault destination, knowledge/manual/concept type)
    "features/changelog-2026-04-05.md": (
        "knowledge/development/claude-code/Claude Code 최근 한달 changelog.md",
        "knowledge",
    ),
    "features/skills.md": (
        "knowledge/development/claude-code/Claude Code Skills.md",
        "knowledge",
    ),
    "features/subagents.md": (
        "knowledge/development/claude-code/Claude Code Subagents.md",
        "knowledge",
    ),
    "features/agent-view.md": (
        "knowledge/development/claude-code/Claude Code Agent View.md",
        "knowledge",
    ),
    "features/hooks.md": (
        "knowledge/development/claude-code/Claude Code Hooks.md",
        "knowledge",
    ),
    "features/plugins.md": (
        "knowledge/development/claude-code/Claude Code Plugins.md",
        "knowledge",
    ),
    "features/mcp.md": (
        "knowledge/development/claude-code/MCP - Model Context Protocol.md",
        "knowledge",
    ),
    "features/slash-commands.md": (
        "knowledge/development/claude-code/Claude Code Slash Commands.md",
        "knowledge",
    ),
    "features/index.md": (
        "knowledge/development/claude-code/_index.md",
        "knowledge",
    ),
    "manuals/global-claude-md.md": (
        "manuals/글로벌 CLAUDE.md 룰.md",
        "manual",
    ),
    "manuals/settings-json.md": (
        "manuals/Claude Code settings.json.md",
        "manual",
    ),
    "manuals/memory-system.md": (
        "manuals/Claude 메모리 시스템.md",
        "manual",
    ),
    "manuals/payment-tracking.md": (
        "manuals/결제 정보 추적.md",
        "manual",
    ),
    "workflow/commit-workflow.md": (
        "manuals/자율 커밋 룰.md",
        "manual",
    ),
    "workflow/diagnostic-first.md": (
        "concepts/진단 우선 원칙.md",
        "concept",
    ),
    "workflow/system-impact.md": (
        "manuals/시스템 영향 작업 컨펌 룰.md",
        "manual",
    ),
    # obsidian-vault.md는 vault 자체 운영 매뉴얼이라 sync 시 무한 self-reference.
    # 일부러 매핑에서 제외 — vault 안에서 따로 관리.
}

FRONTMATTER_TEMPLATES = {
    "knowledge": """---
type: knowledge
domain: development
category: claude-code
last-reviewed: {today}
synced-from: claude-code-base-setting/docs/{source}
tags: [knowledge/development/claude-code]
---

""",
    "manual": """---
type: manual
last-reviewed: {today}
synced-from: claude-code-base-setting/docs/{source}
tags: [manual]
---

""",
    "concept": """---
type: concept
last-reviewed: {today}
synced-from: claude-code-base-setting/docs/{source}
tags: [concept]
---

""",
}


@dataclass
class Plan:
    source: Path
    dest: Path
    doc_type: str
    action: str  # "create" | "update" | "skip"


def strip_frontmatter(text: str) -> str:
    """기존 frontmatter 제거하고 본문만 반환."""
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5 :]


def hash_content(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def vault_content_hash(path: Path) -> str | None:
    """vault 파일에서 frontmatter 빼고 hash."""
    if not path.exists():
        return None
    raw = path.read_text(encoding="utf-8")
    body = strip_frontmatter(raw)
    return hash_content(body)


def build_plan() -> list[Plan]:
    today = date.today().isoformat()
    plans: list[Plan] = []
    for src_rel, (dest_rel, doc_type) in MAPPINGS.items():
        src = DOCS_DIR / src_rel
        dest = VAULT_ROOT / dest_rel
        if not src.exists():
            print(f"⚠️  source missing: {src_rel}", file=sys.stderr)
            continue
        new_body = strip_frontmatter(src.read_text(encoding="utf-8"))
        new_hash = hash_content(new_body)
        old_hash = vault_content_hash(dest)
        if old_hash is None:
            action = "create"
        elif old_hash != new_hash:
            action = "update"
        else:
            action = "skip"
        plans.append(Plan(src, dest, doc_type, action))
    return plans


def render(plan: Plan) -> str:
    today = date.today().isoformat()
    body = strip_frontmatter(plan.source.read_text(encoding="utf-8"))
    source_rel = plan.source.relative_to(DOCS_DIR).as_posix()
    fm = FRONTMATTER_TEMPLATES[plan.doc_type].format(today=today, source=source_rel)
    # 본문 처음의 H1이 있으면 그대로 두기. 없으면 파일명에서.
    if not body.lstrip().startswith("# "):
        title = plan.dest.stem
        body = f"# {title}\n\n{body.lstrip()}"
    return fm + body.lstrip()


def apply(plan: Plan) -> None:
    plan.dest.parent.mkdir(parents=True, exist_ok=True)
    plan.dest.write_text(render(plan), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="실제로 복사 (기본은 dry-run)",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="skip된 것도 표시",
    )
    args = parser.parse_args()

    if not VAULT_ROOT.exists():
        print(f"❌  vault not found: {VAULT_ROOT}", file=sys.stderr)
        print("    iCloud Obsidian 컨테이너 확인 필요", file=sys.stderr)
        return 1

    plans = build_plan()
    counts = {"create": 0, "update": 0, "skip": 0}
    for p in plans:
        counts[p.action] += 1
        if p.action == "skip" and not args.verbose:
            continue
        icon = {"create": "🆕", "update": "📝", "skip": "✓"}[p.action]
        rel = p.dest.relative_to(VAULT_ROOT).as_posix()
        print(f"{icon} {p.action:6}  {rel}")
        if args.apply and p.action in ("create", "update"):
            apply(p)

    print()
    print(
        f"summary: {counts['create']} create · {counts['update']} update · "
        f"{counts['skip']} unchanged"
    )
    if not args.apply:
        print("(dry-run — 실제 sync는 --apply)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
