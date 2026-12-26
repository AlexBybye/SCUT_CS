"""P04 turn/attempt metering tests: whole-pipeline behaviour, not isolated funcs.

These tests drive run_evaluation (and the CLI entry) end to end with the
deterministic Mock model and fixture retrieval. They assert the optional
turn/attempt recorder contract: two-turn cases show two turns, a failing
second turn preserves the first, whole-case retries accumulate rows instead
of overwriting earlier attempts, skipped/exception cases keep rows, and the
default report shape stays byte-for-byte compatible with the legacy fields.
"""

from __future__ import annotations

import json
import time
from dataclasses import replace
from pathlib import Path

import pytest

import scut_senior_api.eval_runner as eval_runner_module
from scut_senior_api.adapters.openrouter import OpenRouterGatewayError
from scut_senior_api.eval_runner import main, run_evaluation
from scut_senior_api.service import IterationZeroService


def _two_turn_case(case_id: str = "turns-two-turn-001") -> dict[str, object]:
    """Minimal two-turn fixture case mirroring multi-turn-followup-001."""
    return {
        "fixture_only": True,
        "case_id": case_id,
        "category": "multi_turn_followup",
        "course_id": "linear_algebra",
        "workflow_type": "knowledge_qa",
        "knowledge_scope": "course_only",
        "course_scope": "single",
        "allowed_course_ids": [],
        "turns": [
            {"role": "user", "content": "解释合成资料第 1 题。"},
            {"role": "assistant", "content": "Mock 回答已引用第 1 页第 1 题。"},
            {"role": "user", "content": "再用分步骤方式解释。"},
        ],
        "expected": {
            "answer_status": "answered",
            "evidence_status": "sufficient",
            "required_answer_block_types": ["repository"],
            "requires_citation": True,
            "allows_general": False,
            "required_locator_types": ["page", "question"],
        },
    }


def _write_cases(tmp_path: Path, cases: list[dict[str, object]]) -> Path:
    path = tmp_path / "cases.json"
    path.write_text(
        json.dumps({"cases": cases}, ensure_ascii=False), encoding="utf-8"
    )
    return path


def test_two_turn_case_logs_both_turns(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report = run_evaluation(cases_path, None, tmp_path / "r.json", turn_metrics=True)

    line = report["cases"][0]
    rows = line["turn_attempts"]
    assert [row["turn_no"] for row in rows] == [1, 2]
    assert all(row["status"] == "executed" for row in rows)
    assert all(row["attempt"] == 0 for row in rows)
    # each turn is one real answer call to the frozen mock model
    assert all(row["answer_call_count"] == 1 for row in rows)
    assert all(
        isinstance(row["elapsed_ms"], int) and row["elapsed_ms"] >= 0
        for row in rows
    )
    assert line["attempt_count"] == 1


def test_second_turn_exception_preserves_first_turn(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    original_run = IterationZeroService.run

    def fake_run(self: IterationZeroService, user, request):  # noqa: ANN001
        if "分步骤" in str(request.user_input):
            raise RuntimeError("second turn blew up")
        return original_run(self, user, request)

    monkeypatch.setattr(IterationZeroService, "run", fake_run)
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report = run_evaluation(cases_path, None, tmp_path / "r.json", turn_metrics=True)

    line = report["cases"][0]
    rows = line["turn_attempts"]
    assert [row["turn_no"] for row in rows] == [1, 2]
    assert [row["status"] for row in rows] == ["executed", "exception"]
    # the first turn keeps its real counters even though the case failed
    assert rows[0]["answer_call_count"] == 1
    assert "RuntimeError" in str(rows[1]["end_reason"])
    assert line["outcome"] == "failed"
    assert line["attempt_count"] == 1


def test_case_retry_keeps_earlier_attempt_rows(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    original_run = IterationZeroService.run
    calls = {"n": 0}

    def flaky_run(self: IterationZeroService, user, request):  # noqa: ANN001
        calls["n"] += 1
        if calls["n"] == 2:  # first attempt, second turn fails transiently
            raise OpenRouterGatewayError(
                status_code=429, code="platform_rate_limited", detail="upstream 429"
            )
        return original_run(self, user, request)

    monkeypatch.setattr(IterationZeroService, "run", flaky_run)
    monkeypatch.setattr("scut_senior_api.eval_runner.time.sleep", lambda s: None)
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report = run_evaluation(
        cases_path, None, tmp_path / "r.json", turn_metrics=True, case_retries=1
    )

    line = report["cases"][0]
    rows = line["turn_attempts"]
    # acceptance contract: both turns of the first try AND both turns of the
    # retry stay in the log; 4 real executions must not collapse into one row
    assert len(rows) == 4
    assert [row["attempt"] for row in rows] == [0, 0, 1, 1]
    assert [row["turn_no"] for row in rows] == [1, 2, 1, 2]
    assert rows[1]["status"] == "exception"
    assert all(row["status"] == "executed" for row in rows[2:])
    assert line["attempt_count"] == 2
    assert line["outcome"] in {"passed", "failed"}


def test_skipped_case_keeps_empty_turn_rows(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Global kill-switch behaviour: recorder on, feature flag off."""
    original_create_app = eval_runner_module.create_app

    def fake_create_app(settings, **kwargs):  # noqa: ANN001
        return original_create_app(replace(settings, cross_course_enabled=False), **kwargs)

    monkeypatch.setattr(eval_runner_module, "create_app", fake_create_app)
    cross_case = {
        **_two_turn_case(),
        "case_id": "turns-cross-disabled-001",
        "course_scope": "cross",
            "course_id": None,
        "allowed_course_ids": ["linear_algebra", "data_structure"],
    }
    cases_path = _write_cases(tmp_path, [cross_case])
    report = run_evaluation(cases_path, None, tmp_path / "r.json", turn_metrics=True)

    line = report["cases"][0]
    assert line["outcome"] == "skipped"
    assert line["attempt_count"] == 0
    assert line["turn_attempts"] == []


def test_default_report_shape_unchanged(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report = run_evaluation(cases_path, None, tmp_path / "r.json")

    line = report["cases"][0]
    assert "turn_attempts" not in line
    assert "attempt_count" not in line
    assert set(line.keys()) <= {
        "case_id",
        "category",
        "course_id",
        "workflow_type",
        "outcome",
        "reasons",
        "anchor_topic_id",
        "runtime_metrics",
        "quality_outcome",
        "quality_rubric",
        "review_material",
    }
    # legacy semantics: whole-case metrics come from the last executed turn
    assert line["runtime_metrics"]["answer_call_count"] == 1
    assert line["runtime_metrics"]["decision_call_count"] == 0


def test_cli_turn_metrics_flag_reaches_report(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report_path = tmp_path / "cli-report.json"
    exit_code = main(
        ["--cases", str(cases_path), "--report", str(report_path), "--turn-metrics"]
    )
    assert exit_code in (0, 1)

    report = json.loads(report_path.read_text(encoding="utf-8"))
    rows = report["cases"][0]["turn_attempts"]
    assert [row["turn_no"] for row in rows] == [1, 2]
    assert report["cases"][0]["attempt_count"] == 1


def test_retry_sleep_is_paced_not_absent(tmp_path: Path) -> None:
    """The retry path keeps its pacing floor even when turn metrics are on."""
    sleep_calls: list[float] = []
    original_run = IterationZeroService.run

    calls = {"n": 0}

    def flaky_run(self: IterationZeroService, user, request):  # noqa: ANN001
        calls["n"] += 1
        if calls["n"] == 2:
            raise OpenRouterGatewayError(
                status_code=429, code="platform_rate_limited", detail="upstream 429"
            )
        return original_run(self, user, request)

    def fake_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatched = pytest.MonkeyPatch()
    monkeypatched.setattr(IterationZeroService, "run", flaky_run)
    monkeypatched.setattr(time, "sleep", fake_sleep)
    try:
        cases_path = _write_cases(tmp_path, [_two_turn_case()])
        run_evaluation(
            cases_path,
            None,
            tmp_path / "r.json",
            turn_metrics=True,
            case_retries=1,
            pace_seconds=0.0,
        )
    finally:
        monkeypatched.undo()
    # the 20s transient-failure floor must not be silently dropped
    assert sleep_calls and max(sleep_calls) >= 20.0
