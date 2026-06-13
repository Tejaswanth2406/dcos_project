"""
Action Compiler — Compiles goals into executable action plans.

Knowledge World → Action Projection Engine → Action Space → Real World

Actions pass through validation layers before execution.
This separation increases reliability: knowing and acting are distinct processes.
"""

from dataclasses import dataclass, field
from enum import Enum
import uuid


class ActionStatus(Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    REJECTED = "rejected"
    EXECUTING = "executing"
    COMPLETE = "complete"
    FAILED = "failed"


class ActionPriority(Enum):
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4


@dataclass
class Action:
    action_id: str
    title: str
    description: str
    priority: ActionPriority
    dependencies: list[str] = field(default_factory=list)
    status: ActionStatus = ActionStatus.PENDING
    confidence: float = 0.8
    risk_score: float = 0.2
    estimated_effort: str = "unknown"
    owner: str = "unassigned"
    tags: list[str] = field(default_factory=list)

    @property
    def is_executable(self) -> bool:
        return (
            self.status == ActionStatus.VALIDATED
            and self.confidence >= 0.6
            and self.risk_score < 0.8
        )


@dataclass
class ExecutionGraph:
    graph_id: str
    goal: str
    actions: list[Action]
    stages: list[list[str]]   # action_ids grouped by parallel execution stage
    total_actions: int
    estimated_timeline: str
    overall_confidence: float
    overall_risk: float


class ActionCompiler:
    """
    Compiles a high-level goal into a staged, validated execution graph.

    Compilation stages:
      Goal → Strategy → Tasks → Dependencies → Resources → Execution Graph
    """

    def compile(self, goal: str, context: dict | None = None) -> ExecutionGraph:
        """Compile a goal into an execution graph."""
        ctx = context or {}
        raw_actions = self._decompose_goal(goal, ctx)
        validated = self._validate_actions(raw_actions)
        stages = self._resolve_dependencies(validated)
        timeline = self._estimate_timeline(validated)
        overall_conf = sum(a.confidence for a in validated) / max(len(validated), 1)
        overall_risk = max((a.risk_score for a in validated), default=0.0)

        return ExecutionGraph(
            graph_id=str(uuid.uuid4())[:8],
            goal=goal,
            actions=validated,
            stages=stages,
            total_actions=len(validated),
            estimated_timeline=timeline,
            overall_confidence=round(overall_conf, 3),
            overall_risk=round(overall_risk, 3),
        )

    def _decompose_goal(self, goal: str, ctx: dict) -> list[Action]:
        """Decompose a goal into concrete actions."""
        lower = goal.lower()
        actions = []

        # Discovery actions
        actions.append(Action(
            action_id="A01",
            title="Feasibility Analysis",
            description=f"Conduct structured feasibility analysis for: {goal[:60]}",
            priority=ActionPriority.CRITICAL,
            confidence=0.90,
            risk_score=0.10,
            estimated_effort="2-4 weeks",
            tags=["research", "planning"],
        ))

        # Stakeholder actions
        actions.append(Action(
            action_id="A02",
            title="Stakeholder Mapping",
            description="Identify and map all key stakeholders, dependencies, and decision-makers.",
            priority=ActionPriority.HIGH,
            dependencies=["A01"],
            confidence=0.85,
            risk_score=0.15,
            estimated_effort="1-2 weeks",
            tags=["planning", "people"],
        ))

        # Domain-specific actions
        if any(w in lower for w in ("build", "develop", "create", "design")):
            actions.append(Action(
                action_id="A03",
                title="Technical Architecture",
                description="Define technical architecture, constraints, and validation criteria.",
                priority=ActionPriority.HIGH,
                dependencies=["A01"],
                confidence=0.82,
                risk_score=0.25,
                estimated_effort="3-6 weeks",
                tags=["engineering", "design"],
            ))

        if any(w in lower for w in ("startup", "invest", "fund", "capital", "market")):
            actions.append(Action(
                action_id="A04",
                title="Financial Modeling",
                description="Build financial model covering capital requirements, milestones, and return scenarios.",
                priority=ActionPriority.HIGH,
                dependencies=["A01"],
                confidence=0.78,
                risk_score=0.30,
                estimated_effort="2-3 weeks",
                tags=["economics", "finance"],
            ))

        if any(w in lower for w in ("regulation", "legal", "compliance", "permit", "license")):
            actions.append(Action(
                action_id="A05",
                title="Regulatory Pathway",
                description="Map the regulatory approval pathway and engage relevant authorities.",
                priority=ActionPriority.HIGH,
                dependencies=["A01", "A02"],
                confidence=0.75,
                risk_score=0.40,
                estimated_effort="4-8 weeks",
                tags=["regulatory", "legal"],
            ))

        # Risk action (always include)
        actions.append(Action(
            action_id="A06",
            title="Risk Register",
            description="Build a comprehensive risk register with mitigation strategies.",
            priority=ActionPriority.MEDIUM,
            dependencies=["A01", "A02"],
            confidence=0.88,
            risk_score=0.10,
            estimated_effort="1-2 weeks",
            tags=["risk", "planning"],
        ))

        # Execution action
        actions.append(Action(
            action_id="A07",
            title="Pilot Execution",
            description="Execute a time-boxed, resource-constrained pilot to validate core assumptions.",
            priority=ActionPriority.MEDIUM,
            dependencies=[a.action_id for a in actions],
            confidence=0.72,
            risk_score=0.35,
            estimated_effort="8-16 weeks",
            tags=["execution", "validation"],
        ))

        return actions

    def _validate_actions(self, actions: list[Action]) -> list[Action]:
        """Validate each action and set its status."""
        for action in actions:
            if action.confidence >= 0.6 and action.risk_score < 0.8:
                action.status = ActionStatus.VALIDATED
            else:
                action.status = ActionStatus.REJECTED
        return actions

    def _resolve_dependencies(self, actions: list[Action]) -> list[list[str]]:
        """
        Resolve dependencies and group actions into parallel execution stages.
        Stage 0 = no dependencies, Stage 1 = depends on Stage 0, etc.
        """
        id_to_action = {a.action_id: a for a in actions}
        stage_map: dict[str, int] = {}

        def get_stage(aid: str) -> int:
            if aid in stage_map:
                return stage_map[aid]
            action = id_to_action.get(aid)
            if not action or not action.dependencies:
                stage_map[aid] = 0
                return 0
            max_dep_stage = max(
                get_stage(dep) for dep in action.dependencies if dep in id_to_action
            ) if action.dependencies else -1
            stage_map[aid] = max_dep_stage + 1
            return stage_map[aid]

        for action in actions:
            get_stage(action.action_id)

        max_stage = max(stage_map.values(), default=0)
        stages: list[list[str]] = [[] for _ in range(max_stage + 1)]
        for aid, stage in stage_map.items():
            stages[stage].append(aid)

        return [s for s in stages if s]

    def _estimate_timeline(self, actions: list[Action]) -> str:
        """Estimate overall timeline from individual action estimates."""
        counts = {"week": 0, "month": 0}
        for action in actions:
            effort = action.estimated_effort.lower()
            if "week" in effort:
                parts = effort.replace("weeks", "").replace("week", "").strip().split("-")
                try:
                    weeks = sum(int(p.strip()) for p in parts) / len(parts)
                    counts["week"] += weeks
                except ValueError:
                    counts["week"] += 4
            elif "month" in effort:
                counts["month"] += 2

        total_weeks = counts["week"] + counts["month"] * 4
        if total_weeks < 8:
            return f"~{int(total_weeks)} weeks"
        elif total_weeks < 26:
            return f"~{int(total_weeks / 4)} months"
        else:
            return f"~{int(total_weeks / 52 * 10) / 10} years"
