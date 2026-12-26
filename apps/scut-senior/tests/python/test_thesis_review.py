"""Offline arithmetic and provenance checks. No identities or generated answers."""
import pytest
from scut_senior_api.thesis.review import score, search_stats, summarize


def test_partial_credit_unknown_na_and_critical():
    marks = dict(conclusion_correct="2", reference_resolved="na", constraints_met="1",
                 evidence_supported="0", critical_error="1", reason="错误引用")
    assert score(marks) == 50
    assert score(dict(marks, evidence_supported="unknown")) is None
    assert score({}) is None
    assert score(dict(marks, constraints_met="2", evidence_supported="2")) == 100
    for invalid in ({"conclusion_correct": "na"}, {"reference_resolved": "3"},
                    {"reason": ""}, {"critical_error": "yes"}):
        with pytest.raises(ValueError):
            score(dict(marks, **invalid))


def test_same_turn_empty_failure_and_restart_are_not_repeats():
    def event(n, ids, attempt=0, ok=True):
        return dict(turn_no=n, attempt=attempt, success=ok, kind="gateway_search",
                    details={"chunk_keys": ids})
    calls = [event(1, ["a"]), event(2, ["a", "b"]), event(2, ["b"]),
             event(2, ["a"]), event(3, ["a", "b"]), event(3, []),
             event(3, [], ok=False), event(1, ["b"], 1), event(2, ["a"], 1)]
    s = search_stats(calls)
    assert s["searches"] == 9
    assert s["followup_searches"] == 7
    assert s["repeat_searches"] == 2
    assert s["empty_searches"] == s["failed_searches"] == 1
    assert search_stats([])["repeat_searches"] == 0
    with pytest.raises(ValueError):
        search_stats([event(2, None)])


def test_incomplete_cases_are_separate_and_one_bad_turn_does_not_erase_another():
    rows = [
        dict(turn_no=1, score_pct=100, critical_error=False, executed=True),
        dict(turn_no=2, score_pct=0, critical_error=True, executed=True),
        dict(turn_no=3, score_pct=None, critical_error=None, executed=False),
    ]
    case = dict(turns=rows, category="修正", completed=False, **search_stats([]))
    stats = summarize([case])
    assert stats["planned_turns"] == 3 and stats["scored_turns"] == 2
    assert stats["mean_turn_pct"] == 50 and stats["critical_errors"] == 1
    assert stats["completed_cases"] == 0
    assert stats["completed_repeat_searches"] is None
    assert stats["mean_followup_pct"] == 0
    assert summarize([])["mean_turn_pct"] is None


def test_review_csv_matches_school_protocol_and_covers_each_turn(tmp_path):
    import csv
    from pathlib import Path
    from scut_senior_api.thesis.review import prepare_review
    prepare_review(tmp_path, [{"case_id": "a", "quality_rubric": {"turn_checks": ["a", "b"]}}], "r")
    with (tmp_path / "review.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["turn_no"] for r in rows] == ["1", "2"]
    assert all(score(r) is None for r in rows)
    template = Path(__file__).resolve().parents[4] / "docs/SCUT-Thesis/templates/review.csv"
    if template.exists():
        assert template.read_text("utf8").strip().split(",") == list(rows[0])


def test_same_coverage_and_partial_completion():
    from scut_senior_api.thesis.review import compare
    first = dict(case_id="a", category="改述", turns=[], completed=True, **search_stats([]))
    second = dict(first, case_id="b", repeat_searches=3)
    meta = dict(provider_id="zhipu", model_id="x", split="dev", cases_sha256="data",
                overall={}, by_category={})
    a = dict(meta, arm="B3", cases=[first, second])
    b = dict(meta, arm="A3", cases=[first, dict(second, completed=False)])
    result = compare(a, b)
    assert result["common_completed_ids"] == ["a"]
    assert result["common_completed"]["B3"]["repeat_searches"] == 0
    assert compare(a, dict(b, cases=[]))["common_completed"]["A3"] is None
    for invalid in ({"arm": "B3"}, {"model_id": "y"}, {"cases_sha256": "changed"}):
        with pytest.raises(ValueError):
            compare(a, dict(b, **invalid))


def test_real_course_search_twice_counts_as_one_repeat():
    from scut_senior_api.eval_runner import DEFAULT_CORPUS_STORE, GatewayCallLedger
    from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
    if not (DEFAULT_CORPUS_STORE / "active.json").exists():
        pytest.skip("requires activated corpus")
    ledger = GatewayCallLedger()
    gateway = LocalCorpusRetrievalGateway(DEFAULT_CORPUS_STORE, ledger=ledger)
    ledger.set_case("counter-check")
    for n in (1, 2):
        ledger.set_turn(0, n)
        gateway.search(["linear_algebra"], "矩阵")
    assert search_stats(ledger.rows)["repeat_searches"] == 1
    assert all(len(k) == 64 for k in ledger.rows[0]["details"]["chunk_keys"])


def test_saved_ledger_review_and_integrity_checks(tmp_path):
    # Parser inputs contain only contract fields, no generated answer text.
    import csv
    import json
    from scut_senior_api.thesis.review import evaluate, prepare_review

    metadata = dict(auth_mode="github_oauth", provider_id="zhipu", model_id="x",
                    retrieval_mode="local_corpus", ledger_rows=1, thesis_arm="B3")
    manifest = dict(arm="B3", run_id="unit", data_digest={"cases_sha256": "input"},
                    effective_config=dict(metadata, turn_metrics=True, split="dev"))
    case = dict(case_id="a", category="改述", attempt_count=1, outcome="failed",
                quality_rubric={"turn_checks": ["one", "two"]},
                turn_attempts=[dict(attempt=0, turn_no=1, status="executed",
                                    real_model_called=True, answer_call_count=1,
                                    review_material={"answer_status": "answered"})])
    (tmp_path / "manifest.json").write_text(json.dumps(manifest), "utf8")
    (tmp_path / "report.json").write_text(json.dumps(dict(metadata, cases=[case])), "utf8")
    ledger = tmp_path / "cost.jsonl"
    ledger.write_text(json.dumps(dict(call_id="1", case_id="a", attempt=0, turn_no=1,
                                      kind="gateway_search", success=False)), "utf8")
    prepare_review(tmp_path, [case], "unit")
    assert evaluate(tmp_path)["overall"]["mean_turn_pct"] is None
    review = tmp_path / "review.csv"
    with review.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    rows[1][3:] = ["2", "na", "2", "1", "0", ""]
    with review.open("w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(rows)
    summary = evaluate(tmp_path)["overall"]
    assert summary["mean_turn_pct"] == 83.33
    assert summary["executed_turns"] == summary["scored_turns"] == 1
    assert summary["completed_cases"] == 0
    assert summary["failed_searches"] == 1
    with review.open("a", encoding="utf8", newline="") as f:
        csv.writer(f).writerow(rows[1])
    with pytest.raises(ValueError, match="duplicate"):
        evaluate(tmp_path)
    with review.open("w", encoding="utf8", newline="") as f:
        rows[2][3:] = rows[1][3:]
        csv.writer(f).writerows(rows)
    with pytest.raises(ValueError, match="no real answer"):
        evaluate(tmp_path)
    ledger.write_text("", "utf8")
    with pytest.raises(ValueError, match="incomplete"):
        evaluate(tmp_path)
