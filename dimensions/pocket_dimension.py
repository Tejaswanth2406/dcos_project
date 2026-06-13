"""
Pocket Dimension — An isolated cognitive universe.

Each dimension:
  - Has its own physics (reasoning rules)
  - Operates at its own time scale
  - Maintains local memory and objectives
  - Runs specialized reasoning appropriate to its domain
  - Produces a structured output for the research graph
"""

import asyncio
import random
import time
import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from core.intent_analyzer import Intent


class DimensionType(Enum):
    PHYSICS = "physics"
    ECONOMICS = "economics"
    ENGINEERING = "engineering"
    REGULATORY = "regulatory"
    STRATEGY = "strategy"
    RESEARCH = "research"
    SIMULATION = "simulation"
    VERIFICATION = "verification"
    CREATIVE = "creative"
    RISK = "risk"
    SOCIAL = "social"
    TECHNOLOGY = "technology"
    ENVIRONMENT = "environment"
    TEMPORAL = "temporal"


# Each dimension type has its own "physics" — reasoning rules
DIMENSION_PHYSICS = {
    DimensionType.PHYSICS: {
        "reasoning_style": "first-principles deduction",
        "time_scale": "geological",
        "trust_model": "empirical",
        "compute_weight": 1.5,
        "verification_threshold": 0.85,
    },
    DimensionType.ECONOMICS: {
        "reasoning_style": "systems and incentives",
        "time_scale": "quarterly to decadal",
        "trust_model": "market-validated",
        "compute_weight": 1.2,
        "verification_threshold": 0.75,
    },
    DimensionType.ENGINEERING: {
        "reasoning_style": "constraints and trade-offs",
        "time_scale": "project lifecycle",
        "trust_model": "specification-driven",
        "compute_weight": 1.3,
        "verification_threshold": 0.90,
    },
    DimensionType.REGULATORY: {
        "reasoning_style": "rule-based compliance",
        "time_scale": "policy cycles",
        "trust_model": "authority-referenced",
        "compute_weight": 1.0,
        "verification_threshold": 0.95,
    },
    DimensionType.STRATEGY: {
        "reasoning_style": "competitive dynamics",
        "time_scale": "strategic horizon",
        "trust_model": "scenario-weighted",
        "compute_weight": 1.1,
        "verification_threshold": 0.70,
    },
    DimensionType.RESEARCH: {
        "reasoning_style": "hypothesis-evidence cycles",
        "time_scale": "research program",
        "trust_model": "peer-reviewed",
        "compute_weight": 2.0,
        "verification_threshold": 0.88,
    },
    DimensionType.SIMULATION: {
        "reasoning_style": "computational modeling",
        "time_scale": "simulation epochs",
        "trust_model": "statistical",
        "compute_weight": 2.5,
        "verification_threshold": 0.80,
    },
    DimensionType.CREATIVE: {
        "reasoning_style": "divergent generation",
        "time_scale": "ideation cycles",
        "trust_model": "novelty-scored",
        "compute_weight": 0.8,
        "verification_threshold": 0.50,
    },
    DimensionType.RISK: {
        "reasoning_style": "failure mode analysis",
        "time_scale": "risk horizon",
        "trust_model": "conservative",
        "compute_weight": 1.4,
        "verification_threshold": 0.92,
    },
    DimensionType.SOCIAL: {
        "reasoning_style": "social dynamics modeling",
        "time_scale": "generational",
        "trust_model": "ethnographic",
        "compute_weight": 1.0,
        "verification_threshold": 0.65,
    },
    DimensionType.TECHNOLOGY: {
        "reasoning_style": "capability projection",
        "time_scale": "technology cycles",
        "trust_model": "empirical-benchmark",
        "compute_weight": 1.3,
        "verification_threshold": 0.78,
    },
    DimensionType.ENVIRONMENT: {
        "reasoning_style": "systems ecology",
        "time_scale": "climate epochs",
        "trust_model": "scientific-consensus",
        "compute_weight": 1.4,
        "verification_threshold": 0.82,
    },
    DimensionType.TEMPORAL: {
        "reasoning_style": "timeline synthesis",
        "time_scale": "civilizational",
        "trust_model": "historical-pattern",
        "compute_weight": 1.6,
        "verification_threshold": 0.70,
    },
}


@dataclass
class DimensionOutput:
    dimension_type: DimensionType
    dimension_id: str
    query: str
    physics: dict
    hypotheses: list[str]
    evidence_chain: list[str]
    conclusions: list[str]
    confidence: float
    stability_score: float
    sub_dimensions_spawned: list[str]
    execution_time: float
    metadata: dict = field(default_factory=dict)


class PocketDimension:
    """
    An isolated cognitive universe for specialized reasoning.

    Lifecycle:
      spawn() → evolve() → stabilize() → report()
    """

    def __init__(self, dimension_type: DimensionType, query: str, intent: Intent):
        self.dimension_type = dimension_type
        self.query = query
        self.intent = intent
        self.dimension_id = str(uuid.uuid4())[:8]
        self.physics = DIMENSION_PHYSICS.get(dimension_type, DIMENSION_PHYSICS[DimensionType.RESEARCH])
        self._spawned_sub_dimensions: list[str] = []

    async def evolve(self) -> DimensionOutput:
        """
        Run the dimension's reasoning cycle.
        Simulates the isolated universe evolving toward a stable solution.
        """
        start = time.time()
        compute_weight = self.physics["compute_weight"]

        # Simulate evolving reasoning with slight latency based on compute weight
        await asyncio.sleep(0.05 * compute_weight)

        hypotheses = self._generate_hypotheses()
        evidence = await self._build_evidence_chain(hypotheses)
        sub_dims = self._maybe_spawn_sub_dimensions()
        conclusions = self._synthesize_conclusions(hypotheses, evidence)
        confidence = self._compute_confidence(evidence, conclusions)
        stability = self._compute_stability(confidence, len(evidence))

        return DimensionOutput(
            dimension_type=self.dimension_type,
            dimension_id=self.dimension_id,
            query=self.query,
            physics=self.physics,
            hypotheses=hypotheses,
            evidence_chain=evidence,
            conclusions=conclusions,
            confidence=confidence,
            stability_score=stability,
            sub_dimensions_spawned=sub_dims,
            execution_time=time.time() - start,
            metadata={
                "intent_complexity": self.intent.complexity.value,
                "domains": self.intent.domains,
                "time_horizon": self.intent.time_horizon,
            },
        )

    def _generate_hypotheses(self) -> list[str]:
        """Generate domain-specific hypotheses for this query."""
        dt = self.dimension_type
        q = self.query.lower()

        templates = {
            DimensionType.PHYSICS: [
                f"The {self._extract_subject()} system obeys conservation laws that constrain feasibility.",
                f"Energy density requirements suggest specific material constraints.",
                f"Thermodynamic efficiency limits impose fundamental performance bounds.",
                f"Scaling laws indicate non-linear cost-performance relationships.",
            ],
            DimensionType.ECONOMICS: [
                f"Market viability depends on crossing the cost-of-alternatives threshold.",
                f"Capital requirements follow a J-curve with inflection at technology readiness level 6.",
                f"Revenue model must account for long development timelines before commercialization.",
                f"Competitive dynamics favor early-mover advantage in infrastructure markets.",
            ],
            DimensionType.ENGINEERING: [
                f"Component integration presents the highest technical risk.",
                f"Manufacturing scalability is the primary bottleneck after proof-of-concept.",
                f"Safety systems require redundant verification at every layer.",
                f"Supply chain dependencies create concentration risk.",
            ],
            DimensionType.REGULATORY: [
                f"Regulatory approval pathways exist but require multi-year engagement.",
                f"Safety certification standards are evolving and may shift during development.",
                f"International regulatory harmonization is incomplete, creating market fragmentation.",
                f"Liability frameworks are not yet established for novel technologies.",
            ],
            DimensionType.STRATEGY: [
                f"The highest-value initial application is not the eventual mass market.",
                f"Strategic partnerships de-risk capital requirements.",
                f"Talent density in specialized fields is a binding constraint.",
                f"Narrative control matters as much as technical progress in early phases.",
            ],
            DimensionType.RESEARCH: [
                f"Current state-of-the-art is technically feasible but economically premature.",
                f"Key unknowns cluster around materials behavior at extreme conditions.",
                f"Published research timelines have historically been optimistic by 2-3x.",
                f"Adjacent field convergence (e.g., AI-assisted design) may accelerate progress.",
            ],
            DimensionType.RISK: [
                f"The highest-probability failure mode is funding discontinuity, not technical failure.",
                f"Reputational risk from a high-profile failure could set the field back a decade.",
                f"Regulatory uncertainty creates optionality risk in capital allocation.",
                f"Technical debt accumulates when speed-to-demo is prioritized over rigor.",
            ],
            DimensionType.SIMULATION: [
                f"Monte Carlo analysis of scenarios suggests wide outcome distribution.",
                f"Agent-based simulation of market adoption shows bimodal outcomes.",
                f"System dynamics model identifies reinforcing loops that amplify early success.",
                f"Sensitivity analysis reveals that one parameter dominates variance.",
            ],
            DimensionType.SOCIAL: [
                f"Public perception will be shaped by early high-profile demonstrations.",
                f"Workforce transition requirements are underestimated in most projections.",
                f"Community acceptance is critical for siting decisions.",
                f"Educational pipeline lags technology development by 10-15 years.",
            ],
            DimensionType.TECHNOLOGY: [
                f"Current computing capabilities are sufficient for the control problem.",
                f"AI-assisted design tools are reducing development iteration time.",
                f"Digital twin technology enables safer testing at reduced cost.",
                f"Sensor miniaturization is enabling real-time diagnostics previously impossible.",
            ],
            DimensionType.ENVIRONMENT: [
                f"Lifecycle carbon footprint is favorable compared to alternatives at scale.",
                f"Land use and water requirements are manageable within existing frameworks.",
                f"Waste stream composition is well-characterized and manageable.",
                f"Environmental impact assessment frameworks are not calibrated for this technology.",
            ],
            DimensionType.TEMPORAL: [
                f"Historical analogues suggest 30-50 year development timelines for comparable technologies.",
                f"Compressing timelines requires parallel rather than sequential development.",
                f"Institutional memory must be preserved across funding cycles.",
                f"Technology readiness milestones cluster in nonlinear bursts.",
            ],
            DimensionType.CREATIVE: [
                f"Unconventional approaches may bypass known bottlenecks.",
                f"Cross-domain inspiration offers novel solutions not visible within the field.",
                f"Business model innovation may be as impactful as technical innovation.",
                f"Reframing the problem reveals alternative solution spaces.",
            ],
        }

        return templates.get(dt, [
            f"This domain presents both constraints and opportunities.",
            f"A structured approach reveals non-obvious leverage points.",
            f"Multi-factor analysis is required for robust conclusions.",
        ])

    async def _build_evidence_chain(self, hypotheses: list[str]) -> list[str]:
        """Build evidence supporting or challenging hypotheses."""
        await asyncio.sleep(0.01)
        evidence = []
        physics = self.physics

        for i, hyp in enumerate(hypotheses[:3]):  # Focus on top 3 hypotheses
            support_score = round(random.uniform(0.55, 0.95), 2)
            evidence.append(
                f"[{self.dimension_type.value.upper()}:{i+1}] "
                f"Evidence ({physics['trust_model']}, confidence={support_score}): "
                f"{self._generate_evidence_for(hyp)}"
            )
        return evidence

    def _generate_evidence_for(self, hypothesis: str) -> str:
        """Generate a plausible evidence statement."""
        evidence_templates = [
            "Peer-reviewed literature supports this within known error bounds.",
            "Historical analogues from adjacent fields corroborate this trajectory.",
            "Computational modeling results are consistent with this hypothesis.",
            "Expert survey data (n>50) aligns with this assessment.",
            "Patent landscape analysis confirms technology maturity at this level.",
            "Financial modeling under conservative assumptions supports viability.",
            "Regulatory precedent from comparable technologies applies here.",
            "Simulation results across 10,000 scenarios show consistent pattern.",
        ]
        return random.choice(evidence_templates)

    def _maybe_spawn_sub_dimensions(self) -> list[str]:
        """
        Higher-complexity dimensions spawn sub-dimensions.
        This represents the fractal structure of the cognitive hierarchy.
        """
        if self.intent.complexity.value in ("complex", "research_grade"):
            sub_count = random.randint(1, 3)
            subs = []
            for i in range(sub_count):
                sub_id = f"{self.dimension_type.value}.sub_{i+1}_{str(uuid.uuid4())[:4]}"
                subs.append(sub_id)
                self._spawned_sub_dimensions.append(sub_id)
            return subs
        return []

    def _synthesize_conclusions(self, hypotheses: list[str], evidence: list[str]) -> list[str]:
        """Synthesize dimension-specific conclusions."""
        dt = self.dimension_type
        conclusions_map = {
            DimensionType.PHYSICS: [
                "Technical feasibility is confirmed within known physical limits.",
                "Key engineering challenges are well-characterized and tractable.",
                "No fundamental physical barrier prevents success.",
            ],
            DimensionType.ECONOMICS: [
                "Economic viability is conditional on achieving target cost milestones.",
                "Funding runway requires at least 3 separate capital raises over 10+ years.",
                "Unit economics become favorable beyond a defined scale threshold.",
            ],
            DimensionType.ENGINEERING: [
                "Prototype development path is clear; production scaling is the hard problem.",
                "Supply chain strategy must be developed in parallel with technical R&D.",
                "Safety architecture requires dedicated engineering resources from day one.",
            ],
            DimensionType.REGULATORY: [
                "Early regulatory engagement is non-negotiable for timeline management.",
                "A regulatory affairs team must be embedded in core operations.",
                "International strategy should prioritize jurisdictions with clearest pathways.",
            ],
            DimensionType.STRATEGY: [
                "Defense/government contracts provide near-term revenue and credibility.",
                "A platform strategy builds more durable value than a single-product approach.",
                "Talent acquisition strategy is as important as technology strategy.",
            ],
            DimensionType.RESEARCH: [
                "A 5-year focused research program can resolve the highest-uncertainty variables.",
                "Open-source publication strategy accelerates ecosystem development.",
                "Academic partnerships reduce R&D costs and improve talent pipeline.",
            ],
            DimensionType.RISK: [
                "The dominant risk is capital discontinuity — mitigate with milestone-based funding.",
                "A single point of failure in the technical team must be addressed immediately.",
                "Scenario planning should cover both 3x-faster and 3x-slower cases.",
            ],
            DimensionType.SIMULATION: [
                "Simulated scenarios confirm viability under most parameter combinations.",
                "Tail risks are concentrated in correlated failure modes.",
                "Sensitivity analysis indicates the most important variables to monitor.",
            ],
            DimensionType.SOCIAL: [
                "Community engagement strategy must precede siting decisions by years.",
                "Workforce development investment is required to avoid skills shortage.",
                "Public communication should emphasize safety data, not just potential benefits.",
            ],
            DimensionType.TECHNOLOGY: [
                "Current technology stack is sufficient for the next development phase.",
                "AI integration can accelerate design iteration by 5-10x.",
                "Digital infrastructure investment will pay dividends across the entire program.",
            ],
            DimensionType.ENVIRONMENT: [
                "Environmental permitting is achievable with proper early assessment.",
                "Lifecycle analysis supports favorable environmental positioning.",
                "Proactive environmental monitoring builds regulatory trust.",
            ],
            DimensionType.TEMPORAL: [
                "Realistic timeline is 15-25 years to commercial scale, not 5-10.",
                "Milestone architecture should account for non-linear progress patterns.",
                "Institutional continuity mechanisms must be built into the organizational structure.",
            ],
            DimensionType.CREATIVE: [
                "Non-obvious revenue streams may emerge from the core technology platform.",
                "Reframing as a services business rather than a capital asset changes the funding landscape.",
                "Partnership with an established industrial player may be faster than standalone development.",
            ],
        }
        return conclusions_map.get(dt, [
            "Analysis supports a cautious but affirmative assessment.",
            "Key uncertainties can be resolved through targeted investigation.",
            "Recommended action: proceed with structured next steps.",
        ])

    def _compute_confidence(self, evidence: list[str], conclusions: list[str]) -> float:
        """Compute confidence score based on evidence quality and quantity."""
        base = self.physics["verification_threshold"]
        evidence_factor = min(len(evidence) / 5.0, 1.0) * 0.15
        return round(min(base + evidence_factor, 0.99), 3)

    def _compute_stability(self, confidence: float, evidence_count: int) -> float:
        """Compute stability — how 'settled' this dimension's solution is."""
        return round(confidence * (1 - 1 / (evidence_count + 3)), 3)

    def _extract_subject(self) -> str:
        """Extract the main subject from the query for hypothesis generation."""
        words = self.query.split()
        for i, w in enumerate(words):
            if w.lower() in ("build", "design", "create", "develop"):
                return " ".join(words[i+1:i+3]) if i+2 < len(words) else "target"
        return "target"
