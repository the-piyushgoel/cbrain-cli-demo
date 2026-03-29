import click

from commands.auth import login
from commands.files import list_files, upload
from commands.jobs import run_job, status

@click.group()
def cli():
    """CBRAIN CLI Demo"""
    pass

cli.add_command(login)
cli.add_command(list_files)
cli.add_command(upload)
cli.add_command(run_job)
cli.add_command(status)

if __name__ == "__main__":
    cli()