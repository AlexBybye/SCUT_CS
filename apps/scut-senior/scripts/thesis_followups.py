"""Build split-safe course dialogues and optionally probe local evidence on dev."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources/evaluation"
sys.path.insert(0, str(ROOT / "api/src"))
from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
from scut_senior_api.eval_runner import DEFAULT_CORPUS_STORE
from scut_senior_api.thesis.evidence import fingerprint

KINDS = ("改述", "指代", "追加", "修正", "撤销", "切换")
SWITCH = re.compile(r"换个问题|另问|换个话题|现在看|转到|换一道")
STYLE = re.compile(r"缩成|换成一句|一句话|改写成|简短|换个说法")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def build(rows):
    data = read(DATA / "reviewed-v2/student-scenarios.json")
    retrieval = read(DATA / "reviewed-v2/retrieval.json")
    if data["corpus_version"] != retrieval["corpus_version"]:
        raise ValueError("corpus version mismatch")
    mapping, families = {}, {}
    for entry in retrieval["entries"]:
        key = entry["topic_id"]
        meta = (entry["course_id"], entry["split"], entry["source_family"])
        if mapping.setdefault(key, meta) != meta or families.setdefault(meta[2], meta[1]) != meta[1]:
            raise ValueError("inconsistent topic or shared source across splits")
    anchors = {}
    for case in data["cases"]:
        if sum(turn["role"] == "user" for turn in case["turns"]) == 2:
            key = case["anchor_topic_id"]
            if key in anchors:
                raise ValueError("duplicate anchor")
            anchors[key] = case
    splits = {name: [] for name in ("dev", "validation")}
    seen, questions = set(), set()
    for row in rows:
        key, target = row["anchor"], row["target"]
        course, split, family = mapping[key]
        base = anchors[key]
        if key in seen or mapping[target][:2] != (course, split) or course != base["course_id"]:
            raise ValueError(f"duplicate or mismatched dialogue {key}")
        seen.add(key)
        if (key != target) != (row["kind"] == "切换") or not row["followups"]:
            raise ValueError(f"invalid target or empty follow-up {key}")
        first = next(t for t in base["turns"] if t["role"] == "user")
        turns = [first]
        checks = [base["quality_rubric"]["reference_answer"]]
        for step in row["followups"]:
            question = step["question"].strip()
            if not question or question in questions or not step["check"].strip():
                raise ValueError(f"duplicate question or missing check {key}")
            questions.add(question)
            turns.append({"role": "user", "content": question})
            checks.append(step["check"])
        rubric = anchors[target]["quality_rubric"]
        splits[split].append({
            "case_id": "course-dialogue-" + key, "category": row["kind"],
            "anchor_topic_id": key, "course_id": course, "course_scope": "single",
            "allowed_course_ids": [], "workflow_type": "knowledge_qa",
            "knowledge_scope": base["knowledge_scope"], "turns": turns,
            "expected": anchors[target]["expected"],
            "quality_rubric": {"turn_checks": checks, "target": target,
                               "source_family": family, "target_family": mapping[target][2],
                               "evidence_groups": rubric["evidence_groups"]},
        })
    for cases in splits.values():
        if Counter(c["category"] for c in cases) != Counter({k: 2 for k in KINDS}):
            raise ValueError("expected two dialogues per type per split")
    return {k: {"corpus_version": data["corpus_version"], "split": k,
                "origin": "synthetic-followups-v1", "cases": v} for k, v in splits.items()}


def probe(dev):
    """Compare retrieval candidates only. Labels are used after retrieval."""
    gateway = LocalCorpusRetrievalGateway(DEFAULT_CORPUS_STORE)
    results = []
    for case in dev["cases"]:
        context = ""
        previous = ()
        prior = None
        for number, turn in enumerate(case["turns"], 1):
            question = turn["content"]
            switch = bool(SWITCH.search(question))
            if not context or switch:
                context = question
            query = question if question == context else context + "\n" + question
            batch = gateway.search([case["course_id"]], query)
            if batch.corpus_version != dev["corpus_version"]:
                raise ValueError("active corpus differs from reviewed snapshot")
            current = tuple(source.chunk_id for source in batch.sources)
            if number > 1:
                # Test pack binding only; this is not evidence of semantic sufficiency.
                prior_keys = [fingerprint(prior, src) for src in prior.sources]
                reopened = gateway.reopen(case["course_id"], prior.corpus_version,
                                          prior.course_pack_version, prior_keys) if prior_keys else None
                simple = bool(previous) and not switch
                conservative = simple and bool(STYLE.search(question)) and not re.search(
                    r"\d|如果|为什么|删去|改成|反例|补充", question
                )
                groups = case["quality_rubric"]["evidence_groups"]
                results.append({
                    "case_id": case["case_id"], "turn": number, "kind": case["category"],
                    "previous_ids": previous, "current_ids": current,
                    "repeat_candidate": simple, "style_candidate": conservative,
                    "previous_anchor_hit": all(set(g["chunk_ids"]).intersection(previous) for g in groups),
                    "current_anchor_hit": all(set(g["chunk_ids"]).intersection(current) for g in groups),
                    "sufficient": None, "reopen_matches": reopened == prior if prior_keys else None,
                })
            previous = current
            prior = batch
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--probe-dev", action="store_true", help="local lexical search, no model calls")
    args = parser.parse_args()
    splits = build(read(DATA / "thesis-followups.json"))
    outputs = {"followup-" + split: doc for split, doc in splits.items()}
    if args.out.exists():
        parser.error("choose a new output directory")
    if args.probe_dev:
        outputs["dev-probe"] = probe(splits["dev"])
    args.out.mkdir(parents=True)
    for name, payload in outputs.items():
        (args.out / (name + ".json")).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    for name, doc in splits.items():
        print(name, len(doc["cases"]), Counter(len(c["turns"]) for c in doc["cases"]))


if __name__ == "__main__":
    main()
