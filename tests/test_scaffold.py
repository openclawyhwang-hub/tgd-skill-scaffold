"""Tests for scaffold generation."""
import tempfile
from pathlib import Path

from tgd_skill_scaffold.scaffold import ScaffoldGenerator, render_template


def test_render_template_basic():
    """render_template should substitute {name} and {description}."""
    result = render_template("basic", "my-skill", "A test skill")
    assert "my-skill" in result["SKILL.md"]
    assert "A test skill" in result["SKILL.md"]
    assert "README.md" in result


def test_render_template_advanced():
    """render_template advanced should include scripts/ references/ templates/."""
    result = render_template("advanced", "my-skill", "An advanced skill")
    assert "SKILL.md" in result
    assert "README.md" in result
    assert "scripts" in str(result) or "scripts/" in str(result)


def test_render_template_invalid():
    """render_template should raise ValueError for unknown template."""
    import pytest
    with pytest.raises(ValueError, match="Unknown template"):
        render_template("nonexistent", "x", "")


def test_scaffold_generator_creates_files():
    """ScaffoldGenerator should create the expected directory structure."""
    with tempfile.TemporaryDirectory() as tmpdir:
        gen = ScaffoldGenerator(
            name="test-skill",
            template="basic",
            output_dir=tmpdir,
            description="A test skill",
        )
        gen.run()

        skill_dir = Path(tmpdir) / "test-skill"
        assert skill_dir.is_dir()
        assert (skill_dir / "SKILL.md").is_file()
        assert (skill_dir / "README.md").is_file()


def test_scaffold_generator_dry_run():
    """ScaffoldGenerator dry-run should not create any files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        gen = ScaffoldGenerator(
            name="test-skill",
            template="basic",
            output_dir=tmpdir,
            description="A test skill",
            dry_run=True,
        )
        gen.run()

        skill_dir = Path(tmpdir) / "test-skill"
        assert not skill_dir.exists()


def test_scaffold_generator_advanced():
    """Advanced template should create scripts/, references/, templates/ dirs."""
    with tempfile.TemporaryDirectory() as tmpdir:
        gen = ScaffoldGenerator(
            name="advanced-skill",
            template="advanced",
            output_dir=tmpdir,
            description="An advanced skill",
        )
        gen.run()

        skill_dir = Path(tmpdir) / "advanced-skill"
        assert (skill_dir / "scripts").is_dir()
        assert (skill_dir / "references").is_dir()
        assert (skill_dir / "templates").is_dir()
