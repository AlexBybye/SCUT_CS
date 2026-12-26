"""Descriptive V1.2 evaluation. Only post-run data enters this module."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

DIMENSIONS = ("conclusion_correct", "reference_resolved", "constraints_met", "evidence_supported")
FIELDS = ("run_id", "case_id", "turn_no", *DIMENSIONS, "critical_error", "reason")
COUNTERS = ("searches", "followup_searches", "repeat_searches", "partial_overlap_searches",
            "new_searches", "empty_searches", "failed_searches")


def score(row):
    """An unreviewed item is unknown, not a zero or an exemption."""
    values = []
    pending = False
    for key in DIMENSIONS:
        mark = row.get(key, "").strip().lower()
        if mark in ("", "unknown"):
            pending = True
        elif mark == "na" and key in ("reference_resolved", "constraints_met"):
            continue
        elif mark in ("0", "1", "2"):
            values.append(int(mark))
        else:
            raise ValueError(f"invalid {key}: {mark}")
    flag = row.get("critical_error", "").strip()
    if flag not in ("", "0", "1"):
        raise ValueError("critical_error must be blank, 0 or 1")
    if flag == "1" and not row.get("reason", "").strip():
        raise ValueError("explain the critical error")
    if pending or not flag:
        return None
    return 100 * sum(values) / (2 * len(values))


def search_stats(calls):
    """Each successful nonempty gateway call compares to strictly earlier turns."""
    counts = dict.fromkeys(COUNTERS, 0)
    history = defaultdict(set)
    groups = defaultdict(list)
    for call in calls:
        if call["kind"] == "gateway_search":
            groups[call["attempt"], call["turn_no"]].append(call)
    for (attempt, turn), batch in sorted(groups.items()):
        seen = history[attempt]
        added = set()
        for call in batch:
            counts["searches"] += 1
            counts["followup_searches"] += int(turn > 1)
            if not call["success"]:
                counts["failed_searches"] += 1
                continue
            keys = call["details"].get("chunk_keys")
            if not isinstance(keys, list) or not all(isinstance(k, str) and k for k in keys):
                raise ValueError("missing version-bound chunk keys; cannot count repeats")
            if not keys:
                counts["empty_searches"] += 1
            elif turn > 1 and seen.issuperset(keys):
                counts["repeat_searches"] += 1
            elif turn > 1 and seen.intersection(keys):
                counts["partial_overlap_searches"] += 1
            elif turn > 1:
                counts["new_searches"] += 1
            added.update(keys)
        seen.update(added)
    return counts


def dimension_stats(turns, key):
    values = [t.get("marks", {}).get(key, "").strip() for t in turns]
    rated = [int(v) for v in values if v in ("0", "1", "2")]
    return {"rated": len(rated), "mean_out_of_2": round(mean(rated), 2) if rated else None}


def summarize(cases):
    turns = [row for case in cases for row in case["turns"]]
    scores = [t for t in turns if t["score_pct"] is not None]
    followups = [t for t in scores if t["turn_no"] > 1]
    completed = [c for c in cases if c["completed"]]
    return {
        "followup_actions": dict(Counter(t["action"] for t in turns
                                        if t["turn_no"] > 1 and t.get("action"))),
        "decision_calls": sum(c.get("decision_calls", 0) for c in cases),
        "rereads": sum(c.get("rereads", 0) for c in cases),
        "cases": len(cases), "completed_cases": len(completed),
        "retries": sum(c.get("retries", 0) for c in cases),
        "pending_turns": sum(t["executed"] and t["score_pct"] is None for t in turns),
        "unexecuted_turns": sum(not t["executed"] for t in turns),
        "executed_followups": sum(t["executed"] and t["turn_no"] > 1 for t in turns),
        "model_calls": sum(c.get("model_calls", 0) for c in cases),
        "model_failures": sum(c.get("model_failures", 0) for c in cases),
        "turn_elapsed_ms": sum(c.get("turn_elapsed_ms", 0) for c in cases),
        "dimension_scores": {key: dimension_stats(turns, key) for key in DIMENSIONS},
        "planned_turns": len(turns), "executed_turns": sum(t["executed"] for t in turns),
        "scored_turns": len(scores), "scored_followups": len(followups),
        "mean_turn_pct": round(mean(t["score_pct"] for t in scores), 2) if scores else None,
        "mean_followup_pct": round(mean(t["score_pct"] for t in followups), 2) if followups else None,
        "critical_errors": sum(t["critical_error"] is True for t in turns),
        "critical_checked": sum(t["critical_error"] is not None for t in turns),
        **{k: sum(c.get(k, 0) for c in cases) for k in COUNTERS},
        "completed_repeat_searches": sum(c["repeat_searches"] for c in completed) if completed else None,
    }


def prepare_review(out: Path, cases, run_id: str):
    # Text, answers and supporting materials stay in JSON, outside the numeric CSV.
    with (out / "review.csv").open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for case in cases:
            for n, _ in enumerate(case["quality_rubric"]["turn_checks"], 1):
                writer.writerow(dict(run_id=run_id, case_id=case["case_id"], turn_no=n))


def evaluate(out: Path):
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    report = json.loads((out / "report.json").read_text(encoding="utf-8"))
    config = manifest["effective_config"]
    if (manifest["arm"] not in ("B3", "A3", "OFF") or report.get("auth_mode") != "github_oauth"
            or report.get("provider_id") not in ("openrouter", "zhipu")
            or report.get("retrieval_mode") != "local_corpus" or not report.get("model_id")
            or not config.get("turn_metrics")
            or any(config.get(k) != report[k] for k in ("provider_id", "model_id", "retrieval_mode"))):
        raise ValueError("requires an authenticated turn-level research run")
    if (report.get("thesis_arm") != manifest["arm"]
            or config.get("thesis_arm") != manifest["arm"]
            or (manifest["arm"] == "A3" and manifest.get("observability_mode") != "apply")):
        raise ValueError("missing or inconsistent execution arm")
    if config.get("protocol") != report.get("protocol"):
        raise ValueError("Run settings disagree with manifest")
    cases = {c["case_id"]: c for c in report["cases"]}
    if not cases or len(cases) != len(report["cases"]):
        raise ValueError("empty report or duplicate case ids")
    reviews = {}
    with (out / "review.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected review columns")
        for row in reader:
            if None in row or None in row.values() or row["run_id"] != manifest["run_id"]:
                raise ValueError("malformed or foreign review row")
            key = row["case_id"], int(row["turn_no"])
            if key in reviews:
                raise ValueError(f"duplicate review {key}")
            reviews[key] = row
    calls = defaultdict(list)
    ids = set()
    with (out / "cost.jsonl").open(encoding="utf-8") as f:
        for line in f:
            call = json.loads(line)
            if call["case_id"] not in cases or call["call_id"] in ids:
                raise ValueError("foreign or duplicated call")
            ids.add(call["call_id"])
            calls[call["case_id"]].append(call)
    if len(ids) != report.get("ledger_rows") or len(ids) != manifest["effective_config"].get("ledger_rows"):
        raise ValueError("incomplete cost ledger")
    results = []
    for key, case in cases.items():
        attempt = case["attempt_count"] - 1
        final = {t["turn_no"]: t for t in case["turn_attempts"] if t["attempt"] == attempt}
        turns = []
        checks = case["quality_rubric"]["turn_checks"]
        if not checks or any(n < 1 or n > len(checks) for n in final):
            raise ValueError(f"turn checks missing for {key}")
        for n, _ in enumerate(checks, 1):
            row = reviews.pop((key, n), {})
            record = final.get(n, {})
            executed = bool(record.get("status") == "executed"
                            and record.get("real_model_called") is True
                            and record.get("answer_call_count", 0) > 0
                            and record.get("review_material"))
            if not executed and any(row.get(k, "").strip() not in ("", "unknown")
                                    for k in (*DIMENSIONS, "critical_error")):
                raise ValueError(f"no real answer for {key} turn {n}")
            flag = row.get("critical_error", "").strip()
            try:
                pct = score(row)
            except ValueError as exc:
                raise ValueError(f"{key} turn {n}: {exc}") from exc
            turns.append(dict(turn_no=n, executed=executed, score_pct=pct,
                              action=record.get("a3_action"), action_reason=record.get("a3_reason"),
                              evidence_states=record.get("a3_statuses"), added_chunks=record.get("added_chunks"),
                              assessment_ms=record.get("assessment_ms"), elapsed_ms=record.get("elapsed_ms"),
                              critical_error=flag == "1" if flag else None,
                              marks={k: row.get(k, "") for k in DIMENSIONS},
                              reason=row.get("reason", "")))
        results.append(dict(case_id=key, category=case["category"], turns=turns,
                            completed=bool(turns) and all(t["executed"] for t in turns),
                            technical_outcome=case["outcome"], retries=max(0, attempt),
                            model_calls=sum(r["kind"] in ("model_generate", "model_decision")
                                            for r in calls[key]),
                            model_failures=sum(r["kind"] in ("model_generate", "model_decision")
                                               and not r["success"] for r in calls[key]),
                            turn_elapsed_ms=sum(t.get("elapsed_ms", 0) for t in case["turn_attempts"]),
                            decision_calls=sum(r["kind"] == "model_decision" for r in calls[key]),
                            rereads=sum(r["kind"] == "reread" for r in calls[key]),
                            **search_stats(calls[key])))
    if reviews:
        raise ValueError("review contains unknown cases or turns")
    return {
        "run_id": manifest["run_id"], "arm": manifest["arm"], "split": config.get("split"),
        "cases_sha256": manifest["data_digest"]["cases_sha256"],
        "provider_id": report["provider_id"], "model_id": report["model_id"],
        "retrieval_settings": report.get("retrieval_settings"),
        "protocol": report.get("protocol"),
        "versions": {case_id: sorted({(
            t["review_material"].get("corpus_version", ""),
            t["review_material"].get("course_pack_version") or ""
        ) for t in c["turn_attempts"] if t.get("review_material")})
            for case_id, c in cases.items()},
        "overall": summarize(results),
        "by_category": {k: summarize([c for c in results if c["category"] == k])
                        for k in sorted({c["category"] for c in results})},
        "cases": results,
    }


def compare(baseline, prototype):
    """Descriptive counts for two groups. No ranking or minimum effect size."""
    if (baseline["arm"], prototype["arm"]) != ("B3", "A3"):
        raise ValueError("comparison requires B3 as baseline and an actual A3 run")
    for key in ("cases_sha256", "provider_id", "model_id", "split"):
        if not baseline.get(key) or baseline[key] != prototype.get(key):
            raise ValueError(f"incompatible {key}")
    if baseline.get("protocol") != prototype.get("protocol"):
        raise ValueError("Experiment protocol changed")
    if baseline.get("retrieval_settings") != prototype.get("retrieval_settings"):
        raise ValueError("retrieval settings changed")
    for key, versions in baseline.get("versions", {}).items():
        other = prototype.get("versions", {}).get(key, [])
        if len(versions) > 1 or len(other) > 1 or (versions and other and versions != other):
            raise ValueError(f"corpus or course pack changed for {key}")
    groups = [baseline, prototype]
    ids = [{c["case_id"] for c in g["cases"] if c["completed"]} for g in groups]
    shared = ids[0] & ids[1]
    return {
        "overall": {g["arm"]: g["overall"] for g in groups},
        "by_category": {g["arm"]: g["by_category"] for g in groups},
        "common_completed_ids": sorted(shared),
        "common_completed": {
            g["arm"]: summarize([c for c in g["cases"] if c["case_id"] in shared])
            if shared else None for g in groups
        },
    }
