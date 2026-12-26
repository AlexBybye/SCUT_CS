"""Evaluate active course data with an authenticated account and real model."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import time
from collections import Counter
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Iterable

from .adapters.openrouter import OpenRouterGatewayError
from .adapters.zhipu import ZhipuPlatformGatewayError
from .config import Settings, UnsafeRuntimeConfiguration, ResearchRunConfig, validate_research_combination
from .auth import AuthenticatedPrincipal
from .adapters.onnx import OnnxEmbeddingProvider
from .contracts import ModelSource, WorkflowRunRequest, WorkflowType
from .main import create_app
from .model_catalog import ModelNotRegistered, ModelTemporarilyUnavailable
from .paths import APP_ROOT
from .thesis.protocol import configuration
from .retrieval_eval import (
    DEFAULT_CORPUS_STORE,
    run_retrieval_evaluation,
)

RUNNER_ID = "scut-senior-eval-v1"
CONTRACT_VERSION = "v1"


def _principal(app):
    # The desktop request already passed the original GitHub session dependency.
    # The isolated evaluator never receives the browser cookie.
    user = getattr(app.state, "evaluation_user", None)
    if user is not None:
        if not isinstance(user, AuthenticatedPrincipal) or not app.state.repository.session_is_active(
            user.user_id, user.auth_session_id
        ):
            raise UnsafeRuntimeConfiguration("Evaluation login expired")
        return user
    token = os.getenv("SCUT_SENIOR_EVAL_SESSION_TOKEN", "").strip()
    user = app.state.repository.authenticate_session(token) if token else None
    if user is None:
        raise UnsafeRuntimeConfiguration("A valid GitHub login session is required")
    return user

_WORKFLOW_NAMES = {workflow.value for workflow in WorkflowType}


def _payload_for(
    workflow_type: str, content: str, case: dict[str, object]
) -> dict[str, object]:
    # Authored scenarios must preserve the student's actual answer/material and
    # time budget. The request contract validates this payload before execution.
    if "workflow_payload" in case:
        payload = case["workflow_payload"]
        if not isinstance(payload, dict):
            raise ValueError("workflow_payload must be an object")
        return dict(payload)
    if workflow_type == "knowledge_qa":
        return {"question": content}
    if workflow_type == "exam_review":
        # An explicit null ``syllabus`` selects the 无大纲 path; only an
        # absent key falls back to the turn content.
        syllabus = case["syllabus"] if "syllabus" in case else content
        return {
            "syllabus": syllabus,
            "exam_date": None,
            "available_hours": 4,
            "goals": [],
            "weak_topics": list(case.get("weak_topics") or []),
        }
    if workflow_type == "problem_tutor":
        return {
            "problem": content,
            "user_answer": None,
            "help_level": "step_by_step",
            "problem_source": None,
        }
    if workflow_type == "mistake_review":
        return {
            "problem": content,
            "original_answer": "（用例未提供原答案）",
            "reference_answer": None,
            "review_focus": None,
        }
    if workflow_type == "temporary_material_reading":
        return {"material_title": None, "material_text": content, "reading_goal": None}
    raise ValueError(f"unsupported workflow_type: {workflow_type}")


def _request_for_case(
    conversation_id: str,
    case: dict[str, object],
    content: str,
    *,
    provider_id: str,
    model_id: str,
) -> dict[str, object]:
    workflow_type = str(case["workflow_type"])
    if workflow_type not in _WORKFLOW_NAMES:
        raise ValueError(f"unknown workflow_type in case: {workflow_type}")
    return {
        "workflow_type": workflow_type,
        "course_scope": case["course_scope"],
        "course_id": case.get("course_id"),
        "allowed_course_ids": list(case.get("allowed_course_ids") or []),
        "conversation_id": conversation_id,
        "model_source": "platform_default",
        "provider_id": provider_id,
        "model_id": model_id,
        "user_input": content,
        "answer_mode": "detailed",
        "tone": "teaching_assistant",
        "knowledge_scope": case["knowledge_scope"],
        "include_bilibili_resources": False,
        "context_refs": [],
        "attachments": [],
        "workflow_payload": _payload_for(workflow_type, content, case),
    }


def _check_expected(
    result: Any, expected: dict[str, object]
) -> list[str]:
    reasons: list[str] = []
    actual_status = result.answer_status.value
    expected_status = expected.get("answer_status")
    if expected_status is not None and actual_status != expected_status:
        reasons.append(f"answer_status={actual_status} != {expected_status}")
    actual_evidence = result.evidence_status.value
    expected_evidence = expected.get("evidence_status")
    if expected_evidence is not None and actual_evidence != expected_evidence:
        reasons.append(f"evidence_status={actual_evidence} != {expected_evidence}")
    block_types = {block.type for block in result.answer_blocks}
    for block_type in expected.get("required_answer_block_types") or []:
        if block_type not in block_types:
            reasons.append(f"缺少回答块 {block_type}")
    requires_citation = expected.get("requires_citation")
    if requires_citation is True and not result.citations:
        reasons.append("requires_citation 但没有任何仓库引用")
    if requires_citation is False and result.citations:
        reasons.append("不应有仓库引用但返回了引用")
    allows_general = expected.get("allows_general", True)
    if not allows_general and "general" in block_types:
        reasons.append("allows_general=false 但返回了通用补充块")
    locator_types = {citation.locator_type for citation in result.citations}
    for locator in expected.get("required_locator_types") or []:
        if locator not in locator_types:
            reasons.append(f"引用缺少 locator_type={locator}")
    # Iteration 5: deterministic exam-review plan expectations.
    requires_plan = bool(expected.get("requires_exam_review_plan"))
    exam_output = (result.workflow_output or {}).get("exam_review")
    if requires_plan and not isinstance(exam_output, dict):
        reasons.append("requires_exam_review_plan 但结果没有备考复习计划")
    expected_path = expected.get("review_path")
    if expected_path is not None:
        if not isinstance(exam_output, dict):
            reasons.append(f"review_path={expected_path} 但没有备考复习计划")
        elif exam_output.get("path") != expected_path:
            reasons.append(
                f"review_path={exam_output.get('path')} != {expected_path}"
            )
    return reasons


def _run_case(
    app: Any,
    case: dict[str, object],
    *,
    provider_id: str,
    model_id: str,
    turn_log: list[dict[str, object]] | None = None,
    attempt_no: int = 0,
) -> tuple[str, list[str], dict[str, object]]:
    if case["course_scope"] == "cross" and not app.state.service.settings.cross_course_enabled:
        return "skipped", ["cross_course_disabled_by_feature_flag"], {}
    conversation_course = case.get("course_id")
    if case["course_scope"] == "cross":
        selected = list(case.get("allowed_course_ids") or [])
        if not selected:
            raise ValueError("cross-course case must name selected courses")
        conversation_course = selected[0]
    conversation = app.state.service.create_conversation(
        _principal(app), str(conversation_course)
    )
    last_run = None
    turn_no = 0
    for turn in case["turns"]:
        if turn.get("role") != "user":
            continue
        content = str(turn.get("content") or "")
        request = WorkflowRunRequest.model_validate(
            _request_for_case(
                conversation.conversation_id,
                case,
                content,
                provider_id=provider_id,
                model_id=model_id,
            )
        )
        turn_no += 1
        ledger = app.state.service.cost_ledger
        if ledger is not None:
            ledger.set_turn(attempt_no, turn_no)
        turn_record: dict[str, object] = {
            "attempt": attempt_no,
            "turn_no": turn_no,
            "status": "executed",
            "elapsed_ms": 0,
        }
        started = time.perf_counter()
        try:
            run_result = app.state.service.run(_principal(app), request)
        except Exception as exc:  # noqa: BLE001 - the row must survive, then re-raise
            if turn_log is not None:
                turn_record["status"] = "exception"
                turn_record["elapsed_ms"] = int((time.perf_counter() - started) * 1000)
                turn_record["end_reason"] = f"{type(exc).__name__}: {exc}"
                turn_log.append(turn_record)
                if ledger is not None:
                    ledger.checkpoint("turn_failed", record=turn_record)
            raise
        turn_record["elapsed_ms"] = int((time.perf_counter() - started) * 1000)
        evidence = _extract_runtime_metrics(run_result)
        if (evidence.get("real_model_called") is not True
                or not evidence.get("answer_call_count")
                or run_result.model.provider_id != provider_id
                or run_result.model.model_id != model_id):
            reason = "missing_or_mismatched_real_model_call"
            if turn_log is not None:
                turn_record.update(evidence, status="failed", end_reason=reason)
                turn_log.append(turn_record)
                if ledger is not None:
                    ledger.checkpoint("turn_failed", record=turn_record)
            return "failed", [reason], evidence
        if turn_log is not None:
            turn_record.update(evidence)
            if (case.get("quality_rubric") or {}).get("turn_checks"):
                turn_record["review_material"] = _review_material(run_result)
            turn_log.append(turn_record)
            if ledger is not None:
                ledger.checkpoint("turn_complete", record=turn_record)
        last_run = run_result
    if last_run is None:
        return "failed", ["用例没有 user 轮次"], {}
    reasons = _check_expected(last_run, case["expected"])
    metrics = _extract_runtime_metrics(last_run)
    if case.get("quality_rubric"):
        metrics["review_material"] = _review_material(last_run)
    return ("passed" if not reasons else "failed"), reasons, metrics


def _review_material(result: Any) -> dict[str, object]:
    return {
        "repository_answer": result.repository_answer,
        "general_supplement": result.general_supplement,
        "answer_blocks": [b.model_dump(mode="json") for b in result.answer_blocks],
        "citations": [citation.model_dump(mode="json") for citation in result.citations],
        "workflow_output": result.workflow_output,
        "answer_status": result.answer_status.value,
        "corpus_version": result.corpus_version,
        "course_pack_version": result.course_pack_version,
        "evidence_status": result.evidence_status.value,
    }


def _extract_runtime_metrics(result: Any) -> dict[str, object]:
    """Expose bounded, comparable runtime counters in evaluation reports.

    The model/provider trace is already a safe aggregate contract. Copy only
    those counters and citation counts here so an evaluation can compare the
    four decision groups without persisting prompts or source text.
    """

    model_event = next(
        (
            event
            for event in reversed(result.trace)
            if event.node in {"openrouter_model", "zhipu_model", "byok_model"}
        ),
        None,
    )
    if model_event is None:
        return {}
    payload = model_event.result.model_dump(exclude_none=True)
    keys = (
        "real_model_called",
        "duration_ms",
        "decision_call_count",
        "model_action_accepted_count",
        "model_action_shadow_count",
        "answer_call_count",
        "provider_retry_count",
        "guard_retry_count",
        "decision_fallback_count",
        "action_rejection_count",
        "retry_count",
    )
    metrics = {key: payload[key] for key in keys if key in payload}
    metrics["duration_ms"] = model_event.duration_ms
    for event in result.trace:
        if event.node in {"a3_reuse", "a3_supplement", "a3_baseline"} and "a3_action" not in metrics:
            metrics.update(a3_action=event.node[3:], a3_reason=event.result.reason_code,
                           a3_statuses=event.result.a3_statuses, assessment_ms=event.duration_ms)
        if event.node == "a3_supplement_result":
            metrics["added_chunks"] = event.result.accepted_count
    retrieval_event = next(
        (event for event in result.trace if event.node == "local_corpus_retrieval"),
        None,
    )
    if retrieval_event is not None:
        retrieval_payload = retrieval_event.result.model_dump(exclude_none=True)
        if "hit_count" in retrieval_payload:
            metrics["candidate_count"] = retrieval_payload["hit_count"]
    metrics.update(
        {
            "accepted_citation_count": len(result.citations),
            # A general-only answer legitimately has no repository_answer.
            "answer_char_count": sum(len(block.content) for block in result.answer_blocks),
        }
    )
    return metrics


def _report_line(
    case: dict[str, object],
    outcome: str,
    reasons: list[str],
    metrics: dict[str, object] | None = None,
    turns_data: dict[str, object] | None = None,
) -> dict[str, object]:
    line = {
        "case_id": case["case_id"],
        "category": case["category"],
        "course_id": case.get("course_id"),
        "workflow_type": case["workflow_type"],
        "outcome": outcome,
        "reasons": reasons,
    }
    if case.get("anchor_topic_id"):
        line["anchor_topic_id"] = case["anchor_topic_id"]
    if metrics:
        line["runtime_metrics"] = {key: value for key, value in metrics.items() if key != "review_material"}
    if turns_data:
        line["attempt_count"] = turns_data["attempt_count"]
        line["turn_attempts"] = turns_data["turn_attempts"]
    if case.get("quality_rubric"):
        line["quality_outcome"] = "not_reviewed"
        line["quality_rubric"] = case["quality_rubric"]
        if metrics and "review_material" in metrics:
            line["review_material"] = metrics["review_material"]
    return line


class GatewayCallLedger:
    """Private, local-only gateway-boundary cost rows (P05).

    One row per real gateway-boundary attempt with a unique call_id. A
    two-legged (lexical + dense) search is ONE gateway_search row with its
    sub-steps inside ``details``; failures count as attempts; ``usage`` stays
    null when the provider cannot supply it — never zero-filled. The ledger
    is not wired unless the evaluation asks for it.
    """

    def __init__(self, live_path=None) -> None:
        self.live_path = live_path
        if live_path:
            live_path.parent.mkdir(parents=True, exist_ok=True)
            live_path.touch(exist_ok=False)
        self.rows: list[dict[str, object]] = []
        self._case_id: str | None = None
        self._attempt: int | None = None
        self._turn_no: int | None = None
        self._seq = 0

    def set_case(self, case_id: str) -> None:
        self._case_id = case_id
        self._attempt = self._turn_no = None

    def set_turn(self, attempt: int, turn_no: int) -> None:
        self._attempt = attempt
        self._turn_no = turn_no
        self.checkpoint("turn_started", attempt=attempt, turn_no=turn_no)

    def record(
        self,
        *,
        kind: str,
        phase: str,
        success: bool,
        attempts: int,
        elapsed_ms: int,
        usage: object | None = None,
        error: str | None = None,
        details: dict[str, object] | None = None,
    ) -> None:
        self._seq += 1
        self.rows.append(
            {
                "call_id": f"gw{self._seq:05d}",
                "case_id": self._case_id,
                "attempt": self._attempt,
                "turn_no": self._turn_no,
                "kind": kind,
                "phase": phase,
                "attempts": attempts,
                "success": success,
                "elapsed_ms": elapsed_ms,
                "usage": usage,
                "error": error,
                "details": details,
            }
        )

        if self.live_path:
            with self.live_path.open("a", encoding="utf-8") as handle:
                print(json.dumps(self.rows[-1], ensure_ascii=False), file=handle)

    def checkpoint(self, event, **data):
        if self.live_path:
            # This is separate from cost.jsonl, so progress is never counted as a call.
            with self.live_path.with_name("progress.jsonl").open("a", encoding="utf-8") as handle:
                print(json.dumps({"event": event, "case_id": self._case_id,
                                  "time": datetime.now(UTC).isoformat(), **data},
                                 ensure_ascii=False), file=handle)

    def write_jsonl(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as handle:
            for row in self.rows:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_evaluation(
    cases_path: Path,
    runner_path: Path | None,
    report_path: Path,
    *,
    provider_id: str,
    model_id: str,
    pace_seconds: float = 0.0,
    case_retries: int = 0,
    agent_decision_mode: str = "rule",
    turn_metrics: bool = False,
    cost_ledger_path: Path | None = None,
    research: ResearchRunConfig | None = None,
    desktop: tuple[Settings, AuthenticatedPrincipal] | None = None,
) -> dict[str, object]:
    if agent_decision_mode not in {"rule", "model", "shadow", "deterministic"}:
        raise ValueError(
            "agent_decision_mode must be 'rule', 'model', 'shadow' or 'deterministic'"
        )
    # Keep documented POSIX-style temporary report paths usable from the
    # Windows development launcher, where ``/tmp`` maps to a protected drive
    # root rather than the system temporary directory.
    if os.name == "nt" and report_path.as_posix().startswith("/tmp/"):
        report_path = Path(tempfile.gettempdir()) / report_path.name
    cases = json.loads(cases_path.read_text(encoding="utf-8"))
    runner = (
        json.loads(runner_path.read_text(encoding="utf-8"))
        if runner_path is not None
        else None
    )
    case_by_id = {case["case_id"]: case for case in cases["cases"]}
    if runner is not None and runner.get("fail_on_missing_case"):
        missing = [
            case_id
            for case_id in runner.get("case_ids", [])
            if case_id not in case_by_id
        ]
        if missing:
            raise ValueError(f"runner 引用了缺失的 case: {missing}")

    if provider_id not in {"openrouter", "zhipu"} or not model_id.strip():
        raise UnsafeRuntimeConfiguration("Specify a real platform provider and model")
    if desktop is not None:
        if (not research or research.arm not in ("B3", "A3")
                or not isinstance(desktop[1], AuthenticatedPrincipal)
                or cases.get("split") not in ("dev", "validation") or cases.get("origin") != "synthetic-followups-v1"):
            raise UnsafeRuntimeConfiguration("Desktop evaluation requires authenticated thesis cases")
    elif not os.getenv("SCUT_SENIOR_EVAL_SESSION_TOKEN", "").strip():
        raise UnsafeRuntimeConfiguration("Missing SCUT_SENIOR_EVAL_SESSION_TOKEN")
    if research:
        validate_research_combination(research)
        if research.observability_mode == "observe":
            raise UnsafeRuntimeConfiguration("observe is offline only")
        if research.arm == "A3" and (not turn_metrics or cost_ledger_path is None
                                    or cases.get("origin") != "synthetic-followups-v1"):
            raise UnsafeRuntimeConfiguration("A3 requires course dialogues and per-turn measurements")
    settings = replace(desktop[0] if desktop else Settings.from_env(), agent_decision_mode=agent_decision_mode,
                       thesis_arm=research.arm if research else None)
    settings.assert_safe()
    key = settings.zhipu_api_key if provider_id == "zhipu" else settings.openrouter_api_key
    if settings.app_env == "test" or settings.model_mode != "openrouter_platform" or not (key or "").strip():
        raise UnsafeRuntimeConfiguration("Real evaluation requires an enabled key for the selected provider")
    app = create_app(settings)
    if desktop is not None:
        app.state.evaluation_user = desktop[1]
    _principal(app)
    try:
        app.state.model_catalog.resolve(provider_id, model_id, ModelSource.PLATFORM_DEFAULT)
    except (ModelNotRegistered, ModelTemporarilyUnavailable) as exc:
        raise UnsafeRuntimeConfiguration(str(exc)) from exc
    protocol = configuration(settings) if research else None
    if protocol and protocol["corpus_version"] != cases.get("corpus_version"):
        raise UnsafeRuntimeConfiguration("Dataset does not match active corpus")
    if protocol and settings.dense_retrieval_enabled and app.state.retrieval.embedding is None:
        raise UnsafeRuntimeConfiguration("Requested embedding model is unavailable")
    ledger = GatewayCallLedger(cost_ledger_path if research else None) if cost_ledger_path is not None else None
    if ledger is not None:
        # optional private wiring: the service and the local-corpus
        # gateway stay silent unless the evaluation asks for a ledger
        app.state.service.cost_ledger = ledger
        app.state.service.retrieval.ledger = ledger
        if research:
            ledger.checkpoint("started", arm=research.arm, model=model_id, provider=provider_id,
                              split=cases["split"], protocol=protocol, planned=len(cases["cases"]))
    lines: list[dict[str, object]] = []
    for index, case in enumerate(cases["cases"]):
        if index and pace_seconds > 0:
            # free-tier platform channels throttle per-account bursts;
            # pacing keeps a real-model sweep under the RPM ceiling
            time.sleep(pace_seconds)
        if ledger is not None:
            ledger.set_case(str(case["case_id"]))
        metrics: dict[str, object] = {}
        turn_log: list[dict[str, object]] = []
        for attempt in range(max(0, case_retries) + 1):
            try:
                outcome, reasons, metrics = _run_case(
                    app,
                    case,
                    provider_id=provider_id,
                    model_id=model_id,
                    turn_log=turn_log if turn_metrics else None,
                    attempt_no=attempt,
                )
                break
            except UnsafeRuntimeConfiguration:
                raise
            except Exception as exc:  # noqa: BLE001 - report any pipeline failure
                outcome, reasons = "failed", [f"{type(exc).__name__}: {exc}"]
                if not (
                    attempt < case_retries
                    and isinstance(exc, (OpenRouterGatewayError, ZhipuPlatformGatewayError))
                    and exc.status_code == 429
                    and exc.code != "platform_daily_quota_exhausted"
                ):
                    break
                time.sleep(max(pace_seconds, 20.0))
        turns_data = None
        if turn_metrics:
            # earlier attempts stay in the log; nothing overwrites a turn
            # row that actually ran, including whole-case retries
            turns_data = {
                "attempt_count": 0 if outcome == "skipped" else attempt + 1,
                "turn_attempts": turn_log,
            }
        lines.append(_report_line(case, outcome, reasons, metrics, turns_data))
        if ledger is not None:
            ledger.checkpoint("case_complete", outcome=outcome, attempt_count=attempt + 1)

    by_course: dict[str, Counter[str]] = {}
    by_anchor: dict[str, Counter[str]] = {}
    for line in lines:
        key = str(line["course_id"] or "cross_course")
        by_course.setdefault(key, Counter())["total"] += 1
        by_course[key][str(line["outcome"])] += 1
        anchor = line.get("anchor_topic_id")
        if anchor:
            by_anchor.setdefault(str(anchor), Counter())["total"] += 1
            by_anchor[str(anchor)][str(line["outcome"])] += 1
    summary = Counter(line["outcome"] for line in lines)
    report: dict[str, object] = {
        "runner_id": RUNNER_ID,
        "contract_version": CONTRACT_VERSION,
        "evaluation_scope": "pipeline_contracts_only; semantic quality requires separate review",
        "auth_mode": "github_oauth",
        "provider_id": provider_id,
        "model_id": model_id,
        "retrieval_mode": "local_corpus",
        "agent_decision_mode": agent_decision_mode,
        "executed_at": datetime.now(UTC).isoformat(),
        "summary": {
            "total": len(lines),
            "passed": summary["passed"],
            "failed": summary["failed"],
            "skipped": summary["skipped"],
            "anchor_topic_count": len(by_anchor),
        },
        "by_course": {
            course: dict(counts)
            for course, counts in sorted(by_course.items())
        },
        "by_anchor_topic": {
            topic: dict(counts)
            for topic, counts in sorted(by_anchor.items())
        },
        "cases": lines,
    }
    if research:
        report["thesis_arm"] = settings.thesis_arm
        report["protocol"] = protocol
        if configuration(settings) != protocol:
            raise UnsafeRuntimeConfiguration("Corpus or implementation changed during evaluation")
        report["retrieval_settings"] = {
            "dense_active": app.state.retrieval.embedding is not None,
            "embedding_model": settings.onnx_embedding_model_id,
            "ranking": settings.retrieval_ranking_strategy,
            "min_score": settings.retrieval_min_score,
        }
    if ledger is not None:
        report["ledger_rows"] = len(ledger.rows)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    if ledger is not None:
        if ledger.live_path is None:
            ledger.write_jsonl(cost_ledger_path)
        else:
            ledger.checkpoint("completed", ledger_rows=len(ledger.rows))
    return report


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cases",
        type=Path,
        help="evaluation cases.json path (required unless --retrieval-only)",
    )
    parser.add_argument(
        "--runner",
        type=Path,
        help="optional runner.json path (validates referenced case ids)",
    )
    parser.add_argument(
        "--report",
        type=Path,
        required=True,
        help="output report.json path",
    )
    parser.add_argument(
        "--retrieval-only",
        action="store_true",
        help="run the PLAN-2 golden-set retrieval baseline instead of the "
        "pipeline case sweep; writes recall@5/recall@20/MRR/noise-rate per course",
    )
    parser.add_argument(
        "--golden",
        type=Path,
        default=None,
        help="explicit legacy/v1 golden directory; omitted uses source-reviewed v2",
    )
    parser.add_argument(
        "--corpus-store",
        type=Path,
        default=DEFAULT_CORPUS_STORE,
        help="active local corpus store for --retrieval-only "
        "(default .local/corpus-store)",
    )
    parser.add_argument(
        "--min-score",
        type=float,
        default=1.0,
        help="retrieval min_score floor for --retrieval-only (default 1.0)",
    )
    parser.add_argument(
        "--hybrid",
        action="store_true",
        help="enable the local ONNX dense leg and rule rerank for retrieval-only",
    )
    parser.add_argument(
        "--onnx-model-dir",
        type=Path,
        help="local bge-small-zh-v1.5 directory for --hybrid (default .local/models/...)",
    )
    parser.add_argument(
        "--provider",
        choices=("openrouter", "zhipu"),
    )
    parser.add_argument(
        "--model",
        help="platform model id for real-model runs (e.g. glm-4.7-flash)",
    )
    parser.add_argument(
        "--execute-real", action="store_true", help="allow model charges and account history writes",
    )
    parser.add_argument(
        "--pace-seconds",
        type=float,
        default=0.0,
        help="sleep between cases (real-model sweeps on free-tier channels "
        "should use 10-20s to stay under per-account RPM limits)",
    )
    parser.add_argument(
        "--agent-decision-mode",
        choices=("rule", "model", "shadow", "deterministic"),
        default="rule",
        help="bounded Action decision mode for AB comparisons; default rule",
    )
    parser.add_argument(
        "--turn-metrics",
        action="store_true",
        help="record per-turn, per-attempt execution rows (attempt, turn_no, "
        "status, elapsed_ms, end_reason, runtime counters) in each case line; "
        "default off keeps the legacy report shape unchanged",
    )
    parser.add_argument(
        "--cost-ledger",
        type=Path,
        default=None,
        help="optional private local path (JSONL) for gateway-boundary cost "
        "rows: one row per real search/decision/generate/humanizer attempt "
        "with a unique call_id; usage stays null when unknown; default off "
        "writes nothing",
    )
    return parser


def _run_retrieval_only(args: argparse.Namespace) -> int:
    try:
        embedding = None
        if args.hybrid:
            model_dir = args.onnx_model_dir or (
                APP_ROOT / ".local" / "models" / "bge-small-zh-v1.5"
            )
            embedding = OnnxEmbeddingProvider(model_dir)
        if args.golden is None:
            from .learning_eval import DEFAULT_SUITE, run_suite
            report = run_suite(DEFAULT_SUITE, args.corpus_store, embedding=embedding, min_score=args.min_score)
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("source-reviewed retrieval (known evidence, not answer accuracy): " + json.dumps(report["summary"]))
            return 0
        report = run_retrieval_evaluation(
            args.golden,
            args.report,
            store_root=args.corpus_store,
            min_score=args.min_score,
            embedding=embedding,
        )
    except ValueError as exc:
        print(f"retrieval evaluation failed: {exc}", file=sys.stderr)
        return 2
    summary = report["summary"]
    print(
        f"retrieval eval: {summary['entry_count']} entries, "
        f"recall@5={summary['recall_at_5']}, recall@20={summary['recall_at_20']}, "
        f"mrr={summary['mrr']}, noise_rate={summary['noise_rate']} -> {args.report}"
    )
    for course, course_report in report["by_course"].items():
        print(
            f"  [{course}] entries={course_report['entry_count']} "
            f"recall@5={course_report['recall_at_5']} "
            f"recall@20={course_report['recall_at_20']} "
            f"mrr={course_report['mrr']} noise_rate={course_report['noise_rate']}"
        )
    return 0


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.retrieval_only:
        return _run_retrieval_only(args)
    if args.cases is None:
        print("--cases is required unless --retrieval-only is set", file=sys.stderr)
        return 2
    if not args.execute_real or not args.provider or not args.model:
        print("--execute-real, --provider and --model are required", file=sys.stderr)
        return 2
    try:
        report = run_evaluation(
            args.cases,
            args.runner,
            args.report,
            provider_id=args.provider,
            model_id=args.model,
            pace_seconds=args.pace_seconds,
            case_retries=0,
            agent_decision_mode=args.agent_decision_mode,
            turn_metrics=args.turn_metrics,
            cost_ledger_path=args.cost_ledger,
        )
    except UnsafeRuntimeConfiguration as exc:
        print(str(exc), file=sys.stderr)
        return 2
    summary = report["summary"]
    print(
        f"evaluation: {summary['total']} cases, "
        f"{summary['passed']} passed, {summary['failed']} failed, "
        f"{summary['skipped']} skipped -> {args.report}"
    )
    for line in report["cases"]:
        if line["outcome"] != "passed":
            print(
                f"  [{line['outcome']}] {line['case_id']}: "
                + "; ".join(str(reason) for reason in line["reasons"])
            )
    return 1 if summary["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
