"""Mechanical manual-review validation; synthetic decisions explicitly written in tests."""
from pathlib import Path
from types import SimpleNamespace
import csv
import json
import pytest
from scut_senior_worker.manual_review import (
    SCHEMA, prepare, inventory, read_text, validate_review, load_complete_reviews,
    build_manual_study_index, write_json, status, submit,
)
from scut_senior_worker.structure_index import validate_study_index


class Tokenizer:
    def encode(self,text):
        return SimpleNamespace(ids=list(text))


def fixture(tmp_path):
    knowledge=tmp_path/"knowledge";knowledge.mkdir()
    header=["status","source_id","course","title","document_role","locator_type","year","output_md","preview"]
    with (knowledge/"manifest.csv").open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=header);w.writeheader()
        for sid in ("a","b"):
            w.writerow(dict(status="passed",source_id=sid,course="linear_algebra",title="样例",document_role="note",locator_type="heading",year="",output_md=f"{sid}.md",preview="false"))
    for sid in ("a","b"):
        (knowledge/f"{sid}.md").write_text("---\nsource_id: "+sid+"\n---\n# 样例\n\n人工主题与公式 $x+1$。自动不应生成概念。\n",encoding="utf8")
    review=tmp_path/"review"
    result=prepare(review,knowledge,1)
    assert result["source_count"]==2
    return knowledge,review


def make_review(root,sid,links=()):
    entry,_,body=read_text(root,sid)
    start=body.index("人工主题")
    data={"schema":SCHEMA,"source_id":sid,"body_sha256":entry["body_sha256"],"reviewer":"r1",
        "records":[[0,start,"metadata","metadata",None,None,[],[],[],"source_heading"],
                   [start,len(body),"passage","explanation","p1",None,["样例"],["人工指定主题"],list(links),"人工选择完整段落"]]}
    write_json(root/"reviews"/f"{sid}.json",data)
    return data,body


def test_incomplete_gate_and_exact_human_only_index(tmp_path):
    knowledge,root=fixture(tmp_path)
    make_review(root,"a",("b#2",))
    with pytest.raises(ValueError,match="incomplete"):
        load_complete_reviews(root,knowledge,{"a","b"},Tokenizer())
    make_review(root,"b",(2,)) # explicit self reference is rejected
    with pytest.raises(ValueError,match="invalid local evidence"):
        validate_review(root,"b",tokenizer=Tokenizer())
    make_review(root,"b",("a#2",))
    reviews,digest=load_complete_reviews(root,knowledge,{"a","b"},Tokenizer())
    assert len(digest)==64
    chunks=[c for r in reviews.values() for c in r["chunks"]]
    assert len(chunks)==2
    assert all(c["text"]=="人工主题与公式 $x+1$。自动不应生成概念。" for c in chunks)
    idx=build_manual_study_index("linear_algebra",chunks,[{"source_id":"a"},{"source_id":"b"}],reviews)
    assert set(idx["concepts"])=={"人工指定主题"}
    assert chunks[1]["chunk_id"] in chunks[0]["evidence_ids"]
    assert chunks[0]["chunk_id"] in chunks[1]["evidence_ids"]
    assert not validate_study_index("linear_algebra",chunks,idx)


def test_manual_boundaries_must_cover_and_not_cut_math(tmp_path):
    _,root=fixture(tmp_path)
    data,body=make_review(root,"a")
    data["records"][1][0]+=1
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="intervals"):
        validate_review(root,"a",tokenizer=Tokenizer())
    data,body=make_review(root,"a")
    cut=body.index("x+1")+1
    last=data["records"].pop()
    irst=last.copy();irst[1]=cut
    tail=last.copy();tail[0]=cut
    data["records"] += [irst,tail]
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="cuts a literal"):
        validate_review(root,"a",tokenizer=Tokenizer())


def test_asset_cannot_be_hidden_in_metadata(tmp_path):
    knowledge,root=fixture(tmp_path)
    # Source mutation after inventory freeze is rejected, regardless of review.
    path=knowledge/"a.md";path.write_text(path.read_text(encoding="utf8")+"\n![](diagram.png)",encoding="utf8")
    with pytest.raises(ValueError,match="source changed"):
        read_text(root,"a")


def test_validation_marker_invalidates_modified_draft_and_submit_is_immutable(tmp_path):
    _,root=fixture(tmp_path)
    review,body=make_review(root,"a")
    result=validate_review(root,"a",tokenizer=Tokenizer())
    write_json(root/"validated/a.json",{"review_sha256":result["review_sha256"],"body_sha256":review["body_sha256"]})
    assert status(root)["validated"]==1
    tmp=tmp_path/"draft.json";write_json(tmp,review)
    with pytest.raises(ValueError,match="immutable"):
        submit(root,tmp,replace_draft=True)
    review["records"][1][-1]="更改的人工说明"
    write_json(root/"reviews/a.json",review)
    assert status(root)["validated"]==0


def test_display_math_closes_before_trailing_score():
    from scut_senior_worker.manual_review import _literal_math_spans
    body="$$x=1$$（2分）\n\n证明如下。\n\n$$y=2$$（3分）"
    spans=_literal_math_spans(body)
    assert [body[a:b] for a,b in spans]==["$$x=1$$","$$y=2$$"]


def test_malformed_inline_double_dollar_does_not_swallow_display():
    from scut_senior_worker.manual_review import _literal_math_spans
    body = "$T_2=$$(n+1)X_i$ text.\n\n$$a=1$$\n\n$$b=2$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$a=1$$", "$$b=2$$"]
    body = "$x$ then $y$ and $$a=1$$ then $z$."
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$a=1$$"]
    body = "$5 then $$a=1$$ and $x$.\n\n$$\nb=2\n$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$a=1$$", "$$\nb=2\n$$"]


def test_pdf_subscript_dollars_do_not_swallow_pages():
    from scut_senior_worker.manual_review import _literal_math_spans
    body = "𝑏$$𝑥$ = 𝑔$\n<!-- page: 2 -->\n𝑎$$ ≤ ϵ\n$$𝑥=𝑦$$\n$$z=1$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$𝑥=𝑦$$", "$$z=1$$"]
    body = "𝑎$$𝑥=𝑦$$\n𝑏$$\nx=1\n$$\n𝑧$x$ then $$y=2$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$𝑥=𝑦$$", "$$\nx=1\n$$", "$$y=2$$"]
    body = "𝑥$$\nx=1\n<!-- page: 3 -->\n+y\n$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$\nx=1\n<!-- page: 3 -->\n+y\n$$"]


def test_duplicate_corrupt_metadata_requires_explicit_intact_evidence(tmp_path):
    from scut_senior_worker.manual_review import sha_text
    _,root=fixture(tmp_path)
    data,body=make_review(root,"a")
    # Synthetic ranges exercise only proof validation, not classification.
    first=data["records"][0]
    first[-1]="duplicate_corrupt_text: reviewer-confirmed duplicate"
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="explicit proof"):
        validate_review(root,"a",tokenizer=Tokenizer())
    proof={"range":first[:2],"raw_range_sha256":sha_text(body[:first[1]]),"equivalent_evidence_records":[2],"reason":"Manually confirmed equivalent source evidence."}
    data["corrupt_duplicate_review"]=[proof]
    write_json(root/"reviews/a.json",data)
    assert len(validate_review(root,"a",tokenizer=Tokenizer())["chunks"])==1
    proof["raw_range_sha256"]="wrong"
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="proof missing"):
        validate_review(root,"a",tokenizer=Tokenizer())


def test_orphan_table_cell_closing_math_does_not_consume_later_display():
    from scut_senior_worker.manual_review import _literal_math_spans
    body = "<table><tr><td>x=1 $$</td><td>$$y=2$$</td></tr></table>\nExperiment 2\n$$\nz=3\n$$"
    assert [body[a:b] for a,b in _literal_math_spans(body)] == ["$$y=2$$", "$$\nz=3\n$$"]


def test_archive_only_does_not_generate_retrieval_chunks(tmp_path):
    from scut_senior_worker.manual_review import sha_text
    _,root=fixture(tmp_path)
    data,body=make_review(root,"a")
    first=data["records"][0];first[-1]="archive_only: explicitly reviewed archive range"
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="archive-only range needs explicit review proof"):
        validate_review(root,"a",tokenizer=Tokenizer())
    data["archive_only_review"]=[{"range":first[:2],"raw_range_sha256":sha_text(body[:first[1]]),"assets":[],"reason":"Only preserve original archive."}]
    write_json(root/"reviews/a.json",data)
    result=validate_review(root,"a",tokenizer=Tokenizer())
    assert len(result["chunks"])==1
    assert result["chunks"][0]["span_start"]>=first[1]
    data["archive_only_review"][0]["raw_range_sha256"]="wrong"
    write_json(root/"reviews/a.json",data)
    with pytest.raises(ValueError,match="invalid archive-only proof"):
        validate_review(root,"a",tokenizer=Tokenizer())



def test_nonpreview_zero_chunk_requires_verified_raw_numeric_source(tmp_path):
    from scut_senior_worker.manual_review import sha_text
    knowledge,root=fixture(tmp_path)
    review,body=make_review(root,"a")
    review["records"]=[[0,len(body),"metadata","metadata",None,None,[],[],[],"source_heading"]]
    write_json(root/"reviews/a.json",review)
    with pytest.raises(ValueError,match="non-preview source has no evidence"):
        validate_review(root,"a",tokenizer=Tokenizer())
    (knowledge/"a.md").write_text("---\nsource_id: a\n---\n# raw experiment\n1\n2\n3\n",encoding="utf8")
    root2=tmp_path/"review2";prepare(root2,knowledge,1)
    entry,_,body=read_text(root2,"a");start=body.index("1")
    review={"schema":SCHEMA,"source_id":"a","body_sha256":entry["body_sha256"],"reviewer":"r1","records":[[0,start,"metadata","metadata",None,None,[],[],[],"source_heading"],[start,len(body),"metadata","metadata",None,None,[],[],[],"raw_numeric_log"]],"raw_data_review":{"method":"manual_classification_format_verification","reason":"Manually examined a scalar output log.","observed_ranges":[[start,start+1],[start+1,start+4],[len(body)-1,len(body)]],"numeric_rows":3,"raw_range_sha256":sha_text(body[start:]),"source_file_sha256":entry["file_sha256"]}}
    write_json(root2/"reviews/a.json",review)
    result=validate_review(root2,"a",tokenizer=Tokenizer())
    assert result["raw_data_only"] is True and result["chunks"]==[]



def test_nonpreview_archive_only_requires_explicit_proof(tmp_path):
    from scut_senior_worker.manual_review import sha_text
    _,root=fixture(tmp_path)
    d,body=make_review(root,"a")
    d["records"]=[[0,len(body),"metadata","metadata",None,None,[],[],[],"archive_only: explicitly excluded by reviewer"]]
    write_json(root/"reviews/a.json",d)
    with pytest.raises(ValueError,match="archive-only range needs explicit review proof"):
        validate_review(root,"a",tokenizer=Tokenizer())
    d["archive_only_review"]=[{"range":[0,len(body)],"raw_range_sha256":sha_text(body),"assets":[],"reason":"Fixture explicitly excluded by reviewer."}]
    write_json(root/"reviews/a.json",d)
    r=validate_review(root,"a",tokenizer=Tokenizer())
    assert r["archive_only_source"] and not r["chunks"]
