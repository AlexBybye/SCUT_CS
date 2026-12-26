"""Channel query projections (PLAN P08).

Three pure-function candidates — lexical BM25F, semantic dense, and
Bilibili — are projected from an immutable :class:`~scut_senior_api.thesis.intent.IntentFrame`.
This module is offline observation ONLY: the retrieval gateway still
receives the original authoritative query from ``workflow_focus`` (asserted
end-to-end by tests), so a projection bug can never change what production
searches.

Projection contract (mirrors the P08 pass conditions):

- lexical keeps exact entities verbatim (``C++``, ``PV 操作``, ``0-1 背包``)
  plus question refs; it never adds the course name and never turns a bare
  date/year into a question id.
- dense renders the same knowledge in natural-language order with the math
  constraints; it drops question ids/years (meaningless for embeddings) and
  never invents an entity (no automatic narrowing like 传输层 → TCP/UDP).
- bilibili orders by topic + learning need, uses the course name at most
  once, and never copies the whole sentence.
- an empty topic or unusable frame degrades every channel to the original
  authorized query — exactly what the gateway would have used anyway.

No model calls, no retrieval, no side effects: the same frame always yields
the same projection.
"""

from __future__ import annotations

from dataclasses import dataclass

from .intent import IntentFrame, IntentItem

MAX_CHANNEL_QUERY_CHARS = 4_500

# Channel-intrinsic learning-need words (not entity narrowing: they are the
# Bilibili search grammar for study content, one per task type).
_BILIBILI_NEED_BY_TASK = {
    "qa": "讲解",
    "exam_review": "考点讲解",
    "problem_tutor": "例题讲解",
    "mistake_review": "易错点讲解",
    "material_reading": "精读讲解",
}


@dataclass(frozen=True, slots=True)
class ChannelQuery:
    """One projected candidate for one channel, with its rationale."""

    channel: str
    query: str
    rationale: str
    source_refs: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class QueryProjection:
    """Immutable projection result (P08).

    ``degraded=True`` means the frame carried no usable topic: every channel
    falls back to the original authorized query and nothing was invented.
    """

    lexical: ChannelQuery
    dense: ChannelQuery
    bilibili: ChannelQuery
    degraded: bool
    fallback_reason: str | None


def _clip(text: str) -> str:
    return text[:MAX_CHANNEL_QUERY_CHARS]


def _join(parts: tuple[str, ...]) -> str:
    return _clip(" ".join(part for part in parts if part.strip()))


def _lexical_query(frame: IntentFrame) -> tuple[str, str, tuple[str, ...]]:
    entity_texts = tuple(item.text for item in frame.knowledge_objects)
    refs = frame.question_refs
    parts = (*entity_texts, *refs)
    rationale = (
        "词法投影：精确实体与题号原样保留（C++/PV 操作/0-1 背包 不做符号清洗），"
        "课程名与独立年份不入词法，双路搜索按一次网关调用计。"
    )
    return _join(parts), rationale, tuple(item.span.source for item in frame.knowledge_objects)


def _dense_query(frame: IntentFrame) -> tuple[str, str, tuple[str, ...]]:
    entity_texts = tuple(item.text for item in frame.knowledge_objects)
    math_texts = tuple(item.text for item in frame.math_constraints)
    parts = (*entity_texts, *math_texts)
    rationale = (
        "语义投影：知识对象与数学约束按自然语序，不含题号与年份（对 embedding 无意义），"
        "不发明实体——不自动把传输层收窄成 TCP/UDP。"
    )
    sources = tuple(
        item.span.source
        for item in (*frame.knowledge_objects, *frame.math_constraints)
    )
    return _join(parts), rationale, sources


def _bilibili_query(frame: IntentFrame) -> tuple[str, str, tuple[str, ...]]:
    need = _BILIBILI_NEED_BY_TASK.get(frame.task_type, "讲解")
    course = frame.course_context[0].text if frame.course_context else ""
    entity_texts = tuple(item.text for item in frame.knowledge_objects)
    parts: list[str] = []
    if course:
        parts.append(course)  # course name at most once
    parts.extend(entity_texts)
    parts.append(need)
    rationale = (
        "B站投影：主题 + 学习诉求排序，课程名至多出现一次，"
        "诉求词为渠道固有语法词；不复制整句原文。"
    )
    sources = tuple(item.span.source for item in frame.knowledge_objects)
    if course:
        sources = ("course_context", *sources)
    return _join(tuple(parts)), rationale, sources


def project_queries(frame: IntentFrame) -> QueryProjection:
    """Project one immutable frame into three pure channel candidates.

    Pure function: no model calls, no retrieval, no side effects; the same
    frame always yields the same projection. When the frame carries no
    usable topic (empty knowledge objects AND empty question refs), every
    channel degrades to the original authorized query so downstream
    consumers keep the gateway default instead of an invented query.
    """
    original = frame.authoritative_query
    has_topic = bool(frame.knowledge_objects) or bool(frame.question_refs)
    if not has_topic or not original.strip():
        return QueryProjection(
            lexical=ChannelQuery(
                channel="lexical_bm25f",
                query=original,
                rationale="降级：无可用主题，回退到授权范围内的原始权威查询。",
                source_refs=(),
            ),
            dense=ChannelQuery(
                channel="semantic_dense",
                query=original,
                rationale="降级：无可用主题，回退到授权范围内的原始权威查询。",
                source_refs=(),
            ),
            bilibili=ChannelQuery(
                channel="bilibili",
                query=original,
                rationale="降级：无可用主题，回退到授权范围内的原始权威查询。",
                source_refs=(),
            ),
            degraded=True,
            fallback_reason="no_knowledge_object",
        )

    lexical_query, lexical_rationale, lexical_sources = _lexical_query(frame)
    dense_query, dense_rationale, dense_sources = _dense_query(frame)
    bilibili_query, bilibili_rationale, bilibili_sources = _bilibili_query(frame)
    return QueryProjection(
        lexical=ChannelQuery(
            channel="lexical_bm25f",
            query=lexical_query,
            rationale=lexical_rationale,
            source_refs=lexical_sources,
        ),
        dense=ChannelQuery(
            channel="semantic_dense",
            query=dense_query,
            rationale=dense_rationale,
            source_refs=dense_sources,
        ),
        bilibili=ChannelQuery(
            channel="bilibili",
            query=bilibili_query,
            rationale=bilibili_rationale,
            source_refs=bilibili_sources,
        ),
        degraded=False,
        fallback_reason=None,
    )