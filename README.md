# Skill Library

A structured, versioned library of reusable AI agent skills.

## Repository Structure

```text
skill-library/
├── README.md                        # Catalog & usage guide
├── CHANGELOG.md                     # Version history
├── skills.json                      # Machine-readable skill manifest
├── templates/
│   └── skill-template/
│       └── SKILL.md                 # Starter template for new skills
├── scripts/
│   └── validate_skills.py           # Validates frontmatter & skills.json sync
├── .github/workflows/
│   └── validate.yml                 # CI validation on push & PR
└── skills/
    └── <skill-name>/
        ├── SKILL.md                 # Required instructions + YAML frontmatter
        ├── references/              # Optional detailed docs
        ├── scripts/                 # Optional helper scripts
        └── examples/                # Optional reference examples
```

## Skills Catalog

| Skill | Category | Version | Description |
| :--- | :--- | :--- | :--- |
| [`mcq-website-design`](./skills/mcq-website-design/SKILL.md) | `web-ui` | `1.0` | High-craft MCQ question banks, focus practice modules, CBT exam simulators, and split-pane review interfaces with mobile-safe fixed viewports and light/dark theming. |

## Adding a New Skill
1. Copy `templates/skill-template/` to `skills/<your-skill-name>/`.
2. Update `SKILL.md` with lowercase hyphenated `name`, clear trigger `description`, workflow steps, and verification instructions.
3. Add any optional `references/`, `scripts/`, or `examples/` inside `skills/<your-skill-name>/`.
4. Register the skill in `skills.json` and add a row to the **Skills Catalog** table above.
5. Validate locally before committing:
   ```bash
   python3 scripts/validate_skills.py
   ```

## Installing a Skill
Copy a skill directory from `skills/<skill-name>` into:
- **Global**: `~/.gemini/config/skills/<skill-name>`
- **Project**: `.agents/skills/<skill-name>`
