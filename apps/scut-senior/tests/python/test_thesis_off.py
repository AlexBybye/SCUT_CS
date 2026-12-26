"""Real baseline admission and offline report tests."""

from __future__ import annotations

import dataclasses
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

_THESIS_RUN_PATH = Path(__file__).parents[2] / "scripts" / "thesis_run.py"
_spec = importlib.util.spec_from_file_location("thesis_run", _THESIS_RUN_PATH)
assert _spec is not None and _spec.loader is not None
thesis_run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(thesis_run)

from scut_senior_api.config import (  # noqa: E402
    ResearchRunConfig,
    UnsafeRuntimeConfiguration,
    validate_research_combination,
)

FIXTURE_CASES = Path(__file__).parents[1] / "fixtures" / "evaluation" / "cases.json"
FIXTURE_RUNNER = Path(__file__).parents[1] / "fixtures" / "evaluation" / "runner.json"


def _off_argv(tmp_path: Path, **overrides) -> list[str]:
    argv = [
        "--arm",
        overrides.get("arm", "OFF"),
        "--out",
        str(overrides.get("out", tmp_path / "off-001")),
        "--agent-decision-mode",
        overrides.get("agent_decision_mode", "rule"),
    ]
    if overrides.get("observability") != "observe":
        argv += ["--provider", overrides.get("provider", "zhipu"), "--model", "glm-4.7-flash",
                 "--execute-real", "--cases", str(overrides.get("cases", FIXTURE_CASES)),
                 "--runner", str(FIXTURE_RUNNER)]
    if overrides.get("observability"):
        argv += ["--observability", overrides["observability"]]
    if overrides.get("flags"):
        argv += ["--flags", *overrides["flags"]]
    if overrides.get("from_report"):
        argv += ["--from-report", str(overrides["from_report"])]
    return argv


@pytest.mark.parametrize("arm", ["B3", "OFF"])
def test_baseline_requires_authenticated_account(tmp_path, monkeypatch, capsys, arm):
    monkeypatch.delenv("SCUT_SENIOR_EVAL_SESSION_TOKEN", raising=False)
    assert thesis_run.main(_off_argv(tmp_path, arm=arm)) == 2
    assert "SESSION_TOKEN" in capsys.readouterr().err
    assert not (tmp_path / "off-001" / "report.json").exists()



def test_unregistered_arm_is_rejected(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    exit_code = thesis_run.main(_off_argv(tmp_path, arm="A9", out=tmp_path / "a3"))
    assert exit_code == 2
    captured = capsys.readouterr()
    assert "not registered" in captured.err
    assert not (tmp_path / "a3").exists()  # rejected before creating anything


def test_apply_mode_rejected_without_intervention_arm(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    exit_code = thesis_run.main(
        _off_argv(tmp_path, observability="apply", out=tmp_path / "apply")
    )
    assert exit_code == 2
    assert "apply" in capsys.readouterr().err


def test_unknown_flag_rejected(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    exit_code = thesis_run.main(
        _off_argv(tmp_path, flags=["mystery-flag"], out=tmp_path / "flagged")
    )
    assert exit_code == 2
    assert "not registered" in capsys.readouterr().err


def test_spending_requires_explicit_switch(tmp_path, capsys):
    argv = _off_argv(tmp_path)
    argv.remove("--execute-real")
    assert thesis_run.main(argv) == 2
    assert "--execute-real" in capsys.readouterr().err


def test_non_rule_decision_mode_rejected(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    exit_code = thesis_run.main(
        _off_argv(tmp_path, agent_decision_mode="shadow", out=tmp_path / "shadow")
    )
    assert exit_code == 2
    assert "rule" in capsys.readouterr().err


def test_existing_out_directory_rejected(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    out_dir = tmp_path / "off-dirty"
    out_dir.mkdir()
    (out_dir / "stale.json").write_text("{}", encoding="utf-8")
    exit_code = thesis_run.main(_off_argv(tmp_path, out=out_dir))
    assert exit_code == 2
    assert "fresh" in capsys.readouterr().err
    # the stale file is untouched: isolation means never overwriting
    assert (out_dir / "stale.json").read_text("utf-8") == "{}"


def test_observe_mode_is_offline_side_computation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    off_dir = tmp_path / "off-001"
    off_dir.mkdir()
    report_path = off_dir / "report.json"
    report_path.write_text(json.dumps({
        "auth_mode": "github_oauth", "provider_id": "zhipu", "model_id": "glm-4.7-flash",
        "retrieval_mode": "local_corpus", "summary": {"total": 1},
        "cases": [{"runtime_metrics": {"answer_call_count": 1}}],
    }), encoding="utf-8")

    def boom(*args, **kwargs):  # noqa: ANN002, ANN003
        raise AssertionError("observe mode must never run a new evaluation")

    monkeypatch.setattr(thesis_run, "run_evaluation", boom)
    obs_dir = tmp_path / "off-001-obs"
    exit_code = thesis_run.main(
        _off_argv(
            tmp_path,
            observability="observe",
            from_report=report_path,
            out=obs_dir,
        )
    )
    assert exit_code == 0
    observations = json.loads((obs_dir / "observations.json").read_text("utf-8"))
    source_summary = json.loads(report_path.read_text("utf-8"))["summary"]
    # every number comes from rows the source report already contains
    assert observations["summary"] == source_summary
    assert observations["runtime_totals"]["answer_call_count"] >= 1
    assert observations["source_report"].endswith("report.json")


def test_observe_mode_requires_from_report(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    exit_code = thesis_run.main(
        _off_argv(tmp_path, observability="observe", out=tmp_path / "obs-missing")
    )
    assert exit_code == 2
    assert "from-report" in capsys.readouterr().err


def test_manifest_records_effective_config_and_digest(tmp_path: Path) -> None:
    cases_path = tmp_path / "cases.json"
    cases_path.write_text(FIXTURE_CASES.read_text("utf-8"), encoding="utf-8")
    out_dir = tmp_path / "off-manifest"
    out_dir.mkdir()
    thesis_run._write_manifest(
        out_dir, config=ResearchRunConfig(arm="OFF"), cases_path=cases_path,
        runner_path=None, effective={"provider_id": "zhipu", "agent_decision_mode": "rule",
                                    "retrieval_mode": "local_corpus"},
        outputs={"report": "report.json"},
    )

    manifest = json.loads((out_dir / "manifest.json").read_text("utf-8"))
    assert manifest["arm"] == "OFF"
    assert manifest["observability_mode"] == "off"
    assert manifest["flags"] == []
    assert manifest["run_id"]
    assert manifest["code_sha"]
    expected_digest = hashlib.sha256(cases_path.read_bytes()).hexdigest()
    assert manifest["data_digest"]["cases_sha256"] == expected_digest
    effective = manifest["effective_config"]
    assert effective["provider_id"] == "zhipu"
    assert effective["agent_decision_mode"] == "rule"
    assert effective["retrieval_mode"] == "local_corpus"
    assert manifest["outputs"]["report"] == "report.json"


def test_research_config_is_immutable() -> None:
    config = ResearchRunConfig(arm="OFF")
    with pytest.raises(dataclasses.FrozenInstanceError):
        config.arm = "A3"  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        config.observability_mode = "apply"  # type: ignore[misc]


def test_research_config_validation_lives_in_config_module() -> None:
    # the config module owns the combination rules the entry enforces
    with pytest.raises(UnsafeRuntimeConfiguration):
        validate_research_combination(ResearchRunConfig(arm="A3"))
    with pytest.raises(UnsafeRuntimeConfiguration):
        validate_research_combination(
            ResearchRunConfig(arm="OFF", observability_mode="apply")
        )
