import click
from rich import print
from services.api import get_jobs

@click.command(name="run-job")
@click.argument('job_name')
def run_job(job_name):
    print(f"[cyan]⚙️ Running job: {job_name}[/cyan]")
    print("[green]✅ Job submitted[/green]")

@click.command()
@click.argument('job_id')
def status(job_id):
    jobs = get_jobs()

    for job in jobs:
        if job["id"] == job_id:
            print(f"[blue]📊 Status: {job['status']}[/blue]")
            return

    print("[red]❌ Job not found[/red]")