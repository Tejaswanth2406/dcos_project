"""
Scenario Simulator — Generates and evaluates scenario branches.

Implements the "infinite possibility manifold" concept:
  Question
    ├── World A
    ├── World B
    ├── World C
    └── ...

Most worlds collapse. Stable ones become the answer.
"""

import random
from dataclasses import dataclass


@dataclass
class Scenario:
    scenario_id: str
    name: str
    description: str
    probability: float
    stability: float
    key_assumption: str
    outcome: str


class ScenarioSimulator:
    """Generates scenario branches and evaluates their stability."""

    SCENARIO_TEMPLATES = [
        {
            "name": "Optimistic Baseline",
            "description": "Core assumptions hold; development proceeds on schedule.",
            "key_assumption": "Funding is available and technical progress is smooth.",
            "outcome": "Success within projected timeline."
        },
        {
            "name": "Timeline Extension",
            "description": "Technical challenges cause 2x timeline stretch.",
            "key_assumption": "Capital markets remain patient.",
            "outcome": "Success but with higher total cost and later returns."
        },
        {
            "name": "Regulatory Disruption",
            "description": "Key regulatory change requires redesign at phase 3.",
            "key_assumption": "Regulatory framework remains stable.",
            "outcome": "Significant delay; recovery possible with regulatory engagement."
        },
        {
            "name": "Competitive Disruption",
            "description": "A better-funded competitor reaches market first.",
            "key_assumption": "Competitive landscape remains fragmented.",
            "outcome": "Pivot to niche market or acquisition."
        },
        {
            "name": "Technology Breakthrough",
            "description": "Adjacent technology advance accelerates development by 50%.",
            "key_assumption": "Technology development proceeds at baseline pace.",
            "outcome": "Ahead of schedule; significant first-mover advantage."
        },
        {
            "name": "Funding Discontinuity",
            "description": "Capital markets contract; Series B cannot be raised.",
            "key_assumption": "Capital is available at key milestones.",
            "outcome": "Project pause; resume when conditions improve or merge with strategic partner."
        },
    ]

    def simulate(self, query: str, n_scenarios: int = 6) -> list[Scenario]:
        """Generate a set of scenario branches."""
        scenarios = []
        templates = random.sample(self.SCENARIO_TEMPLATES, min(n_scenarios, len(self.SCENARIO_TEMPLATES)))

        for i, tmpl in enumerate(templates):
            # Assign probabilities that sum roughly to 1
            prob = round(random.uniform(0.10, 0.35), 2)
            stability = round(random.uniform(0.50, 0.92), 2)

            scenarios.append(Scenario(
                scenario_id=f"S{i+1:02d}",
                name=tmpl["name"],
                description=tmpl["description"],
                probability=prob,
                stability=stability,
                key_assumption=tmpl["key_assumption"],
                outcome=tmpl["outcome"],
            ))

        # Normalize probabilities
        total = sum(s.probability for s in scenarios)
        for s in scenarios:
            s.probability = round(s.probability / total, 2)

        return sorted(scenarios, key=lambda s: s.stability, reverse=True)

    def get_stable_scenarios(self, scenarios: list[Scenario], threshold: float = 0.70) -> list[Scenario]:
        """Return only the stable worlds — these become the answer."""
        return [s for s in scenarios if s.stability >= threshold]
