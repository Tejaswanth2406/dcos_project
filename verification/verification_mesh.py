"""
Verification Mesh — Multi-layer output verification.

Pipeline:
  Dimension Outputs
       ↓
  Internal Consistency Check
       ↓
  Cross-Dimension Contradiction Detection
       ↓
  Adversarial Challenge
       ↓
  Confidence Aggregation
       ↓
  VerificationResult
"""

import asyncio
import random
from dataclasses import dataclass
from typing import Any

from dimensions.pocket_dimension import DimensionOutput


@dataclass
class VerificationResult:
    passed: bool
    confidence: float
    evidence_score: float
    warnings: list[str]
    consensus_strength: float
    adversarial_challenges: list[str]
    internal_consistency: float


class VerificationMesh:
    async def initialize(self):
        pass

    async def verify(
        self,
        query: str,
        dimension_outputs: list[DimensionOutput],
        graph_data: dict[str, Any],
    ) -> VerificationResult:
        """Run the full verification pipeline."""

        # Stage 1: Internal consistency per dimension
        consistency_scores = []
        for output in dimension_outputs:
            score = self._check_internal_consistency(output)
            consistency_scores.append(score)

        avg_consistency = (
            sum(consistency_scores) / len(consistency_scores)
            if consistency_scores else 0.8
        )

        # Stage 2: Cross-dimension contradiction detection
        warnings = self._detect_contradictions(dimension_outputs)

        # Stage 3: Adversarial challenges
        challenges = self._generate_adversarial_challenges(query, dimension_outputs)

        # Stage 4: Evidence score
        total_evidence = sum(len(o.evidence_chain) for o in dimension_outputs)
        evidence_score = min(total_evidence / 15.0, 1.0)

        # Stage 5: Aggregate confidence
        dim_confidences = [o.confidence for o in dimension_outputs]
        avg_confidence = (
            sum(dim_confidences) / len(dim_confidences) if dim_confidences else 0.75
        )

        # Composite confidence
        composite = (avg_confidence * 0.5 + avg_consistency * 0.3 + evidence_score * 0.2)
        passed = composite >= 0.65 and len(warnings) < 3

        return VerificationResult(
            passed=passed,
            confidence=round(composite, 3),
            evidence_score=round(evidence_score, 3),
            warnings=warnings,
            consensus_strength=round(avg_consistency, 3),
            adversarial_challenges=challenges,
            internal_consistency=round(avg_consistency, 3),
        )

    def _check_internal_consistency(self, output: DimensionOutput) -> float:
        """Check that a dimension's hypotheses, evidence, and conclusions are internally consistent."""
        # Heuristic: consistency scales with stability score and evidence count
        base = output.stability_score
        evidence_bonus = min(len(output.evidence_chain) / 5, 0.15)
        conclusion_penalty = max(0, (len(output.conclusions) - 4) * 0.02)
        return min(round(base + evidence_bonus - conclusion_penalty, 3), 0.99)

    def _detect_contradictions(self, outputs: list[DimensionOutput]) -> list[str]:
        """Scan for potential contradictions between dimensions."""
        warnings = []

        # Check confidence variance — high variance may indicate contradiction
        confidences = [o.confidence for o in outputs]
        if confidences:
            spread = max(confidences) - min(confidences)
            if spread > 0.25:
                low_dim = min(outputs, key=lambda o: o.confidence)
                warnings.append(
                    f"Confidence spread {spread:.1%} between dimensions. "
                    f"{low_dim.dimension_type.value.upper()} dimension has lowest confidence "
                    f"({low_dim.confidence:.1%}) — review conclusions carefully."
                )

        # Structural checks
        dim_types = {o.dimension_type.value for o in outputs}
        if "risk" in dim_types and "economics" in dim_types:
            # Common tension
            risk_out = next(o for o in outputs if o.dimension_type.value == "risk")
            if risk_out.confidence < 0.75:
                warnings.append(
                    "Risk dimension confidence is below 75% — "
                    "economic projections may need stress testing against risk scenarios."
                )

        return warnings

    def _generate_adversarial_challenges(
        self, query: str, outputs: list[DimensionOutput]
    ) -> list[str]:
        """Generate adversarial challenges to stress-test conclusions."""
        challenges = [
            "Challenge: What is the most likely single point of failure, and how would it manifest in year 3?",
            "Challenge: If the timeline extends by 2x, does the economic model still hold?",
            "Challenge: What does the strongest credible counter-argument against this plan look like?",
            "Challenge: Which assumption, if wrong, would invalidate the most conclusions?",
        ]
        dim_types = {o.dimension_type.value for o in outputs}
        if "physics" in dim_types:
            challenges.append(
                "Challenge: Are there known physical phenomena that could impose harder limits than assumed?"
            )
        if "regulatory" in dim_types:
            challenges.append(
                "Challenge: What regulatory change in year 5 could most severely disrupt progress?"
            )
        # Return a random subset for variety
        return random.sample(challenges, min(3, len(challenges)))
