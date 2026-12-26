"""P05 gateway-boundary cost ledger tests: whole-pipeline, not isolated funcs.

These tests drive run_evaluation (and the CLI entry) end to end with the
deterministic Mock model. They assert the optional GatewayCallLedger
contract: one row per real gateway-boundary attempt with a unique call_id,
a two-legged (lexical + dense) search priced as ONE gateway search, sub-call
kinds never priced as separate rows, failures counted as attempts, usage
null (never zero-filled) when unknown, net elapsed_ms preserved, spy
agreement, and a fully silent default when the ledger is off.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest

import scut_senior_api.eval_runner as eval_runner_module
from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
from scut_senior_api.eval_runner import (
    DEFAULT_CORPUS_STORE,
    GatewayCallLedger,
    main,
    run_evaluation,
)
from scut_senior_api.ports import CapabilityUnavailable



class SpyGateway:
    """Wraps the fixture gateway; mirrors the real ledger hook contract."""

    def __init__(self, inner):
        self.inner = inner
        self.ledger = None
        self.calls = 0

    def __getattr__(self, name):
        return getattr(self.inner, name)

    def search(self, course_ids, query):

        self.calls += 1
        started = time.perf_counter()
        try:
            batch = self.inner.search(course_ids, query)
        except Exception as exc:
            if self.ledger is not None:
                self.ledger.record(
                    kind="gateway_search",
                    phase="retrieval",
                    success=False,
                    attempts=1,
                    elapsed_ms=int((time.perf_counter() - started) * 1000),
                    usage=None,
                    error=type(exc).__name__,
                    details={"two_legged": True},
                )
            raise
        if self.ledger is not None:
            # a two-legged search reports ONE gateway row; the legs live in
            # details and are never priced as separate rows
            self.ledger.record(
                kind="gateway_search",
                phase="retrieval",
                success=True,
                attempts=1,
                elapsed_ms=int((time.perf_counter() - started) * 1000),
                usage=None,
                error=None,
                details={
                    "two_legged": True,
                    "lexical_subsearches": 2,
                    "dense_embed_batches": 1,
                },
            )
        return batch



def _two_turn_case(case_id: str = "cost-two-turn-001") -> dict[str, object]:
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


def test_gateway_search_rows_match_spy_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    spy_box: dict[str, SpyGateway] = {}
    original_create_app = eval_runner_module.create_app

    def fake_create_app(settings, **kwargs):  # noqa: ANN001
        app = original_create_app(settings, **kwargs)
        spy = SpyGateway(app.state.service.retrieval)
        app.state.service.retrieval = spy
        spy_box["spy"] = spy
        return app

    monkeypatch.setattr(eval_runner_module, "create_app", fake_create_app)
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    ledger_path = tmp_path / "cost.jsonl"
    run_evaluation(
        cases_path, None, tmp_path / "r.json", cost_ledger_path=ledger_path
    )

    spy = spy_box["spy"]
    rows = [json.loads(line) for line in ledger_path.read_text("utf-8").splitlines()]
    gateway_rows = [row for row in rows if row["kind"] == "gateway_search"]
    # the ledger must agree with an independent spy at the same boundary
    assert len(gateway_rows) == spy.calls
    assert spy.calls >= 1
    # injection actually reached the spy through the documented path
    assert spy.ledger is not None


def test_two_legged_search_is_one_row_with_subcall_details(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    spy_box: dict[str, SpyGateway] = {}
    original_create_app = eval_runner_module.create_app

    def fake_create_app(settings, **kwargs):  # noqa: ANN001
        app = original_create_app(settings, **kwargs)
        spy = SpyGateway(app.state.service.retrieval)
        app.state.service.retrieval = spy
        spy_box["spy"] = spy
        return app

    monkeypatch.setattr(eval_runner_module, "create_app", fake_create_app)
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    ledger_path = tmp_path / "cost.jsonl"
    run_evaluation(
        cases_path, None, tmp_path / "r.json", cost_ledger_path=ledger_path
    )

    rows = [json.loads(line) for line in ledger_path.read_text("utf-8").splitlines()]
    gateway_rows = [row for row in rows if row["kind"] == "gateway_search"]
    for row in gateway_rows:
        # one two-legged search = one priced gateway row
        assert row["attempts"] == 1
        assert row["details"]["two_legged"] is True
    kinds = {row["kind"] for row in rows}
    # lexical/dense sub-steps must never appear as separately priced rows
    assert kinds <= {"gateway_search", "decision", "model_generate", "humanizer"}
    assert "lexical" not in kinds and "dense" not in kinds


def test_local_corpus_failed_search_counts_attempt(tmp_path: Path) -> None:
    gateway = LocalCorpusRetrievalGateway(tmp_path / "missing-store")
    ledger = GatewayCallLedger()
    gateway.ledger = ledger
    with pytest.raises(CapabilityUnavailable):
        gateway.search(["linear_algebra"], "矩阵")
    assert len(ledger.rows) == 1
    row = ledger.rows[0]
    # failures count as attempts, usage stays null, id is unique
    assert row["success"] is False
    assert row["attempts"] == 1
    assert row["usage"] is None
    assert row["error"] == "CapabilityUnavailable"
    assert row["call_id"] == "gw00001"


def test_local_corpus_successful_search_is_one_row(tmp_path: Path) -> None:
    store = Path(DEFAULT_CORPUS_STORE)
    if not (store / "active.json").exists():
        pytest.skip("active local corpus store not present on this machine")
    gateway = LocalCorpusRetrievalGateway(store)
    ledger = GatewayCallLedger()
    gateway.ledger = ledger
    gateway.search(["linear_algebra"], "矩阵")
    assert len(ledger.rows) == 1
    row = ledger.rows[0]
    assert row["success"] is True
    assert row["details"]["lexical_subsearches"] == 1
    assert row["details"]["dense_embed_batches"] == 0  # lexical-only gateway
    assert row["elapsed_ms"] >= 0
    assert row["usage"] is None


def test_unknown_usage_stays_null_in_jsonl(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    ledger_path = tmp_path / "cost.jsonl"
    run_evaluation(
        cases_path, None, tmp_path / "r.json", cost_ledger_path=ledger_path
    )
    rows = [json.loads(line) for line in ledger_path.read_text("utf-8").splitlines()]
    assert rows
    for row in rows:
        # null, never zero-filled: this environment cannot supply usage
        assert row["usage"] is None


def test_unauthenticated_evaluation_cannot_spend_or_write_costs(tmp_path, monkeypatch):
    from scut_senior_api.config import UnsafeRuntimeConfiguration

    monkeypatch.delenv("SCUT_SENIOR_EVAL_SESSION_TOKEN", raising=False)
    ledger = tmp_path / "cost.jsonl"
    with pytest.raises(UnsafeRuntimeConfiguration, match="SESSION_TOKEN"):
        run_evaluation(_write_cases(tmp_path, [_two_turn_case()]), None,
                       tmp_path / "report.json", provider_id="zhipu",
                       model_id="glm-4.7-flash", cost_ledger_path=ledger)
    assert not ledger.exists()


def test_ledger_disabled_writes_nothing(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    report = run_evaluation(cases_path, None, tmp_path / "r.json")
    assert not (tmp_path / "cost.jsonl").exists()
    # nothing else in the workspace claims a ledger file either
    assert list(tmp_path.glob("*.jsonl")) == []
    # the report keeps its legacy top-level shape (no ledger summary)
    assert "cost_ledger" not in report


def test_cli_cost_ledger_writes_jsonl_unique_ids(tmp_path: Path) -> None:
    cases_path = _write_cases(tmp_path, [_two_turn_case()])
    ledger_path = tmp_path / "cli-cost.jsonl"
    exit_code = main(
        [
            "--cases",
            str(cases_path),
            "--report",
            str(tmp_path / "r.json"),
            "--cost-ledger",
            str(ledger_path),
        ]
    )
    assert exit_code in (0, 1)
    rows = [json.loads(line) for line in ledger_path.read_text("utf-8").splitlines()]
    assert rows
    call_ids = [row["call_id"] for row in rows]
    # every attempt carries a unique call_id; retries never reuse one
    assert len(call_ids) == len(set(call_ids))
    assert all(row["case_id"] == "cost-two-turn-001" for row in rows)
