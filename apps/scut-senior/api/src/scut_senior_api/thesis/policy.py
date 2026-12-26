"""One optional assessment, no retries. All outbound calls use the selected gateway."""
from time import perf_counter

from .evidence import Assessment, AssessmentTask, Plan, fingerprint, reopen, route


def plan_followup(request, snapshot, retrieval, model, lifecycle, ledger, cancel):
    if not snapshot.chain:
        return Plan("baseline", snapshot.reason)
    if any(c.field == "years" and c.previous and c.operation != "inherit"
           for c in snapshot.delta.changes):
        return Plan("baseline", "year_changed")
    if len(request.workflow_payload.question) > 1200 or any(
        len(a.request.workflow_payload.question) > 1200 for a in snapshot.chain
    ):
        return Plan("baseline", "long_context")
    if (model is None or lifecycle.budget.max_answer_calls < 2
            or lifecycle.metrics["decision_call_count"] or not lifecycle.optional_model_work_allowed()):
        return Plan("baseline", "budget")
    try:
        old = reopen(snapshot, retrieval, request.course_id)
    except (ValueError, LookupError, OSError, RuntimeError, TypeError):
        # Revalidation is optional. A fresh search still runs its own controls.
        return Plan("baseline", "reopen_failed")
    if not old or not old.sources or any(s.course_id != request.course_id for s in old.sources):
        return Plan("baseline", "no_valid_evidence")
    timeout = lifecycle.optional_model_timeout_seconds(cap=25)
    if timeout < 1 or (cancel and cancel()):
        return Plan("baseline", "budget")
    task = AssessmentTask(snapshot, request.workflow_payload.question, old)
    started = perf_counter()
    metrics = lifecycle.metrics
    metrics["decision_call_count"] += 1
    error = None
    audit = {"provider_id": request.provider_id}
    try:
        result = model.generate(request, [], assessment=task, timeout_seconds=timeout, cancel_check=cancel)
        if not isinstance(result, Assessment):
            raise ValueError("invalid assessment")
        candidate = route(task, result)
        # Keep evidence pointers and character offsets, never the question,
        # raw assessment or verbatim material in the cost ledger.
        audit["candidate"] = candidate.action
        audit["anchor_ref"] = next(
            (key for key, text in task.anchors.items() if text == candidate.anchor), None
        )
        audit["gap_ref"] = result.gap if result.gap in task.current else None
        audit["changes"] = [
            {"field": entry.field, "operation": entry.operation}
            for entry in snapshot.delta.changes if entry.operation != "inherit"
        ]
        audit["reason"] = candidate.reason
        audit["checks"] = [
            {"state": item.status, "source": item.source,
             "key": fingerprint(old, old.sources[item.source-1]),
             "start": old.sources[item.source-1].text.find(item.quote),
             "length": len(item.quote)}
            if (candidate.action != "baseline" and item.status == "supported")
            else {"state": item.status}
            for item in result.needs
        ]
    except Exception as exc:
        # No provider message, raw response, source or question is logged.
        error = type(exc).__name__
        candidate = Plan("baseline", "assessment_failed")
    finally:
        if ledger is not None:
            ledger.record(kind="model_decision", phase="a3", attempts=1,
                          elapsed_ms=int((perf_counter()-started)*1000), error=error,
                          success=error is None, details=audit)
    if candidate.action != "baseline" and not lifecycle.optional_model_work_allowed():
        candidate = Plan("baseline", "budget")
    if candidate.action == "baseline":
        metrics["decision_fallback_count"] += 1
    else:
        metrics["model_action_accepted_count"] += 1
    return candidate
