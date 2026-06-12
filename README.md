# tgd-skill-scaffold 🚀

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Scaffold new tGD skills with proper structure and templates — in one command.**

`tgd-skill-scaffold` generates standards-compliant tGD skill directories so you can stop copying boilerplate and start building.

## Quick Start

```bash
# Install
pip install tgd-skill-scaffold

# Create a basic skill
tgd-skill-scaffold init my-awesome-skill

# Preview before writing
tgd-skill-scaffold init my-skill --dry-run

# Use the advanced template (with scripts/, references/, templates/)
tgd-skill-scaffold init my-skill --template advanced

# Specify a different output directory
tgd-skill-scaffold init my-skill --path ~/my-skills/

# Add a description
tgd-skill-scaffold init my-skill -d "Validates user input against custom rules"

# Validate an existing skill directory
tgd-skill-scaffold validate ./my-awesome-skill/
```

## Commands

| Command | Description |
|---------|-------------|
| `init <name>` | Generate a new tGD skill scaffold |
| `list-templates` | Show available template presets |
| `validate <path>` | Check a skill directory is tGD-compliant |

## Template Presets

### `basic` (default)
```
{name}/
├── SKILL.md        # Skill definition with YAML frontmatter
└── README.md       # Quick install guide
```

### `advanced`
```
{name}/
├── SKILL.md        # Full skill definition
├── README.md       # Detailed documentation
├── scripts/        # Runnable helper scripts (executable stubs)
├── references/     # Reference materials
└── templates/      # Code generation templates
```

## Validation

Check any directory for tGD compliance:

```bash
$ tgd-skill-scaffold validate ./my-skill/
✅ Skill structure looks good!
```

Validation checks:
- SKILL.md exists with valid YAML frontmatter
- Required fields present: `name`, `description`
- Scripts directory (if present) has executable permissions

## Example Workflow

```bash
# 1. Scaffold
tgd-skill-scaffold init tgd-file-watcher -t advanced -d "Watch files and trigger events"

# 2. Edit the generated files
cd tgd-file-watcher
vim SKILL.md    # Fill in the details

# 3. Validate
tgd-skill-scaffold validate .
✅ Skill structure looks good!

# 4. Install
cp -r tgd-file-watcher ~/.claude/skills/
```

## Development

```bash
git clone https://github.com/openclawyhwang-hub/tgd-skill-scaffold
cd tgd-skill-scaffold
pip install -e ".[dev]"
pytest -v
```

## License

MIT
