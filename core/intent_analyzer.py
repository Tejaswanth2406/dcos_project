"""
Intent Analyzer — Decodes the query into structured intent.
Determines complexity, domain coverage, risk level, and required reasoning depth.
"""

import re
from dataclasses import dataclass
from enum import Enum


class ComplexityLevel(Enum):
    SIMPLE = "simple"
    MODERATE = "moderate"
    COMPLEX = "complex"
    RESEARCH_GRADE = "research_grade"


class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class Intent:
    raw_query: str
    domains: list[str]
    complexity: ComplexityLevel
    risk_level: RiskLevel
    time_horizon: str          # "immediate" | "short" | "long" | "civilizational"
    requires_simulation: bool
    requires_verification: bool
    requires_creative: bool
    keywords: list[str]
    estimated_dimensions: int


# Domain keyword mappings
DOMAIN_SIGNALS = {
    "physics": ["physics", "quantum", "energy", "reactor", "fusion", "thermodynamics",
                "relativity", "plasma", "particle", "nuclear", "radiation"],
    "economics": ["cost", "market", "investment", "funding", "revenue", "economics",
                  "capital", "startup", "profit", "roi", "valuation", "venture"],
    "engineering": ["build", "design", "manufacture", "engineering", "system",
                    "architecture", "infrastructure", "construct", "prototype"],
    "regulatory": ["regulation", "legal", "compliance", "law", "policy", "permit",
                   "government", "license", "approval", "safety", "standard"],
    "strategy": ["strategy", "plan", "roadmap", "milestone", "goal", "objective",
                 "vision", "mission", "competitive", "advantage"],
    "biology": ["biology", "evolution", "organism", "genetic", "species", "life",
                "ecosystem", "adaptation", "survival", "cellular"],
    "social": ["society", "civilization", "culture", "governance", "population",
               "community", "institution", "democracy", "political"],
    "technology": ["technology", "ai", "software", "algorithm", "compute", "digital",
                   "automation", "machine", "system", "data"],
    "environment": ["climate", "carbon", "environment", "sustainability", "renewable",
                    "emission", "ecosystem", "biodiversity", "pollution"],
    "research": ["research", "science", "hypothesis", "theory", "experiment",
                 "discovery", "innovation", "breakthrough", "study"],
}

COMPLEXITY_SIGNALS = {
    ComplexityLevel.RESEARCH_GRADE: [
        "100,000 years", "civilization", "fusion reactor", "net-zero", "ai safety",
        "unsolved", "comprehensive strategy", "global", "fundamental"
    ],
    ComplexityLevel.COMPLEX: [
        "startup", "build", "design", "strategy", "how should", "what are",
        "critical", "comprehensive"
    ],
    ComplexityLevel.MODERATE: [
        "explain", "describe", "compare", "analyze", "evaluate"
    ],
}

RISK_SIGNALS = {
    RiskLevel.CRITICAL: ["nuclear", "biological", "weapons", "pandemic", "existential"],
    RiskLevel.HIGH: ["fusion", "reactor", "regulation", "investment", "safety", "global"],
    RiskLevel.MEDIUM: ["startup", "strategy", "design", "plan"],
}

TIME_SIGNALS = {
    "civilizational": ["100,000", "civilization", "millennium", "eternal", "forever"],
    "long": ["decade", "year", "long-term", "future", "2050", "century"],
    "short": ["month", "quarter", "soon", "near-term"],
    "immediate": ["now", "today", "immediately", "urgent", "quick"],
}


class IntentAnalyzer:
    async def analyze(self, query: str) -> Intent:
        lower = query.lower()
        words = re.findall(r'\w+', lower)

        # Detect domains
        domains = []
        for domain, signals in DOMAIN_SIGNALS.items():
            if any(s in lower for s in signals):
                domains.append(domain)
        if not domains:
            domains = ["general"]

        # Detect complexity
        complexity = ComplexityLevel.MODERATE
        for level, signals in COMPLEXITY_SIGNALS.items():
            if any(s in lower for s in signals):
                complexity = level
                break

        # Detect risk
        risk = RiskLevel.LOW
        for level, signals in RISK_SIGNALS.items():
            if any(s in lower for s in signals):
                risk = level
                break

        # Detect time horizon
        time_horizon = "short"
        for horizon, signals in TIME_SIGNALS.items():
            if any(s in lower for s in signals):
                time_horizon = horizon
                break

        # Estimate dimensions needed
        base_dims = len(domains)
        if complexity in (ComplexityLevel.COMPLEX, ComplexityLevel.RESEARCH_GRADE):
            base_dims += 2
        estimated_dimensions = min(max(base_dims, 2), 8)

        return Intent(
            raw_query=query,
            domains=domains,
            complexity=complexity,
            risk_level=risk,
            time_horizon=time_horizon,
            requires_simulation=(complexity == ComplexityLevel.RESEARCH_GRADE
                                 or time_horizon in ("long", "civilizational")),
            requires_verification=(risk in (RiskLevel.HIGH, RiskLevel.CRITICAL)
                                   or complexity == ComplexityLevel.RESEARCH_GRADE),
            requires_creative=("design" in lower or "create" in lower
                               or "novel" in lower or "innovative" in lower),
            keywords=list(set(w for domain_signals in DOMAIN_SIGNALS.values()
                              for w in domain_signals if w in words))[:10],
            estimated_dimensions=estimated_dimensions,
        )
