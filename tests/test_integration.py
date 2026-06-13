"""
Integration tests — Full DCOS pipeline end-to-end.
Run with: python -m pytest tests/test_integration.py -v
"""

import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.dcos_engine import DCOSEngine, DCOSResult


class TestDCOSIntegration:
    def setup_method(self):
        self.engine = DCOSEngine()
        asyncio.run(self.engine.initialize())

    def _run(self, query: str) -> DCOSResult:
        return asyncio.run(self.engine.process(query))

    def test_fusion_reactor_query(self):
        result = self._run("How should I build a fusion reactor startup?")
        assert isinstance(result, DCOSResult)
        assert result.consensus
        assert len(result.dimensions_activated) >= 2

    def test_civilization_query(self):
        result = self._run("Design a civilization that survives for 100,000 years.")
        assert result.confidence_score > 0
        assert result.verification_passed is not None

    def test_climate_query(self):
        result = self._run(
            "Design a comprehensive strategy to achieve net-zero carbon emissions by 2050."
        )
        assert len(result.dimension_outputs) >= 2
        assert "environment" in result.dimensions_activated or "strategy" in result.dimensions_activated

    def test_result_has_research_graph(self):
        result = self._run("What is the best approach to AI safety?")
        assert "node_count" in result.research_graph
        assert "dimensions" in result.research_graph

    def test_execution_time_recorded(self):
        result = self._run("How do I start a technology company?")
        assert result.execution_time > 0

    def test_session_id_assigned(self):
        result = self._run("Simple test query.")
        assert result.session_id
        assert len(result.session_id) > 0

    def test_confidence_in_range(self):
        result = self._run("Explain quantum computing strategy for a startup.")
        assert 0.0 <= result.confidence_score <= 1.0
        assert 0.0 <= result.evidence_score <= 1.0

    def test_consensus_is_non_empty_string(self):
        result = self._run("What is the most important technology of the next decade?")
        assert isinstance(result.consensus, str)
        assert len(result.consensus) > 100  # Should be a substantive report

    def test_warnings_is_list(self):
        result = self._run("How do I build a nuclear fusion startup with full regulatory compliance?")
        assert isinstance(result.warnings, list)

    def test_dimension_outputs_match_activated(self):
        result = self._run("Design a strategy for a fusion energy startup.")
        assert set(result.dimension_outputs.keys()) == set(result.dimensions_activated)


if __name__ == "__main__":
    import subprocess
    subprocess.run(["python", "-m", "pytest", __file__, "-v", "--tb=short"])
