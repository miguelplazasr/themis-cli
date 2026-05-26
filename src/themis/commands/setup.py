import click
from pathlib import Path
from rich.console import Console
from rich.prompt import Prompt, Confirm
from themis.config import load_config, save_config, DEFAULT_WORKSPACE

console = Console()


@click.command()
def setup():
    """Interactive setup for Themis."""
    console.print("\n[bold]Welcome to Themis 🚀[/bold]\n")

    existing_config = load_config()

    if existing_config:
        current = existing_config.get("workspace", DEFAULT_WORKSPACE)
        console.print(f"[dim]Existing config found. Current workspace: {current}[/dim]")
        overwrite = Confirm.ask("Do you want to reconfigure?", default=False)
        if not overwrite:
            console.print("[dim]Setup cancelled.[/dim]")
            return

    workspace = Prompt.ask(
        "Where do you want to store your workspace?",
        default=str(DEFAULT_WORKSPACE),
    )

    workspace_path = Path(workspace).expanduser().resolve()

    inbox = workspace_path / "inbox"
    projects = workspace_path / "projects"
    inbox.mkdir(parents=True, exist_ok=True)
    projects.mkdir(parents=True, exist_ok=True)

    save_config({"workspace": str(workspace_path)})

    console.print(f"\n[green]✅ Config saved:[/green] ~/.config/themis/config.json")
    console.print(f"[green]✅ Workspace ready:[/green] {workspace_path}")
    console.print("\nYou're ready. Try:")
    console.print("  [bold]themis init-idea my-first-idea[/bold]\n")