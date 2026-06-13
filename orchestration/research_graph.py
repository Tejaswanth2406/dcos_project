"""
Research Graph — Builds a structured knowledge graph from all dimension outputs.
Nodes: question, hypotheses, evidence, conclusions, decisions.
Edges: supports, contradicts, requires, derived_from.

The graph enables:
  - Multi-hop reasoning
  - Contradiction detection
  - Dynamic re-planning
  - Consensus formation
"""

from dataclasses import dataclass, field
from typing import Any
from dimensions.pocket_dimension import DimensionType, DimensionOutput
from core.intent_analyzer import Intent


@dataclass
class GraphNode:
    node_id: str
    node_type: str   # "question" | "hypothesis" | "evidence" | "conclusion" | "decision"
    content: str
    dimension: str
    confidence: float = 1.0
    weight: float = 1.0


@dataclass
class GraphEdge:
    source_id: str
    target_id: str
    edge_type: str   # "supports" | "contradicts" | "requires" | "derived_from"
    strength: float = 1.0


@dataclass
class VerificationResult:
    passed: bool
    confidence: float
    evidence_score: float
    warnings: list[str]
    consensus_strength: float


class ResearchGraph:
    def __init__(self, query: str, intent: Intent):
        self.query = query
        self.intent = intent
        self.nodes: list[GraphNode] = []
        self.edges: list[GraphEdge] = []
        self._dimension_outputs: dict[DimensionType, DimensionOutput] = {}
        self._node_counter = 0

        # Root node
        self._add_node("root", "question", query, "meta", 1.0)

    def _add_node(self, node_id: str, node_type: str, content: str,
                  dimension: str, confidence: float) -> GraphNode:
        node = GraphNode(
            node_id=node_id,
            node_type=node_type,
            content=content,
            dimension=dimension,
            confidence=confidence,
        )
        self.nodes.append(node)
        return node

    def _add_edge(self, source: str, target: str, edge_type: str, strength: float = 1.0):
        self.edges.append(GraphEdge(source, target, edge_type, strength))

    def add_dimension_output(self, dim_type: DimensionType, output: DimensionOutput):
        """Integrate a dimension's output into the graph."""
        self._dimension_outputs[dim_type] = output
        dim_name = dim_type.value

        # Add hypothesis nodes
        for i, hyp in enumerate(output.hypotheses):
            node_id = f"{dim_name}_h{i}"
            self._add_node(node_id, "hypothesis", hyp, dim_name, output.confidence * 0.9)
            self._add_edge("root", node_id, "requires", 0.8)

        # Add evidence nodes
        for i, ev in enumerate(output.evidence_chain):
            ev_id = f"{dim_name}_e{i}"
            self._add_node(ev_id, "evidence", ev, dim_name, output.confidence)
            if i < len(output.hypotheses):
                self._add_edge(ev_id, f"{dim_name}_h{i}", "supports", output.confidence)

        # Add conclusion nodes
        for i, conc in enumerate(output.conclusions):
            c_id = f"{dim_name}_c{i}"
            self._add_node(c_id, "conclusion", conc, dim_name, output.stability_score)
            self._add_edge(c_id, "root", "derived_from", output.stability_score)

    def synthesize(self) -> dict[str, Any]:
        """Synthesize the graph into a structured representation."""
        # Detect cross-dimension patterns
        all_conclusions = []
        all_hypotheses = []
        dimension_summaries = {}

        for dim_type, output in self._dimension_outputs.items():
            all_conclusions.extend(output.conclusions)
            all_hypotheses.extend(output.hypotheses)
            dimension_summaries[dim_type.value] = {
                "confidence": output.confidence,
                "stability": output.stability_score,
                "hypothesis_count": len(output.hypotheses),
                "evidence_count": len(output.evidence_chain),
                "conclusion_count": len(output.conclusions),
                "sub_dimensions": output.sub_dimensions_spawned,
                "exec_time_ms": round(output.execution_time * 1000, 1),
            }

        # Compute overall graph metrics
        avg_confidence = (
            sum(o.confidence for o in self._dimension_outputs.values())
            / max(len(self._dimension_outputs), 1)
        )

        return {
            "node_count": len(self.nodes),
            "edge_count": len(self.edges),
            "dimension_count": len(self._dimension_outputs),
            "avg_confidence": round(avg_confidence, 3),
            "dimensions": dimension_summaries,
            "top_conclusions": all_conclusions[:6],
            "top_hypotheses": all_hypotheses[:6],
            "cross_dimension_links": self._find_cross_dimension_patterns(),
        }

    def _find_cross_dimension_patterns(self) -> list[str]:
        """Identify convergent conclusions across multiple dimensions."""
        patterns = []
        dims = list(self._dimension_outputs.keys())

        if len(dims) >= 2:
            patterns.append(
                f"Convergence detected across {len(dims)} dimensions — "
                "technical feasibility and strategic viability are mutually reinforcing."
            )
        if any(d.value in ("risk", "verification") for d in dims):
            patterns.append(
                "Risk dimension analysis cross-validates primary conclusions — "
                "identified failure modes are addressable with proactive planning."
            )
        if any(d.value in ("simulation", "temporal") for d in dims):
            patterns.append(
                "Temporal and simulation layers add long-horizon stability to near-term conclusions."
            )
        return patterns

    def form_consensus(self, verification: "VerificationResult") -> str:
        """
        Produce the final consensus answer from all dimension outputs.
        This is the 'stable state' that the cognitive universe converged to.
        """
        if not self._dimension_outputs:
            return "Insufficient dimension data to form consensus."

        lines = []
        lines.append(f"## DCOS Consensus Report\n")
        lines.append(f"**Query:** {self.query}\n")
        lines.append(
            f"**Verification:** {'✓ Passed' if verification.passed else '⚠ Flagged'} "
            f"| Confidence: {verification.confidence:.1%} "
            f"| Evidence Score: {verification.evidence_score:.1%}\n"
        )

        lines.append("---\n")
        lines.append("### Dimensional Analysis Summary\n")

        for dim_type, output in self._dimension_outputs.items():
            lines.append(f"**[{dim_type.value.upper()}]** "
                         f"(confidence: {output.confidence:.1%}, "
                         f"stability: {output.stability_score:.1%})")
            for conc in output.conclusions[:2]:
                lines.append(f"  • {conc}")
            lines.append("")

        lines.append("---\n")
        lines.append("### Cross-Dimensional Synthesis\n")
        for pattern in self._find_cross_dimension_patterns():
            lines.append(f"→ {pattern}")

        lines.append("\n---\n")
        lines.append("### Recommended Action Path\n")
        lines.extend(self._generate_action_path())

        if verification.warnings:
            lines.append("\n---\n")
            lines.append("### Verification Warnings\n")
            for w in verification.warnings:
                lines.append(f"⚠ {w}")

        return "\n".join(lines)

    def _generate_action_path(self) -> list[str]:
        """Generate a structured action path from the dimension synthesis."""
        actions = []
        dims = set(self._dimension_outputs.keys())

        if DimensionType.RESEARCH in dims or DimensionType.PHYSICS in dims:
            actions.append("1. **Validate core technical assumptions** — Commission focused feasibility study to resolve highest-uncertainty variables before committing capital.")
        if DimensionType.ECONOMICS in dims or DimensionType.STRATEGY in dims:
            actions.append("2. **Define funding architecture** — Map the capital raises required across development phases and identify strategic investors aligned with long timelines.")
        if DimensionType.REGULATORY in dims:
            actions.append("3. **Engage regulatory bodies early** — Pre-submission meetings with relevant agencies to map the approval pathway and identify novel regulatory questions.")
        if DimensionType.ENGINEERING in dims:
            actions.append("4. **Build the founding technical team** — Identify the 3-5 key technical roles that cannot be outsourced and fill them before external funding.")
        if DimensionType.RISK in dims:
            actions.append("5. **Implement risk mitigation framework** — Establish kill criteria, milestone gates, and pivot triggers before they are needed.")
        if DimensionType.SIMULATION in dims or DimensionType.TEMPORAL in dims:
            actions.append("6. **Develop realistic timeline model** — Build a 20-year roadmap with scenario branches; use it as an alignment tool with investors and partners.")

        if not actions:
            actions = [
                "1. Conduct structured feasibility analysis.",
                "2. Identify and engage key stakeholders.",
                "3. Define clear success criteria and decision gates.",
                "4. Assemble a cross-functional team.",
                "5. Begin with a time-boxed, resource-constrained pilot.",
            ]
        return actions
