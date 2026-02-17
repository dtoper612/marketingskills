# Contributing

Thanks for your interest in contributing to Marketing Skills! This guide will help you add new skills or improve existing ones.

## Requesting a Skill

You can also suggest new skills by [opening a skill request](https://github.com/coreyhaines31/marketingskills/issues/new?template=skill-request.yml).

## Adding a New Skill

### 1. Create the skill directory

```bash
mkdir -p skills/your-skill-name
```

### 2. Create the SKILL.md file

Every skill needs a `SKILL.md` file with YAML frontmatter:

```yaml
---
name: your-skill-name
description: When to use this skill. Include trigger phrases and keywords that help agents identify relevant tasks.
---

# Your Skill Name

Instructions for the agent go here...
```

For compatibility across Claude Desktop and Claude Cowork, do not add extra frontmatter fields in `SKILL.md`. Use only `name` and `description`.

### 3. Follow the naming conventions

- **Directory name**: lowercase, hyphens only (e.g., `email-sequence`)
- **Name field**: must match directory name exactly
- **Description**: 1-1024 characters, include trigger phrases

### 4. Structure your skill

```
skills/your-skill-name/
├── SKILL.md           # Required - main instructions
├── references/        # Optional - additional documentation
│   └── guide.md
├── scripts/           # Optional - executable code
│   └── helper.py
└── assets/            # Optional - templates, images, data
    └── template.json
```

### 5. Write effective instructions

- Keep `SKILL.md` under 500 lines
- Move detailed reference material to `references/`
- Include step-by-step instructions
- Add examples of inputs and outputs
- Cover common edge cases

### Validate frontmatter before opening a PR

Run:

```bash
python scripts/validate_frontmatter.py
```

This enforces Claude Desktop/Cowork-compatible frontmatter (`name` + `description` only).

### Validate plugin marketplace manifest

Run:

```bash
python scripts/validate_marketplace.py
```

This ensures `.claude-plugin/marketplace.json` stays in sync with `skills/` and references only existing skill directories.

### Track versions outside frontmatter

To keep Claude Desktop/Cowork compatibility, do **not** store version in `SKILL.md` frontmatter.

Use this workflow instead:

1. Update `VERSIONS.md` for any skill change (`Version` + `Last Updated`).
2. Use conventional commits so Git history is searchable by skill name.
3. Optionally create a Git tag for releases (e.g. `skills-v1.1.0`).

Validate the version table:

```bash
python scripts/validate_versions.py
```

## Improving Existing Skills

1. Read the existing skill thoroughly
2. Test your changes locally
3. Keep changes focused and minimal
4. Keep frontmatter limited to `name` and `description` (no version metadata)

## Submitting Your Contribution

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-skill-name`)
3. Make your changes
4. Test locally with an AI agent
5. Submit a pull request using the appropriate template:
   - [New Skill](?template=new-skill.md)
   - [Skill Update](?template=skill-update.md)
   - [Documentation](?template=documentation.md)

## Skill Quality Checklist

- [ ] If you changed the plugin manifest, run `python scripts/validate_marketplace.py`

- [ ] `name` matches directory name
- [ ] `description` clearly explains when to use the skill
- [ ] Instructions are clear and actionable
- [ ] No sensitive data or credentials
- [ ] Follows existing skill patterns in the repo

## Questions?

Open an issue if you have questions or need help with your contribution.
