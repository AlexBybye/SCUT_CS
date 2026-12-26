from uuid import UUID

from scut_senior_api.contracts import ExamReviewPayload, KnowledgeQaPayload, WorkflowRunRequest
from scut_senior_api.thesis.delta import IntentState, reduce_intent
from scut_senior_api.thesis.intent import extract_intent_frame


def _turn(state, turn_id, question, *, course_id="linear_algebra", hours=None, review=True):
    payload = (
        ExamReviewPayload(available_hours=hours, goals=[], weak_topics=[])
        if review else KnowledgeQaPayload(question=question)
    )
    request = WorkflowRunRequest.model_validate({
        "workflow_type": "exam_review" if review else "knowledge_qa",
        "course_scope": "single",
        "course_id": course_id,
        "allowed_course_ids": [],
        "conversation_id": UUID(int=1),
        "model_source": "platform_default",
        "provider_id": "mock",
        "model_id": "deterministic-fixture-v1",
        "user_input": question,
        "answer_mode": "detailed",
        "tone": "teaching_assistant",
        "knowledge_scope": "course_only",
        "include_bilibili_resources": False,
        "context_refs": [],
        "attachments": [],
        "workflow_payload": payload,
    })
    return reduce_intent(
        state, extract_intent_frame(request), turn_id=turn_id, course_ids=(request.course_id,)
    )


def _topics(state):
    return tuple(item.text for item in state.topics)


def test_duration_replacement_then_local_withdrawal():
    _, initial = _turn(IntentState(), "1", "复习重点：矩阵和特征值", hours=12)
    delta, revised = _turn(initial, "2", "改成 6 小时", hours=12)
    assert revised.course_ids == initial.course_ids == ("linear_algebra",)
    assert revised.topics == initial.topics
    assert [item.text for item in revised.time] == ["6 小时"]
    time_change, = [change for change in delta.changes if change.operation == "replace"]
    assert (time_change.field, time_change.reason) == ("time", "updated_duration")
    assert time_change.previous[0].turn_id == "1"
    assert time_change.current[0].turn_id == "2"
    assert delta.affected_needs == ()

    delta, revised = _turn(revised, "3", "矩阵不考了")
    assert _topics(revised) == ("特征值",)
    assert [item.text for item in revised.time] == ["6 小时"]
    assert delta.affected_needs == ("矩阵",)
    removal, = [change for change in delta.changes if change.operation == "remove"]
    assert removal.reason == "explicit_withdrawal"
    assert removal.previous[0].span is not None
    assert removal.previous[0].turn_id == "1"


def test_course_switch_clears_previous_bindings():
    _, initial = _turn(IntentState(), "1", "复习 2023-A-Q1：有重根的矩阵", hours=12)
    delta, switched = _turn(initial, "2", "考传输层", course_id="computer_network")
    assert switched.course_ids == ("computer_network",)
    assert _topics(switched) == ("传输层",)
    assert switched.time == switched.math == switched.questions == switched.years == ()
    assert {"矩阵", "2023-A-Q1", "传输层"} <= set(delta.affected_needs)
    evidence = [change for change in delta.changes if change.reason == "course_changed"]
    assert {change.field for change in evidence} == {"topics", "time", "math", "questions", "years"}


def test_append_then_replay_same_turn_is_idempotent():
    _, initial = _turn(IntentState(), "1", "讲一下矩阵", review=False)
    delta, updated = _turn(initial, "2", "再讲特征值", review=False)
    assert _topics(updated) == ("矩阵", "特征值")
    assert delta.affected_needs == ("特征值",)
    repeated, same = _turn(updated, "2", "再讲行列式", review=False)
    assert repeated.changes == repeated.affected_needs == ()
    assert same is updated


def test_same_turn_withdrawal_wins_but_math_negation_keeps_the_topic():
    _, initial = _turn(IntentState(), "1", "讲一下矩阵和特征值", review=False)
    delta, conflicted = _turn(initial, "2", "再讲矩阵，矩阵不考了", review=False)
    assert _topics(conflicted) == ("特征值",)
    assert "conflicting_topic_directives" in delta.unresolved
    delta, constrained = _turn(conflicted, "3", "为什么有重根不一定能对角化", review=False)
    assert any("对角化" in topic for topic in _topics(constrained))
    assert any(item.text == "有重根" for item in constrained.math)
    assert all(change.operation != "remove" for change in delta.changes)


def test_unresolved_reference_does_not_guess_and_topic_switch_clears_question():
    _, initial = _turn(IntentState(), "1", "讲矩阵的 2023-A-Q1", review=False)
    delta, pending = _turn(initial, "2", "那它是哪个？", review=False)
    assert delta.unresolved == ("unresolved_reference",)
    assert delta.affected_needs == ()
    assert pending.topics == initial.topics and pending.questions == initial.questions
    delta, switched = _turn(pending, "3", "改问特征值", review=False)
    assert _topics(switched) == ("特征值",)
    assert switched.questions == switched.years == ()
    assert {"矩阵", "2023-A-Q1", "特征值"} == set(delta.affected_needs)


def test_ambiguous_duration_preserves_previous_value():
    _, initial = _turn(IntentState(), "1", "复习矩阵", hours=12)
    delta, pending = _turn(initial, "2", "改成 6 小时还是 8 小时？", hours=12)
    assert "conflicting_duration" in delta.unresolved
    assert pending.time == initial.time


def test_year_change_invalidates_old_question_binding():
    _, initial = _turn(IntentState(), "1", "讲矩阵的 2023-A-Q1", review=False)
    delta, updated = _turn(initial, "2", "换成 2024 年的题", review=False)
    assert updated.questions == ()
    assert [item.text for item in updated.years] == ["2024"]
    assert "2023-A-Q1" in delta.affected_needs


def test_explicit_topic_replacement_keeps_unrelated_need():
    _, initial = _turn(IntentState(), "1", "讲矩阵和特征值", review=False)
    delta, updated = _turn(initial, "2", "矩阵换成行列式", review=False)
    assert set(_topics(updated)) == {"特征值", "行列式"}
    change, = [change for change in delta.changes if change.operation == "replace"]
    assert change.previous[0].text == "矩阵"
    assert change.current[0].text == "行列式"
    assert set(delta.affected_needs) == {"矩阵", "行列式"}
