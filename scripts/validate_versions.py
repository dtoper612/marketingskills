#!/usr/bin/env python3
"""Validate VERSIONS.md coverage and formatting for skills."""
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = ROOT / "VERSIONS.md"
SKILLS_DIR = ROOT / "skills"

ROW_RE = re.compile(r"^\|\s*([a-z0-9-]+)\s*\|\s*([0-9]+\.[0-9]+\.[0-9]+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*$")


def parse_versions_table(text: str):
    rows = {}
    in_table = False
    for line in text.splitlines():
        if line.strip().startswith("| Skill | Version | Last Updated |"):
            in_table = True
            continue
        if not in_table:
            continue
        if line.strip().startswith("|-------"):
            continue
        if not line.strip().startswith("|"):
            if rows:
                break
            continue

        m = ROW_RE.match(line)
        if not m:
            raise ValueError(f"Invalid table row format: {line}")

        skill, version, date = m.groups()
        if skill in rows:
            raise ValueError(f"Duplicate skill in VERSIONS.md: {skill}")
        rows[skill] = {"version": version, "date": date}

    if not rows:
        raise ValueError("Could not find version table rows in VERSIONS.md")

    return rows


def main() -> int:
    if not VERSIONS.exists():
        print("VERSIONS.md not found")
        return 1

    skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    if not skills:
        print("No skills found in skills/*/SKILL.md")
        return 1

    try:
        rows = parse_versions_table(VERSIONS.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"Versions validation failed: {exc}")
        return 1

    row_skills = sorted(rows.keys())
    missing = sorted(set(skills) - set(row_skills))
    extra = sorted(set(row_skills) - set(skills))

    errors = []
    if missing:
        errors.append(f"Missing in VERSIONS.md: {', '.join(missing)}")
    if extra:
        errors.append(f"Extra entries in VERSIONS.md: {', '.join(extra)}")
    if row_skills != sorted(row_skills):
        errors.append("Skill rows in VERSIONS.md are not alphabetically sorted")

    if errors:
        print("Versions validation failed:\n")
        for err in errors:
            print(f"- {err}")
        return 1

    print(f"Versions validation passed for {len(skills)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
