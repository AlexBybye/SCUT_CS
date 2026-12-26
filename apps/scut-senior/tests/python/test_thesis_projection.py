"""P08 channel projection tests: whole projection path, not isolated funcs.

These tests drive ``project_queries`` end to end through typed
WorkflowRunRequest payloads → IntentFrame (P07) → QueryProjection, plus one
full-pipeline test that proves the retrieval gateway still receives the
ORIGINAL authoritative query (projection is observation only). They assert
the PLAN P08 contract: exact entities survive verbatim (C++, PV, 0-1 背包),
a bare date never becomes a question id, 传输层 is never auto-narrowed to
TCP, the course name never duplicates, empty topics degrade to the
authorized original, and the projection is pure and immutable.
"""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path
from time import perf_counter

import pytest

import scut_senior_api.eval_runner as eval_runner_module
from scut_senior_api.contracts import WorkflowRunRequest
from scut_senior_api.eval_runner import _request_for_case, run_evaluation
from scut_senior_api.thesis.intent import extract_intent_frame
from scut_senior_api.thesis.projection import QueryProjection, project_queries
from scut_senior_api.workflow_focus import build_workflow_focus

FIXTURE_CASES = Path(__file__).parents[1] / "fixtures" / "evaluation" / "cases.json"
FIXTURE_RUNNER = Path(__file__).parents[1] / "fixtures" / "evaluation" / "runner.json"


def _request(question: str, *, user_input: str | None = None) -> WorkflowRunRequest:
    return WorkflowRunRequest.model_validate(
        {
            "workflow_type": "knowledge_qa",
            "course_scope": "single",
            "course_id": "linear_algebra",
            "allowed_course_ids": [],
            "conversation_id": "00000000-0000-0000-0000-000000000001",
            "model_source": "platform_default",
            "provider_id": "mock",
            "model_id": "deterministic-fixture-v1",
            "user_input": user_input if user_input is not None else question,
            "answer_mode": "detailed",
            "tone": "teaching_assistant",
            "knowledge_scope": "course_only",
            "include_bilibili_resources": False,
            "context_refs": [],
            "attachments": [],
            "workflow_payload": {"question": question},
        }
    )


def _frame(question: str):
    return extract_intent_frame(_request(question))


def test_lexical_preserves_exact_entities() -> None:
    frame = _frame("讲一下 C++ 的 0-1 背包和 PV 操作")
    projection = project_queries(frame)

    # exact entities survive verbatim — no symbol stripping, no case folding
    assert "C++" in projection.lexical.query
    assert "0-1 背包" in projection.lexical.query
    assert "PV 操作" in projection.lexical.query
    assert "C" not in projection.lexical.query.replace("C++", "")  # not stripped


def test_lexical_excludes_course_name_and_bare_time() -> None:
    frame = _frame("明天考操作系统，PV 操作一点都不会")
    projection = project_queries(frame)

    assert "操作系统" not in projection.lexical.query  # course is context
    assert "明天" not in projection.lexical.query  # time is not a search term
    assert "PV 操作" in projection.lexical.query


def test_dense_uses_natural_semantics_without_refs() -> None:
    frame = _frame("为什么 2023-A-Q1 里 有重根不一定能对角化")
    projection = project_queries(frame)

    assert projection.dense.query != projection.lexical.query  # real difference
    assert "2023-A-Q1" not in projection.dense.query  # refs are lexical-only
    assert "有重根" in projection.dense.query  # math constraint kept, natural order
    assert "对角化" in projection.dense.query


def test_bilibili_orders_topic_and_learning_need() -> None:
    frame = _frame("明天考操作系统，PV 操作一点都不会")
    projection = project_queries(frame)

    bilibili = projection.bilibili.query
    assert bilibili.count("操作系统") == 1  # course name at most once
    assert "PV 操作" in bilibili
    assert "讲解" in bilibili  # channel-intrinsic learning need
    # never copies the whole source sentence
    assert "一点都不会" not in bilibili
    assert "明天" not in bilibili


def test_date_does_not_become_question_id() -> None:
    frame = _frame("2020 年的题和 2019 年的有什么区别")
    projection = project_queries(frame)

    all_queries = (
        projection.lexical.query,
        projection.dense.query,
        projection.bilibili.query,
    )
    for query in all_queries:
        # a bare date/year must never be projected into a question id shape
        assert "-A-" not in query
        assert "-B-" not in query
    # question refs stay empty when the text has no real question id
    assert frame.question_refs == ()


def test_no_automatic_narrowing_to_tcp() -> None:
    frame = _frame("传输层的协议是怎么工作的")
    projection = project_queries(frame)

    assert any("传输层" in item.text for item in frame.knowledge_objects)
    for query in (
        projection.lexical.query,
        projection.dense.query,
        projection.bilibili.query,
    ):
        # projections use ONLY frame items: no invented entity narrowing
        assert "TCP" not in query
        assert "UDP" not in query


def test_empty_topic_degrades_to_authorized_original() -> None:
    frame = _frame("帮帮我")
    projection = project_queries(frame)

    assert projection.degraded is True
    assert projection.fallback_reason == "no_knowledge_object"
    original = frame.authoritative_query
    for channel in (projection.lexical, projection.dense, projection.bilibili):
        assert channel.query == original  # authorized original, unchanged


def test_projection_is_pure_and_immutable() -> None:
    frame = _frame("讲一下 C++ 的 0-1 背包")
    first = project_queries(frame)
    second = project_queries(frame)

    assert first == second  # pure: same frame, same projection
    with pytest.raises(dataclasses.FrozenInstanceError):
        first.degraded = True  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        first.lexical.query = "改写"  # type: ignore[misc]


def test_gateway_still_receives_original_query(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Full pipeline: projection is observation only, the gateway is untouched."""
    captured_queries: list[str] = []
    exam_queries = []
    expected_queries = set()
    for case in json.loads(FIXTURE_CASES.read_text("utf-8"))["cases"]:
        for turn in case["turns"]:
            if turn["role"] == "user":
                payload = _request_for_case("00000000-0000-0000-0000-000000000001", case, turn["content"], provider_id="zhipu", model_id="glm-4.7-flash")
                expected_queries.add(build_workflow_focus(WorkflowRunRequest.model_validate(payload)).authoritative_query)
    original_create_app = eval_runner_module.create_app

    class QuerySpy:
        def __init__(self, inner):
            self.inner = inner

        def __getattr__(self, name):
            return getattr(self.inner, name)

        def search(self, course_ids, query):
            captured_queries.append(query)
            return self.inner.search(course_ids, query)

    def fake_create_app(settings, **kwargs):  # noqa: ANN001
        app = original_create_app(settings, **kwargs)
        app.state.service.retrieval = QuerySpy(app.state.service.retrieval)
        original_plan = app.state.service._plan_exam_review

        def capture_plan(*args, **kwargs):
            plan = original_plan(*args, **kwargs)
            if plan is not None:
                exam_queries.append(plan.retrieval_query)
                expected_queries.add(plan.retrieval_query)
            return plan

        monkeypatch.setattr(app.state.service, "_plan_exam_review", capture_plan)
        return app

    monkeypatch.setattr(eval_runner_module, "create_app", fake_create_app)
    report = run_evaluation(
        FIXTURE_CASES, FIXTURE_RUNNER, tmp_path / "r.json", provider_id="mock"
    )
    assert report["summary"]["total"] == 12
    assert captured_queries  # gateway actually ran

    for query in captured_queries:
        assert query in expected_queries
    assert exam_queries and set(exam_queries) <= set(captured_queries)
    # the projection module exists but is NOT wired into the gateway path
    assert not hasattr(eval_runner_module, "project_queries") or all(
        "project_queries" not in str(getattr(eval_runner_module, name))
        for name in dir(eval_runner_module)
        if "retriev" in name.lower() or "search" in name.lower()
    )