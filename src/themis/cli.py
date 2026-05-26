import click
from themis.commands.init_idea import init_idea
from themis.commands.init_project import init_project
from themis.commands.promote import promote
from themis.commands.list import list_all
from themis.commands.config import config
from themis.commands.setup import setup


@click.group()
def main():
    """Themis — AI-assisted project workflow manager."""
    pass


main.add_command(init_idea)
main.add_command(init_project)
main.add_command(promote)
main.add_command(list_all, name="list")
main.add_command(config)
main.add_command(setup)