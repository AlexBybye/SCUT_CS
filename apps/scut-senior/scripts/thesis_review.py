"""Recalculate a saved course-dialogue summary after manual scoring. Offline only."""
import argparse
import hashlib
from collections import Counter
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "api/src"))
from scut_senior_api.thesis.review import compare, evaluate, summarize


def desktop_summary(folder: Path, dev: Path):
    """Combine the pilot and later development cases, including every failed case."""
    original = dev.read_bytes()
    data = json.loads(original)
    if data["split"] != "dev" or data["origin"] != "synthetic-followups-v1":
        raise ValueError("Expected the original development set")
    groups = {"B3": [], "A3": []}
    metadata, runs, ids = None, [], set()
    calls = {arm: Counter() for arm in groups}
    outcomes = {arm: Counter() for arm in groups}
    folders = ["first"]
    if (folder / "remaining").exists():
        folders.append("remaining")
    for part in folders:
        root = folder / part
        raw = (root / "dev.json").read_bytes()
        expected = data["cases"][:1] if part == "first" else data["cases"][1:]
        if json.loads(raw) != dict(data, cases=expected):
            raise ValueError("Development data or order changed")
        results = {arm: evaluate(root / arm) for arm in groups}
        compare(results["B3"], results["A3"])
        for arm, result in results.items():
            config = {k: result[k] for k in ("provider_id", "model_id", "retrieval_settings", "split", "protocol")}
            if metadata is not None and config != metadata:
                raise ValueError("Different model or retrieval settings between parts")
            metadata = config
            if result["split"] != "dev" or result["cases_sha256"] != hashlib.sha256(raw).hexdigest():
                raise ValueError("Run does not match its development file")
            if [r["case_id"] for r in result["cases"]] != [c["case_id"] for c in expected]:
                raise ValueError("Missing or reordered report rows")
            for versions in result["versions"].values():
                if any(v[0] != data["corpus_version"] for v in versions):
                    raise ValueError("Active corpus changed")
            if result["run_id"] in ids:
                raise ValueError("Duplicate run id")
            ids.add(result["run_id"])
            runs.append(dict(part=part, arm=arm, run_id=result["run_id"],
                             cases_sha256=result["cases_sha256"]))
            groups[arm].extend(result["cases"])
            outcomes[arm].update(c["technical_outcome"] for c in result["cases"])
            for line in (root / arm / "cost.jsonl").read_text("utf8").splitlines():
                row = json.loads(line)
                if row["kind"] in ("model_decision", "model_generate", "reread", "gateway_search"):
                    kind = row["kind"]
                    calls[arm][kind] += 1
                    if not row["success"]:
                        calls[arm][kind + "_failed"] += 1
    shared = set.intersection(*({c["case_id"] for c in items if c["completed"]}
                                for items in groups.values()))
    return dict(
        config=metadata, corpus_version=data["corpus_version"],
        original_dev_sha256=hashlib.sha256(original).hexdigest(), runs=runs,
        overall={arm: summarize(items) for arm, items in groups.items()},
        common_completed_ids=sorted(shared), technical_outcomes=outcomes, calls=calls,
        common_completed={arm: summarize([c for c in items if c["case_id"] in shared])
                          if shared else None for arm, items in groups.items()},
        followup_reasons=Counter(t["action_reason"] for c in groups["A3"] for t in c["turns"]
                                 if t["turn_no"] > 1 and t["action_reason"]),
        cases=groups,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path)
    parser.add_argument("--desktop-dev", type=Path, help="original dev file for a desktop P23 batch")
    parser.add_argument("--baseline", type=Path, help="optional B3 directory for an A3 run")
    args = parser.parse_args()
    try:
        if args.desktop_dev:
            if args.baseline:
                parser.error("--desktop-dev already includes B3")
            result = desktop_summary(args.run, args.desktop_dev)
            (args.run / "dev-summary.json").write_text(
                json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            print(result["calls"], result["followup_reasons"])
            return
        result = evaluate(args.run)
        if args.baseline:
            result["comparison"] = compare(evaluate(args.baseline), result)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    (args.run / "summary.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(result["arm"], result["overall"])


if __name__ == "__main__":
    main()
