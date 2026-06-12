# TASKS: tgd-skill-scaffold

## Task Breakdown (dependency order)

### Task 1: Project scaffolding & pyproject.toml
- **Files**: `pyproject.toml`, `.gitignore`
- **What**: Create Python project with Click dependency, ruff config, pytest setup
- **Verify**: `pip install -e .` works, `tgd-skill-scaffold --help` shows output

### Task 2: CLI entry point & command stubs
- **Files**: `src/tgd_skill_scaffold/__init__.py`, `__main__.py`, `cli.py`
- **What**: Click CLI with 3 commands (init, list-templates, validate), --help output
- **Verify**: `tgd-skill-scaffold --help` shows all 3 commands

### Task 3: Template preset system
- **Files**: `src/tgd_skill_scaffold/templates/` (embedded strings in Python)
- **What**: basic and advanced template definitions as Python string templates
- **Verify**: Templates render correctly with substituted {name}, {description}

### Task 4: Scaffold generation (init command)
- **Files**: `src/tgd_skill_scaffold/scaffold.py`
- **What**: Write files, create directories, set permissions, dry-run mode
- **Verify**: `init my-skill --dry-run` shows what would be created without writing

### Task 5: Validation (validate command)
- **Files**: `src/tgd_skill_scaffold/validate.py`
- **What**: Check SKILL.md exists, YAML frontmatter valid, required fields present, directory structure OK
- **Verify**: `validate` on a valid scaffold passes; on empty dir fails

### Task 6: Integration test suite
- **Files**: `tests/test_cli.py`, `tests/test_scaffold.py`, `tests/test_validate.py`
- **What**: pytest tests covering all commands, edge cases, error handling
- **Verify**: `pytest -v` shows all tests passing

### Task 7: README & docs
- **Files**: `README.md`
- **What**: Full documentation with examples, installation, API reference
- **Verify**: README renders correctly as markdown
