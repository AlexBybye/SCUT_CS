"""P07 single-turn intent frame tests: whole extraction path, not isolated funcs.

These tests drive ``extract_intent_frame`` end to end through typed
WorkflowRunRequest payloads (mirroring the field-access rules that
``workflow_focus.build_workflow_focus`` already documents). They assert the
PLAN P07 contract: time vs knowledge objects are distinguished ("明天考操作
系统，PV 操作一点都不会"), negations keep their original scope ("为什么有重
根不一定能对角化"), nothing is guessed when no topic exists, the frame is
answer-blind for mistake_review, all five workflows stay within their
documented permission rules, and the frame is immutable with exact source
spans everywhere.
"""

from __future__ import annotations

import dataclasses
from datetime import date

import pytest

from scut_senior_api.contracts import (
    ExamReviewPayload,
    KnowledgeQaPayload,
    MistakeReviewPayload,
    ProblemTutorPayload,
    TemporaryMaterialReadingPayload,
    WorkflowRunRequest,
)
from scut_senior_api.thesis.intent import (
    IntentFrame,
    extract_intent_frame,
)
from scut_senior_api.workflow_focus import build_workflow_focus


def _request(
    workflow_type: str,
    payload,
    *,
    user_input: str = "请回答",
    course_id: str = "linear_algebra",
) -> WorkflowRunRequest:
    return WorkflowRunRequest.model_validate(
        {
            "workflow_type": workflow_type,
            "course_scope": "single",
            "course_id": course_id,
            "allowed_course_ids": [],
            "conversation_id": "00000000-0000-0000-0000-000000000001",
            "model_source": "platform_default",
            "provider_id": "mock",
            "model_id": "deterministic-fixture-v1",
            "user_input": user_input,
            "answer_mode": "detailed",
            "tone": "teaching_assistant",
            "knowledge_scope": "course_only",
            "include_bilibili_resources": False,
            "context_refs": [],
            "attachments": [],
            "workflow_payload": payload,
        }
    )


def test_time_and_knowledge_are_distinguished() -> None:
    request = _request(
        "knowledge_qa",
        {"question": "明天考操作系统，PV 操作一点都不会"},
        user_input="明天考操作系统，PV 操作一点都不会",
    )
    frame = extract_intent_frame(request)

    time_texts = [item.text for item in frame.time_constraints]
    knowledge_texts = [item.text for item in frame.knowledge_objects]
    context_texts = [item.text for item in frame.course_context]

    # time and knowledge land in DIFFERENT fields, never merged
    assert any("明天" in text for text in time_texts)
    assert any("PV 操作" in text or "PV操作" in text for text in knowledge_texts)
    # the generic course name is context, never a knowledge object
    assert any("操作系统" in text for text in context_texts)
    assert not any("操作系统" in text for text in knowledge_texts)
    assert frame.unresolved == ()


def test_negation_is_preserved_with_original_scope() -> None:
    request = _request(
        "knowledge_qa", {"question": "为什么有重根不一定能对角化"}
    )
    frame = extract_intent_frame(request)

    negation_texts = [item.text for item in frame.negations]
    math_texts = [item.text for item in frame.math_constraints]
    knowledge_texts = [item.text for item in frame.knowledge_objects]

    # the negation keeps its original meaning and scope — never flipped
    assert any(text.startswith("不一定") for text in negation_texts)
    assert any("对角化" in text for text in negation_texts)
    # the math precondition is kept as a constraint, with its span
    assert any("有重根" in text for text in math_texts)
    # concept hits ground the knowledge objects in the source text
    assert any("对角化" in text for text in knowledge_texts)
    for item in frame.negations:
        assert 0 <= item.span.start < item.span.end
        assert item.span.source == "payload.question"


def test_no_topic_is_not_guessed() -> None:
    request = _request("knowledge_qa", {"question": "帮帮我"})
    frame = extract_intent_frame(request)

    assert frame.knowledge_objects == ()
    assert "no_knowledge_object_detected" in frame.unresolved
    # no invented topic, no fallback course name
    assert frame.course_context == ()


def test_five_workflows_keep_permissions() -> None:
    cases = [
        ("knowledge_qa", {"question": "解释线性无关的定义"},
         {"user_input": "外层输入应被忽略"}),
        ("exam_review", {"syllabus": None, "goals": [], "weak_topics": []},
         {"user_input": "明天考线性代数，矩阵对角化不会"}),
        ("problem_tutor", {"problem": "求矩阵 A 的特征值", "help_level": "step_by_step"},
         {"user_input": "这道题怎么做"}),
        ("mistake_review",
         {"problem": "判断矩阵是否可对角化",
          "original_answer": "答案是肯定的", "review_focus": None},
         {"user_input": "帮我改错"}),
        ("temporary_material_reading",
         {"material_title": None,
          "material_text": "# 矩阵对角化讲义\n本章讨论特征值。"},
         {"user_input": "看看这份材料"}),
    ]
    for workflow_type, payload, extras in cases:
        request = _request(workflow_type, payload, **extras)
        frame = extract_intent_frame(request)

        # the documented permission rule survives: authority comes from the
        # typed payload (except exam_review, whose outer input leads), and
        # the frame simply reuses workflow_focus without touching scope
        focus = build_workflow_focus(request)
        assert frame.authoritative_query == focus.authoritative_query
        assert frame.focus_strategy == str(focus.focus_strategy)
        assert frame.workflow_type == workflow_type
        assert frame.task_type == workflow_type.replace("knowledge_qa", "qa").replace(
            "temporary_material_reading", "material_reading"
        )
        # a frame carries no permission field: it observes, never grants
        assert not any(
            "scope" in field_name or "permission" in field_name
            for field_name in IntentFrame.__dataclass_fields__
        )


def test_answer_blind_for_mistake_review() -> None:
    request = _request(
        "mistake_review",
        {
            "problem": "判断矩阵是否可对角化",
            "original_answer": "特征值是 5，所以一定可对角化",
            "reference_answer": "错：有重根时不可对角化",
            "review_focus": None,
        },
        user_input="帮我改错",
    )
    frame = extract_intent_frame(request)

    # the authoritative query and every span come from the problem only
    assert frame.authoritative_query == "判断矩阵是否可对角化"
    answer_leak = [item.text for item in frame.knowledge_objects
                   if "一定可对角化" in item.text or "特征值是 5" in item.text]
    assert answer_leak == []


def test_frame_is_immutable() -> None:
    request = _request("knowledge_qa", {"question": "解释递归"})
    frame = extract_intent_frame(request)
    with pytest.raises(dataclasses.FrozenInstanceError):
        frame.task_type = "exam_review"  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        frame.authoritative_query = "改写"  # type: ignore[misc]


def test_question_and_year_refs_extracted() -> None:
    request = _request(
        "knowledge_qa",
        {"question": "2023-A-Q1 和 2020 年的题有什么区别？"},
    )
    frame = extract_intent_frame(request)
    assert "2023-A-Q1" in frame.question_refs
    assert "2023" in frame.year_refs or "2020" in frame.year_refs


def test_exam_review_uses_structured_time_fields() -> None:
    request = _request(
        "exam_review",
        {
            "syllabus": None,
            "exam_date": "2027-01-10",
            "available_hours": 6.0,
            "goals": [], "weak_topics": ["矩阵对角化"],
        },
        user_input="明天考线性代数，矩阵对角化不会",
    )
    frame = extract_intent_frame(request)
    time_texts = [item.text for item in frame.time_constraints]
    sources = [item.span.source for item in frame.time_constraints]
    # structured payload time beats text guessing, and both are kept
    assert any("2027-01-10" in text for text in time_texts)
    assert any("payload.exam_date" in source for source in sources)
    assert any("小时" in text for text in time_texts)
    # the exam_review exception: outer user_input IS the review question
    assert frame.authoritative_query.startswith("明天考线性代数")
    assert "exam_review_without_syllabus" in frame.unresolved
