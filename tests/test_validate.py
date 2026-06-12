"""Tests for validation logic."""
import tempfile
from pathlib import Path

from tgd_skill_scaffold.validate import validate_skill_dir


def test_validate_valid_skill():
    """A properly structured skill should pass validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "valid-skill"
        skill_dir.mkdir()

        (skill_dir / "SKILL.md").write_text("""\
---
name: valid-skill
description: A valid skill
---
""")
        (skill_dir / "README.md").write_text("# valid-skill")

        result = validate_skill_dir(str(skill_dir))
        assert result.valid is True
        assert len(result.errors) == 0


def test_validate_missing_skill_md():
    """Missing SKILL.md should fail validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = validate_skill_dir(tmpdir)
        assert result.valid is False
        assert any("SKILL.md" in e for e in result.errors)


def test_validate_invalid_yaml():
    """Invalid YAML frontmatter should fail validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "bad-skill"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text("""\
---
name: "unclosed yaml
---
Content
""")
        result = validate_skill_dir(str(skill_dir))
        assert result.valid is False


def test_validate_missing_name():
    """SKILL.md without name field should fail validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "no-name"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text("""\
---
description: No name here
---
""")
        result = validate_skill_dir(str(skill_dir))
        assert result.valid is False
        assert any("name" in e.lower() for e in result.errors)


def test_validate_missing_description():
    """SKILL.md without description field should fail validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_dir = Path(tmpdir) / "no-desc"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text("""\
---
name: no-desc
---
""")
        result = validate_skill_dir(str(skill_dir))
        assert result.valid is False
        assert any("description" in e.lower() for e in result.errors)


def test_validate_scripts_executable(tmp_path):
    """Scripts without executable permission should warn."""
    skill_dir = tmp_path / "test-skill"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text("""\
---
name: test-skill
description: A skill
---
""")
    (skill_dir / "README.md").write_text("# test-skill")

    script_dir = skill_dir / "scripts"
    script_dir.mkdir()
    script_file = script_dir / "help.sh"
    script_file.write_text("#!/bin/bash\necho hi")
    # Not setting executable

    result = validate_skill_dir(str(skill_dir))
    assert result.valid is True  # warnings don't fail validation
    assert len(result.warnings) > 0
