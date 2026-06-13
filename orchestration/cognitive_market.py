"""
Cognitive Market — Hypothesis competition engine.

Hypotheses compete for confidence capital.
Strong hypotheses gain influence; weak ones decay.
Intelligence emerges from market dynamics rather than programming.
"""

import random
from dataclasses import dataclass, field
from typing import Callable


@dataclass
class Hypothesis:
    hyp_id: str
    content: str
    domain: str
    confidence_capital: float = 1.0   # Starting capital
    evidence_score: float = 0.5
    challenge_count: int = 0
    survival_rounds: int = 0

    def is_viable(self) -> bool:
        return self.confidence_capital > 0.1

    def gain(self, amount: float):
        self.confidence_capital = min(self.confidence_capital + amount, 10.0)

    def decay(self, rate: float = 0.15):
        self.confidence_capital = max(self.confidence_capital - rate, 0.0)


@dataclass
class MarketResult:
    winners: list[Hypothesis]
    losers: list[Hypothesis]
    rounds: int
    consensus_hypothesis: str
    market_confidence: float


class CognitiveMarket:
    """
    A hypothesis competition engine.

    Each round:
      1. All hypotheses compete for evidence
      2. Well-supported hypotheses gain capital
      3. Poorly-supported hypotheses decay
      4. Dead hypotheses are removed
      5. Strong hypotheses spawn variants
    """

    def __init__(self, max_rounds: int = 10, spawn_threshold: float = 5.0):
        self.max_rounds = max_rounds
        self.spawn_threshold = spawn_threshold
        self._hypotheses: list[Hypothesis] = []

    def add_hypothesis(self, hyp: Hypothesis):
        self._hypotheses.append(hyp)

    def run(self) -> MarketResult:
        """Run the hypothesis market for max_rounds or until stable."""
        round_num = 0
        while round_num < self.max_rounds and len(self._hypotheses) > 1:
            self._run_round()
            round_num += 1
            if self._is_stable():
                break

        winners = [h for h in self._hypotheses if h.is_viable()]
        losers = [h for h in self._hypotheses if not h.is_viable()]

        winners.sort(key=lambda h: h.confidence_capital, reverse=True)

        consensus = (
            winners[0].content if winners
            else "No stable hypothesis emerged from market competition."
        )
        market_conf = (
            winners[0].confidence_capital / 10.0 if winners else 0.0
        )

        return MarketResult(
            winners=winners,
            losers=losers,
            rounds=round_num,
            consensus_hypothesis=consensus,
            market_confidence=round(min(market_conf, 1.0), 3),
        )

    def _run_round(self):
        """Run one competition round."""
        for hyp in self._hypotheses:
            if not hyp.is_viable():
                continue

            # Evidence competition
            evidence_roll = random.gauss(hyp.evidence_score, 0.15)
            if evidence_roll > 0.6:
                gain = random.uniform(0.3, 0.8) * evidence_roll
                hyp.gain(gain)
                hyp.survival_rounds += 1
            else:
                hyp.decay()
                hyp.challenge_count += 1

            # Spawn variant if very strong
            if hyp.confidence_capital >= self.spawn_threshold and len(self._hypotheses) < 12:
                variant = Hypothesis(
                    hyp_id=f"{hyp.hyp_id}_v{hyp.survival_rounds}",
                    content=f"[Variant] {hyp.content}",
                    domain=hyp.domain,
                    confidence_capital=hyp.confidence_capital * 0.4,
                    evidence_score=hyp.evidence_score * random.uniform(0.8, 1.2),
                )
                self._hypotheses.append(variant)
                hyp.confidence_capital *= 0.7  # Cost of spawning

        # Prune dead hypotheses
        self._hypotheses = [h for h in self._hypotheses if h.is_viable()]

    def _is_stable(self) -> bool:
        """Market is stable when one hypothesis dominates."""
        if len(self._hypotheses) <= 1:
            return True
        capitals = sorted([h.confidence_capital for h in self._hypotheses], reverse=True)
        if len(capitals) >= 2:
            return capitals[0] > capitals[1] * 3.0  # Dominant winner
        return False
