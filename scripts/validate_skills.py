#!/usr/bin/env python3
"""Validate all skills in skills/ for required frontmatter and skills.json sync."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANIFEST_PATH = ROOT / "skills.json"


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return {}
    block = match.group(1)
    data: dict[str, str] = {}
    current_key: str | None = None
    lines = block.splitlines()
    for line in lines:
        if re.match(r"^[a-zA-Z0-9_-]+:\s*", line):
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            data[current_key] = "" if val in (">-", "|", ">", "|-") else val.strip("\"'")
        elif current_key and (line.startswith("  ") or line.startswith("\t")):
            data[current_key] = (data[current_key] + " " + line.strip()).strip()
    return data


def main() -> int:
    errors: list[str] = []

    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1

    if not MANIFEST_PATH.is_file():
        print("ERROR: skills.json not found", file=sys.stderr)
        return 1

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest_entries = {s["name"]: s for s in manifest.get("skills", [])}

    found_names: set[str] = set()
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{skill_dir.name}: missing SKILL.md")
            continue

        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        name = fm.get("name", "")
        desc = fm.get("description", "")

        if not name:
            errors.append(f"{skill_dir.name}/SKILL.md: missing frontmatter 'name'")
        elif name != skill_dir.name:
            errors.append(f"{skill_dir.name}/SKILL.md: frontmatter name '{name}' != folder '{skill_dir.name}'")
        elif not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", name):
            errors.append(f"{skill_dir.name}/SKILL.md: name '{name}' must be lowercase hyphenated")

        if not desc:
            errors.append(f"{skill_dir.name}/SKILL.md: missing frontmatter 'description'")

        found_names.add(skill_dir.name)
        if skill_dir.name not in manifest_entries:
            errors.append(f"{skill_dir.name}: missing from skills.json")

    for name in sorted(manifest_entries):
        if name not in found_names:
            errors.append(f"skills.json: '{name}' has no matching folder in skills/")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Validated {len(found_names)} skill(s) successfully: {', '.join(sorted(found_names))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
