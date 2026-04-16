import click
import subprocess
from rich.console import Console
from themis.config import PROJECTS_DIR, STACKS
from themis.templates import render_project_claude, render_decision_template

console = Console()


def scaffold_stack(stack: str, project_dir):
    """Run native tooling for the given stack."""
    name = project_dir.name
    parent = project_dir.parent

    if stack == "python":
        subprocess.run(["uv", "init", name], cwd=parent, check=True)
    elif stack == "nextjs":
        subprocess.run(
            ["pnpm", "create", "next-app", name],
            cwd=parent,
            check=True,
        )
    elif stack == "angular":
        subprocess.run(["ng", "new", name], cwd=parent, check=True)
    elif stack == "node":
        project_dir.mkdir(parents=True)
        subprocess.run(["pnpm", "init"], cwd=project_dir, check=True)


def add_project_files(project_dir, stack: str, research_notes: str = ""):
    """Add CLAUDE.md and docs/ to an existing project directory."""
    docs_decisions = project_dir / "docs" / "decisions"
    docs_decisions.mkdir(parents=True, exist_ok=True)

    (project_dir / "CLAUDE.md").write_text(
        render_project_claude(project_dir.name, stack, research_notes)
    )
    (docs_decisions / "000-template.md").write_text(render_decision_template())

    gitignore = project_dir / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text(".env\n.env.*\n.DS_Store\n")


def init_git(project_dir):
    """Initialize git repo and make first commit."""
    subprocess.run(["git", "init", "-b", "main"], cwd=project_dir, check=True)
    subprocess.run(["git", "add", "-A"], cwd=project_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "chore: init project"],
        cwd=project_dir,
        check=True,
    )


@click.command()
@click.argument("name")
@click.argument("stack", required=False)
def init_project(name: str, stack: str):
    """Create a new project."""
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

    console.print(f"[bold]🚀 Initializing project:[/bold] {name} ({stack})")

    scaffold_stack(stack, project_dir)
    add_project_files(project_dir, stack)
    init_git(project_dir)

    console.print(f"\n[green]✅ Project ready:[/green] {project_dir}")
    console.print(f"\nNext: [bold]cd {project_dir}[/bold] and open Claude Code")
