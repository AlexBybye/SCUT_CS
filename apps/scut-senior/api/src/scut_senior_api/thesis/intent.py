"""Single-turn intent frame extraction (PLAN P07, M0).

Reads ONLY the current turn's primary input — the typed workflow payload
field that ``workflow_focus`` already designates as authoritative (or the
outer ``user_input`` for ``exam_review``, mirroring its documented
exception) — and never the generated answer, retrieved sources, or turn
history. ``MistakeReviewPayload.original_answer`` / ``reference_answer``
are deliberately NOT read here: the frame must be answer-blind.

Every derived item carries the exact source span (start/end offsets inside
its source text) so later stages (M1 multi-turn diffing) can audit what was
read and where it came from. Nothing is guessed: when no knowledge object
can be grounded in the primary text, the frame records an unresolved reason
instead of inventing a topic or falling back to a generic course name.

All rules are local and explainable (bounded regexes + closed word lists).
This module performs no model calls and no retrieval; it is pure offline
observation and changes no permission anywhere.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from ..contracts import (
    ExamReviewPayload,
    KnowledgeQaPayload,
    MistakeReviewPayload,
    ProblemTutorPayload,
    TemporaryMaterialReadingPayload,
    WorkflowRunRequest,
    WorkflowType,
)
from ..workflow_focus import build_workflow_focus

_TASK_TYPE_BY_WORKFLOW = {
    WorkflowType.KNOWLEDGE_QA.value: "qa",
    WorkflowType.EXAM_REVIEW.value: "exam_review",
    WorkflowType.PROBLEM_TUTOR.value: "problem_tutor",
    WorkflowType.MISTAKE_REVIEW.value: "mistake_review",
    WorkflowType.TEMPORARY_MATERIAL_READING.value: "material_reading",
}

# Generic course names are context, never knowledge objects: the workflow
# focus directives already forbid replacing the asked concept with them.
_GENERIC_COURSE_NAMES = (
    "操作系统", "线性代数", "数据结构", "数据库", "数据库系统",
    "计算机网络", "计算机组成原理", "编译原理", "软件工程", "操作系统原理",
    "概率论", "概率论与数理统计", "高等数学", "大学物理", "离散数学",
    "机器学习", "人工智能导论", "数值分析", "复变函数", "大学物理实验",
)

# Closed concept word list (math + core CS): anchors for knowledge objects
# and math constraints. Bounded on purpose so extraction stays explainable.
_CONCEPT_WORDS = (
    "重根", "特征值", "特征向量", "特征多项式", "对角化", "可对角化",
    "线性无关", "线性相关", "满秩", "秩", "行列式", "逆矩阵", "转置",
    "二次型", "矩阵", "初等变换", "收敛", "发散", "连续", "可导", "可微", "极限",
    "定积分", "不定积分", "偏导数", "梯度", "期望", "方差", "协方差",
    "置信区间", "假设检验", "正态分布", "PV操作", "PV 操作", "信号量",
    "进程", "线程", "死锁", "事务", "范式", "索引", "哈希", "递归",
    "动态规划", "哈夫曼", "拓扑排序", "最短路",
    "传输层", "网络层", "链路层", "滑动窗口", "三次握手", "路由", "带宽",
    "C++", "0-1 背包", "背包",
)

_TIME_RE = re.compile(
    r"(明天下午|明天|后天|今天|今晚|下周|本周|这周|这学期|下个月|月底|"
    r"期中|期末|考前|考试|\d+(?:\.\d+)?\s*(?:天|小时|周|个月|分钟))"
)
_NEGATION_RE = re.compile(r"(不一定|一点都|完全不|并不|无法|不能|不会|不懂|不熟悉|不理解|没掌握|没|不)")
_QUESTION_ID_RE = re.compile(
    r"(\d{4}\s*[-—–]\s*[A-Za-z]\s*[-—–]\s*[Qq]\d+|第\s*[0-9一二三四五六七八九十]+\s*题|[Qq]\d+)"
)
_YEAR_RE = re.compile(r"(?<!\d)((?:19|20)\d{2})(?!\d)\s*年?")
_MATH_MODIFIER_RE = re.compile(r"(有|无|存在|没有|互不相同|线性无关)")
_SENTENCE_BREAK_RE = re.compile(r"[。？！?!;；,，]")

_SENTENCE_END_MAX_CHARS = 40


@dataclass(frozen=True, slots=True)
class IntentSpan:
    """Exact character offsets inside the named source text."""

    start: int
    end: int
    source: str


@dataclass(frozen=True, slots=True)
class IntentItem:
    """One derived intent item with its verbatim source span."""

    text: str
    span: IntentSpan


@dataclass(frozen=True, slots=True)
class IntentFrame:
    """Immutable single-turn intent (PLAN P07).

    Built from the current turn's primary input and typed payload only.
    No answer is ever read back; no permission field is present because a
    frame observes intent — it must never grant or restrict anything.
    """

    workflow_type: str
    task_type: str
    focus_strategy: str
    authoritative_query: str
    knowledge_objects: tuple[IntentItem, ...]
    time_constraints: tuple[IntentItem, ...]
    math_constraints: tuple[IntentItem, ...]
    negations: tuple[IntentItem, ...]
    question_refs: tuple[str, ...]
    year_refs: tuple[str, ...]
    course_context: tuple[IntentItem, ...]
    unresolved: tuple[str, ...]
    primary_text: str


def _item(text: str, start: int, end: int, source: str) -> IntentItem:
    return IntentItem(text=text, span=IntentSpan(start=start, end=end, source=source))


def _dedupe(items: tuple[IntentItem, ...]) -> tuple[IntentItem, ...]:
    seen: set[tuple[str, int, int, str]] = set()
    unique: list[IntentItem] = []
    for item in items:
        key = (item.text, item.span.start, item.span.end, item.span.source)
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return tuple(unique)


def _negation_scope(text: str, match_start: int) -> int:
    """End offset of a negation's scope: up to the next sentence break."""
    for break_match in _SENTENCE_BREAK_RE.finditer(text, match_start):
        if break_match.start() > match_start:
            return break_match.start()
    return min(len(text), match_start + _SENTENCE_END_MAX_CHARS)


def _extract_negations(text: str, source: str) -> tuple[IntentItem, ...]:
    items: list[IntentItem] = []
    for match in _NEGATION_RE.finditer(text):
        end = _negation_scope(text, match.start())
        if end <= match.start():
            continue
        items.append(_item(text[match.start():end], match.start(), end, source))
    return _dedupe(tuple(items))


def _extract_time_constraints(text: str, source: str) -> tuple[IntentItem, ...]:
    return _dedupe(
        tuple(
            _item(match.group(0), match.start(), match.end(), source)
            for match in _TIME_RE.finditer(text)
        )
    )


def _extract_math_constraints(text: str, source: str) -> tuple[IntentItem, ...]:
    """Modifier + concept pairs like 有重根 / 互不相同特征值 (with spans)."""
    items: list[IntentItem] = []
    for modifier in _MATH_MODIFIER_RE.finditer(text):
        tail = text[modifier.end():modifier.end() + 8]
        for word in _CONCEPT_WORDS:
            if tail.startswith(word):
                end = modifier.end() + len(word)
                items.append(
                    _item(text[modifier.start():end], modifier.start(), end, source)
                )
                break
    return _dedupe(tuple(items))


def _extract_concept_hits(text: str, source: str) -> list[IntentItem]:
    hits: list[IntentItem] = []
    for word in _CONCEPT_WORDS:
        for match in re.finditer(re.escape(word), text):
            hits.append(_item(word, match.start(), match.end(), source))
    distinct = []
    for hit in sorted(hits, key=lambda item: (item.span.start, -item.span.end)):
        if not distinct or hit.span.start >= distinct[-1].span.end:
            distinct.append(hit)
    return distinct


def _is_course_name(candidate: str) -> bool:
    stripped = candidate.strip()
    return any(stripped == name or stripped.endswith(name) and len(stripped) - len(name) <= 4
               for name in _GENERIC_COURSE_NAMES)


def _extract_knowledge_objects(
    text: str, source: str
) -> tuple[tuple[IntentItem, ...], tuple[IntentItem, ...], tuple[str, ...]]:
    """Knowledge objects from bounded patterns; courses stay context.

    Returns (knowledge_objects, course_context, unresolved_reasons). Nothing
    is invented: a pattern hit must be grounded in the source text, and a
    course-name hit is recorded as context instead of a knowledge object.
    """
    knowledge: list[IntentItem] = []
    context: list[IntentItem] = []
    pattern_1 = re.compile(r"([\u4e00-\u9fffA-Za-z0-9 ）()（）]{1,24}?)\s*(一点都|完全不|都不|不会|不懂|没掌握|不熟悉|不理解)")
    pattern_2 = re.compile(r"(?:备考|(?<!不)考|(?<!不)复习)\s*([\u4e00-\u9fffA-Za-z0-9 ）()（）]{1,24}?)(?=[，。,；;？！?！]|$)")
    for match in pattern_1.finditer(text):
        candidate = match.group(1).strip()
        if not candidate:
            continue
        start = match.start(1) + match.group(1).index(candidate)
        item = _item(candidate, start, start + len(candidate), source)
        (context if _is_course_name(candidate) else knowledge).append(item)
    for match in pattern_2.finditer(text):
        candidate = match.group(1).strip()
        if not candidate:
            continue
        start = match.start(1) + match.group(1).index(candidate)
        item = _item(candidate, start, start + len(candidate), source)
        (context if _is_course_name(candidate) else knowledge).append(item)
    for hit in _extract_concept_hits(text, source):
        knowledge.append(hit)
    unresolved: list[str] = []
    if not knowledge:
        unresolved.append("no_knowledge_object_detected")
    return _dedupe(tuple(knowledge)), _dedupe(tuple(context)), tuple(unresolved)


def _extract_question_refs(text: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(match.group(0).strip() for match in _QUESTION_ID_RE.finditer(text)))


def _extract_year_refs(text: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(match.group(1) for match in _YEAR_RE.finditer(text)))


def _primary_text(request: WorkflowRunRequest) -> tuple[str, str]:
    """Primary input per the same field-access rules as workflow_focus.

    ``MistakeReviewPayload`` answers are intentionally NOT returned: the
    frame is answer-blind (P07 contract).
    """
    payload = request.workflow_payload
    if request.workflow_type == WorkflowType.KNOWLEDGE_QA:
        typed = _require(payload, KnowledgeQaPayload, request.workflow_type)
        return typed.question, "payload.question"
    if request.workflow_type == WorkflowType.EXAM_REVIEW:
        typed = _require(payload, ExamReviewPayload, request.workflow_type)
        return request.user_input, "user_input"
    if request.workflow_type == WorkflowType.PROBLEM_TUTOR:
        typed = _require(payload, ProblemTutorPayload, request.workflow_type)
        return typed.problem, "payload.problem"
    if request.workflow_type == WorkflowType.MISTAKE_REVIEW:
        typed = _require(payload, MistakeReviewPayload, request.workflow_type)
        return typed.problem, "payload.problem"
    if request.workflow_type == WorkflowType.TEMPORARY_MATERIAL_READING:
        typed = _require(payload, TemporaryMaterialReadingPayload, request.workflow_type)
        if typed.material_title and typed.material_title.strip():
            return typed.material_title, "payload.material_title"
        first_heading = ""
        for line in typed.material_text.splitlines():
            if line.startswith("#"):
                first_heading = line.lstrip("#").strip()
                break
            if line.strip():
                first_heading = line.strip()
                break
        if first_heading:
            return first_heading, "payload.material_text"
        return typed.material_text[:200], "payload.material_text"
    raise ValueError(f"unsupported workflow_type: {request.workflow_type}")


def _require(payload: object, expected_type: type, workflow_type: WorkflowType) -> Any:
    if not isinstance(payload, expected_type):
        raise ValueError(
            f"{workflow_type.value} payload must be {expected_type.__name__}"
        )
    return payload


def extract_intent_frame(request: WorkflowRunRequest) -> IntentFrame:
    """Build the immutable single-turn intent frame (M0).

    Reuses ``workflow_focus.build_workflow_focus`` for the strategy and the
    authoritative query (payload validation included), then adds the
    span-grounded intent items. No answer is read; no model is called; no
    retrieval happens; no permission is granted or restricted.
    """
    focus = build_workflow_focus(request)
    text, source = _primary_text(request)

    negations = _extract_negations(text, source)
    time_items = _extract_time_constraints(text, source)
    math_items = _extract_math_constraints(text, source)
    knowledge, context, unresolved = _extract_knowledge_objects(text, source)
    question_refs = _extract_question_refs(text)
    year_refs = _extract_year_refs(text)

    if request.workflow_type == WorkflowType.EXAM_REVIEW:
        typed = _require(request.workflow_payload, ExamReviewPayload, request.workflow_type)
        if typed.exam_date is not None:
            time_items += (
                _item(str(typed.exam_date), 0, len(str(typed.exam_date)), "payload.exam_date"),
            )
        if typed.available_hours is not None:
            rendered = f"{typed.available_hours:g}小时"
            time_items += (_item(rendered, 0, len(rendered), "payload.available_hours"),)
        time_items = _dedupe(time_items)
        if not typed.syllabus or not typed.syllabus.strip():
            unresolved += ("exam_review_without_syllabus",)

    return IntentFrame(
        workflow_type=request.workflow_type.value,
        task_type=_TASK_TYPE_BY_WORKFLOW[request.workflow_type.value],
        focus_strategy=str(focus.focus_strategy),
        authoritative_query=focus.authoritative_query,
        knowledge_objects=knowledge,
        time_constraints=time_items,
        math_constraints=math_items,
        negations=negations,
        question_refs=question_refs,
        year_refs=year_refs,
        course_context=context,
        unresolved=unresolved,
        primary_text=text,
    )