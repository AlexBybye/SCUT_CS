import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "check_corpus_freshness.py"
spec = importlib.util.spec_from_file_location("freshness", SCRIPT)
freshness = importlib.util.module_from_spec(spec)
spec.loader.exec_module(freshness)


def test_classification_detects_content_changes_even_with_same_id():
    assert freshness.classify(None, ("same-id", "new")) == "added"
    assert freshness.classify(("same-id", "old"), None) == "removed"
    assert freshness.classify(("same-id", "old"), ("same-id", "new")) == "changed"
    assert freshness.classify(("same-id", "old"), ("same-id", "old")) == "unchanged"


def test_mismatched_active_pointer_fails_closed(tmp_path):
    store = tmp_path / "store"
    candidate = store / "candidates" / "v"
    candidate.mkdir(parents=True)
    (store / "active.json").write_text(json.dumps({"active_corpus_version": "v", "source_commit": "a"}))
    (candidate / "metadata.json").write_text(json.dumps({"corpus_version": "v", "source_commit": "b"}))
    with pytest.raises(ValueError, match="do not match"):
        freshness.check(tmp_path, store, tmp_path / "courses.json")


def test_invalid_active_path_fails_closed(tmp_path):
    (tmp_path / "active.json").write_text(json.dumps({"active_corpus_version": "../escape"}))
    with pytest.raises(ValueError, match="invalid active version"):
        freshness.check(tmp_path, tmp_path, tmp_path / "courses.json")


from test_corpus_builder import fixed_repo, _build  # noqa: E402,F401


def test_real_builder_sources_and_uncommitted_content(fixed_repo, tmp_path):
    repo, knowledge, commit = fixed_repo
    store = tmp_path / "store"
    built = _build(repo, knowledge, commit, store)
    (store / "active.json").write_text(json.dumps({
        "active_corpus_version": built.corpus_version, "source_commit": commit,
        "course_switches": {"linear_algebra": True},
    }), encoding="utf8")
    courses = repo / "apps/scut-senior/packages/contracts/v1/courses.json"
    before = freshness.check(knowledge, store, courses)
    assert len(before["courses"]["linear_algebra"]["unchanged"]) == 1
    assert len(before["courses"]["linear_algebra"]["not_indexed_by_manifest"]) == 1
    md = knowledge / "linear_algebra/exam.md"
    md.write_text(md.read_text(encoding="utf8") + "\n修改后的内容。\n", encoding="utf8")
    after = freshness.check(knowledge, store, courses)
    change = after["courses"]["linear_algebra"]["changed"][0]
    assert "text_chunks_or_locators" in change["changed_parts"]
    assert change["markdown_differs_from_source_commit"] is True
