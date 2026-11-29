#!/usr/bin/env python3
"""Portable self-check for the Parallel Agent Operations package."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "docs/00-overview.md",
    "docs/01-principles.md",
    "docs/02-roles-and-concurrency.md",
    "docs/03-conversation-protocol.md",
    "docs/04-planning-and-adversarial-review.md",
    "docs/05-skills-and-context.md",
    "docs/06-isolation-and-integration.md",
    "docs/07-evidence-and-observability.md",
    "docs/08-security-and-secrets.md",
    "docs/09-failure-modes.md",
    "docs/10-adoption-guide.md",
    "templates/conversation-brief.md",
    "templates/plan.md",
    "templates/worker-report.md",
    "templates/integration-report.md",
    "templates/registry.json",
    "templates/skill/SKILL.md",
    "checklists/orchestrator.md",
    "checklists/worker.md",
    "checklists/integration.md",
    "skills/parallel-orchestrator/SKILL.md",
    "skills/integration-gate/SKILL.md",
]

SECRET_PATTERNS = [
    r"gh[pousr]_[A-Za-z0-9_]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"sk-[A-Za-z0-9]{20,}",
    r"AKIA[0-9A-Z]{16}",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?i)authorization:\s*bearer\s+[A-Za-z0-9._-]{20,}",
]

PROJECT_TOKENS = [
    "Mo7heet",
    "first-light",
    "mcp-search-admin",
    "mcp-search-web",
    "mcp-ui-kit",
    "10-portfolio-mcp-hub",
    "SERPER_API_KEYS",
]

ABSOLUTE_PATH_PATTERNS = [
    r"/workspace/",
    r"/home/[A-Za-z0-9_.-]+/",
    r"[A-Za-z]:\\\\",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SKILL_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def markdown_files() -> list[Path]:
    return sorted(
        p
        for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and "node_modules" not in p.parts
    )


def check_required(errors: list[str]) -> None:
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")


def check_links(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (path.parent / target).resolve()
            if ROOT not in resolved.parents and resolved != ROOT:
                errors.append(f"{path.relative_to(ROOT)}: link escapes repo: {target}")
            elif not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link: {target}")


def check_text(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for pattern in SECRET_PATTERNS:
            if re.search(pattern, text):
                errors.append(f"{rel}: secret-shaped string matched {pattern}")
        for token in PROJECT_TOKENS:
            if token.lower() in text.lower():
                errors.append(f"{rel}: project-specific token: {token}")
        for pattern in ABSOLUTE_PATH_PATTERNS:
            if re.search(pattern, text):
                errors.append(f"{rel}: absolute path matched {pattern}")


def check_skills(errors: list[str]) -> None:
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        match = SKILL_FRONTMATTER.match(text)
        if not match:
            errors.append(f"{skill.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        front = match.group(1)
        name = re.search(r"(?m)^name:\s*(.+)$", front)
        version = re.search(r"(?m)^version:\s*(.+)$", front)
        if not name or name.group(1).strip() != skill.parent.name:
            errors.append(f"{skill.relative_to(ROOT)}: name must match folder")
        if not version:
            errors.append(f"{skill.relative_to(ROOT)}: missing version")
        if not (skill.parent / "CHANGELOG.md").exists():
            errors.append(f"{skill.relative_to(ROOT)}: missing CHANGELOG.md")


def main() -> int:
    errors: list[str] = []
    check_required(errors)
    check_links(errors)
    check_text(errors)
    check_skills(errors)
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS — {len(markdown_files())} markdown files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
