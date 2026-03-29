import click
from rich import print
from utils.config import load_config, save_config

@click.command()
@click.option('--user', prompt=True)
@click.option('--password', prompt=True, hide_input=True)
def login(user, password):
    config = load_config()
    config["token"] = f"{user}_token"
    save_config(config)

    print(f"[green]✅ Logged in as {user}[/green]")