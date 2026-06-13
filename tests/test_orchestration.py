"""
Extended tests for orchestration and simulation components.
Run with: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from orchestration.cognitive_market import CognitiveMarket, Hypothesis
from orchestration.asset_gravity import KnowledgeCosmos, KnowledgeAsset
from orchestration.action_compiler import ActionCompiler, ActionStatus, ActionPriority
from simulation.temporal_scaler import TemporalScaler, TemporalLayer
from simulation.scenario_simulator import ScenarioSimulator


# ── Cognitive Market ──────────────────────────────────────────────────────────

class TestCognitiveMarket:
    def _make_market(self, n=4):
        market = CognitiveMarket(max_rounds=5)
        for i in range(n):
            market.add_hypothesis(Hypothesis(
                hyp_id=f"H{i:02d}",
                content=f"Hypothesis {i}: Test statement about the domain.",
                domain="test",
                confidence_capital=1.0,
                evidence_score=0.5 + i * 0.05,
            ))
        return market

    def test_run_returns_result(self):
        market = self._make_market()
        result = market.run()
        assert result is not None

    def test_winners_are_viable(self):
        market = self._make_market()
        result = market.run()
        for w in result.winners:
            assert w.is_viable()

    def test_consensus_hypothesis_is_string(self):
        market = self._make_market()
        result = market.run()
        assert isinstance(result.consensus_hypothesis, str)
        assert len(result.consensus_hypothesis) > 0

    def test_market_confidence_in_range(self):
        market = self._make_market()
        result = market.run()
        assert 0.0 <= result.market_confidence <= 1.0

    def test_rounds_positive(self):
        market = self._make_market()
        result = market.run()
        assert result.rounds >= 1

    def test_single_hypothesis_market(self):
        market = CognitiveMarket(max_rounds=3)
        market.add_hypothesis(Hypothesis("H00", "Only hypothesis", "test", 2.0, 0.8))
        result = market.run()
        assert len(result.winners) <= 1


# ── Asset Gravity ─────────────────────────────────────────────────────────────

class TestKnowledgeCosmos:
    def _make_cosmos(self):
        cosmos = KnowledgeCosmos()
        import random
        for i in range(5):
            asset = KnowledgeAsset(
                asset_id=f"K{i:02d}",
                content=f"Knowledge fact {i}",
                domain="test",
                mass=float(i + 1),
                position=(float(i), float(i)),
            )
            for _ in range(i):
                asset.verify(0.2)
            cosmos.add(asset)
        return cosmos

    def test_step_runs_without_error(self):
        cosmos = self._make_cosmos()
        cosmos.step(dt=0.1)
        assert True

    def test_find_attractors(self):
        cosmos = self._make_cosmos()
        for _ in range(3):
            cosmos.step()
        attractors = cosmos.find_attractors(threshold=2.0)
        assert isinstance(attractors, list)

    def test_decay_removes_unstable(self):
        cosmos = self._make_cosmos()
        initial = len(cosmos._assets)
        # Force some unstable
        for a in cosmos._assets[:2]:
            a.contradiction_count = 10
            a.mass = 0.1
        cosmos.decay_unstable(decay_rate=0.2)
        assert len(cosmos._assets) <= initial

    def test_summary_has_expected_keys(self):
        cosmos = self._make_cosmos()
        summary = cosmos.summary()
        assert "total_assets" in summary
        assert "stable_assets" in summary
        assert "avg_mass" in summary

    def test_verify_increases_mass(self):
        asset = KnowledgeAsset("T01", "test", "test", mass=1.0)
        original_mass = asset.mass
        asset.verify(0.5)
        assert asset.mass > original_mass

    def test_contradict_decreases_mass(self):
        asset = KnowledgeAsset("T02", "test", "test", mass=2.0)
        original_mass = asset.mass
        asset.contradict(0.3)
        assert asset.mass < original_mass


# ── Action Compiler ───────────────────────────────────────────────────────────

class TestActionCompiler:
    def setup_method(self):
        self.compiler = ActionCompiler()

    def test_compile_returns_graph(self):
        graph = self.compiler.compile("How should I build a fusion reactor startup?")
        assert graph is not None

    def test_graph_has_actions(self):
        graph = self.compiler.compile("Design a strategy for a technology startup.")
        assert graph.total_actions > 0
        assert len(graph.actions) > 0

    def test_all_actions_validated_or_rejected(self):
        graph = self.compiler.compile("Build a renewable energy company.")
        for action in graph.actions:
            assert action.status in (ActionStatus.VALIDATED, ActionStatus.REJECTED)

    def test_stages_not_empty(self):
        graph = self.compiler.compile("Build a fusion reactor startup.")
        assert len(graph.stages) > 0

    def test_overall_confidence_in_range(self):
        graph = self.compiler.compile("Design an AI safety research program.")
        assert 0.0 <= graph.overall_confidence <= 1.0

    def test_timeline_is_string(self):
        graph = self.compiler.compile("Build a fusion reactor startup.")
        assert isinstance(graph.estimated_timeline, str)

    def test_action_priorities_assigned(self):
        graph = self.compiler.compile("Build a fusion reactor startup.")
        priorities = {a.priority for a in graph.actions}
        assert len(priorities) > 1  # Should have more than one priority level

    def test_dependencies_reference_valid_ids(self):
        graph = self.compiler.compile("Build a fusion reactor startup.")
        all_ids = {a.action_id for a in graph.actions}
        for action in graph.actions:
            for dep in action.dependencies:
                assert dep in all_ids, f"Dependency {dep} not in action IDs"


# ── Temporal Scaler ───────────────────────────────────────────────────────────

class TestTemporalScaler:
    def setup_method(self):
        self.scaler = TemporalScaler()

    def test_analyze_returns_list(self):
        analyses = self.scaler.analyze("Build a fusion reactor startup.", "short")
        assert isinstance(analyses, list)
        assert len(analyses) > 0

    def test_civilizational_includes_long_layers(self):
        analyses = self.scaler.analyze("Design a 100,000-year civilization.", "civilizational")
        layers = {a.layer for a in analyses}
        assert TemporalLayer.CIVILIZATIONAL in layers

    def test_each_analysis_has_milestones(self):
        analyses = self.scaler.analyze("Build a startup.", "strategic")
        for a in analyses:
            assert len(a.key_milestones) > 0

    def test_each_analysis_has_actions(self):
        analyses = self.scaler.analyze("Build a startup.", "long")
        for a in analyses:
            assert len(a.recommended_actions) > 0

    def test_uncertainty_label_is_string(self):
        analyses = self.scaler.analyze("test", "short")
        for a in analyses:
            assert a.uncertainty_level in ("Low", "Medium", "High", "Very High")


# ── Scenario Simulator (extended) ────────────────────────────────────────────

class TestScenarioSimulatorExtended:
    def setup_method(self):
        self.sim = ScenarioSimulator()

    def test_high_stability_scenarios_first(self):
        scenarios = self.sim.simulate("test query")
        if len(scenarios) >= 2:
            assert scenarios[0].stability >= scenarios[-1].stability

    def test_scenario_descriptions_non_empty(self):
        scenarios = self.sim.simulate("fusion reactor startup")
        for s in scenarios:
            assert len(s.description) > 0
            assert len(s.outcome) > 0
            assert len(s.key_assumption) > 0

    def test_stable_threshold_filtering(self):
        scenarios = self.sim.simulate("test", n_scenarios=6)
        for threshold in (0.5, 0.7, 0.9):
            stable = self.sim.get_stable_scenarios(scenarios, threshold)
            assert all(s.stability >= threshold for s in stable)


if __name__ == "__main__":
    import subprocess
    subprocess.run(["python", "-m", "pytest", __file__, "-v"])
