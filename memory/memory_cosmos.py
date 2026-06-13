"""
Memory Cosmos — A multi-dimensional memory system.

Dimensions:
  Episodic  — stores interactions and events
  Semantic  — stores facts and knowledge
  Procedural — stores workflows and skills
  Strategic  — stores long-term goals

Memory is treated as geography: concepts are visited, not retrieved.
"""

import json
import os
import time
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path


class MemoryType(Enum):
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    PROCEDURAL = "procedural"
    STRATEGIC = "strategic"


@dataclass
class MemoryRecord:
    memory_id: str
    memory_type: MemoryType
    query: str
    summary: str
    session_id: str
    timestamp: float
    confidence: float = 0.9
    access_count: int = 0
    tags: list[str] = field(default_factory=list)


class MemoryCosmos:
    """
    Persistent multi-dimensional memory store.
    Saves to JSON files in a local 'memory_store/' directory.
    """

    def __init__(self, storage_path: str = "memory_store"):
        self.storage_path = Path(storage_path)
        self._memories: dict[MemoryType, list[MemoryRecord]] = {
            mt: [] for mt in MemoryType
        }

    async def initialize(self):
        """Load existing memories from disk."""
        self.storage_path.mkdir(exist_ok=True)
        for mt in MemoryType:
            path = self.storage_path / f"{mt.value}.json"
            if path.exists():
                try:
                    with open(path) as f:
                        records = json.load(f)
                    self._memories[mt] = [
                        MemoryRecord(
                            memory_id=r["memory_id"],
                            memory_type=MemoryType(r["memory_type"]),
                            query=r["query"],
                            summary=r["summary"],
                            session_id=r["session_id"],
                            timestamp=r["timestamp"],
                            confidence=r.get("confidence", 0.9),
                            access_count=r.get("access_count", 0),
                            tags=r.get("tags", []),
                        )
                        for r in records
                    ]
                except (json.JSONDecodeError, KeyError):
                    self._memories[mt] = []

    async def store(self, query: str, consensus: str, session_id: str):
        """Store a new episodic memory and extract semantic fragments."""
        import uuid

        # Episodic: the full interaction
        episodic = MemoryRecord(
            memory_id=str(uuid.uuid4())[:8],
            memory_type=MemoryType.EPISODIC,
            query=query,
            summary=consensus[:500] + "..." if len(consensus) > 500 else consensus,
            session_id=session_id,
            timestamp=time.time(),
            tags=self._extract_tags(query),
        )
        self._memories[MemoryType.EPISODIC].append(episodic)

        # Semantic: key facts distilled
        semantic = MemoryRecord(
            memory_id=str(uuid.uuid4())[:8],
            memory_type=MemoryType.SEMANTIC,
            query=query,
            summary=f"Analysis of: {query[:100]}",
            session_id=session_id,
            timestamp=time.time(),
            tags=self._extract_tags(query),
        )
        self._memories[MemoryType.SEMANTIC].append(semantic)

        await self._persist()

    async def search(self, query: str, memory_type: MemoryType | None = None) -> list[MemoryRecord]:
        """Simple keyword search across memory dimensions."""
        query_words = set(query.lower().split())
        results = []
        search_types = [memory_type] if memory_type else list(MemoryType)

        for mt in search_types:
            for record in self._memories[mt]:
                record_words = set(record.query.lower().split())
                if query_words & record_words:
                    record.access_count += 1
                    results.append(record)

        return sorted(results, key=lambda r: r.timestamp, reverse=True)[:5]

    def get_stats(self) -> dict:
        return {
            mt.value: len(records)
            for mt, records in self._memories.items()
        }

    def _extract_tags(self, text: str) -> list[str]:
        tag_keywords = [
            "fusion", "reactor", "startup", "ai", "climate", "civilization",
            "energy", "research", "safety", "strategy", "economics"
        ]
        return [w for w in tag_keywords if w in text.lower()]

    async def _persist(self):
        """Save all memories to disk."""
        for mt, records in self._memories.items():
            path = self.storage_path / f"{mt.value}.json"
            data = [
                {
                    "memory_id": r.memory_id,
                    "memory_type": r.memory_type.value,
                    "query": r.query,
                    "summary": r.summary,
                    "session_id": r.session_id,
                    "timestamp": r.timestamp,
                    "confidence": r.confidence,
                    "access_count": r.access_count,
                    "tags": r.tags,
                }
                for r in records[-100:]  # Keep last 100 per type
            ]
            with open(path, "w") as f:
                json.dump(data, f, indent=2)
