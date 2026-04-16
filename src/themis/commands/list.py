import click
from rich.console import Console
from rich.table import Table
from themis.config import INBOX_DIR, PROJECTS_DIR

console = Console()


def get_subdirs(path):
    if not path.exists():
        return []
    return sorted([d.name for d in path.iterdir() if d.is_dir()])


@click.command()
def list_all():
    """List all ideas and projects."""
    ideas = get_subdirs(INBOX_DIR)
    projects = get_subdirs(PROJECTS_DIR)

    if not ideas and not projects:
        console.print("[dim]No ideas or projects found.[/dim]")
        return

    table = Table(title="Themis Workspace", show_lines=True)
    table.add_column("Type", style="dim")
    table.add_column("Name", style="bold")

    for idea in ideas:
        table.add_row("💡 idea", idea)

    for project in projects:
        table.add_row("🚀 project", project)

    console.print(table)
