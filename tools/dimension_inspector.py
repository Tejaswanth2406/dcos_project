"""
DCOS Dimension Inspector — Inspect physics and properties of any dimension type.

Usage:
    python tools/dimension_inspector.py
    python tools/dimension_inspector.py --dim physics
    python tools/dimension_inspector.py --compare physics economics
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from dimensions.pocket_dimension import DimensionType, DIMENSION_PHYSICS

console = Console()


def inspect_all():
    table = Table(title="All Pocket Dimension Physics", box=box.ROUNDED, border_style="cyan",
                  show_header=True, header_style="bold cyan")
    table.add_column("Dimension", style="bold yellow", width=14)
    table.add_column("Reasoning Style", width=30)
    table.add_column("Time Scale", width=20)
    table.add_column("Trust Model", width=22)
    table.add_column("Compute Weight", justify="center", width=14)
    table.add_column("Verify Threshold", justify="center", width=16)

    for dim_type in DimensionType:
        physics = DIMENSION_PHYSICS.get(dim_type)
        if physics:
            cw = physics["compute_weight"]
            vt = physics["verification_threshold"]
            cw_color = "red" if cw >= 2.0 else "yellow" if cw >= 1.3 else "green"
            vt_color = "green" if vt >= 0.85 else "yellow" if vt >= 0.70 else "red"
            table.add_row(
                dim_type.value.upper(),
                physics["reasoning_style"],
                physics["time_scale"],
                physics["trust_model"],
                f"[{cw_color}]{cw:.1f}×[/{cw_color}]",
                f"[{vt_color}]{vt:.0%}[/{vt_color}]",
            )

    console.print(table)


def inspect_one(dim_name: str):
    try:
        dim_type = DimensionType(dim_name.lower())
    except ValueError:
        console.print(f"[red]Unknown dimension: {dim_name}[/red]")
        console.print(f"Valid: {[d.value for d in DimensionType]}")
        return

    physics = DIMENSION_PHYSICS.get(dim_type, {})
    content = "\n".join(f"  [bold]{k}:[/bold] {v}" for k, v in physics.items())
    console.print(Panel(content, title=f"[bold cyan]{dim_type.value.upper()} Dimension Physics[/bold cyan]",
                        border_style="cyan"))


def compare(dim_names: list[str]):
    types = []
    for name in dim_names:
        try:
            types.append(DimensionType(name.lower()))
        except ValueError:
            console.print(f"[yellow]Skipping unknown dimension: {name}[/yellow]")

    if len(types) < 2:
        console.print("[red]Need at least 2 valid dimensions to compare.[/red]")
        return

    fields = ["reasoning_style", "time_scale", "trust_model", "compute_weight", "verification_threshold"]
    table = Table(title="Dimension Comparison", box=box.ROUNDED, border_style="cyan",
                  header_style="bold cyan")
    table.add_column("Property", style="bold", width=22)
    for t in types:
        table.add_column(t.value.upper(), width=24)

    for field in fields:
        row = [field.replace("_", " ").title()]
        for t in types:
            physics = DIMENSION_PHYSICS.get(t, {})
            val = physics.get(field, "—")
            row.append(str(val))
        table.add_row(*row)

    console.print(table)


def main():
    parser = argparse.ArgumentParser(description="DCOS Dimension Inspector")
    parser.add_argument("--dim", metavar="NAME", help="Inspect a specific dimension")
    parser.add_argument("--compare", nargs="+", metavar="NAME", help="Compare 2+ dimensions")
    args = parser.parse_args()

    if args.compare:
        compare(args.compare)
    elif args.dim:
        inspect_one(args.dim)
    else:
        inspect_all()


if __name__ == "__main__":
    main()
