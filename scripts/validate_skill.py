#!/usr/bin/env python3
"""Zero-dependency validator for the chat-wingman Agent Skill repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_MD = ROOT / "SKILL.md"
README_MD = ROOT / "README.md"
REFERENCES_DIR = ROOT / "references"
SCRIPTS_DIR = ROOT / "scripts"


def parse_frontmatter(text: str) -> dict[str, str]:
    cleaned = text.lstrip("\ufeff")
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", cleaned, re.DOTALL)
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
            val = val.strip()
            if val in {">", ">-", "|", "|-"}:
                val = ""
            fields[current_key] = val
        elif current_key and (raw_line.startswith(" ") or raw_line.startswith("\t")):
            part = raw_line.strip()
            fields[current_key] = f"{fields[current_key]} {part}".strip() if fields[current_key] else part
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
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"Invalid skill name in frontmatter: {name!r}")
    if name != ROOT.name:
        errors.append(f"Skill name {name!r} does not match directory name {ROOT.name!r}")
    if len(description) < 40 or len(description) > 1024:
        errors.append(f"Frontmatter description length out of bounds: {len(description)} (expected 40..1024)")

    line_count = len(skill_text.splitlines())
    if line_count > 160:
        errors.append(f"SKILL.md is too long ({line_count} lines; keep <= 160 for lightweight loading)")

    ref_pattern = r"references/(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_.-]+\.md"
    referenced_docs = sorted(set(re.findall(ref_pattern, skill_text)))
    if not referenced_docs:
        errors.append("SKILL.md does not reference any files under references/")

    for rel_path in referenced_docs:
        target = ROOT / rel_path
        if not target.exists():
            errors.append(f"Referenced doc missing: {rel_path}")
        elif target.stat().st_size < 200:
            errors.append(f"Referenced doc looks unexpectedly short: {rel_path}")

    if REFERENCES_DIR.exists():
        actual_refs = {p.relative_to(ROOT).as_posix() for p in REFERENCES_DIR.rglob("*.md")}
        unreferenced = sorted(actual_refs - set(referenced_docs))
        if unreferenced:
            errors.append(f"Unreferenced files in references/: {', '.join(unreferenced)}")

        for doc_path in sorted(REFERENCES_DIR.rglob("*.md")):
            doc_text = doc_path.read_text(encoding="utf-8")
            for cross_ref in set(re.findall(ref_pattern, doc_text)):
                if not (ROOT / cross_ref).exists():
                    errors.append(f"Broken cross-reference in {doc_path.relative_to(ROOT).as_posix()}: {cross_ref}")

    referenced_scripts = sorted(set(re.findall(r"scripts/[a-zA-Z0-9_.-]+\.py", skill_text)))
    for rel_script in referenced_scripts:
        script_target = ROOT / rel_script
        if not script_target.exists():
            errors.append(f"Referenced script missing: {rel_script}")

    if SCRIPTS_DIR.exists():
        for py_file in sorted(SCRIPTS_DIR.glob("*.py")):
            try:
                compile(py_file.read_text(encoding="utf-8"), str(py_file), "exec")
            except SyntaxError as exc:
                errors.append(f"Syntax error in {py_file.name}: {exc}")

    for required_file in ("README.md", "LICENSE"):
        if not (ROOT / required_file).exists():
            errors.append(f"Missing repository file: {required_file}")

    if README_MD.exists():
        readme_text = README_MD.read_text(encoding="utf-8")
        for m in re.finditer(r"(\d+)(?:%20|\s*)(?:lines|行)", readme_text):
            claimed = int(m.group(1))
            if claimed != line_count:
                errors.append(
                    f"README.md claims SKILL.md has {claimed} lines, actual is {line_count}"
                )

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: skill={name!r}, SKILL.md={line_count} lines, "
        f"references={len(referenced_docs)} files, scripts={len(referenced_scripts)} referenced"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
