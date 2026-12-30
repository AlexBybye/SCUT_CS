"""Offline study routing regression: no credentials, services or real user history."""
from types import SimpleNamespace

from scut_senior_api.contracts import TraceSafeResult
from scut_senior_api.ports import ConversationTurn, RetrievedSource
from scut_senior_api.runtime.selection import Selection, StudyPlanner
from scut_senior_api.runtime.evidence_selection import EvidenceRequest, choose_evidence

def request(q):
    return SimpleNamespace(workflow_payload=SimpleNamespace(question=q), knowledge_scope="course_first")

def invalid(_task):
    raise ValueError("invalid synthetic planner response")

def planner():
    return StudyPlanner("高等数学", True, semantic=True)

def test_greeting_may_clarify_but_exam_review_retrieves_after_invalid_decision():
    assert planner().decide(request("你好"), (), invalid, None) == "ask_clarification"
    p = planner()
    assert p.decide(request("能依据历年的期末试题安排复习重点吗？"), (), invalid, None) == "retrieve"
    assert p.choice.exam_stats
    assert p.evidence_request().review_overview
    assert p.evidence_request().past_exam
    assert p.fallback_reason == "invalid_plan"

def test_exam_review_adaptation_reuses_validated_intent_and_preserves_student_constraints():
    previous = (ConversationTurn("user", "希望按考试资料制定复习顺序", exam_review_context=True),
                ConversationTurn("assistant", "先给出复习计划。"),
                ConversationTurn("user", "我时间不多"))
    p = planner()
    q = request("我零基础，想优先复习分值高且容易上手的内容")
    assert p.decide(q, previous, invalid, None) == "retrieve"
    assert p.choice.exam_stats
    assert "复习" in p.query
    # The current user question is not replaced by the fallback query.
    assert "零基础" in q.workflow_payload.question
    p = planner()
    assert p.fallback(q, previous) == "retrieve"
    assert p.choice.exam_stats and p.fallback_reason == "decision_budget"

def test_valid_search_for_review_has_stats_but_specific_locator_is_not_overridden():
    def search(_):
        return Selection(route="search", query="历年数学考题", moves=["schedule"], depth="normal", exam_stats=False, clarify="")
    p = planner()
    assert p.decide(request("依据往年考试制定复习计划"), (), search, None) == "retrieve"
    assert p.choice.exam_stats
    p = planner()
    prev = (ConversationTurn("user", "历年考试复习", exam_review_context=True),)
    assert p.decide(request("复习2023年第2题"), prev, invalid, None) == "retrieve"
    assert not p.choice.exam_stats
    assert "2023" in p.query

def test_no_locator_does_not_mean_missing_premise_and_new_topic_does_not_inherit_plan():
    p = planner()
    assert p.decide(request("请解释不定积分"), (), invalid, None) == "retrieve"
    assert p.query == "请解释不定积分"
    prev = (ConversationTurn("user", "历年考试复习", exam_review_context=True),)
    p = planner()
    assert p.decide(request("换个话题，解释算法时间复杂度"), prev, invalid, None) == "retrieve"
    assert not p.choice.exam_stats
    assert p.query == "换个话题，解释算法时间复杂度"
    assert TraceSafeResult(reason_code="invalid_selection", degradation_code="invalid_plan").degradation_code == "invalid_plan"

def test_review_prefers_diverse_authorized_question_examples_without_new_candidates():
    def s(source, num, year):
        return RetrievedSource(f"{source}-{num}", "course", source,
            f"{year}期末试卷", f"求解题目 {source}-{num}", "page", num, num,
            str(num), (), evidence_role="question")
    hits = [s("a",i,2024) for i in range(1,5)] + [s("b",1,2021),s("c",1,2018)]
    result = choose_evidence(hits, limit=3, request=EvidenceRequest(
        roles=("question",), past_exam=True, review_overview=True))
    assert [item.source_id for item in result] == ["a","b","c"]
    assert all(item in hits for item in result)

def test_valid_clarification_and_intervening_unrelated_turn_are_respected():
    p = planner()
    def clarify(_):
        return Selection(route="clarify", query="", moves=[], depth="normal",
                         exam_stats=False, clarify="具体哪部分？")
    assert p.decide(request("这个"), (), clarify, None) == "ask_clarification"
    assert not p.last_used_fallback
    old_plan = ConversationTurn("user", "往年考试复习建议", exam_review_context=True)
    p = planner()
    assert p.decide(request("零基础怎么上手"), (old_plan, ConversationTurn("user", "请解释计算机时钟")), invalid, None) == "retrieve"
    assert not p.choice.exam_stats
    p = planner()
    assert p.decide(request("你好"), (old_plan,), invalid, None) == "ask_clarification"

def test_history_intent_marker_cannot_cross_course_or_knowledge_scope():
    from scut_senior_api.service import _build_conversation_history
    from scut_senior_api.contracts import KnowledgeQaPayload, WorkflowType, RunStatus, AnswerStatus
    from uuid import uuid4
    def req(q,scope="course_first"):
        return SimpleNamespace(workflow_type=WorkflowType.KNOWLEDGE_QA,
            workflow_payload=KnowledgeQaPayload(question=q),
            knowledge_scope=scope, course_scope="single")
    def attempt(course, question, scope="course_first", plan=False):
        return SimpleNamespace(workflow_run_id=uuid4(), attempt_group_id=uuid4(),
            request=req(question,scope), result=SimpleNamespace(
                run_status=RunStatus.COMPLETED, answer_status=AnswerStatus.PARTIAL,
                repository_answer="学习说明", answer_blocks=[], citations=[],
                workflow_output={"exam_review":{"sample":True}} if plan else {},
                course_ids=[course], corpus_version="v1", course_pack_version="p1"))
    r=attempt("course_a","往年考试复习计划",plan=True)
    prior=_build_conversation_history(SimpleNamespace(runs=[r]), course_ids=["course_a"],
        request=req("零基础"))
    assert prior[0].exam_review_context
    assert not _build_conversation_history(SimpleNamespace(runs=[r]), course_ids=["course_b"],
        request=req("零基础"))
    assert not _build_conversation_history(SimpleNamespace(runs=[r]), course_ids=["course_a"],
        request=req("零基础","course_only"))

def test_exam_record_roles_do_not_inflate_formal_topic_occurrences():
    from scut_senior_api.exam_review import ExamCorpusFacts, ExamQuestionFact, ExamSourceFact, build_exam_review_plan, render_exam_review_appendix
    srcs=(ExamSourceFact("paper","2020期末试卷","past_exam",2020),
          ExamSourceFact("answer","2020期末答案","past_exam_answer",2020),
          ExamSourceFact("practice","2021练习","practice_exam",2021))
    qs=tuple(ExamQuestionFact("q1", r.source_id,r.source_title,r.year,
              (r.source_title,"不定积分"),"page",1,1) for r in srcs)
    facts=ExamCorpusFacts("course","v1","p1",srcs,qs,())
    plan=build_exam_review_plan(course_id="course",payload_syllabus=None,payload_weak_topics=[],
        payload_available_hours=None,knowledge_scope_allows_general=True,facts=facts)
    stats=plan.past_exam_stats
    assert stats["question_count"] == 3
    assert stats["distinct_exam_question_count"] is None
    assert {row["key"]: row["count"] for row in stats["record_role_distribution"]} == {
        "past_exam":1,"past_exam_answer":1,"practice_exam":1}
    assert sum(x["count"] for x in stats["paper_type_distribution"]) == 1
    assert plan.knowledge_points
    assert len(plan.knowledge_points[0]["questions"]) == 1
    assert "未完成跨文档去重" in render_exam_review_appendix(plan)
