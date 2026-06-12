# SPEC: tgd-skill-scaffold

## Tech Stack
- **Language**: Python 3.10+
- **CLI Framework**: Click
- **Testing**: pytest with coverage
- **Linting**: ruff (built-in CI)
- **Packaging**: pip-installable via `pyproject.toml`

## Architecture

```
tgd-skill-scaffold/
├── src/
│   └── tgd_skill_scaffold/
│       ├── __init__.py          # Package init, version
│       ├── __main__.py          # python -m entry point
│       ├── cli.py               # Click CLI definitions
│       ├── scaffold.py          # Scaffold generation logic
│       └── templates/           # Jinja2-like string templates
│           ├── basic/           # Basic skill template
│           └── advanced/        # Advanced skill with scripts + refs
├── tests/
│   ├── test_cli.py              # CLI command tests
│   ├── test_scaffold.py         # Scaffold generation tests
│   └── test_validate.py         # Validation tests
├── pyproject.toml               # Build config
└── README.md
```

## CLI Commands

### `tgd-skill-scaffold init <name> [--template basic|advanced] [--path DIR] [--dry-run]`
Generate a new tGD skill scaffold.

**Arguments:**
- `name`: Skill name in kebab-case (required)
- `--template`, `-t`: Template preset (default: basic)
- `--path`, `-p`: Output directory (default: current directory)
- `--dry-run`, `-n`: Preview only, don't write files
- `--description`, `-d`: Short description for SKILL.md

### `tgd-skill-scaffold list-templates`
List available template presets with descriptions.

### `tgd-skill-scaffold validate <path>`
Validate a skill directory is tGD-compliant.

**Checks:**
- SKILL.md exists and has valid YAML frontmatter
- Required frontmatter fields: name, description
- Directory structure matches tGD conventions
- No forbidden files present

## Key Components

### ScaffoldGenerator
- Takes a name, template preset, and options
- Renders templates from embedded string templates (no Jinja2 dependency)
- Writes files with proper permissions
- Supports dry-run mode

### Validator
- Walks a directory and checks against tGD conventions
- Returns structured validation results (pass/warning/error)
- Reports missing required files, invalid YAML, structural issues

### Template Presets

**basic** (default):
```
{name}/
  SKILL.md          — With frontmatter, overview, usage, troubleshooting
  README.md          — Brief description + install instructions
```

**advanced**:
```
{name}/
  SKILL.md          — Full template with all sections
  README.md          — Detailed documentation
  scripts/           — With --help stub
  references/        — Empty, with .gitkeep
  templates/         — Empty, with .gitkeep
```

## Testing Strategy
- **Unit tests**: Test scaffold generation in temp directories, validate output structure
- **CLI tests**: Test each command's argument parsing, output, and error handling
- **Validation tests**: Test valid and invalid skill directories
- **Coverage target**: ≥ 85%

---

## Sign-off
- [ ] **DEV**: TBD
- [ ] **QA**: TBD
