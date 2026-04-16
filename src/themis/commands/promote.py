import click
import shutil
from rich.console import Console
from themis.config import INBOX_DIR, PROJECTS_DIR, STACKS
from themis.commands.init_project import scaffold_stack, add_project_files, init_git

console = Console()


def extract_research_notes(claude_md_path) -> str:
    """Extract full content of inbox CLAUDE.md to use as research notes."""
    if not claude_md_path.exists():
        return ""
    return claude_md_path.read_text()


def migrate_decisions(inbox_dir, project_dir):
    """Copy decisions from inbox to project docs/decisions/."""
    src = inbox_dir / "decisions"
    dst = project_dir / "docs" / "decisions"

    if not src.exists():
        return

    for f in src.iterdir():
        if f.name == "000-template.md":
            continue
        dest_file = dst / f.name
        shutil.copy2(f, dest_file)
        console.print(f"  [dim]Migrated:[/dim] {f.name}")


@click.command()
@click.argument("name")
@click.argument("stack", required=False)
def promote(name: str, stack: str):
    """Promote an idea from inbox to a full project."""
    idea_dir = INBOX_DIR / name

    if not idea_dir.exists():
        console.print(f"[red]❌ Idea not found:[/red] {idea_dir}")
        raise SystemExit(1)

    if not stack:
        stack = click.prompt(
            "Stack",
            type=click.Choice(STACKS),
            show_choices=True,
        )

    project_dir = PROJECTS_DIR / name

    if project_dir.exists():
        console.print(f"[red]❌ Project already exists:[/red] {project_dir}")
        raise SystemExit(1)

    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)

    console.print(f"[bold]🚀 Promoting:[/bold] {name} → projects/ ({stack})")

    research_notes = extract_research_notes(idea_dir / "CLAUDE.md")

    scaffold_stack(stack, project_dir)
    add_project_files(project_dir, stack, research_notes)

    console.print("\n[dim]Migrating decisions...[/dim]")
    migrate_decisions(idea_dir, project_dir)

    init_git(project_dir)

    shutil.rmtree(idea_dir)
    console.print(f"[dim]Removed inbox/{name}[/dim]")

    console.print(f"\n[green]✅ Project ready:[/green] {project_dir}")
    console.print(f"\nNext: [bold]cd {project_dir}[/bold] and open Claude Code")
