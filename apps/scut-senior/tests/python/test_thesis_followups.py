"""Contracts for the supplemental undergraduate dialogue set."""
import importlib.util
from pathlib import Path
from uuid import UUID

import pytest
from scut_senior_api.contracts import WorkflowRunRequest
from scut_senior_api.eval_runner import _request_for_case

path = Path(__file__).resolve().parents[2] / "scripts/thesis_followups.py"
spec = importlib.util.spec_from_file_location("thesis_followups", path)
suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suite)


def test_splits_and_request_isolation():
    splits = suite.build(suite.read(suite.DATA / "thesis-followups.json"))
    families = {}
    for split, doc in splits.items():
        families[split] = set()
        assert len(doc["cases"]) == 12
        assert sum(len(c["turns"]) for c in doc["cases"]) == 34
        for case in doc["cases"]:
            rubric = case["quality_rubric"]
            families[split].update([rubric["source_family"], rubric["target_family"]])
            assert len(rubric["turn_checks"]) == len(case["turns"])
            for turn in case["turns"]:
                request = WorkflowRunRequest.model_validate(
                    _request_for_case(str(UUID(int=1)), case, turn["content"], provider_id="zhipu", model_id="glm-4.7-flash")
                )
                assert request.workflow_payload.question == turn["content"]
                assert request.context_refs == [] and request.attachments == []
    assert families["dev"].isdisjoint(families["validation"])


@pytest.mark.parametrize("error", ["duplicate", "target", "missing_check"])
def test_bad_supplement_rejected(error):
    rows = suite.read(suite.DATA / "thesis-followups.json")
    if error == "duplicate":
        rows.append(rows[0])
    elif error == "target":
        rows[0]["target"] = rows[-1]["anchor"]
    else:
        rows[0]["followups"][0]["check"] = ""
    with pytest.raises(ValueError):
        suite.build(rows)
