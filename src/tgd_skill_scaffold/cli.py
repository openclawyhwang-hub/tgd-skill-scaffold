"""CLI definitions for tgd-skill-scaffold."""
import click

from tgd_skill_scaffold.scaffold import ScaffoldGenerator
from tgd_skill_scaffold.validate import validate_skill_dir

TEMPLATES = {
    "basic": "Minimal skill with SKILL.md and README.md",
    "advanced": "Full skill with scripts/, references/, and templates/ directories",
}


@click.group()
def cli():
    """Scaffold new tGD skills with proper structure and templates."""


@cli.command()
@click.argument("name")
@click.option("--template", "-t", default="basic", show_default=True,
              type=click.Choice(list(TEMPLATES.keys())),
              help="Template preset to use")
@click.option("--path", "-p", default=".", type=click.Path(),
              help="Output directory")
@click.option("--dry-run", "-n", is_flag=True, default=False,
              help="Preview without writing files")
@click.option("--description", "-d", default="", help="Short description for SKILL.md")
def init(name, template, path, dry_run, description):
    """Generate a new tGD skill scaffold.

    NAME is the skill name in kebab-case (e.g., 'my-awesome-skill').
    """
    generator = ScaffoldGenerator(
        name=name,
        template=template,
        output_dir=path,
        description=description,
        dry_run=dry_run,
    )

    click.echo(f"✨ Initializing skill '{name}' with '{template}' template...")
    files_created = generator.run()

    if dry_run:
        click.echo(f"\n📋 Would create {len(files_created)} file(s) in {path}/{name}/")
        for f in files_created:
            click.echo(f"   📄 {f}")
    else:
        click.echo(f"\n✅ Created {len(files_created)} file(s) in {path}/{name}/")
        for f in files_created:
            click.echo(f"   📄 {f}")


@cli.command()
def list_templates():
    """List available template presets."""
    click.echo("Available templates:")
    click.echo("")
    for name, desc in TEMPLATES.items():
        click.echo(f"  📦 {name:12s}  {desc}")


@cli.command()
@click.argument("path", type=click.Path(exists=True))
def validate(path):
    """Validate a skill directory is tGD-compliant."""
    result = validate_skill_dir(path)

    if result.errors:
        click.echo(f"❌ Validation failed ({len(result.errors)} error(s)):")
        for err in result.errors:
            click.echo(f"   ✗ {err}")

    if result.warnings:
        click.echo(f"\n⚠️  {len(result.warnings)} warning(s):")
        for w in result.warnings:
            click.echo(f"   ⚠ {w}")

    if result.valid:
        click.echo("✅ Skill structure looks good!")

    if not result.valid:
        raise click.ClickException("Validation failed")


def main():
    cli()
