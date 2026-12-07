#!/usr/bin/env python3
"""Zero-dependency validator for the chat-wingman Agent Skill repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_MD = ROOT / "SKILL.md"
REFERENCES_DIR = ROOT / "references"


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md is missing valid YAML frontmatter (--- ... ---)")
    block = match.group(1)
    fields: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in block.splitlines():
        if not raw_line.strip():
            continue
        if re.match(r"^[a-zA-Z0-9_-]+\s*:", raw_line):
            key, _, val = raw_line.partition(":")
            current_key = key.strip()
            fields[current_key] = val.strip()
        elif current_key and (raw_line.startswith("  ") or raw_line.startswith("\t")):
            fields[current_key] = (fields[current_key] + " " + raw_line.strip()).strip()
    return fields


def main() -> int:
    errors: list[str] = []

    if not SKILL_MD.exists():
        print("FAIL: SKILL.md not found", file=sys.stderr)
        return 1

    skill_text = SKILL_MD.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(skill_text)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    name = fm.get("name", "")
    description = fm.get("description", "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,63}", name):
        errors.append(f"Invalid skill name in frontmatter: {name!r}")
    if len(description) < 40:
        errors.append("Frontmatter description is too short (< 40 chars)")

    line_count = len(skill_text.splitlines())
    if line_count > 160:
        errors.append(f"SKILL.md is too long ({line_count} lines; keep <= 160 for lightweight loading)")

    referenced = sorted(set(re.findall(r"references/[a-zA-Z0-9_.-]+\.md", skill_text)))
    if not referenced:
        errors.append("SKILL.md does not reference any files under references/")

    for rel_path in referenced:
        target = ROOT / rel_path
        if not target.exists():
            errors.append(f"Referenced file missing: {rel_path}")
        elif target.stat().st_size < 200:
            errors.append(f"Referenced file looks unexpectedly short: {rel_path}")

    if REFERENCES_DIR.exists():
        actual_refs = {f"references/{p.name}" for p in REFERENCES_DIR.glob("*.md")}
        unreferenced = sorted(actual_refs - set(referenced))
        if unreferenced:
            errors.append(f"Unreferenced files in references/: {', '.join(unreferenced)}")

    for required_file in ("README.md", "LICENSE"):
        if not (ROOT / required_file).exists():
            errors.append(f"Missing repository file: {required_file}")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: skill={name!r}, SKILL.md={line_count} lines, "
        f"references={len(referenced)} files"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
