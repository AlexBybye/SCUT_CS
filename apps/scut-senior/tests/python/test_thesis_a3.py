"""A3 component checks use typed questions, logged metadata and real course packs."""
from types import SimpleNamespace as Row
from uuid import UUID
from dataclasses import replace
from scut_senior_api.thesis.evidence import Assessment, Need, Plan
import json

import pytest

from scut_senior_api.contracts import WorkflowRunRequest, TraceSafeResult
from scut_senior_api.eval_runner import _request_for_case, GatewayCallLedger, DEFAULT_CORPUS_STORE
from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
from scut_senior_api.thesis.history import snapshot
from scut_senior_api.thesis.evidence import AssessmentTask, fingerprint, route


def question(text):
    case = dict(course_scope="single", workflow_type="knowledge_qa",
                knowledge_scope="course_only", course_id="linear_algebra")
    return WorkflowRunRequest.model_validate(_request_for_case(
        str(UUID(int=1)), case, text, provider_id="zhipu", model_id="glm-4.7-flash"))


def attempt(n, text, parent=None, status="completed"):
    req = question(text)
    event = Row(node="a3_context", result=TraceSafeResult(
        a3_parent_id=UUID(int=parent) if parent else None, a3_keys=[]))
    return Row(request=req, result=Row(trace=[event], run_status=status,
               course_ids=[req.course_id]), workflow_run_id=UUID(int=n), updated_at=n)


def test_follow_only_linked_completed_predecessors():
    root = attempt(1, "TCP累计确认号表示什么？")
    other = attempt(2, "并发分支", 1)
    child = attempt(3, "那它是501时呢？", 1)
    failed = attempt(4, "失败的请求", 3, "failed")
    req = question("再简短一点")
    runs = [root, other, child, failed]
    assert snapshot(req, runs).chain == (root, child)
    assert snapshot(req, runs, child.workflow_run_id).chain == (root,)
    assert not snapshot(req, runs, root.workflow_run_id).chain
    assert not snapshot(req, [other, child]).chain
    assert not snapshot(req, [root, attempt(5, "换个问题，矩阵如何求秩？", 1)],
                        UUID(int=999)).chain


def test_restore_and_switch():
    a = attempt(1, "保险投保人年龄上限为60岁，如何分档？")
    b = attempt(2, "把上限改为65岁", 1)
    state = snapshot(question("我撤回刚才的修改，回到原题，19岁呢？"), [a,b])
    assert state.chain == (a,) and state.reason == "restore"
    assert "65岁" not in str(state.state)
    assert not snapshot(question("换个问题，怎么求导？"), [a,b]).chain


@pytest.fixture(scope="module")
def materials():
    if not (DEFAULT_CORPUS_STORE / "active.json").exists():
        pytest.skip("no local pack")
    gateway = LocalCorpusRetrievalGateway(DEFAULT_CORPUS_STORE)
    batch = gateway.search(["linear_algebra"], "矩阵")
    assert batch.sources
    return gateway, batch


def test_verified_reopen_is_not_search(materials):
    gateway, batch = materials
    keys = [fingerprint(batch, s) for s in batch.sources]
    old = gateway.reopen("linear_algebra", batch.corpus_version, batch.course_pack_version, keys)
    assert old == batch
    assert not gateway.reopen("linear_algebra", "obsolete", batch.course_pack_version, keys)
    assert not gateway.reopen("linear_algebra", batch.corpus_version, batch.course_pack_version, ["0"*64])


def test_a3_only_explicit_apply():
    from scut_senior_api.config import ResearchRunConfig, validate_research_combination
    validate_research_combination(ResearchRunConfig(arm="A3", observability_mode="apply"))


def test_decision_needs_actual_quote_and_explicit_anchor(materials):
    _, batch = materials
    task = AssessmentTask(
        snapshot(question("换一种说法"), [attempt(1, "矩阵的秩是什么？")]), "换一种说法", batch
    )
    payload = task.payload({"model": "selected"})
    assert payload["model"] == "selected"
    data = json.loads(payload["messages"][1]["content"])
    assert "turn_checks" not in data and "answer" not in data
    quote = next(s.text[:100] for s in batch.sources if len(s.text.strip()) > 20)
    source = next(i for i,s in enumerate(batch.sources,1) if s.text.startswith(quote))
    need = Need(need="概念", status="supported", source=source, quote=quote)
    candidate = Assessment(relation="continue", anchor="矩阵", needs=[need])
    assert route(task, candidate).action == "reuse"
    assert route(task, candidate.model_copy(update={"anchor":"未给出的对象"})).action == "baseline"
    for status in ("conflict", "unknown"):
        bad = Need(need="含义", status=status)
        assert route(task, candidate.model_copy(update={"needs":[need,bad]})).action == "baseline"
    bad = need.model_copy(update={"quote":"这段原文根本不存在于给定材料中"})
    assert route(task, candidate.model_copy(update={"needs":[bad]})).reason == "unverified_quote"
    assert route(task, candidate.model_copy(update={"relation":"ambiguous"})).action == "baseline"
    assert route(task, candidate.model_copy(update={"relation":"switch"})).reason == "switch"
    missing = Need(need="例子", status="missing")
    extra = candidate.model_copy(update={"needs":[need, missing], "gap":"另一种说法"})
    assert route(task, extra).query == "矩阵 另一种说法"
    assert route(task, extra.model_copy(update={"needs":[missing,missing]})).action == "baseline"
    with pytest.raises(ValueError):
        task.parse(b"{}")


def exercise(gateway, plan, arm="A3"):
    from scut_senior_api.config import Settings
    from scut_senior_api.runtime.retrieval import RetrievalCoordinator
    from scut_senior_api.service import _append_trace
    from scut_senior_api.agent_loop import AgentState, record_action_result
    traces = []
    state = AgentState()
    def action(name):
        nonlocal state
        state = record_action_result(state, name)
    ledger = GatewayCallLedger()
    ledger.set_case("component")
    ledger.set_turn(0, 2)
    gateway.ledger = ledger
    try:
        result = RetrievalCoordinator(
            Settings(thesis_arm=arm), gateway, None,
            lambda **event: _append_trace(traces, **event)
        ).retrieve(
            user_id="", request=question("矩阵"), course_ids=["linear_algebra"],
            course_display_name="线性代数", retrieval_query="矩阵", history=(),
            has_exam_plan=False, use_user_key=False, initial_corpus_version="unavailable",
            initial_course_pack_version=None, decide=None, record_action=action,
            record_observation=lambda: None, optional_work_allowed=lambda: True,
            plan=plan)
        return result, ledger.rows, traces, state
    finally:
        gateway.ledger = None


def test_reuse_and_targeted_query_hit_real_gateway(materials):
    gateway, batch = materials
    baseline, calls, _, _ = exercise(gateway, None, "B3")
    assert len(calls) == 1 and baseline.sources == batch.sources
    result, calls, _, state = exercise(gateway, Plan("reuse", "all_supported", batch))
    assert result.sources == batch.sources and state.retrieval_rounds == 0
    assert [r["kind"] for r in calls] == ["reread"]
    plan = Plan("supplement", "local_gap", replace(batch, sources=batch.sources[:1]), "矩阵 特征值")
    result, calls, trace, state = exercise(gateway, plan)
    assert [r["kind"] for r in calls] == ["gateway_search"]
    assert state.retrieval_rounds == state.query_rewrites == 1
    assert result.sources[0] == batch.sources[0] and len(result.sources) <= 8
    assert any(e.node == "a3_supplement_result" for e in trace)


def test_cross_course_drift_and_off_cannot_reuse(materials):
    from scut_senior_api.runtime.errors import ContractConflict
    gateway, batch = materials
    wrong = replace(batch.sources[0], course_id="other")
    with pytest.raises(ContractConflict):
        exercise(gateway, Plan("reuse", "all_supported", replace(batch, sources=(wrong,))))
    with pytest.raises(ContractConflict):
        exercise(gateway, Plan("reuse", "all_supported", batch), "OFF")
    with pytest.raises(ContractConflict):
        exercise(gateway, Plan("supplement", "local_gap", replace(batch, corpus_version="obsolete"), "矩阵"))


def test_tcp_single_reference_and_ambiguity_are_separate(materials):
    _, batch = materials
    prior = attempt(1, "TCP确认号是指下一个期望字节吗？")
    state = snapshot(question("那它是501时呢？"), [prior])
    task = AssessmentTask(state, "那它是501时呢？", batch)
    missing = [Need(need="累计确认规则", status="missing")]
    decision = Assessment(relation="continue", anchor="TCP确认号", needs=missing, gap="501字节")
    assert route(task, decision).query == "TCP确认号 501字节"
    assert route(task, decision.model_copy(update={"relation":"ambiguous"})).action == "baseline"


def test_preflight_budget_and_cancellation_never_spend(materials):
    from scut_senior_api.agent_loop import AgentBudget
    from scut_senior_api.runtime.lifecycle import RunLifecycle
    from scut_senior_api.thesis.policy import plan_followup
    gateway, batch = materials
    item = attempt(1, "矩阵")
    item.result.corpus_version = batch.corpus_version
    item.result.course_pack_version = batch.course_pack_version
    item.result.trace[0].result.a3_keys = [fingerprint(batch, s) for s in batch.sources]
    req = question("再说明一下")
    branch = snapshot(req, [item])
    for budget, cancel in ((1, False), (2, True)):
        lifecycle = RunLifecycle(None, UUID(int=5), None, False, budget=AgentBudget(max_answer_calls=budget))
        result = plan_followup(req, branch, gateway, object(), lifecycle, None, lambda: cancel)
        assert result.reason == "budget" and not lifecycle.metrics["decision_call_count"]


def test_trace_survives_storage_serialization(materials):
    from scut_senior_api.contracts import TraceEvent
    from scut_senior_api.service import _append_trace
    _, batch = materials
    keys = [fingerprint(batch, s) for s in batch.sources]
    event = _append_trace([], node="a3_context", result={
        "a3_parent_id": UUID(int=1), "a3_keys": keys, "reason_code": "followup"})
    assert TraceEvent.model_validate_json(event.model_dump_json()) == event


def test_cli_a3_requires_real_session(tmp_path, monkeypatch):
    import importlib.util
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    spec = importlib.util.spec_from_file_location("thesis_run", root / "scripts/thesis_run.py")
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    monkeypatch.delenv("SCUT_SENIOR_EVAL_SESSION_TOKEN", raising=False)
    cases = tmp_path / "cases.json"
    cases.write_text(json.dumps({"origin":"synthetic-followups-v1",
        "cases":[{"case_id":"a", "course_scope":"single", "workflow_type":"knowledge_qa", "quality_rubric":{"turn_checks":["check"]},
                  "turns":[{"role":"user","content":"矩阵"}]}]}), encoding="utf8")
    args = ["--arm", "A3", "--observability", "apply", "--provider", "zhipu",
            "--model", "glm-4.7-flash", "--out", str(tmp_path / "out"), "--cases", str(cases)]
    assert cli.main(args) == 2
    assert cli.main(args + ["--execute-real"]) == 2
    assert not (tmp_path / "out" / "report.json").exists()


def test_second_look_only_for_policy_routes(materials):
    from scut_senior_api.thesis.evidence import answer_check
    from scut_senior_api.adapters.openrouter import _build_structured_request
    _, batch = materials
    req = question("它的特征值呢？")
    base = _build_structured_request(req, list(batch.sources))
    assert answer_check(Plan("baseline", "first"), list(batch.sources)) == ""
    route_plan = Plan("supplement", "local_gap", replace(batch,sources=batch.sources[:1]),
                      "矩阵 特征值", anchor="矩阵")
    hint = answer_check(route_plan, list(batch.sources))
    payload = _build_structured_request(req, list(batch.sources), evidence_check=hint)
    assert payload["messages"][0] == base["messages"][0]
    assert hint in payload["messages"][-1]["content"]
    meta = json.loads(hint.splitlines()[-1])
    assert "S1" not in meta["本次新增候选"]
    assert meta["历史对象候选"] == "矩阵"


def test_a3_report_cannot_be_a_renamed_baseline(tmp_path):
    from scut_senior_api.thesis.review import evaluate
    settings = {"turn_metrics": True, "model_id":"x", "retrieval_mode":"local_corpus",
                "provider_id":"zhipu", "thesis_arm":"B3"}
    for name, body in [
        ("report", dict(settings, auth_mode="github_oauth")),
        ("manifest", {"arm":"A3", "observability_mode":"apply", "effective_config":settings}),
    ]:
        (tmp_path / (name+".json")).write_text(json.dumps(body), "utf8")
    with pytest.raises(ValueError,match="execution arm"):
        evaluate(tmp_path)


def test_conflicting_fields_cannot_trigger_a_targeted_search(materials):
    _, batch = materials
    q = "给出矩阵的例子"
    task = AssessmentTask(snapshot(question(q), [attempt(1, "矩阵的定义")]), q, batch)
    for unexpected in ({"source": 1}, {"quote": "不应出现的引用"}):
        gap = Need(need="例子", status="missing", **unexpected)
        result = Assessment(relation="continue", anchor="矩阵", needs=[gap], gap="矩阵的例子")
        assert route(task, result).action == "baseline"


def test_incompatible_status_for_same_need_cannot_trigger_supplement(materials):
    _, batch = materials
    q = "矩阵的定义是什么？"
    task = AssessmentTask(snapshot(question(q), [attempt(1, "矩阵")]), q, batch)
    support = Need(need="定义", status="supported", source=1, quote=batch.sources[0].text[:100])
    missing = Need(need="定义", status="missing")
    result = Assessment(relation="continue", anchor="矩阵", needs=[support, missing], gap="定义")
    assert route(task, result).action == "baseline"
    other = support.model_copy(update={"need": "适用条件"})
    shared = result.model_copy(update={"needs": [support, other], "gap": ""})
    assert route(task, shared).batch.sources == (batch.sources[0],)
    remaining = shared.model_copy(update={"needs": [other]})
    assert route(task, remaining).batch.sources == (batch.sources[0],)


def test_assessment_span_is_bound_to_the_selected_source(materials):
    _, batch = materials
    q = "矩阵还有什么性质？"
    task = AssessmentTask(snapshot(question(q), [attempt(1, "矩阵")]), q, batch)
    data = json.loads(task.payload({"model": "glm-4-flash-250414"})["messages"][1]["content"])
    snippets = data["passages"][0]["spans"]
    ref = next(k for k, text in snippets.items() if len(text) > 30)

    def parse(pointer):
        doc = {"relation": "continue", "anchor": "矩阵", "gap": "",
               "needs": [{"need": "定义", "status": "supported", "source": 1, "quote": pointer}]}
        return task.parse(json.dumps({"choices": [{"message": {"content": json.dumps(doc)}}]}).encode())

    assert parse(ref).needs[0].quote == snippets[ref]
    assert snippets[ref] in batch.sources[0].text
    assert route(task, parse(ref)).action == "reuse"
    with pytest.raises(ValueError):
        parse("E2.1")
    with pytest.raises(ValueError):
        parse("E1.500")


def test_experiment_formatting_is_shared_and_web_unaffected():
    from scut_senior_api.thesis.evidence import evaluation_instructions
    assert evaluation_instructions(None, None, []) is None
    common = evaluation_instructions("B3", None, [])
    assert "伪代码" in common
    assert evaluation_instructions("A3", Plan("baseline", "first"), []) == common
    assert evaluation_instructions("OFF", None, []) == common
