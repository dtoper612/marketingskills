#!/usr/bin/env python3
"""Validate SKILL.md YAML frontmatter for Claude compatibility."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, "Missing opening frontmatter delimiter (--- on first line)"

    end = text.find("\n---\n", 4)
    if end == -1:
        return None, "Missing closing frontmatter delimiter (---)"

    block = text[4:end]
    data = {}
    for i, line in enumerate(block.splitlines(), start=2):
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            return None, f"Invalid frontmatter line {i}: {line!r}"
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key in data:
            return None, f"Duplicate frontmatter key {key!r}"
        if not value:
            return None, f"Empty value for frontmatter key {key!r}"
        data[key] = value

    return data, None


def unquote(value: str) -> str:
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def validate_file(path: Path):
    errors = []
    text = path.read_text(encoding="utf-8")
    data, err = parse_frontmatter(text)
    if err:
        return [f"{path}: {err}"]

    required = {"name", "description"}
    keys = set(data.keys())

    missing = required - keys
    if missing:
        errors.append(f"{path}: Missing required key(s): {', '.join(sorted(missing))}")

    extra = keys - required
    if extra:
        errors.append(
            f"{path}: Unsupported key(s): {', '.join(sorted(extra))}. Use only name + description for Claude compatibility."
        )

    name = unquote(data.get("name", ""))
    description = unquote(data.get("description", ""))

    expected_name = path.parent.name
    if name and name != expected_name:
        errors.append(f"{path}: name {name!r} does not match directory {expected_name!r}")

    if name and (len(name) > 64 or not NAME_RE.match(name)):
        errors.append(
            f"{path}: name must be 1-64 chars, lowercase letters/numbers/hyphens, no leading/trailing/consecutive hyphens"
        )

    if description and not (1 <= len(description) <= 1024):
        errors.append(f"{path}: description must be 1-1024 characters")

    return errors


def main() -> int:
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        print("No skills found.")
        return 1

    all_errors = []
    for file in skill_files:
        all_errors.extend(validate_file(file))

    if all_errors:
        print("Frontmatter validation failed:\n")
        for err in all_errors:
            print(f"- {err}")
        return 1

    print(f"Frontmatter validation passed for {len(skill_files)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
