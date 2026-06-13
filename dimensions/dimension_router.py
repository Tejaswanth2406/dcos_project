"""
Dimension Router — Selects which pocket dimensions to activate for a given intent.
Uses a scoring model to match domains and complexity to dimension types.
"""

from dimensions.pocket_dimension import DimensionType
from core.intent_analyzer import Intent, ComplexityLevel


# Maps domain keywords to dimension types
DOMAIN_TO_DIMENSION = {
    "physics": DimensionType.PHYSICS,
    "economics": DimensionType.ECONOMICS,
    "engineering": DimensionType.ENGINEERING,
    "regulatory": DimensionType.REGULATORY,
    "strategy": DimensionType.STRATEGY,
    "research": DimensionType.RESEARCH,
    "biology": DimensionType.SOCIAL,
    "social": DimensionType.SOCIAL,
    "technology": DimensionType.TECHNOLOGY,
    "environment": DimensionType.ENVIRONMENT,
    "general": DimensionType.STRATEGY,
}

# Always include these for high-complexity tasks
MANDATORY_FOR_COMPLEX = [DimensionType.RISK, DimensionType.VERIFICATION]
MANDATORY_FOR_RESEARCH = [DimensionType.SIMULATION, DimensionType.TEMPORAL, DimensionType.RESEARCH]
CREATIVE_DIMENSION = DimensionType.CREATIVE


class DimensionRouter:
    async def initialize(self):
        pass  # No async initialization needed currently

    async def select_dimensions(self, intent: Intent) -> list[DimensionType]:
        """
        Select which dimensions to activate based on intent.
        Returns a deduplicated, ordered list of DimensionType.
        """
        selected: list[DimensionType] = []

        # Add domain-specific dimensions
        for domain in intent.domains:
            dim = DOMAIN_TO_DIMENSION.get(domain)
            if dim and dim not in selected:
                selected.append(dim)

        # Add mandatory dimensions for complex tasks
        if intent.complexity in (ComplexityLevel.COMPLEX, ComplexityLevel.RESEARCH_GRADE):
            for dim in MANDATORY_FOR_COMPLEX:
                if dim not in selected:
                    selected.append(dim)

        if intent.complexity == ComplexityLevel.RESEARCH_GRADE:
            for dim in MANDATORY_FOR_RESEARCH:
                if dim not in selected:
                    selected.append(dim)

        # Add creative dimension if required
        if intent.requires_creative and CREATIVE_DIMENSION not in selected:
            selected.append(CREATIVE_DIMENSION)

        # Fallback: ensure at least 2 dimensions
        if len(selected) < 2:
            for fallback in [DimensionType.STRATEGY, DimensionType.RESEARCH]:
                if fallback not in selected:
                    selected.append(fallback)
                if len(selected) >= 2:
                    break

        # Cap at 8 dimensions for tractability
        return selected[:8]
