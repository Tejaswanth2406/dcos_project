"""
Display utilities — Rich-formatted output for DCOS results.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.rule import Rule
from rich.columns import Columns
from rich import box
from rich.markdown import Markdown

console = Console()


def display_banner():
    banner = Text()
    banner.append("  ██████╗  ██████╗ ██████╗ ███████╗\n", style="bold cyan")
    banner.append("  ██╔══██╗██╔════╝██╔═══██╗██╔════╝\n", style="bold cyan")
    banner.append("  ██║  ██║██║     ██║   ██║███████╗\n", style="bold blue")
    banner.append("  ██║  ██║██║     ██║   ██║╚════██║\n", style="bold blue")
    banner.append("  ██████╔╝╚██████╗╚██████╔╝███████║\n", style="bold magenta")
    banner.append("  ╚═════╝  ╚═════╝ ╚═════╝ ╚══════╝\n", style="bold magenta")
    banner.append("\n  Dimensional Cognitive Operating System", style="bold white")
    banner.append("  v1.0\n", style="dim white")

    console.print(Panel(banner, border_style="cyan", padding=(1, 4)))


def display_result(result):
    """Display a DCOSResult with rich formatting."""
    console.print()
    console.rule("[bold cyan]DCOS Result[/bold cyan]")

    # Header panel
    header_text = (
        f"[bold]Session:[/bold] {result.session_id}  "
        f"[bold]Time:[/bold] {result.execution_time:.2f}s  "
        f"[bold]Dimensions:[/bold] {len(result.dimensions_activated)}"
    )
    console.print(Panel(header_text, border_style="dim"))

    # Dimension table
    table = Table(
        title="Pocket Dimensions Activated",
        box=box.ROUNDED,
        border_style="cyan",
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Dimension", style="bold yellow", width=16)
    table.add_column("Confidence", justify="center", width=12)
    table.add_column("Stability", justify="center", width=12)
    table.add_column("Evidence Items", justify="center", width=14)
    table.add_column("Sub-Dims", justify="center", width=10)

    for dim_name, stats in result.research_graph.get("dimensions", {}).items():
        conf = stats.get("confidence", 0)
        stab = stats.get("stability", 0)
        evid = stats.get("evidence_count", 0)
        subs = len(stats.get("sub_dimensions", []))

        conf_color = "green" if conf >= 0.80 else "yellow" if conf >= 0.65 else "red"
        stab_color = "green" if stab >= 0.75 else "yellow" if stab >= 0.60 else "red"

        table.add_row(
            dim_name.upper(),
            f"[{conf_color}]{conf:.1%}[/{conf_color}]",
            f"[{stab_color}]{stab:.1%}[/{stab_color}]",
            str(evid),
            str(subs) if subs else "—",
        )

    console.print(table)
    console.print()

    # Verification status
    v_color = "green" if result.verification_passed else "red"
    v_label = "PASSED" if result.verification_passed else "FLAGGED"
    console.print(
        f"[bold]Verification Mesh:[/bold] [{v_color}]{v_label}[/{v_color}]  "
        f"Confidence: [bold]{result.confidence_score:.1%}[/bold]  "
        f"Evidence Score: [bold]{result.evidence_score:.1%}[/bold]"
    )
    console.print()

    # Warnings
    if result.warnings:
        console.print("[bold yellow]⚠ Verification Warnings:[/bold yellow]")
        for w in result.warnings:
            console.print(f"  [yellow]• {w}[/yellow]")
        console.print()

    # Graph stats
    graph = result.research_graph
    console.print(
        f"[dim]Research Graph: {graph.get('node_count', 0)} nodes, "
        f"{graph.get('edge_count', 0)} edges, "
        f"avg confidence {graph.get('avg_confidence', 0):.1%}[/dim]"
    )
    console.print()

    # Consensus
    console.rule("[bold green]Consensus Report[/bold green]")
    console.print(Markdown(result.consensus))
    console.print()
    console.rule("[dim]End of DCOS Report[/dim]")
    console.print()
