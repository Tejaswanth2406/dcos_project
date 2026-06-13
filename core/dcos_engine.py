"""
DCOS Engine — The Meta-Orchestrator
Coordinates all dimensions, verification, memory, and simulation layers.
"""

import asyncio
import time
import uuid
from dataclasses import dataclass, field
from typing import Any
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn

from dimensions.dimension_router import DimensionRouter
from dimensions.pocket_dimension import PocketDimension, DimensionType
from orchestration.research_graph import ResearchGraph
from verification.verification_mesh import VerificationMesh
from memory.memory_cosmos import MemoryCosmos
from core.intent_analyzer import IntentAnalyzer

console = Console()


@dataclass
class DCOSResult:
    query: str
    session_id: str
    dimensions_activated: list[str]
    research_graph: dict
    consensus: str
    confidence_score: float
    evidence_score: float
    verification_passed: bool
    execution_time: float
    dimension_outputs: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


class DCOSEngine:
    """
    The central intelligence of the DCOS.

    Architecture:
        User Query
            ↓
        Intent Analyzer
            ↓
        Dimension Router
            ↓
        Pocket Dimensions (parallel)
            ↓
        Research Graph
            ↓
        Verification Mesh
            ↓
        Consensus Formation
            ↓
        DCOSResult
    """

    def __init__(self):
        self.session_id = str(uuid.uuid4())[:8]
        self.router = DimensionRouter()
        self.verification = VerificationMesh()
        self.memory = MemoryCosmos()
        self.intent_analyzer = IntentAnalyzer()
        self._initialized = False

    async def initialize(self):
        """Warm up all subsystems."""
        console.print("[dim]Initializing DCOS subsystems...[/dim]")
        await asyncio.gather(
            self.memory.initialize(),
            self.router.initialize(),
            self.verification.initialize(),
        )
        self._initialized = True
        console.print("[green]✓ DCOS online[/green]\n")

    async def process(self, query: str) -> DCOSResult:
        """
        Full DCOS pipeline:
        1. Analyze intent
        2. Route to appropriate dimensions
        3. Spawn pocket dimensions in parallel
        4. Build research graph
        5. Verify outputs
        6. Form consensus
        """
        start_time = time.time()
        session_id = str(uuid.uuid4())[:8]

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TimeElapsedColumn(),
            console=console,
            transient=True,
        ) as progress:

            # Stage 1: Intent Analysis
            task = progress.add_task("[cyan]Analyzing intent...", total=7)
            intent = await self.intent_analyzer.analyze(query)
            progress.advance(task)

            # Stage 2: Dimension Selection
            progress.update(task, description="[cyan]Routing to dimensions...")
            dimension_types = await self.router.select_dimensions(intent)
            progress.advance(task)

            # Stage 3: Spawn Pocket Dimensions
            progress.update(task, description=f"[cyan]Spawning {len(dimension_types)} pocket dimensions...")
            dimensions = [PocketDimension(dt, query, intent) for dt in dimension_types]
            progress.advance(task)

            # Stage 4: Parallel Dimension Processing
            progress.update(task, description="[cyan]Running parallel cognitive universes...")
            dimension_tasks = [dim.evolve() for dim in dimensions]
            dimension_results = await asyncio.gather(*dimension_tasks)
            progress.advance(task)

            # Stage 5: Build Research Graph
            progress.update(task, description="[cyan]Constructing research graph...")
            graph = ResearchGraph(query, intent)
            for dim, result in zip(dimensions, dimension_results):
                graph.add_dimension_output(dim.dimension_type, result)
            graph_data = graph.synthesize()
            progress.advance(task)

            # Stage 6: Verification
            progress.update(task, description="[cyan]Running verification mesh...")
            verification_result = await self.verification.verify(
                query, dimension_results, graph_data
            )
            progress.advance(task)

            # Stage 7: Consensus Formation
            progress.update(task, description="[cyan]Forming consensus...")
            consensus = graph.form_consensus(verification_result)
            await self.memory.store(query, consensus, session_id)
            progress.advance(task)

        execution_time = time.time() - start_time

        return DCOSResult(
            query=query,
            session_id=session_id,
            dimensions_activated=[d.dimension_type.value for d in dimensions],
            research_graph=graph_data,
            consensus=consensus,
            confidence_score=verification_result.confidence,
            evidence_score=verification_result.evidence_score,
            verification_passed=verification_result.passed,
            execution_time=execution_time,
            dimension_outputs={
                d.dimension_type.value: r
                for d, r in zip(dimensions, dimension_results)
            },
            warnings=verification_result.warnings,
        )
