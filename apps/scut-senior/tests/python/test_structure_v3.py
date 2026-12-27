"""Structure-v3 exact spans, parent bindings and actual regression sources."""
from pathlib import Path
from types import SimpleNamespace
import json
import pytest
from scut_senior_worker.structure_index import chunk_document, build_study_index, validate_study_index
from scut_senior_worker.corpus_builder import _manifest_rows, validate_candidate
from scut_senior_worker.structure_v3 import document_mode

APP=Path(__file__).resolve().parents[2]


def build(tmp_path, text, *, role="note", title="教学资料", locator="none", max_chars=1200):
    path=tmp_path/"source.md"
    path.write_text(text,encoding="utf8")
    source={"source_id":"sample","course_id":"data_structure","source_title":title,
            "document_role":role,"locator_type":locator,"year":2023}
    out=chunk_document(parsed=SimpleNamespace(body=text),source=source,markdown_path=path,
                       knowledge_root=tmp_path,max_chunk_chars=max_chars)
    for c in out:
        assert text[c["span_start"]:c["span_end"]]==c["text"]
    assert all(a["span_end"]<=b["span_start"] for a,b in zip(out,out[1:]))
    return out,source


def test_exact_exam_stem_options_solution_and_page_locators(tmp_path):
    text="""# 试卷
<!-- page: 1 -->
<!-- question: 2023-A-Q1 -->
1. 给定二叉树，求遍历序列。
A. 选项一
B. 选项二
<!-- page: 2 -->
（1）列出前序。
（2）说明理由。
解：先访问根结点，再访问左右子树。
"""
    chunks,source=build(tmp_path,text,role="past_exam",locator="page")
    q=[c for c in chunks if c["role"]=="question"]
    a=[c for c in chunks if c["role"]=="answer"]
    assert len(q)==len(a)==1
    assert all(x in q[0]["text"] for x in ("给定二叉树","A. 选项一","B. 选项二","列出前序","说明理由"))
    assert q[0]["locator_start"]==1 and q[0]["locator_end"]==2
    assert a[0]["locator_start"]==a[0]["locator_end"]==2
    assert q[0]["parent_id"]==a[0]["parent_id"] and q[0]["question_id"]==a[0]["question_id"]=="2023-A-Q1"
    index=build_study_index("data_structure",chunks,[source])
    assert a[0]["chunk_id"] in q[0]["evidence_ids"]
    assert q[0]["chunk_id"] in a[0]["evidence_ids"]
    assert not validate_study_index("data_structure",chunks,index)


def test_numbered_proof_steps_are_not_questions_and_keep_formula(tmp_path):
    text="""# 数值分析
<!-- page: 1 -->
一、插值误差估计
定理：插值余项具有以下形式。
$$R(x)=f(x)-P(x)$$
证明模板：
1. 构造辅助函数。
2. 使用 Rolle 定理。
<!-- page: 2 -->
3. 得出余项公式。
二、其他主题
一个独立概念的定义。
"""
    chunks,source=build(tmp_path,text,locator="page")
    proof=next(c for c in chunks if "构造辅助函数" in c["text"])
    assert proof["role"]=="explanation" and proof["question_id"] is None
    assert all(word in proof["text"] for word in ("定理：","$$R(x)","使用 Rolle 定理","得出余项公式"))
    assert proof["locator_start"]==1 and proof["locator_end"]==2
    assert any("插值误差估计" in h for h in proof["heading_path"])
    assert all(c["role"]!="question" for c in chunks)
    index=build_study_index("data_structure",chunks,[source])
    assert "插值误差估计" in index["concepts"]
    assert not validate_study_index("data_structure",chunks,index)


def test_short_heading_and_formula_stay_with_context(tmp_path):
    text="""# 讲义
<!-- page: 1 -->
概念说明
<!-- page: 2 -->
## 误差模型
定义：误差为近似值与真值之间的差。
$$e=x^*-x$$
其中 x 为真值，x* 为近似值。
"""
    chunks,_=build(tmp_path,text,locator="page")
    assert not any(c["text"].strip() in {"讲义","误差模型","概念说明"} for c in chunks)
    assert any("误差为近似值" in c["text"] and "$$e=x^*-x$$" in c["text"] for c in chunks)


def test_visible_exam_repeated_numbers_and_preamble_are_distinct(tmp_path):
    text="""# 数据结构期末
**SCUT Final Exam**
2. 所有答案请直接答在试卷上；
3. 考试形式：闭卷
**II. Fill in the blanks**
1. Binary tree leaves: ______
1. The time complexity is ______
**III Application of Data Structure**
1. Given a directed graph G=(V,E).
1. Draw the graph.
1. Show BFS.
(3) Perform a topological sort.
1. Given an array [1,2], sort the array.
"""
    chunks,_=build(tmp_path,text)
    q=[c for c in chunks if c["role"]=="question"]
    assert not any("考试形式" in c["text"] or "所有答案请" in c["text"] for c in q)
    fill=[c for c in q if "____" in c["text"]]
    assert len(fill)==2 and len({c["question_id"] for c in fill})==2
    graph=next(c for c in q if "Given a directed graph" in c["text"])
    assert all(x in graph["text"] for x in ("Draw the graph","Show BFS","topological sort"))
    assert "Given an array" not in graph["text"]


def test_title_and_role_not_inferred_from_numbered_note(tmp_path):
    chunks,_=build(tmp_path,"# 笔记\n1. 定义条件\n2. 收敛性\n3. 单调有界定理\n")
    assert all(c["role"]!="question" and c["question_id"] is None for c in chunks)
    assert document_mode({"document_role":"past_exam","source_title":"复习试卷"})=="exam"


def test_real_regression_proofs_and_exam():
    from tokenizers import Tokenizer
    root=APP/"knowledge"
    tok=Tokenizer.from_file(str(APP/".local/models/bge-small-zh-v1.5/tokenizer.json"))
    targets={"computing-methods-001","computing-methods-003","data-structure-020"}
    found=set()
    for row,parsed,source,path,assets,preview in _manifest_rows(root/"manifest.csv",root,APP/"packages/contracts/v1/courses.json"):
        sid=source["source_id"]
        if sid not in targets:continue
        found.add(sid)
        chunks=chunk_document(parsed=parsed,source=source,markdown_path=path,knowledge_root=root,max_chunk_chars=1200,preview=preview,tokenizer=tok)
        assert all(parsed.body[c["span_start"]:c["span_end"]]==c["text"] for c in chunks)
        assert {a for c in chunks for a in c["assets"]}==set(assets)
        if sid=="computing-methods-001":
            group=next(c for c in chunks if "最小二乘正规方程组" in c["text"])
            assert group["role"]=="explanation" and group["locator_end"]>group["locator_start"]
            assert all(c["role"]!="question" for c in chunks)
        elif sid=="computing-methods-003":
            assert not any(len(c["text"])<20 for c in chunks)
        else:
            group=next(c for c in chunks if "Given the characters and their frequencies" in c["text"])
            assert all(x in group["text"] for x in ("Construct the Huffman","Derive the Huffman","(3)"))
            assert group["role"]=="question"
    assert found==targets


def test_active_v04_remains_readable_until_coordinated_switch():
    store=APP/".local/corpus-store"
    if not (store/"active.json").is_file():pytest.skip("no local active corpus")
    active=json.loads((store/"active.json").read_text(encoding="utf8"))
    candidate=store/"candidates"/active["active_corpus_version"]
    meta=json.loads((candidate/"metadata.json").read_text(encoding="utf8"))
    if meta["builder_version"]!="0.4.0":pytest.skip("old corpus no longer active")
    assert validate_candidate(candidate)["ok"]


def test_concepts_are_literal_topic_labels_not_generic_colon_prose(tmp_path):
    text="""# 讲义
## 插值误差估计
教材封面：数值分析。
public: internal implementation.
上述准则应去掉的观测站为：一条描述。
误差限：误差的上界。
TCP：传输控制协议。
"""
    chunks,source=build(tmp_path,text)
    idx=build_study_index("data_structure",chunks,[source])
    assert {"插值误差估计","TCP","误差限"}<=set(idx["concepts"])
    assert not {"教材封面","public","上述准则应去掉的观测站为"}&set(idx["concepts"])


def test_consecutive_directory_labels_group_as_outline(tmp_path):
    text="""# 内容目录
<!-- page: 1 -->
4.2.1 离散信源信息的度量
4.2.2 离散信源的平均信息量
4.2.3 熵的最大化
<!-- page: 2 -->
4.2.4 联合熵与条件熵
内容说明：联合熵描述两个随机变量联合不确定性。
"""
    chunks,_=build(tmp_path,text,locator="page")
    outline=next(c for c in chunks if "4.2.2" in c["text"])
    assert all(x in outline["text"] for x in ("4.2.1","4.2.2","4.2.3"))
    assert outline["role"]=="outline" and "内容说明" not in outline["text"]
