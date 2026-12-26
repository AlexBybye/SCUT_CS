"""Run authenticated real B3, OFF or A3 cases or inspect an existing real report offline."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import uuid
from datetime import UTC, datetime
from pathlib import Path

_APP_ROOT = Path(__file__).resolve().parents[1]
_API_SRC = _APP_ROOT / "api" / "src"
if str(_API_SRC) not in sys.path:
    # allow `python scripts/thesis_run.py` straight from the app root
    sys.path.insert(0, str(_API_SRC))

from scut_senior_api.config import (  # noqa: E402
    ResearchRunConfig,
    UnsafeRuntimeConfiguration,
    validate_research_combination,
)
from scut_senior_api.eval_runner import run_evaluation  # noqa: E402


from scut_senior_api.thesis.review import prepare_review, evaluate  # noqa: E402


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _code_sha() -> str:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=_APP_ROOT,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return "git-unavailable"
    if result.returncode != 0:
        return "git-unavailable"
    return result.stdout.strip() or "git-unavailable"


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute-real", action="store_true", help="allow model charges and account history writes")
    parser.add_argument("--turn-metrics", action="store_true", help="include each attempt and local review material")
    parser.add_argument(
        "--arm",
        required=True,
        help="research arm id; only registered arms are accepted (B3, OFF, A3)",
    )
    parser.add_argument(
        "--cases",
        type=Path,
        help="evaluation cases.json path (required for the baseline)",
    )
    parser.add_argument(
        "--runner",
        type=Path,
        help="optional runner.json path (passed through to run_evaluation)",
    )
    parser.add_argument(
        "--out",
        type=Path,
        required=True,
        help="fresh isolated output directory; existing non-empty dirs are "
        "rejected so runs never overwrite each other",
    )
    parser.add_argument(
        "--provider",
        choices=("openrouter", "zhipu"),
    )
    parser.add_argument(
        "--model",
        help="registered platform model id",
    )
    parser.add_argument(
        "--agent-decision-mode",
        default="rule",
        help="only 'rule' is accepted here: the baseline must stay on the "
        "frozen baseline decision mode",
    )
    parser.add_argument(
        "--case-retries",
        type=int,
        default=0,
        help="whole-case retry budget, default 0",
    )
    parser.add_argument(
        "--pace-seconds",
        type=float,
        default=0.0,
        help="sleep between cases (only relevant for authorized real runs)",
    )
    parser.add_argument(
        "--observability",
        default="off",
        choices=("off", "observe", "apply"),
        help="off records nothing extra; observe computes aggregates offline "
        "from an existing report (--from-report); apply enables A3 only",
    )
    parser.add_argument(
        "--flags",
        nargs="*",
        default=[],
        help="research feature flags; every unregistered flag is rejected",
    )
    parser.add_argument(
        "--from-report",
        type=Path,
        help="existing report.json for --observability observe (required "
        "there, rejected otherwise)",
    )
    return parser


def _ensure_fresh_out_dir(out_dir: Path) -> None:
    if out_dir.exists():
        if any(out_dir.iterdir()):
            raise UnsafeRuntimeConfiguration(
                f"--out {out_dir} already exists and is not empty; runs must "
                "use a fresh isolated directory"
            )
        return
    out_dir.mkdir(parents=True)


def _write_manifest(
    out_dir: Path,
    *,
    config: ResearchRunConfig,
    cases_path: Path | None,
    runner_path: Path | None,
    effective: dict[str, object],
    outputs: dict[str, str],
) -> str:
    digest: dict[str, object] = {}
    if cases_path is not None:
        digest["cases_sha256"] = _sha256_file(cases_path)
    if runner_path is not None:
        digest["runner_sha256"] = _sha256_file(runner_path)
    manifest = {
        "run_id": uuid.uuid4().hex,
        "code_sha": _code_sha(),
        "arm": config.arm,
        "observability_mode": config.observability_mode,
        "flags": list(config.flags),
        "effective_config": effective,
        "data_digest": digest,
        "started_at": datetime.now(UTC).isoformat(),
        "outputs": outputs,
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return manifest["run_id"]


def _run_arm(args: argparse.Namespace, config: ResearchRunConfig, *, desktop=None) -> int:
    assert args.cases is not None  # validated by main()
    started_at = datetime.now(UTC).isoformat()
    dataset = json.loads(args.cases.read_text(encoding="utf-8"))
    dialogues = dataset.get("origin") == "synthetic-followups-v1"
    if config.arm == "A3" and not dialogues:
        raise UnsafeRuntimeConfiguration("A3 requires thesis_followups.py data")
    if dialogues:
        ids = set()
        for case in dataset["cases"]:
            if case.get("course_scope") != "single" or case.get("workflow_type") != "knowledge_qa":
                raise UnsafeRuntimeConfiguration("course dialogues require single-course knowledge QA")
            checks = case["quality_rubric"]["turn_checks"]
            if (not checks or len(checks) != sum(t["role"] == "user" for t in case["turns"])
                    or case["case_id"] in ids):
                raise UnsafeRuntimeConfiguration("duplicate case or missing turn checks")
            ids.add(case["case_id"])
        if not ids:
            raise UnsafeRuntimeConfiguration("empty dialogue set")
    report = run_evaluation(
        args.cases,
        args.runner,
        args.out / "report.json",
        provider_id=args.provider,
        model_id=args.model,
        pace_seconds=args.pace_seconds,
        case_retries=args.case_retries,
        turn_metrics=dialogues or args.turn_metrics,
        cost_ledger_path=args.out / "cost.jsonl" if dialogues else None,
        research=config if dialogues else None,
        desktop=desktop,
        agent_decision_mode=args.agent_decision_mode,
    )
    outputs = {"report": "report.json"}
    if dialogues:
        outputs.update(ledger="cost.jsonl", progress="progress.jsonl", review="review.csv", summary="summary.json")
    run_id = _write_manifest(
        args.out,
        config=config,
        cases_path=args.cases,
        runner_path=args.runner,
        effective={
            "thesis_arm": report.get("thesis_arm"),
            "protocol": report.get("protocol"),
            "provider_id": report.get("provider_id"),
            "model_id": report.get("model_id"),
            "retrieval_mode": report.get("retrieval_mode"),
            "agent_decision_mode": report.get("agent_decision_mode"),
            "auth_mode": report["auth_mode"],
            "turn_metrics": dialogues or args.turn_metrics,
            "ledger_rows": report.get("ledger_rows"),
            "split": dataset.get("split"),
            "dataset_corpus_version": dataset.get("corpus_version"),
            "started_at": started_at,
        },
        outputs=outputs,
    )
    if dialogues:
        prepare_review(args.out, report["cases"], run_id)
        result = evaluate(args.out)
        (args.out / "summary.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print("Descriptive results (quality pending review):", result["overall"])
    summary = report["summary"]
    print(
        f"Pipeline checks [{config.arm}]: {summary['total']} cases, "
        f"{summary['passed']} passed, {summary['failed']} failed, "
        f"{summary['skipped']} skipped -> {args.out}"
    )
    return 1 if summary["failed"] else 0


def _run_observe(args: argparse.Namespace, config: ResearchRunConfig) -> int:
    assert args.from_report is not None  # validated by main()
    report = json.loads(args.from_report.read_text(encoding="utf-8"))
    if not report.get("model_id") or report.get("auth_mode") != "github_oauth" or report.get("provider_id") not in {"openrouter", "zhipu"} or report.get("retrieval_mode") != "local_corpus":
        raise UnsafeRuntimeConfiguration("observe requires an authenticated real-model report")
    runtime_totals: dict[str, float] = {}
    for line in report.get("cases", []):
        for key, value in (line.get("runtime_metrics") or {}).items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                runtime_totals[key] = runtime_totals.get(key, 0) + value
    observations = {
        "source_report": str(args.from_report),
        "computed_at": datetime.now(UTC).isoformat(),
        # offline side-computation only: every number below is derived from
        # rows the source report already contains — no app, no model calls,
        # no new retrieval ever happens in this mode
        "summary": report.get("summary"),
        "by_course": report.get("by_course"),
        "by_anchor_topic": report.get("by_anchor_topic"),
        "runtime_totals": runtime_totals,
    }
    (args.out / "observations.json").write_text(
        json.dumps(observations, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    _write_manifest(
        args.out,
        config=config,
        cases_path=None,
        runner_path=None,
        effective={"source_report": str(args.from_report)},
        outputs={"observations": "observations.json"},
    )
    print(f"thesis_run[observe]: aggregates -> {args.out / 'observations.json'}")
    return 0


def main(argv: list[str] | None = None, *, desktop=None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        config = ResearchRunConfig(
            arm=args.arm,
            observability_mode=args.observability,
            flags=tuple(args.flags),
        )
        validate_research_combination(config)
        if config.observability_mode != "observe" and not (args.execute_real and args.provider and args.model):
            raise UnsafeRuntimeConfiguration("--execute-real, --provider and --model are required")
        if args.agent_decision_mode != "rule":
            raise UnsafeRuntimeConfiguration(
                "the baseline must stay on the frozen baseline decision "
                "mode 'rule'"
            )
        _ensure_fresh_out_dir(args.out)
        if config.observability_mode == "observe":
            if args.from_report is None:
                raise UnsafeRuntimeConfiguration(
                    "--observability observe requires --from-report pointing "
                    "at an existing report.json"
                )
            if args.execute_real or args.turn_metrics or args.provider or args.model:
                raise UnsafeRuntimeConfiguration("observe reads existing reports only")
            if args.cases is not None or args.runner is not None:
                raise UnsafeRuntimeConfiguration(
                    "--cases and --runner are not accepted in observe mode: observe only "
                    "computes existing signals from --from-report"
                )
            return _run_observe(args, config)
        if args.from_report is not None:
            raise UnsafeRuntimeConfiguration(
                "--from-report is only accepted with --observability observe"
            )
        if args.cases is None:
            raise UnsafeRuntimeConfiguration(
                "--cases is required for the baseline"
            )
        if not args.cases.is_file():
            raise UnsafeRuntimeConfiguration(
                f"--cases file not found: {args.cases}"
            )
        return _run_arm(args, config, desktop=desktop)
    except UnsafeRuntimeConfiguration as exc:
        print(f"thesis_run rejected the combination: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
