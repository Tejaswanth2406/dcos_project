"""
Asset Gravity — Models knowledge as having gravitational mass.

High-confidence information becomes gravitationally attractive.
Concepts orbit around trusted knowledge.
False information decays because it lacks mass to maintain position.

This creates a self-organizing knowledge cosmos.
"""

from dataclasses import dataclass, field
import math


@dataclass
class KnowledgeAsset:
    asset_id: str
    content: str
    domain: str
    mass: float = 1.0            # Confidence-derived mass
    position: tuple[float, float] = (0.0, 0.0)   # Position in knowledge space
    velocity: tuple[float, float] = (0.0, 0.0)
    verification_count: int = 0
    contradiction_count: int = 0

    def verify(self, confidence_gain: float = 0.1):
        """Verification increases mass."""
        self.mass = min(self.mass + confidence_gain, 10.0)
        self.verification_count += 1

    def contradict(self, loss: float = 0.2):
        """Contradiction reduces mass."""
        self.mass = max(self.mass - loss, 0.0)
        self.contradiction_count += 1

    @property
    def is_stable(self) -> bool:
        return self.mass > 0.5 and self.verification_count > self.contradiction_count


class KnowledgeCosmos:
    """
    A gravitational model of knowledge.

    Assets attract each other proportional to mass.
    Stable attractors emerge around well-verified knowledge.
    """

    G = 0.1  # Gravitational constant of the knowledge universe

    def __init__(self):
        self._assets: list[KnowledgeAsset] = []

    def add(self, asset: KnowledgeAsset):
        self._assets.append(asset)

    def step(self, dt: float = 0.1):
        """Advance the gravitational simulation by one time step."""
        for i, a in enumerate(self._assets):
            if not a.is_stable:
                continue
            fx, fy = 0.0, 0.0
            for j, b in enumerate(self._assets):
                if i == j or not b.is_stable:
                    continue
                dx = b.position[0] - a.position[0]
                dy = b.position[1] - a.position[1]
                dist = max(math.sqrt(dx**2 + dy**2), 0.1)
                force = self.G * a.mass * b.mass / (dist ** 2)
                fx += force * dx / dist
                fy += force * dy / dist

            # Update velocity
            vx = a.velocity[0] + fx / a.mass * dt
            vy = a.velocity[1] + fy / a.mass * dt
            a.velocity = (vx * 0.95, vy * 0.95)  # Damping

            # Update position
            a.position = (
                a.position[0] + a.velocity[0] * dt,
                a.position[1] + a.velocity[1] * dt,
            )

    def find_attractors(self, threshold: float = 3.0) -> list[KnowledgeAsset]:
        """Find high-mass stable attractors in the knowledge cosmos."""
        return sorted(
            [a for a in self._assets if a.mass >= threshold and a.is_stable],
            key=lambda a: a.mass,
            reverse=True,
        )

    def decay_unstable(self, decay_rate: float = 0.05):
        """Unstable (unverified / contradicted) assets lose mass naturally."""
        for asset in self._assets:
            if not asset.is_stable:
                asset.contradict(decay_rate)
        self._assets = [a for a in self._assets if a.mass > 0.0]

    def summary(self) -> dict:
        total = len(self._assets)
        stable = sum(1 for a in self._assets if a.is_stable)
        attractors = self.find_attractors()
        return {
            "total_assets": total,
            "stable_assets": stable,
            "unstable_assets": total - stable,
            "attractors": len(attractors),
            "top_attractor": attractors[0].content[:80] if attractors else None,
            "avg_mass": round(
                sum(a.mass for a in self._assets) / max(total, 1), 3
            ),
        }
