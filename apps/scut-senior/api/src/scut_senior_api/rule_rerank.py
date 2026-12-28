"""Deterministic final ranking strategies for hybrid retrieval.

``rule_rerank`` is the historical lexical-first strategy.  The opt-in
``protected_rrf_rerank`` keeps only verified structural anchors hard-protected,
then lets lexical and dense candidates compete by weighted reciprocal rank.
"""

from __future__ import annotations

from collections.abc import Collection, Sequence

from .fusion import DEFAULT_RRF_K


def rule_rerank(
    lexical_ranked: Sequence[str],
    dense_ranked: Sequence[str],
    *,
    protected_ids: Collection[str] = (),
    limit: int,
) -> list[str]:
    if limit < 1:
        raise ValueError("rule rerank limit must be positive")
    protected = set(protected_ids)
    result: list[str] = []
    seen: set[str] = set()
    for chunk_id in lexical_ranked:
        if chunk_id in protected and chunk_id not in seen:
            result.append(chunk_id)
            seen.add(chunk_id)
    for chunk_id in lexical_ranked:
        if chunk_id not in seen:
            result.append(chunk_id)
            seen.add(chunk_id)
    for chunk_id in dense_ranked:
        if len(result) >= limit:
            break
        if chunk_id not in seen:
            result.append(chunk_id)
            seen.add(chunk_id)
    return result[:limit]


def protected_rrf_rerank(
    lexical_ranked: Sequence[str],
    dense_ranked: Sequence[str],
    *,
    protected_ids: Collection[str] = (),
    limit: int,
    lexical_weight: float = 1.0,
    dense_weight: float = 0.6,
    k: int = DEFAULT_RRF_K,
) -> list[str]:
    """Keep verified anchors, then rank both retrieval legs with weighted RRF."""

    if limit < 1:
        raise ValueError("protected RRF limit must be positive")
    if k < 1 or lexical_weight < 0 or dense_weight < 0:
        raise ValueError("protected RRF parameters must be non-negative")
    lexical_positions = {
        chunk_id: rank for rank, chunk_id in enumerate(lexical_ranked, 1)
    }
    dense_positions = {
        chunk_id: rank for rank, chunk_id in enumerate(dense_ranked, 1)
    }
    candidates = set(lexical_positions) | set(dense_positions) | set(protected_ids)
    protected = sorted(
        set(protected_ids) & candidates,
        key=lambda chunk_id: (
            min(
                lexical_positions.get(chunk_id, float("inf")),
                dense_positions.get(chunk_id, float("inf")),
            ),
            chunk_id,
        ),
    )
    result = protected[:limit]
    remainder = candidates - set(result)
    scored = []
    for chunk_id in remainder:
        score = 0.0
        if (rank := lexical_positions.get(chunk_id)) is not None:
            score += lexical_weight / (k + rank)
        if (rank := dense_positions.get(chunk_id)) is not None:
            score += dense_weight / (k + rank)
        scored.append((score, chunk_id))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return result + [chunk_id for _, chunk_id in scored[: limit - len(result)]]


def hybrid_rank(query, sources, lexical, dense, protected, limit, *,
                concept_rank=(), metadata_rank=(), intent="general",
                requested_roles=(), matched_concepts=None, hint=False, exam=False):
    """Rank the union of the two legs, then greedily cover distinct query terms.

    Reciprocal ranks are comparable across BM25F and cosine. Term rarity is
    computed only within the candidate pool, never against other courses.
    """
    from collections import Counter
    from math import log1p
    import re
    from .bm25f import term_counts
    from .study_retrieval import best_passage, passage_score, concept_groups

    lex = {key: i for i, key in enumerate(lexical, 1)}
    vec = {key: i for i, key in enumerate(dense, 1)}
    con = {key: i for i, key in enumerate(concept_rank, 1)}
    meta = {key: i for i, key in enumerate(metadata_rank, 1)}
    matched_concepts = matched_concepts or {}
    pool = (lex.keys() | vec.keys() | con.keys() | meta.keys() | set(protected)) & sources.keys()
    if hint:
        pool = {key for key in pool if sources[key].evidence_role != "answer"}
    if not pool:
        return []
    asked = set(term_counts(query, max_terms=256))
    years = set(re.findall(r"(?<![0-9])(?:19|20)[0-9]{2}(?![0-9])", query))
    terms, hits, headings, year_score, local_score, passage_keys, df = {}, {}, {}, {}, {}, {}, Counter()
    has_concepts = any(concept_groups(query, sources[k].course_id) for k in pool)
    local_mode = has_concepts
    exam_intent = bool(re.search(r"真题|试卷|考题|历年|哪年|哪道题|一道.*题|找.*题|考了|考过", query))
    for key in pool:
        source = sources[key]
        title = " ".join((source.source_title, *source.heading_path, source.question_id or ""))
        names = set(term_counts(title, max_terms=200))
        start, end = best_passage(query, source.text, source.course_id)
        passage = source.text[start:end]
        local_mode = local_mode or (start, end) != (0, len(source.text))
        terms[key] = set(term_counts(passage, max_terms=1800))
        local_score[key] = passage_score(query, passage, source.course_id)
        if exam_intent and local_score[key] > 0:
            is_exam = bool(re.search(r"试卷|真题|exam|(?:19|20)\d{2}\s*[- ]\s*[ab]", title, re.I))
            is_recall = bool(re.search(r"回忆|考点", title))
            local_score[key] += 0.55 if is_exam and not is_recall else (-0.25 if is_recall else 0)
        passage_keys[key] = " ".join(passage.casefold().split())
        hits[key] = asked & (names | terms[key])
        headings[key] = asked & names
        df.update(hits[key])
        tagged = set(re.findall(r"(?<![0-9])(?:19|20)[0-9]{2}(?![0-9])", title))
        year_score[key] = 0 if not years or not tagged else (0.28 if years & tagged else -0.5)
    weights = {t: log1p(len(pool) / (1 + df[t])) for t in sorted(asked)}
    total = sum(weights.values()) or 1.0

    def coverage(items):
        return sum(weights[t] for t in sorted(items)) / total

    def rr(index, key):
        return 13 / (12 + index[key]) if key in index else 0.0

    # Intent selects the balance of four independent candidate channels. None
    # of these inferred scores grants an exact-anchor or citation exemption.
    channel_weights = {
        "exam": (0.50, 0.26, 0.18, 0.32),
        "concept": (0.40, 0.42, 0.28, 0.08),
        "concept_exam": (0.44, 0.36, 0.30, 0.20),
        "algorithm": (0.46, 0.36, 0.24, 0.08),
        "similar": (0.37, 0.46, 0.28, 0.08),
        "compare": (0.40, 0.40, 0.30, 0.08),
        "review": (0.38, 0.34, 0.38, 0.08),
        "followup": (0.40, 0.44, 0.25, 0.08),
    }.get(intent, (0.50, 0.40, 0.20, 0.08))
    wl, wd, wc, wm = channel_weights
    base = {
        k: (wl * rr(lex, k) + wd * rr(vec, k) + wc * rr(con, k) * (1.0 if k in matched_concepts else 0.2) + wm * rr(meta, k)
            + 0.45 * coverage(hits[k]) + 0.18 * coverage(headings[k])
            + (0.65 * local_score[k] if local_mode else 0) + year_score[k])
        for k in pool
    }
    if exam:
        from .exam_search import PAPER, viable_stem, topic_match, SEQUENCE
        for k in pool:
            src = sources[k]
            if viable_stem(src):
                base[k] += 0.22
                if PAPER.search(src.source_title):
                    base[k] += 0.18
                if SEQUENCE.search(query) and topic_match(query, src):
                    base[k] += 0.45
            elif src.evidence_role not in {"answer", "explanation"} or "answer" not in requested_roles:
                base[k] -= 0.55 if len(src.text.strip()) < 35 else 0.18
            if "�" in src.text or "(cid:" in src.text:
                base[k] -= 0.35
    selected, covered = [], set()
    covered_roles, covered_concepts = set(), set()
    similarity = dict.fromkeys(pool, 0.0)
    seen_passages = set()
    docs = Counter()
    while pool and len(selected) < limit:
        def order(k):
            duplicate = passage_keys[k] in seen_passages
            role = sources[k].evidence_role
            new_role = role in requested_roles and role not in covered_roles
            new_concepts = set(matched_concepts.get(k, ())) - covered_concepts
            context_cost = min(0.18, len(sources[k].text) / 24000)
            score = (base[k] + 0.24 * coverage(hits[k] - covered)
                     + (0.18 if new_role else 0) + 0.12 * min(2, len(new_concepts))
                     - 0.25 * similarity[k] - (1.5 if duplicate else 0) - context_cost)
            if exam and not years and not new_role:
                score -= min(0.6, 0.22 * docs[sources[k].source_id])
            return (k not in protected, -score, lex.get(k, 999), vec.get(k, 999), k)

        winner = min(pool, key=order)
        pool.remove(winner)
        selected.append(winner)
        covered.update(hits[winner])
        seen_passages.add(passage_keys[winner])
        covered_roles.add(sources[winner].evidence_role)
        covered_concepts.update(matched_concepts.get(winner, ()))
        docs[sources[winner].source_id] += 1
        for k in pool:
            a, b = terms[winner], terms[k]
            overlap = len(a & b)
            ratio = overlap / max(1, len(a) + len(b) - overlap)
            similarity[k] = max(similarity[k], ratio)
    return selected
