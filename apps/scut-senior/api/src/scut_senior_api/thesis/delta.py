"""Reduce a typed turn into an auditable, request-local intent state (P11)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

from .intent import IntentFrame, IntentItem, IntentSpan


_CLAUSE = re.compile(r"[^，,。！？!?；;\n]+")
_REMOVE_PREFIX = re.compile(r"^\s*(?:先)?(?:不(?:用|再)?(?:看|讲|复习|学)|去掉|撤销|删掉|跳过)\s*")
_REMOVE_SUFFIX = re.compile(r"\s*(?:不考了|不学了|不讲了|不复习了|不用看了|先不看)\s*$")
_REPLACE_TOPICS = re.compile(r"^\s*(?:只(?:看|学|复习|讲)|改问|改(?:成|为)只(?:看|学|复习))")
_REPLACE_BETWEEN = re.compile(r"\s*(?:改成|改为|换成|换为|替换为)\s*")
_TIME_OVERRIDE = re.compile(r"(?:改成|改为|调整为|缩短到|延长到|只有|只剩)\s*$")
_DURATION = re.compile(r"\d+(?:\.\d+)?\s*(?:小时|分钟|天|周|个月)")
_REFERENCE = re.compile(r"(?:它|这道题|上一题|那个|这个|刚才那个)(?=\s|[的是也还能不算，,。？！?!]|$)")


@dataclass(frozen=True, slots=True)
class IntentValue:
    text: str
    turn_id: str
    span: IntentSpan | None = None


@dataclass(frozen=True, slots=True)
class IntentState:
    course_ids: tuple[str, ...] = ()
    task_type: str = ""
    binding_turn_id: str = ""
    topics: tuple[IntentValue, ...] = ()
    time: tuple[IntentValue, ...] = ()
    math: tuple[IntentValue, ...] = ()
    questions: tuple[IntentValue, ...] = ()
    years: tuple[IntentValue, ...] = ()
    applied_turn_ids: frozenset[str] = frozenset()


@dataclass(frozen=True, slots=True)
class IntentChange:
    operation: Literal["inherit", "add", "replace", "remove", "switch"]
    field: str
    previous: tuple[IntentValue, ...]
    current: tuple[IntentValue, ...]
    reason: str


@dataclass(frozen=True, slots=True)
class IntentDelta:
    turn_id: str
    changes: tuple[IntentChange, ...] = ()
    affected_needs: tuple[str, ...] = ()
    unresolved: tuple[str, ...] = ()


def _key(text: str) -> str:
    return "".join(text.casefold().split())


def _values(items: tuple[IntentItem, ...], turn_id: str) -> tuple[IntentValue, ...]:
    unique: dict[str, IntentValue] = {}
    for item in items:
        unique.setdefault(_key(item.text), IntentValue(item.text, turn_id, item.span))
    return tuple(unique.values())


def _removal_spans(text: str) -> tuple[tuple[int, int], ...]:
    spans = []
    for clause in _CLAUSE.finditer(text):
        prefix = _REMOVE_PREFIX.match(clause[0])
        suffix = _REMOVE_SUFFIX.search(clause[0])
        if prefix:
            spans.append((clause.start() + prefix.end(), clause.end()))
        elif suffix:
            spans.append((clause.start(), clause.start() + suffix.start()))
    return tuple(spans)


def _is_removed(item: IntentItem, spans: tuple[tuple[int, int], ...]) -> bool:
    return any(start <= item.span.start and item.span.end <= end for start, end in spans)


def _topic_replacements(frame: IntentFrame) -> dict[str, str]:
    items = sorted(frame.knowledge_objects, key=lambda item: (item.span.start, item.span.end))
    return {
        _key(old.text): _key(new.text)
        for old, new in zip(items, items[1:])
        if old.span.end <= new.span.start
        and _REPLACE_BETWEEN.fullmatch(frame.primary_text[old.span.end:new.span.start])
    }


def _merge(
    field: str,
    previous: tuple[IntentValue, ...],
    incoming: tuple[IntentValue, ...],
    changes: list[IntentChange],
) -> tuple[IntentValue, ...]:
    existing = {_key(value.text) for value in previous}
    added = tuple(value for value in incoming if _key(value.text) not in existing)
    if previous:
        changes.append(IntentChange("inherit", field, previous, previous, "carry_forward"))
    if added:
        changes.append(IntentChange("add", field, (), added, "current_turn"))
    return (*previous, *added)


def _replace(
    field: str,
    previous: tuple[IntentValue, ...],
    incoming: tuple[IntentValue, ...],
    reason: str,
    changes: list[IntentChange],
    *,
    switch: bool = False,
) -> tuple[IntentValue, ...]:
    if tuple(_key(value.text) for value in previous) == tuple(_key(value.text) for value in incoming):
        return _merge(field, previous, incoming, changes)
    operation = "switch" if switch else "replace" if previous else "add"
    changes.append(IntentChange(operation, field, previous, incoming, reason))
    return incoming


def _time_slot(value: IntentValue) -> str:
    if _DURATION.fullmatch(value.text):
        return "duration"
    if value.span and value.span.source == "payload.exam_date":
        return "exam_date"
    return value.text


def _reduce_time(
    previous: tuple[IntentValue, ...],
    frame: IntentFrame,
    turn_id: str,
    changes: list[IntentChange],
    unresolved: list[str],
) -> tuple[IntentValue, ...]:
    result = []
    incoming = _values(frame.time_constraints, turn_id)
    for slot in dict.fromkeys(_time_slot(value) for value in (*previous, *incoming)):
        old = tuple(value for value in previous if _time_slot(value) == slot)
        proposed = tuple(value for value in incoming if _time_slot(value) == slot)
        if slot == "duration":
            textual = tuple(
                value for value in proposed
                if value.span and value.span.source != "payload.available_hours"
            )
            explicit_start = next((
                value.span.start for value in textual
                if _TIME_OVERRIDE.search(frame.primary_text[:value.span.start])
            ), None)
            if explicit_start is not None:
                proposed = tuple(value for value in textual if value.span.start >= explicit_start)
            if len(proposed) > 1:
                unresolved.append("conflicting_duration")
                proposed = ()
        if proposed:
            result.extend(_replace("time", old, proposed, f"updated_{slot}", changes))
        else:
            result.extend(_merge("time", old, (), changes))
    return tuple(result)


def reduce_intent(
    previous: IntentState,
    frame: IntentFrame,
    *,
    turn_id: str,
    course_ids: tuple[str, ...],
) -> tuple[IntentDelta, IntentState]:
    """Apply one completed turn. The session caller supplies the bound course IDs.

    Course and task switches invalidate previous bindings first. Within the new
    context, explicit replacement precedes addition and removal wins a conflict.
    Unresolved references remain observations for the history step.
    """
    if not turn_id:
        raise ValueError("turn_id must be nonempty")
    if turn_id in previous.applied_turn_ids:
        return IntentDelta(turn_id), previous

    changes: list[IntentChange] = []
    unresolved: list[str] = []
    bound_courses = tuple(sorted(set(course_ids)))
    state = previous
    reset_reason = (
        "course_changed" if previous.course_ids != bound_courses
        else "task_changed" if previous.task_type != frame.task_type
        else None
    )
    for field, before, after in (
        ("course_ids", previous.course_ids, bound_courses),
        ("task_type", (previous.task_type,) if previous.task_type else (), (frame.task_type,)),
    ):
        if before != after:
            changes.append(IntentChange(
                "switch" if before else "add", field,
                tuple(IntentValue(text, previous.binding_turn_id) for text in before),
                tuple(IntentValue(text, turn_id) for text in after),
                "bound_course" if field == "course_ids" else "workflow_task",
            ))
    if reset_reason:
        for field in ("topics", "time", "math", "questions", "years"):
            values = getattr(previous, field)
            if values:
                changes.append(IntentChange("switch", field, values, (), reset_reason))
        state = IntentState()

    spans = _removal_spans(frame.primary_text)
    removed = {_key(item.text) for item in frame.knowledge_objects if _is_removed(item, spans)}
    replacements = _topic_replacements(frame)
    replacements = {before: after for before, after in replacements.items() if before != after}
    positive = _values(tuple(
        item for item in frame.knowledge_objects
        if not _is_removed(item, spans) and _key(item.text) not in replacements
    ), turn_id)
    if removed.intersection(_key(value.text) for value in positive):
        unresolved.append("conflicting_topic_directives")
    incoming_topics = tuple(value for value in positive if _key(value.text) not in removed)
    withdrawn = tuple(value for value in state.topics if _key(value.text) in removed)
    if withdrawn:
        changes.append(IntentChange("remove", "topics", withdrawn, (), "explicit_withdrawal"))
    kept_topics = tuple(value for value in state.topics if _key(value.text) not in removed)
    replace_topics = bool(_REPLACE_TOPICS.match(frame.primary_text))
    if replace_topics and not incoming_topics:
        unresolved.append("unknown_replacement_topic")
    if replace_topics and incoming_topics:
        topics = _replace("topics", kept_topics, incoming_topics, "explicit_topic_switch", changes, switch=True)
    else:
        active = {_key(value.text): value for value in kept_topics}
        candidates = {_key(value.text): value for value in incoming_topics}
        for before, after in replacements.items():
            if before not in active:
                continue
            if after in removed or after not in candidates and after not in active:
                unresolved.append("conflicting_topic_directives")
                continue
            old = active.pop(before)
            new = active.get(after) or candidates.pop(after)
            changes.append(IntentChange("replace", "topics", (old,), (new,), "explicit_topic_replacement"))
            active[after] = new
        topics = _merge("topics", tuple(active.values()), tuple(candidates.values()), changes)

    time = _reduce_time(state.time, frame, turn_id, changes, unresolved)
    math_values = _values(tuple(item for item in frame.math_constraints if not _is_removed(item, spans)), turn_id)
    topic_switched = replace_topics and incoming_topics and topics != kept_topics
    math = (
        _replace("math", state.math, math_values, "topic_changed", changes, switch=True)
        if topic_switched else _merge("math", state.math, math_values, changes)
    )
    new_questions = tuple(IntentValue(ref, turn_id) for ref in frame.question_refs)
    new_years = tuple(IntentValue(ref, turn_id) for ref in frame.year_refs)
    year_changed = bool(new_years and tuple(v.text for v in new_years) != tuple(v.text for v in state.years))
    questions = (
        _replace("questions", state.questions, new_questions, "updated_question_binding", changes)
        if new_questions or year_changed or topic_switched
        else _merge("questions", state.questions, (), changes)
    )
    years = (
        _replace("years", state.years, new_years, "updated_year_binding", changes)
        if new_years or new_questions or topic_switched else _merge("years", state.years, (), changes)
    )

    if _REFERENCE.search(frame.primary_text):
        unresolved.append("unresolved_reference")
    if spans and not removed:
        unresolved.append("unknown_withdrawal_target")
    affected = [
        value.text
        for change in changes
        if change.operation != "inherit" and change.field in {"topics", "questions"}
        for value in (*change.previous, *change.current)
    ]
    if any(change.operation != "inherit" and change.field in {"math", "years"} for change in changes):
        affected.extend(value.text for value in (*previous.questions, *questions, *topics))
    return (
        IntentDelta(turn_id, tuple(changes), tuple(dict.fromkeys(affected)), tuple(unresolved)),
        IntentState(
            course_ids=bound_courses,
            task_type=frame.task_type,
            binding_turn_id=turn_id if reset_reason else previous.binding_turn_id,
            topics=topics,
            time=time,
            math=math,
            questions=questions,
            years=years,
            applied_turn_ids=previous.applied_turn_ids | {turn_id},
        ),
    )
