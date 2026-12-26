from __future__ import annotations

import json
from pathlib import Path

from scut_senior_api.eval_runner import main, run_evaluation

CASES = Path(__file__).parents[1] / "fixtures" / "evaluation" / "cases.json"
RUNNER = Path(__file__).parents[1] / "fixtures" / "evaluation" / "runner.json"


import os
import pytest


@pytest.fixture
def live_model():
    if os.getenv("SCUT_SENIOR_RUN_LIVE_TESTS") != "1":
        pytest.skip("Requires explicit live model spending and account history writes")
    return dict(provider_id=os.environ["SCUT_SENIOR_TEST_PROVIDER"],
                model_id=os.environ["SCUT_SENIOR_TEST_MODEL"])


def test_eval_runner_executes_all_cases_and_reports_per_course(tmp_path: Path, live_model) -> None:
    report_path = tmp_path / "report.json"
    report = run_evaluation(CASES, RUNNER, report_path, **live_model)

    assert report["runner_id"] == "scut-senior-eval-v1"
    assert report["contract_version"] == "v1"
    assert report["agent_decision_mode"] == "rule"
    summary = report["summary"]
    assert summary["total"] == 12
    assert summary["passed"] + summary["failed"] + summary["skipped"] == 12
    assert len(report["cases"]) == 12
    assert {line["outcome"] for line in report["cases"]} <= {
        "passed",
        "failed",
        "skipped",
    }
    # Cross-course support is enabled in Settings; the runner must actually run
    # it, rather than silently skipping all cross-course quality measurements.
    cross = next(
        line for line in report["cases"] if line["case_id"] == "cross-course-scope-001"
    )
    assert cross["outcome"] != "skipped"
    assert "cross_course" in report["by_course"]
    assert report["by_course"]["linear_algebra"]["total"] == 11
    assert report_path.read_text(encoding="utf-8").strip()

    # Runtime counters are emitted as bounded aggregates for AB attribution;
    # they must not contain prompts or raw source payloads.
    measured = [line for line in report["cases"] if "runtime_metrics" in line]
    assert measured
    metrics = measured[0]["runtime_metrics"]
    assert metrics["answer_call_count"] == 1
    assert metrics["decision_call_count"] == 0
    assert metrics["answer_char_count"] > 0
    assert "user_input" not in metrics

    persisted = json.loads(report_path.read_text(encoding="utf-8"))
    assert persisted["cases"] == report["cases"]


def test_eval_covers_all_five_workflows(tmp_path, live_model):
    report_path = tmp_path / "five-workflows.json"
    report = run_evaluation(CASES, RUNNER, report_path, **live_model)

    covered = {line["workflow_type"] for line in report["cases"]}
    assert covered == {
        "knowledge_qa",
        "exam_review",
        "problem_tutor",
        "mistake_review",
        "temporary_material_reading",
    }
    for case_id in (
        "exam-review-fixture-001",
        "mistake-review-fixture-001",
        "temporary-material-fixture-001",
    ):
        line = next(item for item in report["cases"] if item["case_id"] == case_id)
        assert line["outcome"] == "passed", line


def test_eval_runner_can_select_model_decision_group(tmp_path, live_model):
    report = run_evaluation(
        CASES,
        RUNNER,
        tmp_path / "model-mode.json",
        agent_decision_mode="model", **live_model,
    )
    assert report["agent_decision_mode"] == "model"
    measured = [line for line in report["cases"] if "runtime_metrics" in line]
    assert measured
    assert measured[0]["runtime_metrics"]["decision_call_count"] == 1
    metrics = measured[0]["runtime_metrics"]
    assert metrics["model_action_accepted_count"] + metrics["decision_fallback_count"] == 1


def test_cli_rejects_missing_provider_model_and_execution_flag(
    tmp_path: Path,
) -> None:
    report_path = tmp_path / "report.json"
    exit_code = main(
        [
            "--cases",
            str(CASES),
            "--runner",
            str(RUNNER),
            "--report",
            str(report_path),
        ]
    )
    assert exit_code == 2
    assert not report_path.exists()


def test_eval_runner_fails_when_runner_references_a_missing_case(tmp_path: Path) -> None:
    runner_path = tmp_path / "runner.json"
    runner_path.write_text(
        json.dumps(
            {
                "contract_version": "v1",
                "runner_id": "missing-case",
                "case_file": "cases.json",
                "case_ids": ["does-not-exist-001"],
                "group_by": ["course_id", "category"],
                "fail_on_missing_case": True,
            }
        ),
        encoding="utf-8",
    )
    try:
        run_evaluation(CASES, runner_path, tmp_path / "report.json", provider_id="zhipu", model_id="glm-4.7-flash")
    except ValueError as exc:
        assert "does-not-exist-001" in str(exc)
    else:
        raise AssertionError("missing case must fail the evaluation")


def test_eval_runner_groups_scenario_variants_by_anchor_topic(tmp_path, live_model):
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    cases["cases"] = [
        {**cases["cases"][0], "case_id": "anchor-a", "anchor_topic_id": "same-topic"},
        {**cases["cases"][1], "case_id": "anchor-b", "anchor_topic_id": "same-topic"},
    ]
    path = tmp_path / "anchored-cases.json"
    path.write_text(json.dumps(cases), encoding="utf-8")
    report = run_evaluation(path, None, tmp_path / "report.json", **live_model)
    assert report["summary"]["anchor_topic_count"] == 1
    assert report["by_anchor_topic"]["same-topic"]["total"] == 2
    assert all(line["anchor_topic_id"] == "same-topic" for line in report["cases"])
