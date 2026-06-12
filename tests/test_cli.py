"""Tests for tgd-skill-scaffold CLI."""
import subprocess
import sys


def test_cli_help():
    """Running --help should show usage info and exit 0."""
    result = subprocess.run(
        [sys.executable, "-m", "tgd_skill_scaffold", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "Usage:" in result.stdout
    assert "init" in result.stdout
    assert "list-templates" in result.stdout
    assert "validate" in result.stdout


def test_cli_init_help():
    """init --help should show init-specific options."""
    result = subprocess.run(
        [sys.executable, "-m", "tgd_skill_scaffold", "init", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "--template" in result.stdout
    assert "--path" in result.stdout
    assert "--dry-run" in result.stdout


def test_cli_validate_help():
    """validate --help should show validate-specific options."""
    result = subprocess.run(
        [sys.executable, "-m", "tgd_skill_scaffold", "validate", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "PATH" in result.stdout


def test_cli_list_templates():
    """list-templates should show available templates."""
    result = subprocess.run(
        [sys.executable, "-m", "tgd_skill_scaffold", "list-templates"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "basic" in result.stdout.lower()
    assert "advanced" in result.stdout.lower()
