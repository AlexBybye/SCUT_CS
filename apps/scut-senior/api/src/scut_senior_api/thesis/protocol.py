"""Reproducible settings for the two thesis arms. No environment dumps or identities."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from ..agent_loop import AgentBudget


def pipeline_id() -> str:
    # HEAD alone does not identify experiments run from an uncommitted tree.
    root = Path(__file__).resolve().parents[1]
    h = hashlib.sha256()
    for file in sorted(root.rglob("*.py")):
        h.update(file.relative_to(root).as_posix().encode())
        h.update(b"\0")
        h.update(hashlib.sha256(file.read_bytes()).digest())
    return h.hexdigest()


def configuration(settings):
    budget = AgentBudget()
    active = settings.corpus_store_path / "active.json"
    pointer = active.read_bytes()
    return {
        "pipeline_sha256": pipeline_id(),
        "active_sha256": hashlib.sha256(pointer).hexdigest(),
        "corpus_version": json.loads(pointer)["active_corpus_version"],
        "ranking": settings.retrieval_ranking_strategy,
        "dense": settings.dense_retrieval_enabled,
        "embedding": settings.onnx_embedding_model_id,
        "engine": settings.vector_search_engine,
        "min_score": settings.retrieval_min_score,
        "answer_temperature": 0.2, "answer_max_tokens": 16384,
        "decision_temperature": 0.1, "decision_max_tokens": 1800,
        "decision_timeout_cap_seconds": 25,
        "answer_and_decision_cap": budget.max_answer_calls,
        "rewrite_cap": budget.max_query_rewrite,
        "search_cap": budget.max_retrieval_rounds,
        "wall_time_cap_seconds": budget.max_runtime_seconds,
    }
