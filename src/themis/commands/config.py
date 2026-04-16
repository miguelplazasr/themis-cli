import click
from rich.console import Console
from themis.config import load_config, save_config, get_workspace

console = Console()


@click.group()
def config():
    """Manage Themis configuration."""
    pass


@config.command()
@click.argument("key")
@click.argument("value")
def set(key: str, value: str):
    """Set a configuration value."""
    allowed = ["workspace"]
    if key not in allowed:
        console.print(f"[red]❌ Unknown key:[/red] {key}")
        console.print(f"Allowed keys: {', '.join(allowed)}")
        raise SystemExit(1)

    data = load_config()
    data[key] = value
    save_config(data)
    console.print(f"[green]✅ {key}[/green] → {value}")


@config.command()
@click.argument("key")
def get(key: str):
    """Get a configuration value."""
    data = load_config()
    value = data.get(key)
    if not value:
        console.print(f"[dim]{key} is not set. Default: {get_workspace()}[/dim]")
        return
    console.print(f"{key}: [bold]{value}[/bold]")