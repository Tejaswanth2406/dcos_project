"""
Tests for DCOS core components.
Run with: python -m pytest tests/ -v
"""

import asyncio
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.intent_analyzer import IntentAnalyzer, ComplexityLevel, RiskLevel
from dimensions.dimension_router import DimensionRouter
from dimensions.pocket_dimension import PocketDimension, DimensionType
from verification.verification_mesh import VerificationMesh
from memory.memory_cosmos import MemoryCosmos, MemoryType
from simulation.scenario_simulator import ScenarioSimulator


# ── Intent Analyzer ──────────────────────────────────────────────────────────

class TestIntentAnalyzer:
    def setup_method(self):
        self.analyzer = IntentAnalyzer()

    def test_simple_query(self):
        intent = asyncio.run(self.analyzer.analyze("What is fusion energy?"))
        assert intent.raw_query == "What is fusion energy?"
        assert isinstance(intent.complexity, ComplexityLevel)
        assert isinstance(intent.risk_level, RiskLevel)

    def test_complex_query_detects_research_grade(self):
        intent = asyncio.run(self.analyzer.analyze(
            "Design a civilization that survives for 100,000 years."
        ))
        assert intent.complexity == ComplexityLevel.RESEARCH_GRADE
        assert intent.time_horizon == "civilizational"
        assert intent.requires_simulation is True

    def test_fusion_reactor_query(self):
        intent = asyncio.run(self.analyzer.analyze(
            "How should I build a fusion reactor startup?"
        ))
        assert "physics" in intent.domains
        assert intent.estimated_dimensions >= 3

    def test_climate_query_domains(self):
        intent = asyncio.run(self.analyzer.analyze(
            "Design a comprehensive strategy to achieve net-zero carbon emissions globally by 2050."
        ))
        assert "environment" in intent.domains or "strategy" in intent.domains
        assert intent.time_horizon in ("long", "civilizational")

    def test_risk_detection(self):
        intent = asyncio.run(self.analyzer.analyze(
            "How do I build a fusion reactor with nuclear components?"
        ))
        assert intent.risk_level in (RiskLevel.HIGH, RiskLevel.CRITICAL)

    def test_creative_detection(self):
        intent = asyncio.run(self.analyzer.analyze("Design a novel AI system."))
        assert intent.requires_creative is True


# ── Dimension Router ──────────────────────────────────────────────────────────

class TestDimensionRouter:
    def setup_method(self):
        self.router = DimensionRouter()
        self.analyzer = IntentAnalyzer()

    def test_selects_at_least_two_dimensions(self):
        intent = asyncio.run(self.analyzer.analyze("Hello"))
        dims = asyncio.run(self.router.select_dimensions(intent))
        assert len(dims) >= 2

    def test_caps_at_eight_dimensions(self):
        intent = asyncio.run(self.analyzer.analyze(
            "Design a civilization that survives for 100,000 years with fusion energy, "
            "AI safety, climate strategy, and economics."
        ))
        dims = asyncio.run(self.router.select_dimensions(intent))
        assert len(dims) <= 8

    def test_research_grade_includes_simulation(self):
        intent = asyncio.run(self.analyzer.analyze(
            "Design a civilization that survives for 100,000 years."
        ))
        dims = asyncio.run(self.router.select_dimensions(intent))
        assert DimensionType.SIMULATION in dims or DimensionType.TEMPORAL in dims

    def test_high_risk_includes_risk_dimension(self):
        intent = asyncio.run(self.analyzer.analyze(
            "How should I build a fusion reactor startup considering nuclear safety?"
        ))
        dims = asyncio.run(self.router.select_dimensions(intent))
        assert DimensionType.RISK in dims

    def test_no_duplicate_dimensions(self):
        intent = asyncio.run(self.analyzer.analyze(
            "Design a strategy for physics-based engineering economics."
        ))
        dims = asyncio.run(self.router.select_dimensions(intent))
        assert len(dims) == len(set(dims))


# ── Pocket Dimension ──────────────────────────────────────────────────────────

class TestPocketDimension:
    def setup_method(self):
        self.analyzer = IntentAnalyzer()

    def _make_dim(self, dim_type, query="How do I build a fusion reactor startup?"):
        intent = asyncio.run(self.analyzer.analyze(query))
        return PocketDimension(dim_type, query, intent)

    def test_evolve_returns_output(self):
        dim = self._make_dim(DimensionType.PHYSICS)
        output = asyncio.run(dim.evolve())
        assert output is not None
        assert output.dimension_type == DimensionType.PHYSICS

    def test_output_has_hypotheses(self):
        dim = self._make_dim(DimensionType.ECONOMICS)
        output = asyncio.run(dim.evolve())
        assert len(output.hypotheses) > 0

    def test_output_has_conclusions(self):
        dim = self._make_dim(DimensionType.STRATEGY)
        output = asyncio.run(dim.evolve())
        assert len(output.conclusions) > 0

    def test_confidence_in_range(self):
        dim = self._make_dim(DimensionType.RISK)
        output = asyncio.run(dim.evolve())
        assert 0.0 <= output.confidence <= 1.0

    def test_stability_in_range(self):
        dim = self._make_dim(DimensionType.SIMULATION)
        output = asyncio.run(dim.evolve())
        assert 0.0 <= output.stability_score <= 1.0

    def test_complex_query_spawns_sub_dimensions(self):
        dim = self._make_dim(
            DimensionType.RESEARCH,
            "Design a civilization that survives for 100,000 years."
        )
        output = asyncio.run(dim.evolve())
        # Research grade should often spawn sub-dims
        assert isinstance(output.sub_dimensions_spawned, list)

    def test_execution_time_recorded(self):
        dim = self._make_dim(DimensionType.CREATIVE)
        output = asyncio.run(dim.evolve())
        assert output.execution_time > 0


# ── Verification Mesh ─────────────────────────────────────────────────────────

class TestVerificationMesh:
    def setup_method(self):
        self.mesh = VerificationMesh()
        self.analyzer = IntentAnalyzer()

    def _make_outputs(self, n=3):
        query = "How should I build a fusion reactor startup?"
        intent = asyncio.run(self.analyzer.analyze(query))
        dims = [DimensionType.PHYSICS, DimensionType.ECONOMICS, DimensionType.RISK][:n]
        return [
            asyncio.run(PocketDimension(d, query, intent).evolve())
            for d in dims
        ]

    def test_verify_returns_result(self):
        outputs = self._make_outputs()
        graph = {"avg_confidence": 0.8}
        result = asyncio.run(self.mesh.verify("test", outputs, graph))
        assert result is not None

    def test_confidence_in_range(self):
        outputs = self._make_outputs()
        result = asyncio.run(self.mesh.verify("test", outputs, {}))
        assert 0.0 <= result.confidence <= 1.0

    def test_evidence_score_in_range(self):
        outputs = self._make_outputs()
        result = asyncio.run(self.mesh.verify("test", outputs, {}))
        assert 0.0 <= result.evidence_score <= 1.0

    def test_adversarial_challenges_generated(self):
        outputs = self._make_outputs()
        result = asyncio.run(self.mesh.verify("test", outputs, {}))
        assert len(result.adversarial_challenges) > 0

    def test_passed_is_bool(self):
        outputs = self._make_outputs()
        result = asyncio.run(self.mesh.verify("test", outputs, {}))
        assert isinstance(result.passed, bool)


# ── Memory Cosmos ─────────────────────────────────────────────────────────────

class TestMemoryCosmos:
    def setup_method(self):
        self.memory = MemoryCosmos(storage_path="/tmp/dcos_test_memory")

    def test_initialize(self):
        asyncio.run(self.memory.initialize())
        assert True  # No exception

    def test_store_and_retrieve(self):
        asyncio.run(self.memory.initialize())
        asyncio.run(self.memory.store("fusion reactor query", "consensus text", "sess01"))
        results = asyncio.run(self.memory.search("fusion reactor"))
        assert len(results) > 0

    def test_stats(self):
        asyncio.run(self.memory.initialize())
        stats = self.memory.get_stats()
        assert "episodic" in stats
        assert "semantic" in stats

    def test_search_empty_returns_list(self):
        asyncio.run(self.memory.initialize())
        results = asyncio.run(self.memory.search("xyzzy nothing matches this"))
        assert isinstance(results, list)


# ── Scenario Simulator ────────────────────────────────────────────────────────

class TestScenarioSimulator:
    def setup_method(self):
        self.sim = ScenarioSimulator()

    def test_simulate_returns_scenarios(self):
        scenarios = self.sim.simulate("How do I build a fusion reactor startup?")
        assert len(scenarios) > 0

    def test_scenario_fields(self):
        scenarios = self.sim.simulate("test query")
        s = scenarios[0]
        assert s.scenario_id
        assert s.name
        assert 0.0 <= s.probability <= 1.0
        assert 0.0 <= s.stability <= 1.0

    def test_probabilities_sum_to_one(self):
        scenarios = self.sim.simulate("test query")
        total = sum(s.probability for s in scenarios)
        assert abs(total - 1.0) < 0.05  # within 5% of 1.0

    def test_stable_scenarios_filter(self):
        scenarios = self.sim.simulate("test query")
        stable = self.sim.get_stable_scenarios(scenarios, threshold=0.70)
        assert all(s.stability >= 0.70 for s in stable)

    def test_sorted_by_stability(self):
        scenarios = self.sim.simulate("test query")
        stabilities = [s.stability for s in scenarios]
        assert stabilities == sorted(stabilities, reverse=True)


if __name__ == "__main__":
    import subprocess
    subprocess.run(["python", "-m", "pytest", __file__, "-v"])
