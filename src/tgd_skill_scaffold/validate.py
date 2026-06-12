"""Validation logic for tGD skill directory structure."""
import os
import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ValidationResult:
    """Result of validating a skill directory."""
    valid: bool = True
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)


def parse_frontmatter(content):
    """Parse YAML-like frontmatter from SKILL.md content.

    Returns a dict of frontmatter fields, or None if parsing fails.
    """
    # Match content between --- markers at start of file
    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return None

    yaml_text = match.group(1)
    fields = {}
    for line in yaml_text.strip().split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            # Strip quotes from value
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            elif value.startswith("'") and value.endswith("'"):
                value = value[1:-1]
            # Handle list values like [linux, macos, windows]
            if value.startswith("[") and value.endswith("]"):
                value = [v.strip() for v in value[1:-1].split(",") if v.strip()]
            fields[key] = value

    return fields


def validate_skill_dir(path):
    """Validate that a path is a properly structured tGD skill directory.

    Returns a ValidationResult.
    """
    result = ValidationResult()
    skill_path = Path(path)

    if not skill_path.is_dir():
        result.valid = False
        result.errors.append(f"Not a directory: {path}")
        return result

    # Check SKILL.md exists
    skill_md = skill_path / "SKILL.md"
    if not skill_md.is_file():
        result.valid = False
        result.errors.append("Missing required file: SKILL.md")
        return result

    # Parse frontmatter
    content = skill_md.read_text()
    frontmatter = parse_frontmatter(content)

    if frontmatter is None:
        result.valid = False
        result.errors.append("SKILL.md is missing valid YAML frontmatter (enclosed in ---)")
        return result

    # Check required fields
    if "name" not in frontmatter or not frontmatter["name"]:
        result.valid = False
        result.errors.append("SKILL.md frontmatter missing required field: name")

    if "description" not in frontmatter or not frontmatter["description"]:
        result.valid = False
        result.errors.append("SKILL.md frontmatter missing required field: description")

    # Check scripts directory
    scripts_dir = skill_path / "scripts"
    if scripts_dir.is_dir():
        for script_file in scripts_dir.iterdir():
            if script_file.is_file() and not script_file.name.startswith("."):
                # Check if executable
                is_exec = os.access(str(script_file), os.X_OK)
                if not is_exec:
                    result.warnings.append(
                        f"Script is not executable: scripts/{script_file.name}"
                    )

    return result
