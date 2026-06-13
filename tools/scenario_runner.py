"""
DCOS Scenario Runner — Run standalone scenario simulations.

Usage:
    python tools/scenario_runner.py "How should I build a fusion reactor startup?"
    python tools/scenario_runner.py --n 8 "Design a civilization that survives 100,000 years"
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from simulation.scenario_simulator import ScenarioSimulator

console = Console()


def main():
    parser = argparse.ArgumentParser(description="DCOS Scenario Runner")
    parser.add_argument("query", nargs="?", default="How should I build a fusion reactor startup?")
    parser.add_argument("--n", type=int, default=6, help="Number of scenarios to generate")
    parser.add_argument("--threshold", type=float, default=0.70,
                        help="Stability threshold for 'stable world' selection")
    args = parser.parse_args()

    sim = ScenarioSimulator()
    scenarios = sim.simulate(args.query, n_scenarios=args.n)
    stable = sim.get_stable_scenarios(scenarios, threshold=args.threshold)

    console.print(Panel(f"[bold cyan]Query:[/bold cyan] {args.query}",
                        title="DCOS Scenario Simulator", border_style="cyan"))

    table = Table(title=f"Scenario Manifold ({len(scenarios)} worlds generated)",
                  box=box.ROUNDED, border_style="cyan")
    table.add_column("ID", width=5)
    table.add_column("Scenario", width=25)
    table.add_column("Probability", justify="center", width=12)
    table.add_column("Stability", justify="center", width=12)
    table.add_column("Key Assumption", width=35)
    table.add_column("Stable?", justify="center", width=8)

    for s in scenarios:
        is_stable = s.stability >= args.threshold
        stab_color = "green" if is_stable else "yellow" if s.stability >= 0.55 else "red"
        table.add_row(
            s.scenario_id,
            s.name,
            f"{s.probability:.0%}",
            f"[{stab_color}]{s.stability:.0%}[/{stab_color}]",
            s.key_assumption[:33],
            "[green]✓[/green]" if is_stable else "[dim]✗[/dim]",
        )

    console.print(table)
    console.print()

    if stable:
        console.print(f"[bold green]{len(stable)} stable world(s)[/bold green] "
                      f"survived (stability ≥ {args.threshold:.0%}):\n")
        for s in stable:
            console.print(f"  [bold]{s.scenario_id} — {s.name}[/bold]")
            console.print(f"    Outcome: {s.outcome}")
            console.print()
    else:
        console.print("[yellow]No stable worlds found at this threshold. "
                      "Try lowering --threshold.[/yellow]")


if __name__ == "__main__":
    main()
