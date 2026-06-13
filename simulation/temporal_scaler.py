"""
Temporal Scaling Layer — Reasoning across multiple subjective timescales.

Layer       | Time Horizon   | Focus
------------|----------------|----------------------------------
Reflex      | Milliseconds   | Immediate reactions
Operational | Minutes/Hours  | Task execution
Strategic   | Months/Years   | Planning and investment
Research    | Years/Decades  | Scientific programs
Civilizational | Generations | Societal transformation

The AI reasons across entire timelines rather than predicting one step at a time.
"""

from dataclasses import dataclass
from enum import Enum


class TemporalLayer(Enum):
    REFLEX = "reflex"
    OPERATIONAL = "operational"
    STRATEGIC = "strategic"
    RESEARCH = "research"
    CIVILIZATIONAL = "civilizational"


TEMPORAL_CONFIG = {
    TemporalLayer.REFLEX: {
        "horizon": "milliseconds to seconds",
        "planning_depth": 1,
        "uncertainty_tolerance": 0.05,
        "focus": "pattern matching and immediate response",
        "example_questions": ["Is this safe?", "What is the most likely intent?"],
    },
    TemporalLayer.OPERATIONAL: {
        "horizon": "hours to weeks",
        "planning_depth": 5,
        "uncertainty_tolerance": 0.20,
        "focus": "task decomposition and execution sequencing",
        "example_questions": ["What are the next steps?", "Who does what by when?"],
    },
    TemporalLayer.STRATEGIC: {
        "horizon": "months to 5 years",
        "planning_depth": 15,
        "uncertainty_tolerance": 0.40,
        "focus": "resource allocation and competitive positioning",
        "example_questions": ["What milestones must we hit?", "What are the key risks?"],
    },
    TemporalLayer.RESEARCH: {
        "horizon": "5 to 30 years",
        "planning_depth": 30,
        "uncertainty_tolerance": 0.65,
        "focus": "hypothesis generation and long-term program design",
        "example_questions": ["What do we not know?", "What should we invest in discovering?"],
    },
    TemporalLayer.CIVILIZATIONAL: {
        "horizon": "decades to millennia",
        "planning_depth": 100,
        "uncertainty_tolerance": 0.90,
        "focus": "institutional design and civilizational resilience",
        "example_questions": [
            "What must persist across regime changes?",
            "How do we encode knowledge for 1000 years?"
        ],
    },
}


@dataclass
class TemporalAnalysis:
    layer: TemporalLayer
    horizon: str
    key_questions: list[str]
    key_milestones: list[str]
    uncertainty_level: str
    recommended_actions: list[str]


class TemporalScaler:
    """
    Analyzes a query across all temporal layers.
    Returns a multi-horizon analysis.
    """

    def analyze(self, query: str, time_horizon: str = "short") -> list[TemporalAnalysis]:
        """
        Generate temporal analysis across relevant layers.
        """
        active_layers = self._select_layers(time_horizon)
        return [self._analyze_layer(layer, query) for layer in active_layers]

    def _select_layers(self, time_horizon: str) -> list[TemporalLayer]:
        horizon_to_layers = {
            "immediate": [TemporalLayer.REFLEX, TemporalLayer.OPERATIONAL],
            "short": [TemporalLayer.OPERATIONAL, TemporalLayer.STRATEGIC],
            "long": [TemporalLayer.STRATEGIC, TemporalLayer.RESEARCH],
            "civilizational": [
                TemporalLayer.STRATEGIC,
                TemporalLayer.RESEARCH,
                TemporalLayer.CIVILIZATIONAL,
            ],
        }
        return horizon_to_layers.get(time_horizon, [TemporalLayer.OPERATIONAL, TemporalLayer.STRATEGIC])

    def _analyze_layer(self, layer: TemporalLayer, query: str) -> TemporalAnalysis:
        config = TEMPORAL_CONFIG[layer]
        uncertainty = config["uncertainty_tolerance"]
        unc_label = (
            "Low" if uncertainty < 0.25 else
            "Medium" if uncertainty < 0.55 else
            "High" if uncertainty < 0.80 else "Very High"
        )

        milestones = self._generate_milestones(layer)
        actions = self._generate_actions(layer)

        return TemporalAnalysis(
            layer=layer,
            horizon=config["horizon"],
            key_questions=config["example_questions"],
            key_milestones=milestones,
            uncertainty_level=unc_label,
            recommended_actions=actions,
        )

    def _generate_milestones(self, layer: TemporalLayer) -> list[str]:
        milestones = {
            TemporalLayer.REFLEX: [
                "Immediate intent classified",
                "Safety check complete",
                "Response generated",
            ],
            TemporalLayer.OPERATIONAL: [
                "Task decomposition complete",
                "Resources allocated",
                "First deliverable produced",
                "Iteration complete",
            ],
            TemporalLayer.STRATEGIC: [
                "Market entry validated",
                "Series A closed",
                "First commercial contract signed",
                "Break-even achieved",
                "Market leadership established",
            ],
            TemporalLayer.RESEARCH: [
                "Core hypotheses validated",
                "Proof of concept demonstrated",
                "First peer-reviewed publication",
                "Technology licensed or commercialized",
                "Field-defining breakthrough",
            ],
            TemporalLayer.CIVILIZATIONAL: [
                "Institutional knowledge codified",
                "Succession mechanism proven",
                "Technology embedded in critical infrastructure",
                "Cultural integration complete",
                "Self-sustaining ecosystem established",
            ],
        }
        return milestones.get(layer, ["Milestone undefined at this temporal scale."])

    def _generate_actions(self, layer: TemporalLayer) -> list[str]:
        actions = {
            TemporalLayer.REFLEX: [
                "Establish fast-path decision rules.",
                "Pre-compute common responses.",
            ],
            TemporalLayer.OPERATIONAL: [
                "Create detailed 90-day execution plan.",
                "Assign clear ownership to each task.",
                "Define weekly review cadence.",
            ],
            TemporalLayer.STRATEGIC: [
                "Build 5-year financial model with scenario branches.",
                "Identify strategic partners for each development phase.",
                "Establish board-level milestone governance.",
            ],
            TemporalLayer.RESEARCH: [
                "Design a 10-year research program with defined kill criteria.",
                "Build academic and industry consortium.",
                "Invest in talent pipeline 5 years before it's needed.",
            ],
            TemporalLayer.CIVILIZATIONAL: [
                "Design institutions that outlast their founders.",
                "Create mechanisms for knowledge transfer across generations.",
                "Build in constitutional-level change processes for governance.",
                "Establish redundant preservation systems for critical knowledge.",
            ],
        }
        return actions.get(layer, ["Action undefined at this temporal scale."])
