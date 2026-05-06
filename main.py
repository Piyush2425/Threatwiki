"""
ThreatWiki CLI — command-line interface using Click + Rich.
"""

import logging
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table
from rich.progress import Progress
from rich.panel import Panel

from ingestion.stix_fetcher import StixFetcher
from llm.ollama_client import OllamaClient, OllamaUnavailableError
from wiki.pipeline import Pipeline
from storage.db import Database
import config


logger = logging.getLogger(__name__)
console = Console()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)


@click.group()
def cli():
    """ThreatWiki — Local LLM-powered threat intelligence wiki."""
    pass


@cli.command()
def validate():
    """Validate environment and dependencies."""
    console.print("\n[bold]🛡️  ThreatWiki Environment Check[/bold]\n")

    checks = []

    # Check data files
    data_dir = Path(config.DATA_DIR)
    mitre_file = data_dir / "mitre_attack_groups.json"
    etda_file = data_dir / "threat_actor_profiles.json"

    checks.append(("Data directory exists", data_dir.exists(), "✓"))
    checks.append(("MITRE data file", mitre_file.exists(), "mitre_attack_groups.json"))
    checks.append(("ETDA data file", etda_file.exists(), "threat_actor_profiles.json"))

    # Check Ollama
    client = OllamaClient()
    ollama_available = client.check_availability()
    checks.append(("Ollama running", ollama_available, config.OLLAMA_BASE_URL))

    if ollama_available:
        checks.append(("Model available", True, config.OLLAMA_MODEL))
    else:
        checks.append(("Model available", False, f"Start Ollama: ollama serve"))

    # Display results
    table = Table(title="Environment Status")
    table.add_column("Check", style="cyan")
    table.add_column("Status", style="green")
    table.add_column("Detail", style="yellow")

    for check_name, passed, detail in checks:
        status = "[green]✓[/green]" if passed else "[red]✗[/red]"
        table.add_row(check_name, status, detail)

    console.print(table)

    if not all(c[1] for c in checks):
        console.print("\n[red]⚠️  Some checks failed. Please resolve issues above.[/red]\n")
        sys.exit(1)

    console.print("\n[green]✓ All checks passed![/green]\n")


@cli.command()
@click.option("--force", is_flag=True, help="Ignore cache and re-download")
def fetch_stix(force):
    """Download and cache STIX data."""
    console.print("\n[bold]📥 Fetching STIX Data[/bold]\n")

    try:
        fetcher = StixFetcher()
        with console.status("[bold green]Downloading STIX frameworks..."):
            data = fetcher.fetch_all(force=force)

        intrusion_sets = len(data.get("intrusion_sets", {}))
        attack_patterns = len(data.get("attack_patterns", {}))

        console.print(f"\n✓ Downloaded {intrusion_sets} intrusion sets")
        console.print(f"✓ Downloaded {attack_patterns} attack patterns\n")

    except Exception as e:
        console.print(f"\n[red]✗ Failed to fetch STIX: {e}[/red]\n")
        sys.exit(1)


@cli.command()
@click.option("--actor", help="Specific actor name or group ID to ingest")
@click.option("--force", is_flag=True, help="Re-ingest even if not modified")
@click.option("--limit", type=int, help="Max actors to ingest (for testing)")
@click.option("--all", "ingest_all_flag", is_flag=True, help="Ingest all actors")
def ingest(actor, force, limit, ingest_all_flag):
    """Ingest threat actors into the wiki."""
    console.print("\n[bold]📝 Ingestion Pipeline[/bold]\n")

    pipeline = Pipeline()

    try:
        if actor:
            # Single actor
            result = pipeline.ingest_actor(actor, force=force)
            _print_ingest_result(result)
        elif ingest_all_flag:
            # All actors with progress bar
            from ingestion.normalizer import Normalizer
            normalizer = Normalizer()
            all_actors = normalizer.normalize_all()
            actor_ids = list(all_actors.keys())

            if limit:
                actor_ids = actor_ids[:limit]

            results = []
            with Progress() as progress:
                task = progress.add_task(
                    "[cyan]Ingesting...", total=len(actor_ids)
                )

                for actor_id in actor_ids:
                    result = pipeline.ingest_actor(actor_id, force=force)
                    results.append(result)
                    progress.update(task, advance=1)

            # Summary
            created = sum(1 for r in results if r.status == "created")
            updated = sum(1 for r in results if r.status == "updated")
            skipped = sum(1 for r in results if r.status == "skipped")
            failed = sum(1 for r in results if r.status == "failed")

            console.print(f"\n[bold]Summary:[/bold]")
            console.print(f"  Created: {created}")
            console.print(f"  Updated: {updated}")
            console.print(f"  Skipped: {skipped}")
            console.print(f"  Failed:  {failed}\n")

        else:
            console.print("[yellow]Use --actor {name} or --all to ingest[/yellow]\n")

    except OllamaUnavailableError as e:
        console.print(f"\n[red]✗ {e}[/red]\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[red]✗ Ingestion failed: {e}[/red]\n")
        sys.exit(1)


@cli.command()
@click.option("--host", default="0.0.0.0", help="Host to bind to")
@click.option("--port", type=int, default=8000, help="Port to bind to")
def serve(host, port):
    """Start the API server."""
    import webbrowser
    import uvicorn

    console.print(f"\n[bold]🚀 Starting ThreatWiki API[/bold]\n")
    console.print(f"  Listening on [cyan]http://{host}:{port}[/cyan]\n")
    console.print("  Press Ctrl+C to stop.\n")

    # Try to open browser
    try:
        webbrowser.open(f"http://localhost:{port}")
    except:
        pass

    uvicorn.run(
        "api.main:app",
        host=host,
        port=port,
        reload=True,
    )


@cli.command()
def stats():
    """Display system statistics."""
    db = Database()

    total_actors = db.count_actors()
    techniques = db.get_all_techniques()
    conflicts = db.get_contradictions(resolved=False)
    log_entries = db.get_ingestion_log(limit=1)

    console.print("\n[bold]📊 ThreatWiki Statistics[/bold]\n")

    table = Table()
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Total Actors", str(total_actors))
    table.add_row("Techniques Mapped", str(len(techniques)))
    table.add_row("Unresolved Conflicts", str(len(conflicts)))
    table.add_row("Model", config.OLLAMA_MODEL)

    console.print(table)
    console.print()


@cli.command()
@click.argument("query")
@click.option("--limit", type=int, default=20, help="Max results")
def search(query, limit):
    """Search for actors."""
    db = Database()
    results = db.search_actors(query, limit=limit)

    if not results:
        console.print(f"\n[yellow]No results for: {query}[/yellow]\n")
        return

    table = Table(title=f"Search Results for '{query}'")
    table.add_column("Actor", style="cyan")
    table.add_column("Country", style="yellow")
    table.add_column("Tags", style="green")

    for result in results:
        country = ", ".join(result.get("country", [])) or "Unknown"
        tags = ", ".join(result.get("tags", [])[:2])
        table.add_row(
            result.get("primary_name", ""),
            country,
            tags,
        )

    console.print()
    console.print(table)
    console.print()


@cli.command()
@click.option("--severity", help="Filter by severity (high/medium/low)")
def conflicts(severity):
    """List data contradictions."""
    db = Database()
    conflicts_list = db.get_contradictions(resolved=False)

    if severity:
        conflicts_list = [c for c in conflicts_list if c.get("severity") == severity]

    if not conflicts_list:
        console.print("\n[green]✓ No unresolved conflicts[/green]\n")
        return

    table = Table(title="Unresolved Data Contradictions")
    table.add_column("Actor", style="cyan")
    table.add_column("Field", style="yellow")
    table.add_column("MITRE", style="red")
    table.add_column("ETDA", style="blue")
    table.add_column("Severity", style="magenta")

    for conflict in conflicts_list[:50]:
        table.add_row(
            conflict.get("actor_id", ""),
            conflict.get("field", ""),
            str(conflict.get("mitre_value", ""))[:20],
            str(conflict.get("etda_value", ""))[:20],
            conflict.get("severity", ""),
        )

    console.print()
    console.print(table)
    console.print(f"\nTotal: {len(conflicts_list)}\n")


def _print_ingest_result(result):
    """Print a single ingestion result."""
    status_color = {
        "created": "green",
        "updated": "blue",
        "skipped": "yellow",
        "failed": "red",
    }.get(result.status, "white")

    status_icon = {
        "created": "✓",
        "updated": "⟳",
        "skipped": "⊘",
        "failed": "✗",
    }.get(result.status, "?")

    panel_content = f"""
{result.actor_name} ({result.actor_id})

Status: [{status_color}]{status_icon} {result.status}[/{status_color}]
Duration: {result.duration_seconds:.1f}s
Techniques: {result.techniques_count}
Tools: {result.tools_count}
Contradictions: {result.contradictions_count}
"""

    if result.error:
        panel_content += f"\nError: [red]{result.error}[/red]"

    console.print(Panel(panel_content.strip(), border_style=status_color))


if __name__ == "__main__":
    cli()
