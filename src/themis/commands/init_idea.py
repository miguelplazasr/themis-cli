import click
from rich.console import Console
from themis.config import INBOX_DIR
from themis.templates import (
    render_inbox_claude,
    render_inbox_readme,
    render_decision_template,
)

console = Console()


@click.command()
@click.argument("name")
def init_idea(name: str):
    """Create a new idea in inbox."""
    idea_dir = INBOX_DIR / name

    if idea_dir.exists():
        console.print(f"[red]❌ Idea already exists:[/red] {idea_dir}")
        raise SystemExit(1)

    decisions_dir = idea_dir / "decisions"
    decisions_dir.mkdir(parents=True)

    (idea_dir / "CLAUDE.md").write_text(render_inbox_claude(name))
    (idea_dir / "README.md").write_text(render_inbox_readme(name))
    (decisions_dir / "000-template.md").write_text(render_decision_template())

    console.print(f"[green]✅ Idea created:[/green] {idea_dir}")
    console.print("\nNext steps:")
    console.print("  1. Open CLAUDE.md and define the problem")
    console.print("  2. Start researching with Claude")
    console.print(f"  3. When ready: [bold]themis promote {name}[/bold]")
