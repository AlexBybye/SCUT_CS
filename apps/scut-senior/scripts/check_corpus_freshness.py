"""Read-only comparison of current builder inputs with the local active artifact."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP / "worker" / "src"))
from scut_senior_worker.corpus_builder import (  # noqa: E402
    _manifest_rows, _chunk_document, _legacy_chunk_document, BUILDER_VERSION,
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def classify(old, new):
    if old is None:
        return "added"
    if new is None:
        return "removed"
    return "unchanged" if old == new else "changed"


def check(knowledge, store, courses):
    pointer = read_json(store / "active.json")
    version = pointer["active_corpus_version"]
    if Path(version).name != version or version in (".", ".."):
        raise ValueError("invalid active version")
    candidate = store / "candidates" / version
    metadata = read_json(candidate / "metadata.json")
    if metadata.get("corpus_version") != version or metadata.get("source_commit") != pointer.get("source_commit"):
        raise ValueError("active pointer and metadata do not match")
    builder_version = metadata.get("builder_version")
    if builder_version not in ("0.2.0", BUILDER_VERSION):
        raise ValueError("active builder version differs; comparison cannot be verified")
    limit = metadata["build_parameters"]["max_chunk_chars"]
    with (knowledge / "manifest.csv").open(encoding="utf-8-sig", newline="") as f:
        manifest = list(csv.DictReader(f))
    passed = _manifest_rows(knowledge / "manifest.csv", knowledge, courses)
    current = {}
    details = {}
    for row, parsed, source, path, assets, preview in passed:
        splitter = _legacy_chunk_document if builder_version == "0.2.0" else _chunk_document
        chunks = splitter(parsed=parsed, source=source, markdown_path=path,
                                 knowledge_root=knowledge, max_chunk_chars=limit, preview=preview)
        for chunk in chunks:
            chunk["assets"] = ["assets/" + a for a in chunk["assets"]]
        asset_hashes = {"assets/" + a: digest(knowledge / a) for a in assets}
        record = {**source, "assets": ["assets/" + a for a in assets],
                  "chunk_ids": [c["chunk_id"] for c in chunks]}
        key = (source["course_id"], source["source_id"])
        current[key] = (record, chunks, asset_hashes)
        details[key] = {"output_md": row["output_md"], "original_path": row["original_path"],
                        "text_chunks": len(chunks), "preview": row["preview"]}
    if builder_version == BUILDER_VERSION:
        from scut_senior_worker.structure_index import build_study_index
        for course in {key[0] for key in current}:
            keys = sorted(key for key in current if key[0] == course)
            build_study_index(course, [chunk for key in keys for chunk in current[key][1]],
                              [current[key][0] for key in keys])
    old = {}
    switches = pointer.get("course_switches", {})
    for course in metadata["available_courses"]:
        pack = read_json(candidate / "course-packs" / (course + ".json"))
        index = read_json(candidate / "courses" / (course + ".json"))
        if any(doc.get("source_commit") != pointer["source_commit"] or doc.get("course_id") != course or doc.get("corpus_version") != version for doc in (pack, index)):
            raise ValueError("course artifact binding mismatch: " + course)
        groups = defaultdict(list)
        for chunk in index["chunks"]:
            groups[chunk["source_id"]].append(chunk)
        for record in pack["sources"]:
            hashes = {}
            for asset in record["assets"]:
                p = (candidate / asset).resolve()
                if not p.is_relative_to(candidate.resolve() / "assets"):
                    raise ValueError("unsafe artifact asset path")
                hashes[asset] = digest(p)
            key = (course, record["source_id"])
            if key in old:
                raise ValueError("duplicate active source")
            old[key] = (record, groups[record["source_id"]], hashes)
    git_changed = None
    git_error = None
    try:
        def git(*args):
            return subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(knowledge), *args],
                                  check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
        git("cat-file", "-e", pointer["source_commit"] + "^{commit}")
        changed = git("diff", "--name-only", "-z", "--no-renames", "--relative", pointer["source_commit"], "--", ".")
        untracked = git("ls-files", "--others", "--exclude-standard", "-z", "--", ".")
        git_changed = set((changed + untracked).decode("utf-8").split("\0"))
    except (OSError, subprocess.CalledProcessError, UnicodeError) as exc:
        git_error = str(exc)
    result = defaultdict(lambda: defaultdict(list))
    for key in sorted(old.keys() | current.keys()):
        course, sid = key
        state = classify(old.get(key), current.get(key))
        detail = {"source_id": sid, **(details[key] if key in details else {"output_md": old[key][0]["output_md"]})}
        if key in current:
            detail["markdown_differs_from_source_commit"] = (
                detail["output_md"] in git_changed if git_changed is not None else None)
        if state == "changed":
            detail["changed_parts"] = [name for name, a, b in zip(
                ("source_metadata", "text_chunks_or_locators", "asset_bytes"), old[key], current[key]) if a != b]
        if key in current and not current[key][1]:
            detail["coverage"] = "no_text_chunks"
        if not switches.get(course, False):
            detail["course_enabled_in_active"] = False
        result[course][state].append(detail)
    for row in manifest:
        if row["status"].strip() != "passed":
            result[row["course"]]["not_indexed_by_manifest"].append({
                "source_id": row["source_id"], "status": row["status"],
                "output_md": row["output_md"], "original_path": row["original_path"]})
    listed = {row["output_md"].replace("\\", "/") for row in manifest if row.get("output_md")}
    unlisted = sorted(p.relative_to(knowledge).as_posix() for p in knowledge.rglob("*.md")
                      if p.relative_to(knowledge).as_posix() not in listed)
    return {"source_commit_comparison_error": git_error, "unlisted_markdown": unlisted, "active_version": version, "active_source_commit": pointer["source_commit"],
            "structure_rebuild_required": builder_version == "0.2.0",
            "active_courses": len(metadata["available_courses"]),
            "enabled_courses": sum(bool(x) for x in switches.values()),
            "current_passed_sources": len(current), "active_sources": len(old),
            "courses": {k: dict(v) for k, v in sorted(result.items())},
            "limitations": ["Local active artifact only; remote deployment is not verified.",
                "Comparison uses current builder; equal version strings cannot prove identical builder code.",
                "No semantic quality, original-file completeness, embedding or vector integrity assessment."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--knowledge", type=Path, default=APP / "knowledge")
    parser.add_argument("--store", type=Path, default=APP / ".local" / "corpus-store")
    parser.add_argument("--courses", type=Path, default=APP / "packages" / "contracts" / "v1" / "courses.json")
    parser.add_argument("--fail-on-drift", action="store_true", help="exit 1 when active differs or courses are disabled")
    args = parser.parse_args()
    try:
        result = check(args.knowledge.resolve(), args.store.resolve(), args.courses.resolve())
    except Exception as exc:
        print(json.dumps({"error": str(exc), "status": "cannot_verify"}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    drift = any(any(data.get(s) for s in ("added", "changed", "removed")) for data in result["courses"].values())
    disabled = result["enabled_courses"] < result["active_courses"]
    return 1 if args.fail_on_drift and (drift or disabled) else 0


if __name__ == "__main__":
    raise SystemExit(main())
