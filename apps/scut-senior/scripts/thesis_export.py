"""Offline P25/P27 handoff from paired local reports. No login or provider calls."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "api/src"))
from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
from scut_senior_api.paths import APP_ROOT
from scut_senior_api.thesis.review import compare, evaluate, summarize

ARMS = ("B3", "A3")


def block(value):
    """Keep untrusted model output inside an indented Markdown code block."""
    return "\n" + "\n".join("    " + line for line in str(value or "无记录").splitlines()) + "\n"


def rows(directory):
    grouped = defaultdict(list)
    for line in (directory / "cost.jsonl").read_text("utf8").splitlines():
        row = json.loads(line)
        grouped[row["case_id"], row["attempt"], row["turn_no"]].append(row)
    return grouped


def original_evidence(gateway, course, calls):
    """Resolve only the original active public course and matching fingerprints."""
    sources = {}
    failed = False
    for call in calls:
        if call["kind"] != "evidence_set":
            continue
        d = call["details"]
        keys = d["chunk_keys"]
        if not keys:
            continue
        batch = gateway.reopen(course, d["corpus_version"], d["course_pack_version"], keys)
        if not batch:
            failed = True
            continue
        sources.update(zip(keys, batch.sources, strict=True))
    if failed:
        yield "原版本材料无法重读，须人工核查。"
    for call in calls:
        if call["kind"] != "model_decision":
            continue
        for check in (call.get("details") or {}).get("checks", []):
            if check.get("key") is None:
                continue
            src = sources.get(check["key"])
            if src is None:
                yield "核验依据未进入本轮最终材料或当前版本无法重读。"
                continue
            start, size = check["start"], check["length"]
            if not (0 <= start and 6 <= size <= 160 and start + size <= len(src.text)):
                raise ValueError("Invalid evidence location")
            yield f"{src.source_title}　{src.chunk_id}　字符 [{start}, {start+size})\n{src.text[start:start+size]}"


def export(pair: Path, cases_file: Path, output: Path, include_quotes=False):
    loaded = {a: evaluate(pair / a) for a in ARMS}
    comparison = compare(loaded["B3"], loaded["A3"])
    raw = cases_file.read_bytes()
    data = json.loads(raw)
    if (hashlib.sha256(raw).hexdigest() != loaded["B3"]["cases_sha256"]
            or data["origin"] != "synthetic-followups-v1"
            or data["split"] != loaded["B3"]["split"]):
        raise ValueError("Mismatched dialogue file")
    cases = data["cases"]
    expected_ids = [c["case_id"] for c in cases]
    for group in loaded.values():
        if [c["case_id"] for c in group["cases"]] != expected_ids:
            raise ValueError("Missing or reordered cases")
    reports = {a: json.loads((pair / a / "report.json").read_bytes()) for a in ARMS}
    costs = {a: rows(pair / a) for a in ARMS}
    gateway = LocalCorpusRetrievalGateway(APP_ROOT / ".local/corpus-store") if include_quotes else None
    md = ["# 课程追问逐轮复核", "", "仅供本机复核。原始回答和材料摘录不宜直接公开。", "",
          "本文件按题库原序列出全部对话。未评分轮次不作零分处理。技术检查单独记录。"]
    tabular = []
    for index, case in enumerate(cases):
        cid = case["case_id"]
        md.extend(["", f"## {index+1}　{case['category']}　{cid}"])
        questions = [t["content"] for t in case["turns"] if t["role"] == "user"]
        for number, question in enumerate(questions, 1):
            md.extend(["", f"### 第 {number} 轮", block(question),
                       "题库复核要点", block(case["quality_rubric"]["turn_checks"][number-1])])
            for arm in ARMS:
                result = loaded[arm]["cases"][index]
                info = result["turns"][number-1]
                case_report = reports[arm]["cases"][index]
                final = case_report["attempt_count"] - 1
                entries = [t for t in case_report["turn_attempts"] if t["turn_no"] == number]
                event = next((e for e in entries if e["attempt"] == final), {})
                material = event.get("review_material") or {}
                calls = costs[arm][cid, final, number]
                all_calls = [c for (k, _, n), values in costs[arm].items()
                             if k == cid and n == number for c in values]
                outcome = next((c["details"] for c in calls if c["kind"] == "evidence_set"), {})
                decision = next(((c["details"] or {}) for c in calls if c["kind"] == "model_decision"), {})
                action = info.get("action") or outcome.get("action") or ("baseline" if arm == "B3" and event else None)
                reason = info.get("action_reason") or outcome.get("reason") or decision.get("reason")
                score = info["score_pct"]
                searches = sum(c["kind"] == "gateway_search" for c in all_calls)
                tabular.append([cid, case["category"], number, arm, event.get("status", "not_run"),
                                action, reason, searches, len(material.get("citations", [])),
                                sum(e["elapsed_ms"] for e in entries) if entries else None, score,
                                info.get("critical_error")])
                md.extend([f"#### {arm}　{action or '无动作记录'}　{reason or ''}",
                           f"检索 {searches} 次，计入全部尝试。评分 {str(score)+'%' if score is not None else '待核或无回答'}。",
                           "最终尝试的回答"])
                answer = "\n\n".join(b["content"] for b in material.get("answer_blocks", []))
                answer = answer or "\n\n".join(filter(None, [material.get("repository_answer"),
                                                              material.get("general_supplement")]))
                md.append(block(answer or event.get("end_reason") or "未取得有效回答"))
                references = [f"{c['citation_id']}  {c['source_title']}  {c['chunk_id']}  "
                              f"{c.get('locator_type')} {c.get('locator_start')}"
                              for c in material.get("citations", [])]
                md.extend(["回答引用", block("\n".join(references))])
                if decision:
                    md.extend(["核验记录", block(json.dumps(decision, ensure_ascii=False, indent=2))])
                if gateway:
                    for excerpt in original_evidence(gateway, case["course_id"], calls):
                        md.extend(["重读的原文", block(excerpt)])
                if info["reason"]:
                    md.extend(["评阅备注", block(info["reason"])])

    summary = ["# 课程问答实验记录", "",
               f"数据划分为 {data['split']}，平台为 {loaded['B3']['provider_id']}，模型为 {loaded['B3']['model_id']}。",
               f"共 {len(cases)} 段，两组都有逐轮回答的对话共 {len(comparison['common_completed_ids'])} 段。",
               "重复检索按同一次尝试的历史片段指纹判断。缺失评分与没有共同完成样本的指标记为待核。", "",
               "| 范围 | 组 | 完成段数 | 回答轮数 | 追问检索 | 全重复 | 部分重复 | 全新 | 核验调用 | 模型调用 | 已评轮数 | 追问均分 |",
               "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    categories = list(dict.fromkeys(c["category"] for c in cases))
    for label, groups in [("全部", comparison["overall"]), ("共同完成", comparison["common_completed"])] + [
        (kind, {a: summarize([c for c in loaded[a]["cases"] if c["category"] == kind]) for a in ARMS})
        for kind in categories
    ]:
        for arm in ARMS:
            stats = groups[arm] or {}
            values = [stats.get(k) for k in ("completed_cases", "executed_turns", "followup_searches",
                      "repeat_searches", "partial_overlap_searches", "new_searches", "decision_calls",
                      "model_calls", "scored_turns", "mean_followup_pct")]
            summary.append("| " + " | ".join([label, arm] + [str(v) if v is not None else "待核"
                                                             for v in values]) + " |")
    summary.extend(["", "分组计数不能替代答案质量评阅。各类样本较少，仅用于解释具体情境。", "",
                    "## 复现信息", block(json.dumps({
                        "input_sha256": loaded["B3"]["cases_sha256"],
                        "runs": {a: loaded[a]["run_id"] for a in ARMS},
                        "protocol": loaded["B3"].get("protocol"),
                        "retrieval": loaded["B3"]["retrieval_settings"],
                    }, ensure_ascii=False, indent=2))])
    output.mkdir(parents=True, exist_ok=False)
    (output / "逐轮复核.md").write_text("\n".join(md) + "\n", "utf8")
    (output / "实验汇总.md").write_text("\n".join(summary) + "\n", "utf8")
    (output / "comparison.json").write_text(json.dumps(comparison, ensure_ascii=False, indent=2), "utf8")
    with (output / "逐轮指标.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["对话", "类型", "轮次", "组别", "状态", "动作", "原因", "搜索次数",
                         "引用数", "耗时毫秒", "得分率", "严重错误"])
        for row in tabular:
            writer.writerow(["'" + x if isinstance(x, str) and x.lstrip().startswith(("=", "+", "-", "@"))
                             else x for x in row])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", type=Path, required=True)
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--include-quotes", action="store_true", help="reopen authorized local public excerpts")
    args = parser.parse_args()
    export(args.pair, args.cases, args.out, args.include_quotes)
