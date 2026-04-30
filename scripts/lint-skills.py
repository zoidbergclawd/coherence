#!/usr/bin/env python3
"""Lint SKILL.md files: verify frontmatter and required sections.

Exits 0 if every skill passes, 1 otherwise. Run from repo root or anywhere;
the script locates the repo by its own path.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "When to use this skill",
    "Core principle",
    "Procedure",
    "Required output format",
    "Stop conditions / escalation triggers",
    "Short examples",
]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HEADER_RE = re.compile(r"^##\s+(.+?)\s*$", flags=re.MULTILINE)


def lint_skill(skill_md: Path) -> list[str]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()

    if not lines or lines[0].strip() != "---":
        errors.append("missing opening '---' on first line of frontmatter")
        return errors
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append("missing closing '---' for frontmatter")
        return errors

    fm: dict[str, str] = {}
    for raw in lines[1:end]:
        if ":" in raw:
            key, _, value = raw.partition(":")
            fm[key.strip()] = value.strip()

    name = fm.get("name", "")
    description = fm.get("description", "")

    if not name:
        errors.append("frontmatter missing 'name'")
    if not description:
        errors.append("frontmatter missing 'description'")

    dirname = skill_md.parent.name
    if name and name != dirname:
        errors.append(f"name '{name}' does not match directory '{dirname}'")
    if name and not NAME_RE.match(name):
        errors.append(
            f"name '{name}' must be lowercase letters, numbers, and hyphens only"
        )

    if description and not description.lower().startswith("use when"):
        errors.append("description should start with 'Use when'")

    body = "\n".join(lines[end + 1 :])
    headers = HEADER_RE.findall(body)
    for required in REQUIRED_SECTIONS:
        if required not in headers:
            errors.append(f"missing required section: '## {required}'")

    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        print(f"error: {skills_dir} does not exist", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_dirs:
        print(f"error: no skills found in {skills_dir}", file=sys.stderr)
        return 1

    failed = 0
    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            print(f"FAIL {skill_dir.name}: missing SKILL.md")
            failed += 1
            continue
        errors = lint_skill(skill_md)
        if errors:
            print(f"FAIL {skill_dir.name}")
            for err in errors:
                print(f"  - {err}")
            failed += 1
        else:
            print(f"OK   {skill_dir.name}")

    print()
    if failed:
        print(f"{failed} skill(s) failed lint")
        return 1
    print(f"All {len(skill_dirs)} skills passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
