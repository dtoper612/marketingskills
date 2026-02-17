#!/usr/bin/env python3
"""Validate .claude-plugin/marketplace.json against repository structure."""
from __future__ import annotations

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / ".claude-plugin" / "marketplace.json"
SKILLS_DIR = ROOT / "skills"


def fail(msg: str) -> int:
    print(f"Marketplace validation failed: {msg}")
    return 1


def main() -> int:
    if not MANIFEST.exists():
        return fail("missing .claude-plugin/marketplace.json")

    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return fail(f"invalid JSON ({exc})")

    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        return fail("plugins must be a non-empty array")

    skill_dirs = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_dirs:
        return fail("no skills found in skills/*/SKILL.md")

    manifest_skills_all: list[str] = []

    for plugin in plugins:
        name = plugin.get("name", "<unknown>")
        skills = plugin.get("skills")
        if not isinstance(skills, list) or not skills:
            return fail(f"plugin {name!r} must include a non-empty skills array")

        normalized: list[str] = []
        for path in skills:
            if not isinstance(path, str):
                return fail(f"plugin {name!r} has non-string skill entry: {path!r}")
            p = path.removeprefix("./")
            normalized.append(p)

            skill_md = ROOT / p / "SKILL.md"
            if not skill_md.exists():
                return fail(f"plugin {name!r} references missing skill: {path}")

        if len(normalized) != len(set(normalized)):
            return fail(f"plugin {name!r} has duplicate skill paths")

        manifest_skills_all.extend(normalized)

    manifest_skill_names = sorted(Path(p).name for p in manifest_skills_all)
    missing = sorted(set(skill_dirs) - set(manifest_skill_names))
    extra = sorted(set(manifest_skill_names) - set(skill_dirs))

    if missing:
        return fail(f"skills missing from manifest: {', '.join(missing)}")
    if extra:
        return fail(f"extra skills in manifest: {', '.join(extra)}")
    if manifest_skill_names != sorted(manifest_skill_names):
        return fail("manifest skill list is not alphabetically sorted")

    print(f"Marketplace validation passed for {len(skill_dirs)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
