"""
DCOS Memory Explorer — Query and inspect the memory cosmos.

Usage:
    python tools/memory_explorer.py --search "fusion reactor"
    python tools/memory_explorer.py --stats
    python tools/memory_explorer.py --list episodic
"""

import asyncio
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from rich.console import Console
from rich.table import Table
from rich import box
from memory.memory_cosmos import MemoryCosmos, MemoryType

console = Console()


async def run(args):
    memory = MemoryCosmos()
    await memory.initialize()

    if args.stats:
        stats = memory.get_stats()
        table = Table(title="Memory Cosmos Statistics", box=box.ROUNDED, border_style="cyan")
        table.add_column("Dimension", style="bold yellow")
        table.add_column("Records", justify="right")
        for dim, count in stats.items():
            table.add_row(dim.upper(), str(count))
        console.print(table)

    elif args.search:
        results = await memory.search(args.search)
        if not results:
            console.print(f"[dim]No memories found for: {args.search}[/dim]")
            return
        table = Table(title=f"Search: '{args.search}'", box=box.ROUNDED, border_style="green")
        table.add_column("ID", width=8)
        table.add_column("Type", width=12)
        table.add_column("Query", width=40)
        table.add_column("Accessed", justify="right", width=8)
        for r in results:
            table.add_row(r.memory_id, r.memory_type.value, r.query[:38], str(r.access_count))
        console.print(table)

    elif args.list:
        try:
            mt = MemoryType(args.list)
        except ValueError:
            console.print(f"[red]Unknown memory type: {args.list}[/red]")
            console.print(f"Valid types: {[m.value for m in MemoryType]}")
            return
        results = await memory.search("", mt)
        if not results:
            console.print(f"[dim]No memories in {args.list} dimension.[/dim]")
            return
        for r in results:
            console.print(f"[cyan]{r.memory_id}[/cyan] [{r.memory_type.value}] {r.query[:80]}")
    else:
        console.print("[yellow]No action specified. Use --stats, --search, or --list.[/yellow]")


def main():
    parser = argparse.ArgumentParser(description="DCOS Memory Explorer")
    parser.add_argument("--stats", action="store_true", help="Show memory statistics")
    parser.add_argument("--search", metavar="QUERY", help="Search memories")
    parser.add_argument("--list", metavar="TYPE",
                        help="List memories by type (episodic|semantic|procedural|strategic)")
    args = parser.parse_args()
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
