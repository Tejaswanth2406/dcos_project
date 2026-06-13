<img width="1672" height="941" alt="image" src="https://github.com/user-attachments/assets/470fbdf0-6d89-42dd-b8fc-f6f6fc4aea93" />
# Dimensional Cognitive Operating System (DCOS)

A research-grade AI orchestration framework inspired by pocket dimensions, cognitive universes, and multi-layer verification.

---

## Concept

Instead of a single model producing a single output, DCOS routes every query through a set of **pocket dimensions** — isolated cognitive universes, each with its own reasoning physics, time scale, trust model, and compute budget. Results converge through a **research graph** and **verification mesh** into a validated consensus.

```
User Query
    ↓
Intent Analyzer
    ↓
Dimension Router
    ↓
Pocket Dimensions (parallel)
  ├── Physics Dimension
  ├── Economics Dimension
  ├── Engineering Dimension
  ├── Risk Dimension
  └── ... (up to 8)
    ↓
Research Graph
    ↓
Verification Mesh
    ↓
Consensus Report
```

---

## Architecture

| Layer | Module | Purpose |
|---|---|---|
| Intent Analysis | `core/intent_analyzer.py` | Decodes query into structured intent |
| Dimension Routing | `dimensions/dimension_router.py` | Selects relevant pocket dimensions |
| Pocket Dimensions | `dimensions/pocket_dimension.py` | Isolated cognitive universes |
| Research Graph | `orchestration/research_graph.py` | Synthesizes dimension outputs |
| Cognitive Market | `orchestration/cognitive_market.py` | Hypothesis competition engine |
| Asset Gravity | `orchestration/asset_gravity.py` | Knowledge mass/gravity model |
| Action Compiler | `orchestration/action_compiler.py` | Compiles goals into execution graphs |
| Verification Mesh | `verification/verification_mesh.py` | Multi-layer output verification |
| Memory Cosmos | `memory/memory_cosmos.py` | Episodic/semantic/procedural/strategic memory |
| Scenario Simulator | `simulation/scenario_simulator.py` | Scenario branch generation |
| Temporal Scaler | `simulation/temporal_scaler.py` | Multi-horizon temporal analysis |

---

## Quick Start

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the default demo

```bash
python main.py
```

### Run a specific demo

```bash
python main.py --demo fusion_reactor
python main.py --demo civilization
python main.py --demo ai_safety
python main.py --demo climate
```

### Interactive mode

```bash
python main.py --interactive
```

---

## Tools

### Dimension Inspector

Inspect the physics of any pocket dimension:

```bash
python tools/dimension_inspector.py
python tools/dimension_inspector.py --dim physics
python tools/dimension_inspector.py --compare physics economics risk
```

### Scenario Runner

Run standalone scenario simulations:

```bash
python tools/scenario_runner.py "How should I build a fusion reactor startup?"
python tools/scenario_runner.py --n 8 --threshold 0.65 "Design a 100,000-year civilization"
```

### Memory Explorer

Inspect the memory cosmos:

```bash
python tools/memory_explorer.py --stats
python tools/memory_explorer.py --search "fusion reactor"
python tools/memory_explorer.py --list episodic
```

---

## Run Tests

```bash
# Unit tests
python -m pytest tests/test_dcos.py -v

# Orchestration tests
python -m pytest tests/test_orchestration.py -v

# Integration tests (full pipeline)
python -m pytest tests/test_integration.py -v

# All tests
python -m pytest tests/ -v
```

---

## Pocket Dimension Types

| Dimension | Reasoning Style | Time Scale | Trust Model |
|---|---|---|---|
| Physics | First-principles deduction | Geological | Empirical |
| Economics | Systems and incentives | Quarterly to decadal | Market-validated |
| Engineering | Constraints and trade-offs | Project lifecycle | Specification-driven |
| Regulatory | Rule-based compliance | Policy cycles | Authority-referenced |
| Strategy | Competitive dynamics | Strategic horizon | Scenario-weighted |
| Research | Hypothesis-evidence cycles | Research program | Peer-reviewed |
| Risk | Failure mode analysis | Risk horizon | Conservative |
| Simulation | Computational modeling | Simulation epochs | Statistical |
| Creative | Divergent generation | Ideation cycles | Novelty-scored |
| Social | Social dynamics modeling | Generational | Ethnographic |
| Technology | Capability projection | Technology cycles | Empirical-benchmark |
| Environment | Systems ecology | Climate epochs | Scientific-consensus |
| Temporal | Timeline synthesis | Civilizational | Historical-pattern |

---

## Key Concepts

### Dimensional Physics
Each dimension has its own laws of reasoning. An adversarial prompt entering one dimension cannot automatically affect others.

### Cognitive Market
Hypotheses compete for confidence capital. Strong hypotheses gain compute allocation; weak ones decay. Intelligence emerges from competition.

### Asset Gravity
Knowledge has mass. High-confidence information becomes gravitationally attractive. False information decays because it lacks mass to maintain its position.

### Research Graph
A structured knowledge graph where nodes are hypotheses, evidence, and conclusions, and edges are logical relationships. Enables multi-hop reasoning and contradiction detection.

### Verification Mesh
Every output is challenged through internal consistency checks, cross-dimension contradiction detection, and adversarial challenges before producing a consensus.

### Memory Cosmos
Memory is geography — concepts are *visited*, not retrieved. Four dimensions: episodic (events), semantic (facts), procedural (skills), strategic (goals).

---

## Project Structure

```
dcos/
├── main.py                          # Entry point
├── requirements.txt
├── setup.py
├── README.md
├── core/
│   ├── dcos_engine.py               # Main orchestrator
│   └── intent_analyzer.py           # Query intent analysis
├── dimensions/
│   ├── pocket_dimension.py          # Isolated cognitive universes
│   └── dimension_router.py          # Dimension selection
├── orchestration/
│   ├── research_graph.py            # Knowledge graph synthesis
│   ├── cognitive_market.py          # Hypothesis competition
│   ├── asset_gravity.py             # Knowledge mass model
│   └── action_compiler.py           # Goal-to-action compilation
├── verification/
│   └── verification_mesh.py         # Multi-layer verification
├── memory/
│   └── memory_cosmos.py             # Persistent multi-dimensional memory
├── simulation/
│   ├── scenario_simulator.py        # Scenario branch generation
│   └── temporal_scaler.py           # Multi-horizon temporal analysis
├── tools/
│   ├── dimension_inspector.py       # CLI: inspect dimension physics
│   ├── scenario_runner.py           # CLI: run scenario simulations
│   └── memory_explorer.py           # CLI: explore memory cosmos
└── tests/
    ├── test_dcos.py                 # Unit tests: core components
    ├── test_orchestration.py        # Unit tests: orchestration & simulation
    └── test_integration.py          # Integration tests: full pipeline
```

---

## Theoretical Background

This framework implements concepts from the "Dimensional Cognitive Operating System" architecture:

- **Pocket Dimensions** → Isolated latent subspaces dedicated to specific domains
- **Temporal Compression** → Internal dimensions operating at different subjective time scales
- **Asset Gravity** → Knowledge as a gravitational system where confidence = mass
- **Cognitive Market** → Intelligence emerging from hypothesis competition
- **Reality Engine** → Queries spawning temporary cognitive universes that evolve toward stable solutions
- **Verification Economy** → Truth emerging through repeated adversarial challenge

The architecture draws inspiration from Mixture-of-Experts (MoE), Hierarchical Memory Systems, RAG, Multi-agent AI, and Modular Neural Networks — while pushing toward a unified framework where dimensions are the primary abstraction.
