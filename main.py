"""
Dimensional Cognitive Operating System (DCOS)
=============================================
A research-grade AI orchestration framework inspired by pocket dimensions,
cognitive universes, and multi-layer verification.

Usage:
    python main.py
    python main.py --demo fusion_reactor
    python main.py --demo civilization
    python main.py --interactive
"""

import asyncio
import argparse
import sys
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from core.dcos_engine import DCOSEngine
from utils.display import display_banner, display_result

console = Console()


DEMO_QUERIES = {
    "fusion_reactor": "How should I build a fusion reactor startup? Consider physics, economics, regulation, and investment.",
    "civilization": "Design a civilization that survives for 100,000 years. Consider governance, energy, biology, and culture.",
    "ai_safety": "What are the most critical unsolved problems in AI safety, and how should they be prioritized?",
    "climate": "Design a comprehensive strategy to achieve net-zero carbon emissions globally by 2050.",
}


async def run_demo(query_key: str):
    query = DEMO_QUERIES.get(query_key, DEMO_QUERIES["fusion_reactor"])
    console.print(Panel(f"[bold cyan]Demo Query:[/bold cyan]\n{query}", title="DCOS Demo"))

    engine = DCOSEngine()
    await engine.initialize()

    result = await engine.process(query)
    display_result(result)


async def run_interactive():
    display_banner()
    engine = DCOSEngine()
    await engine.initialize()

    console.print("[bold green]DCOS Interactive Mode[/bold green] — type 'exit' to quit\n")

    while True:
        try:
            query = console.input("[bold yellow]Query >[/bold yellow] ").strip()
            if query.lower() in ("exit", "quit", "q"):
                console.print("[dim]Shutting down DCOS...[/dim]")
                break
            if not query:
                continue

            result = await engine.process(query)
            display_result(result)

        except KeyboardInterrupt:
            console.print("\n[dim]Interrupted.[/dim]")
            break


def main():
    parser = argparse.ArgumentParser(description="Dimensional Cognitive Operating System")
    parser.add_argument("--demo", choices=list(DEMO_QUERIES.keys()), help="Run a preset demo query")
    parser.add_argument("--interactive", action="store_true", help="Start interactive mode")
    parser.add_argument("--list-demos", action="store_true", help="List available demos")
    args = parser.parse_args()

    if args.list_demos:
        console.print("[bold]Available Demos:[/bold]")
        for key, query in DEMO_QUERIES.items():
            console.print(f"  [cyan]{key}[/cyan]: {query[:80]}...")
        return

    if args.demo:
        asyncio.run(run_demo(args.demo))
    elif args.interactive:
        asyncio.run(run_interactive())
    else:
        # Default: run the fusion reactor demo
        display_banner()
        console.print("[dim]No mode specified. Running default demo (fusion_reactor).[/dim]\n")
        console.print("[dim]Use --interactive for interactive mode or --demo <name> for other demos.[/dim]\n")
        asyncio.run(run_demo("fusion_reactor"))


if __name__ == "__main__":
    main()
