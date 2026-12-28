from __future__ import annotations

import hashlib
import json
import threading
from dataclasses import dataclass, replace
from pathlib import Path
from time import perf_counter
from typing import Any, Literal, Sequence

from scut_senior_worker.corpus_builder import (
    CorpusBuildError,
    _candidate_directory,
    _load_active,
    _read_json,
    _require_active_candidate_binding,
    _require_version,
    validate_candidate,
)

from ..bm25f import BM25FIndex
from ..embedding import EmbeddingProvider
from ..fusion import reciprocal_rank_fusion
from ..ports import CapabilityUnavailable, RetrievalBatch, RetrievedSource, fingerprint
from ..query_variants import build_query_variants
from ..retrieval_anchors import find_exact_anchor_matches
from .onnx_reranker import OnnxReranker
from ..runtime.evidence_selection import EvidenceRequest, allowed_content, choose_evidence, has_locator, locator_matches
from ..rule_rerank import hybrid_rank, protected_rrf_rerank, rule_rerank
from ..study_retrieval import alias_query, indexed_candidates, legacy_study_index
from ..vector_store import VectorStore
from ..vector_search import VectorSnapshotCache, VectorSnapshotKey


_DISABLED_PREFIX = "course is disabled or unavailable:"
# BM25F relevance floor (PLAN-2 阶段一 步骤 2): drops incidental n-gram
# collisions so weak-noise candidates never reach the citation guard; an empty
# result -> honest insufficient_evidence. Recalibrated from the P0 golden set
# (see retrieval_eval.py), no longer the iteration-1 integer weighted-overlap 6.
_DEFAULT_MIN_SCORE = 1.0


@dataclass(frozen=True, slots=True)
class _CourseSearchInput:
    course_id: str
    corpus_version: str
    course_pack_version: str
    sources: tuple[RetrievedSource, ...]
    study_index: dict
    indexed: bool


class LocalCorpusRetrievalGateway:
    """Version-bound lexical and dense retrieval over validated course packs."""

    def __init__(
        self,
        store_root: Path,
        *,
        limit: int = 5,
        production_evidence: bool = False,
        reranker_path: Path | None = None,
        min_score: float = _DEFAULT_MIN_SCORE,
        embedding: EmbeddingProvider | None = None,
        vector_search_engine: Literal["scalar", "matrix"] = "matrix",
        vector_snapshot_cache_bytes: int = 256 * 1024 * 1024,
        ranking_strategy: Literal["lexical_first_v1", "protected_rrf_v1", "hybrid_v2", "hybrid_v3"] = (
            "hybrid_v2"
        ),
        ledger: Any | None = None,
    ):
        if isinstance(limit, bool) or not 1 <= limit <= 20:
            raise ValueError("local corpus retrieval limit must be between 1 and 20")
        if isinstance(min_score, bool) or not isinstance(min_score, (int, float)):
            raise ValueError("local corpus retrieval min score must be a number")
        if min_score < 0:
            raise ValueError("local corpus retrieval min score must be >= 0")
        if vector_search_engine not in {"scalar", "matrix"}:
            raise ValueError("vector search engine must be scalar or matrix")
        if ranking_strategy not in {"lexical_first_v1", "protected_rrf_v1", "hybrid_v2", "hybrid_v3"}:
            raise ValueError(
                "ranking strategy must be lexical_first_v1, protected_rrf_v1 hybrid_v2 or hybrid_v3"
            )
        self.store_root = store_root.resolve()
        self.limit = limit
        self.production_evidence = production_evidence
        self.reranker = (
            OnnxReranker(reranker_path)
            if reranker_path is not None and all((reranker_path / name).is_file()
                                                for name in ("model.onnx", "tokenizer.json"))
            else None
        )
        self.min_score = float(min_score)
        # Optional dense leg (PLAN-2 阶段一 步骤 3). ``None`` keeps the gateway
        # lexical-only; the dense leg is only exercised when a provider is wired
        # AND the corpus carries a matching ``-e{model}`` version segment.
        self.embedding = embedding
        self.vector_search_engine = vector_search_engine
        self.ranking_strategy = ranking_strategy
        # Optional gateway-boundary cost recorder (P05). ``None`` keeps the
        # gateway silent; when set it sees exactly one row per real search
        # call — a two-legged (lexical + dense) search is one gateway search.
        self.ledger = ledger
        self._vector_snapshots = VectorSnapshotCache(
            max_bytes=vector_snapshot_cache_bytes
        )
        # Full-candidate validation is memoized per active-pointer value (see
        # _load_active_course); these slots are guarded for the FastAPI
        # threadpool, where availability checks run concurrently.
        self._cache_lock = threading.Lock()
        self._validated_pointer_key: bytes | None = None
        self._validated_candidate: Path | None = None
        # BM25F inverted index per course, keyed by corpus_version (candidates
        # are immutable, so a cached index stays valid until activation/rollback
        # moves the pointer to a different version).
        self._index_cache: dict[str, tuple[str, BM25FIndex]] = {}
        self._study_cache: dict[str, tuple[str, dict]] = {}
        # Only hints for fast location; never cache authorization or reuse text.
        self._chunk_hints: dict[str, str] = {}

    def _load_active_course(
        self, course_id: str, *, pointer: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """``load_active_course`` semantics, amortizing full validation.

        The activated candidate directory is immutable by contract (activation
        and rollback always write a new candidate and a fresh ``active.json``),
        so the expensive whole-candidate ``validate_candidate`` pass only needs
        to run once per active-pointer value. Re-running it on every call made
        each availability check pay O(candidate) cost — with the current
        activated corpus that is seconds per course, which turned every course
        listing into minutes and starved the API threadpool. The memoization
        key is a digest of the parsed pointer itself, so activation, rollback,
        or a course-switch flip forces exactly one fresh validation; malformed
        or missing pointer state keeps failing closed on every call.
        """
        course = _require_version(course_id, "course_id")
        pointer = pointer if pointer is not None else _load_active(self.store_root)
        if pointer["course_switches"].get(course) is not True:
            raise CorpusBuildError(f"course is disabled or unavailable: {course}")
        candidate = _candidate_directory(
            self.store_root.resolve(), pointer["active_corpus_version"]
        )
        pointer_key = _active_pointer_key(pointer)
        with self._cache_lock:
            validated = (
                self._validated_candidate
                if pointer_key == self._validated_pointer_key
                else None
            )
        if validated is None:
            # Dense identity is checked when the vector file is opened below;
            # keep that explicit ValueError visible to callers. Full candidate
            # validation (including vector completeness) remains available to
            # the corpus build/activation gates.
            validate_candidate(candidate, check_vectors=False)
            with self._cache_lock:
                self._validated_pointer_key = pointer_key
                self._validated_candidate = candidate
        # The per-call tail (metadata binding + course index read) stays fresh:
        # both are cheap local reads, and the binding check keeps failing closed
        # if metadata and the active pointer ever disagree.
        metadata = _read_json(candidate / "metadata.json")
        _require_active_candidate_binding(pointer, metadata)
        return _read_json(candidate / "courses" / f"{course}.json")

    def is_course_available(self, course_id: str) -> bool:
        try:
            self._load_active_course(course_id)
        except CorpusBuildError as exc:
            if str(exc).startswith(_DISABLED_PREFIX):
                return False
            raise _unavailable() from None
        except (OSError, ValueError, TypeError):
            raise _unavailable() from None
        return True

    def reopen(self, course_id: str, corpus_version: str, pack_version: str | None,
               keys: list[str]) -> RetrievalBatch | None:
        started = perf_counter()
        batch = None
        try:
            batch = self._reopen(course_id, corpus_version, pack_version, keys)
            return batch
        finally:
            if self.ledger is not None:
                self.ledger.record(kind="reread", phase="a3", success=batch is not None,
                                   attempts=1, elapsed_ms=int((perf_counter()-started)*1000),
                                   details={"chunk_keys": list(keys)})

    def _reopen(self, course_id, corpus_version, pack_version, keys) -> RetrievalBatch | None:
        """Read the current authorized pack again without ranking or embedding."""
        if not keys or len(keys) > 8 or len(set(keys)) != len(keys):
            return None
        pointer = _load_active(self.store_root)
        current = self._load_active_course(course_id, pointer=pointer)
        if (current["corpus_version"] != corpus_version
                or _load_course_pack_version(self.store_root, corpus_version, course_id) != pack_version):
            return None
        batch = RetrievalBatch((), corpus_version, pack_version)
        wanted = set(keys)
        with self._cache_lock:
            hints = {self._chunk_hints.get(key) for key in keys}
        found = {}
        for raw in current["chunks"]:
            if None not in hints and raw["chunk_id"] not in hints:
                continue
            source = _source_from_chunk(raw, course_id)
            if (self.ranking_strategy == "hybrid_v2" and not (
                isinstance(current.get("study_index"), dict) and all(
                    isinstance(current["study_index"].get(name), dict)
                    for name in ("parents", "concepts", "coverage", "metadata")))):
                from scut_senior_worker.structure_index import _role
                source = replace(source, evidence_role=_role(source.text, {"source_title": source.source_title}))
            key = fingerprint(batch, source)
            if key in wanted:
                if key in found:
                    return None
                found[key] = source
        if (wanted != set(found) or
                _active_pointer_key(_load_active(self.store_root)) != _active_pointer_key(pointer)):
            return None
        return RetrievalBatch(tuple(found[k] for k in keys), corpus_version, pack_version)

    def search(self, course_ids: list[str], query: str, *, original: str = "", evidence: EvidenceRequest = EvidenceRequest()) -> RetrievalBatch:
        started = perf_counter()
        success = False
        error_name: str | None = None
        details: dict[str, Any] = {
            "courses": len(course_ids),
            "query_chars": len(query),
        }
        try:
            batch = self._search_impl(course_ids, query, details, original=original, evidence=evidence)
        except Exception as exc:  # noqa: BLE001 - the attempt row must survive
            error_name = type(exc).__name__
            raise
        else:
            # Cache locations only. Even outside experiments, rereads should
            # not hash the entire course. Every hit is checked against live text.
            keys = [fingerprint(batch, s) for s in batch.sources]
            if self.ledger is not None:
                details["chunk_keys"] = keys
            with self._cache_lock:
                for key, src in zip(keys, batch.sources, strict=True):
                    self._chunk_hints[key] = src.chunk_id
                while len(self._chunk_hints) > 512:
                    self._chunk_hints.pop(next(iter(self._chunk_hints)))
            success = True
            return batch
        finally:
            if self.ledger is not None:
                # One two-legged (lexical + dense) search is ONE gateway search;
                # lexical/dense sub-steps stay in details and are never priced
                # as separate gateway rows. usage is None: this gateway is
                # local-only and reports no token usage.
                self.ledger.record(
                    kind="gateway_search",
                    phase="retrieval",
                    success=success,
                    attempts=1,
                    elapsed_ms=int((perf_counter() - started) * 1000),
                    usage=None,
                    error=error_name,
                    details=details,
                )

    def _search_impl(
        self, course_ids: list[str], query: str, details: dict[str, Any], *, original: str = "",
        evidence: EvidenceRequest = EvidenceRequest()
    ) -> RetrievalBatch:
        if (
            not course_ids
            or len(course_ids) != len(set(course_ids))
            or any(not course_id for course_id in course_ids)
        ):
            raise CapabilityUnavailable(
                "retrieval",
                "local corpus retrieval requires a non-empty unique course set",
            )
        try:
            pointer = _load_active(self.store_root)
            pointer_key = _active_pointer_key(pointer)
            inputs = [
                self._prepare_course_input(course_id, pointer=pointer)
                for course_id in course_ids
            ]
        except CorpusBuildError:
            raise _unavailable() from None
        except (json.JSONDecodeError, KeyError, OSError, TypeError, ValueError):
            raise _unavailable() from None

        corpus_versions = {item.corpus_version for item in inputs}
        if len(corpus_versions) != 1:
            raise _unavailable()
        variants_by_course = {
            item.course_id: build_query_variants(item.course_id, query)
            for item in inputs
        }
        if self.ranking_strategy == "hybrid_v3":
            variants_by_course = {item.course_id: (query,) for item in inputs}
        elif original and original.strip() != query.strip():
            for key, variants in variants_by_course.items():
                # Share one active snapshot, index and embedding batch. The
                # expansion dictionary never crowds out the student's words.
                variants_by_course[key] = tuple(dict.fromkeys(
                    (variants[0], original.strip(), *variants[1:])
                ))[:3]
        details["query_variants"] = sum(
            len(variants) for variants in variants_by_course.values()
        )
        vectors_by_query = self._embed_request_variants(variants_by_course.values())
        details["dense_embed_batches"] = 1 if self.embedding is not None else 0
        details["lexical_subsearches"] = sum(
            len(_lexical_variants(item.course_id, query, original, variants_by_course[item.course_id]))
            if self.ranking_strategy == "hybrid_v2" else len(variants_by_course[item.course_id])
            for item in inputs
        )
        details["ranking"] = self.ranking_strategy
        ranks = []
        study_rows = []
        details["legs"] = ranks
        batches = [
            self._search_course(
                item,
                query,
                variants_by_course[item.course_id],
                vectors_by_query,
                ranks, original=original, study_rows=study_rows, evidence=evidence,
            )
            for item in inputs
        ]
        # A result must never combine chunks from before and after an activation
        # or course-switch update. Cached vector matrices remain safe because
        # this pointer check still occurs on every request.
        if _active_pointer_key(_load_active(self.store_root)) != pointer_key:
            raise CapabilityUnavailable(
                "retrieval", "active corpus changed while retrieval was running"
            )
        merged = _round_robin_sources(batches, limit=self.limit)
        diagnostics = _merge_diagnostics(study_rows) if self.ranking_strategy == "hybrid_v2" else {}
        if self.ranking_strategy == "hybrid_v3":
            diagnostics = {"reranking": ranks}
        return RetrievalBatch(
            tuple(merged),
            inputs[0].corpus_version,
            inputs[0].course_pack_version,
            diagnostics,
        )

    def _prepare_course_input(
        self, course_id: str, *, pointer: dict[str, Any]
    ) -> _CourseSearchInput:
        course_index = self._load_active_course(course_id, pointer=pointer)
        corpus_version = course_index["corpus_version"]
        raw_chunks = course_index["chunks"]
        if not isinstance(corpus_version, str) or not corpus_version:
            raise ValueError("invalid corpus version")
        if not isinstance(raw_chunks, list):
            raise ValueError("invalid chunk collection")
        sources = tuple(_source_from_chunk(chunk, course_id) for chunk in raw_chunks)
        study_index = course_index.get("study_index")
        indexed = (isinstance(study_index, dict) and all(
            isinstance(study_index.get(key), dict)
            for key in ("parents", "concepts", "coverage", "metadata")
        ))
        if self.ranking_strategy == "hybrid_v2" and not indexed:
            with self._cache_lock:
                cached = self._study_cache.get(course_id)
            if cached is None or cached[0] != corpus_version:
                fallback = legacy_study_index(sources)
                with self._cache_lock:
                    self._study_cache[course_id] = (corpus_version, fallback)
                study_index = fallback
            else:
                study_index = cached[1]
        if not isinstance(study_index, dict):
            study_index = {}
        if self.ranking_strategy == "hybrid_v2" and not indexed:
            # Legacy inferred roles guide retrieval only; coverage is incomplete.
            role_map = {key: role for role, keys in study_index.get("metadata", {}).get("role", {}).items() for key in keys}
            sources = tuple(replace(source, evidence_role=role_map.get(source.chunk_id, "other")) for source in sources)
        return _CourseSearchInput(
            course_id=course_id,
            corpus_version=corpus_version,
            course_pack_version=_load_course_pack_version(
                self.store_root, corpus_version, course_id
            ),
            sources=sources,
            study_index=study_index,
            indexed=indexed,
        )

    def _embed_request_variants(
        self, variants_by_course: Sequence[tuple[str, ...]]
    ) -> dict[str, list[float]]:
        if self.embedding is None:
            return {}
        unique_queries = tuple(
            dict.fromkeys(
                variant for variants in variants_by_course for variant in variants
            )
        )
        if not unique_queries:
            return {}
        vectors = self.embedding.embed(unique_queries)
        if len(vectors) != len(unique_queries):
            raise ValueError("embedding provider returned an unexpected query batch")
        normalized: dict[str, list[float]] = {}
        for query, vector in zip(unique_queries, vectors):
            if len(vector) != self.embedding.dimensions:
                raise ValueError("embedding provider returned an invalid query vector")
            normalized[query] = list(vector)
        return normalized

    def _search_course(
        self,
        item: _CourseSearchInput,
        query: str,
        query_variants: tuple[str, ...],
        vectors_by_query: dict[str, list[float]],
        ranks: list | None = None, *, original: str = "", study_rows: list | None = None,
        evidence: EvidenceRequest = EvidenceRequest(),
    ) -> list[RetrievedSource]:
        sources = list(item.sources)
        bm25f_index = self._load_index(item.course_id, item.corpus_version, sources)
        source_by_id = {source.chunk_id: source for source in sources}
        lexical_variants = (_lexical_variants(item.course_id, query, original, query_variants)
                            if self.ranking_strategy == "hybrid_v2" else query_variants)
        lexical_lists = [
            [
                chunk_id
                for score, chunk_id in bm25f_index.score(variant)
                if score >= self.min_score
            ][:50]
            for variant in lexical_variants
        ]
        lexical_ranked = (
            reciprocal_rank_fusion(lexical_lists, top_n=50)
            if len(lexical_lists) > 1
            else lexical_lists[0]
        )
        dense_ranked = (
            self._dense_chunk_ids(
                item.course_id,
                item.corpus_version,
                [vectors_by_query[variant] for variant in query_variants],
            )
            if self.embedding is not None
            else []
        )
        if self.ranking_strategy == "hybrid_v3":
            eligible = {key: source for key, source in source_by_id.items()
                        if locator_matches(original, source) and allowed_content(source, evidence)}
            lexical = [key for key in lexical_ranked if key in eligible]
            dense = [key for key in dense_ranked if key in eligible]
            fused = reciprocal_rank_fusion([lexical, dense], top_n=30) if lexical and dense else (lexical or dense)[:30]
            # Keep exact locator matches available even when search scores are weak.
            if not fused and eligible and has_locator(original) and len(eligible) < len(source_by_id):
                fused = sorted(eligible)[:24]
            unique = {}
            for key in fused:
                source = eligible[key]
                content = " ".join(source.text.casefold().split())
                # Identical text in different exam papers can carry different provenance.
                unique.setdefault((source.source_id, source.question_id, content), source)
            candidates = list(unique.values())[:24]
            status = "no_candidates" if not candidates else "model_unavailable"
            if candidates and self.reranker is not None:
                try:
                    candidates = self.reranker.rerank(query, candidates)
                    status = "reranked"
                except Exception:
                    status = "reranker_degraded"
            selected = choose_evidence(candidates, limit=self.limit, request=evidence, authorized=eligible)
            if ranks is not None:
                ranks.append({"status": status, "candidate_count": len(candidates), "selected_count": len(selected)})
            return selected
        if self.ranking_strategy == "hybrid_v2":
            anchors = {m.chunk_id for m in find_exact_anchor_matches(original or query, sources)}
            # Original dates take precedence over dates introduced by a rewrite.
            rank_query = (original[:400] + " " + query) if original else query
            plan = indexed_candidates(rank_query, item.study_index, source_by_id, lexical_ranked, dense_ranked)
            exam = self.production_evidence and plan["intent"] in {"exam", "concept_exam"}
            selected_ids = hybrid_rank(
                rank_query, source_by_id, lexical_ranked, dense_ranked, anchors, self.limit,
                concept_rank=plan["concept_rank"], metadata_rank=plan["metadata_rank"],
                intent=plan["intent"], requested_roles=plan["requested_roles"],
                matched_concepts=plan["matched_concepts"], hint=plan["hint"], exam=exam,
            )
            selected_ids = _add_related_evidence(selected_ids, source_by_id, plan, self.limit, anchors, exam=exam)
            if study_rows is not None:
                study_rows.append({"intent": plan["intent"], "requested_roles": plan["requested_roles"],
                    "concepts": plan["concepts"], "coverage": plan["coverage"],
                    "matched_concepts": {k: plan["matched_concepts"][k] for k in selected_ids if k in plan["matched_concepts"]}, "indexed": item.indexed,
                    "channels": {"lexical": len(lexical_ranked), "dense": len(dense_ranked),
                        "concept": len(plan["concept_rank"]), "metadata": len(plan["metadata_rank"])}})
        elif self.ranking_strategy == "protected_rrf_v1":
            protected_ids = {
                match.chunk_id for match in find_exact_anchor_matches(query, sources)
            }
            selected_ids = protected_rrf_rerank(
                lexical_ranked,
                dense_ranked,
                protected_ids=protected_ids,
                limit=self.limit,
            )
        else:
            selected_ids = rule_rerank(
                lexical_ranked,
                dense_ranked,
                protected_ids=bm25f_index.exact_match_ids(query),
                limit=self.limit,
            )
        if ranks is not None:
            ranks.append({
                "lexical": len(lexical_ranked), "dense": len(dense_ranked),
                "selected_ranks": [
                    [leg.index(k) + 1 if k in leg else None
                     for leg in (lexical_ranked, dense_ranked)]
                    for k in selected_ids
                ],
            })
        return [
            source_by_id[chunk_id]
            for chunk_id in selected_ids
            if chunk_id in source_by_id
        ]

    def _dense_chunk_ids(
        self,
        course_id: str,
        corpus_version: str,
        query_vectors: Sequence[Sequence[float]],
    ) -> list[str]:
        """Return the dense leg's top-50 chunk ids for the course, or ``[]`` to
        degrade to lexical-only (no dense vectors built for this corpus)."""
        assert self.embedding is not None
        candidate = _candidate_directory(self.store_root, corpus_version)
        metadata = _read_json(candidate / "metadata.json")
        expected = metadata.get("embedding_model_id")
        if expected is None:
            # Lexical-only corpus: it must not silently adopt dense vectors.
            return []
        if expected != self.embedding.model_id:
            raise ValueError(
                "dense leg model mismatch: corpus "
                f"{corpus_version!r} was built with embedding {expected!r} but "
                f"the configured provider is {self.embedding.model_id!r}"
            )
        vector_file = candidate / "vectors" / f"{course_id}.db"
        if not vector_file.exists():
            return []
        if self.vector_search_engine == "scalar":
            store = VectorStore(
                vector_file,
                dimensions=self.embedding.dimensions,
                model_id=self.embedding.model_id,
            )
            try:
                dense_lists = [
                    [
                        chunk_id
                        for _, chunk_id in store.search(
                            query_vector, k=50, course_ids=[course_id]
                        )
                    ]
                    for query_vector in query_vectors
                ]
            finally:
                store.close()
        else:
            snapshot = self._vector_snapshots.get_or_load(
                VectorSnapshotKey(
                    store_root=self.store_root,
                    corpus_version=corpus_version,
                    course_id=course_id,
                    model_id=self.embedding.model_id,
                    dimensions=self.embedding.dimensions,
                ),
                vector_file,
            )
            dense_lists = [
                [chunk_id for _, chunk_id in ranked]
                for ranked in snapshot.search_many(query_vectors, k=50)
            ]
        return (
            reciprocal_rank_fusion(dense_lists, top_n=50)
            if len(dense_lists) > 1
            else dense_lists[0]
        )

    def _load_index(
        self,
        course_id: str,
        corpus_version: str,
        sources: list[RetrievedSource],
    ) -> BM25FIndex:
        with self._cache_lock:
            cached = self._index_cache.get(course_id)
            if cached is not None and cached[0] == corpus_version:
                return cached[1]
        index = BM25FIndex(
            {
                "chunk_id": source.chunk_id,
                "title": source.source_title,
                "heading": " ".join(source.heading_path),
                "question": source.question_id or "",
                "text": source.text,
            }
            for source in sources
        )
        with self._cache_lock:
            self._index_cache[course_id] = (corpus_version, index)
        return index


def _active_pointer_key(pointer: dict[str, Any]) -> bytes:
    return hashlib.sha256(
        json.dumps(pointer, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).digest()


def _round_robin_sources(
    batches: Sequence[Sequence[RetrievedSource]], *, limit: int
) -> list[RetrievedSource]:
    """Preserve the existing cross-course fairness rule after shared encoding."""

    merged: list[RetrievedSource] = []
    for index in range(max((len(batch) for batch in batches), default=0)):
        for batch in batches:
            if index < len(batch):
                merged.append(batch[index])
                if len(merged) >= limit:
                    return merged
    return merged


def _source_from_chunk(chunk: Any, expected_course_id: str) -> RetrievedSource:
    if not isinstance(chunk, dict) or chunk.get("course_id") != expected_course_id:
        raise ValueError("course-filtered chunk payload is invalid")
    heading_path = chunk.get("heading_path")
    if not isinstance(heading_path, list) or not all(
        isinstance(heading, str) and heading for heading in heading_path
    ):
        raise ValueError("chunk heading path is invalid")
    required_strings = (
        "chunk_id",
        "source_id",
        "source_title",
        "text",
        "locator_type",
    )
    if any(
        not isinstance(chunk.get(field), str) or not chunk[field]
        for field in required_strings
    ):
        raise ValueError("chunk source payload is invalid")
    question_id = chunk.get("question_id")
    if question_id is not None and not isinstance(question_id, str):
        raise ValueError("chunk question identifier is invalid")
    return RetrievedSource(
        chunk_id=chunk["chunk_id"],
        course_id=expected_course_id,
        source_id=chunk["source_id"],
        source_title=chunk["source_title"],
        text=chunk["text"],
        locator_type=chunk["locator_type"],
        locator_start=chunk.get("locator_start"),
        locator_end=chunk.get("locator_end"),
        question_id=question_id,
        heading_path=tuple(heading_path),
        parent_id=chunk.get("parent_id") if isinstance(chunk.get("parent_id"), str) else None,
        evidence_ids=tuple(v for v in chunk.get("evidence_ids", []) if isinstance(v, str)) if isinstance(chunk.get("evidence_ids", []), list) else (),
        span_start=chunk.get("span_start") if isinstance(chunk.get("span_start"), int) and not isinstance(chunk.get("span_start"), bool) else None,
        span_end=chunk.get("span_end") if isinstance(chunk.get("span_end"), int) and not isinstance(chunk.get("span_end"), bool) else None,
        evidence_kind=chunk.get("kind") if isinstance(chunk.get("kind"), str) else "other",
        evidence_role=chunk.get("role") if isinstance(chunk.get("role"), str) else "other",
    )


def _load_course_pack_version(
    store_root: Path, corpus_version: str, course_id: str
) -> str:
    candidates_root = (store_root / "candidates").resolve()
    candidate = (candidates_root / corpus_version).resolve()
    candidate.relative_to(candidates_root)
    pack_path = candidate / "course-packs" / f"{course_id}.json"
    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    if (
        not isinstance(pack, dict)
        or pack.get("corpus_version") != corpus_version
        or pack.get("course_id") != course_id
        or not isinstance(pack.get("course_pack_version"), str)
        or not pack["course_pack_version"]
    ):
        raise ValueError("course pack version binding is invalid")
    return pack["course_pack_version"]


def _unavailable() -> CapabilityUnavailable:
    return CapabilityUnavailable(
        "retrieval",
        "local corpus is unavailable, invalid, or the requested course is disabled",
    )


def _lexical_variants(course_id: str, query: str, original: str, variants: tuple[str, ...]) -> tuple[str, ...]:
    combined = " ".join(dict.fromkeys(part.strip() for part in (query, original) if part.strip()))
    expanded = alias_query(combined, course_id)
    if expanded == combined or expanded in variants:
        return variants
    return (*variants[:2], expanded)


def _merge_diagnostics(rows: list[dict]) -> dict:
    if not rows:
        return {}
    result = {"intent": rows[0]["intent"], "requested_roles": rows[0]["requested_roles"],
              "concepts": [], "coverage": {}, "matched_concepts": {},
              "indexed": all(row["indexed"] for row in rows), "channels": {}}
    for row in rows:
        for name in row["concepts"]:
            if name not in result["concepts"]:
                result["concepts"].append(name)
        for name, counts in row["coverage"].items():
            target = result["coverage"].setdefault(name, {})
            for role, count in counts.items():
                if isinstance(count, int) and not isinstance(count, bool) and count >= 0:
                    target[role] = target.get(role, 0) + count
        result["matched_concepts"].update(row["matched_concepts"])
        for channel, count in row["channels"].items():
            result["channels"][channel] = result["channels"].get(channel, 0) + count
    return result


def _add_related_evidence(selected: list[str], sources: dict[str, RetrievedSource], plan: dict,
                          limit: int, anchors: set[str], *, exam=False) -> list[str]:
    """Select at most two explicitly linked, separately citable support chunks."""
    if not selected or limit < 2:
        return selected
    wanted = set(plan["requested_roles"])
    protected = set(anchors) | {selected[0]}
    priorities = {role: i for i, role in enumerate(plan["requested_roles"])}
    candidates = []
    seen = set(selected)
    for position, key in enumerate(selected[:3]):
        source = sources[key]
        for linked_id in source.evidence_ids:
            other = sources.get(linked_id)
            if other is None or linked_id in seen:
                continue
            if other.evidence_role == "answer" and (plan["hint"] or "answer" not in wanted):
                continue
            same_parent = bool(source.parent_id and source.parent_id == other.parent_id)
            same_source = source.source_id == other.source_id
            # Explicit same-source links also cover slides, lab prerequisites,
            # formulas, and code whose role may be unclassified. Cross-source
            # links need the requested evidence role (e.g. question/answer).
            if not same_parent and not same_source and other.evidence_role not in wanted:
                continue
            if exam:
                # Adjacency by itself does not establish a question/answer pair.
                if other.evidence_role not in wanted or source.evidence_role == other.evidence_role:
                    continue
                if same_source and not same_parent:
                    continue
                if not same_source and key not in other.evidence_ids:
                    continue
                if same_source and source.question_id and other.question_id and source.question_id != other.question_id:
                    continue
            seen.add(linked_id)
            complement = other.evidence_role in wanted and other.evidence_role != source.evidence_role
            candidates.append((0 if complement else 1, priorities.get(other.evidence_role, 99),
                               position, 0 if same_parent else 1, linked_id, key))
    result = list(selected)
    added = set()
    matched = plan.get("matched_concepts", {})
    for _, _, _, _, linked_id, parent_key in sorted(candidates):
        if len(added) >= 2:
            break
        if parent_key not in result:
            continue
        if len(result) < limit:
            result.append(linked_id)
        else:
            def removable_at(i):
                key = result[i]
                if key in protected or key in added or key == parent_key:
                    return False
                role = sources[key].evidence_role
                if role in wanted and not any(sources[k].evidence_role == role for j, k in enumerate(result) if j != i):
                    return False
                for concept in matched.get(key, ()):
                    if not any(concept in matched.get(k, ()) for j, k in enumerate(result) if j != i):
                        return False
                return True
            removable = next((i for i in range(len(result) - 1, -1, -1) if removable_at(i)), None)
            if removable is None:
                continue
            result[removable] = linked_id
        protected.add(parent_key)
        added.add(linked_id)
    return result
