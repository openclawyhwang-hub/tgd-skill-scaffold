"""Template rendering and scaffold generation for tGD skills."""
from pathlib import Path

# Template definitions as multi-line strings
TEMPLATES = {
    "basic": {
        "SKILL.md": """\
---
name: {name}
description: {description}
version: 0.1.0
author: Your Name
license: MIT
platforms: [linux, macos, windows]
---

# {name}

{description}

## Overview

TODO: Describe what this skill does and when to use it.

## Usage

TODO: Document how to invoke this skill.

## Troubleshooting

TODO: Common issues and solutions.
""",
        "README.md": """\
# {name}

{description}

## Installation

Copy this skill to your agent's skills directory:

```bash
cp -r {name} ~/.claude/skills/
```
""",
    },
    "advanced": {
        "SKILL.md": """\
---
name: {name}
description: {description}
version: 0.1.0
author: Your Name
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: []
    related_skills: []
---

# {name}

{description}

## Overview

TODO: Describe what this skill does and when to use it.

## When to Use

TODO: List trigger conditions.

## Workflow

1. TODO: Step one
2. TODO: Step two
3. TODO: Step three

## Usage

```bash
bash /path/to/scripts/script.sh [args]
```

## Output

TODO: Describe expected output.

## Troubleshooting

TODO: Common issues and solutions.
""",
        "README.md": """\
# {name}

{description}

## Installation

```bash
cp -r {name} ~/.claude/skills/
```

## Contents

- `SKILL.md` — Skill definition and usage
- `scripts/` — Runnable helper scripts
- `references/` — Reference materials
- `templates/` — Templates for code generation

## Requirements

TODO: List any dependencies.
""",
        "scripts/help.sh": """\
#!/bin/bash
# {name} - {description}
# Usage: bash scripts/help.sh

set -e

echo "{name} - {description}"
echo ""
echo "Usage:"
echo "  bash scripts/help.sh    Show this help message"
""",
    },
}


def render_template(template_name, name, description):
    """Render a template preset with the given name and description.

    Returns a dict of {relative_path: content}.
    """
    if template_name not in TEMPLATES:
        raise ValueError(f"Unknown template: {template_name}")

    rendered = {}
    for path, content in TEMPLATES[template_name].items():
        rendered[path] = content.format(name=name, description=description)

    return rendered


class ScaffoldGenerator:
    """Generates a tGD skill scaffold directory."""

    def __init__(self, name, template="basic", output_dir=".", description="", dry_run=False):
        self.name = name
        self.template = template
        self.output_dir = Path(output_dir)
        self.description = description
        self.dry_run = dry_run

    def run(self):
        """Generate the scaffold. Returns a list of relative paths created."""
        rendered = render_template(self.template, self.name, self.description)
        skill_dir = self.output_dir / self.name
        created = []

        if not self.dry_run:
            skill_dir.mkdir(parents=True, exist_ok=True)

        for rel_path, content in rendered.items():
            full_path = skill_dir / rel_path

            if not self.dry_run:
                # Create parent directory
                full_path.parent.mkdir(parents=True, exist_ok=True)

                # Check if it's a directory marker (ends with /)
                if rel_path.endswith("/"):
                    full_path.mkdir(parents=True, exist_ok=True)
                else:
                    full_path.write_text(content)

                    # Make scripts executable
                    if rel_path.startswith("scripts/"):
                        full_path.chmod(0o755)
            else:
                print(f"  [dry-run] Would create: {rel_path}")

            created.append(rel_path)

        # Create empty directories for advanced template
        if not self.dry_run and self.template == "advanced":
            for subdir in ["references", "templates"]:
                subdir_path = skill_dir / subdir
                subdir_path.mkdir(parents=True, exist_ok=True)
                (subdir_path / ".gitkeep").write_text("")
                created.append(f"{subdir}/.gitkeep")

        return created
