import click
from rich import print
from services.api import get_files

@click.command(name="list-files")
def list_files():
    files = get_files()

    print("[bold blue]📂 Files:[/bold blue]")
    for f in files:
        print(f"- {f['name']}")

@click.command()
@click.argument('filename')
def upload(filename):
    print(f"[yellow]⬆️ Uploading {filename}...[/yellow]")
    print("[green]✅ Upload successful (demo)[/green]")