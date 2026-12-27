"""Conservative coverage estimates from an authorized retrieval batch."""
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any

from ..ports import RetrievedSource


EQUIVALENT = {"answer": {"answer", "explanation"}, "explanation": {"answer", "explanation"}}
ROLE_QUERY = {"question": "题目", "answer": "答案解析", "explanation": "解释解析",
              "definition": "定义", "example": "例题", "code": "代码", "formula": "公式", "outline": "提纲"}


@dataclass(frozen=True, slots=True)
class Coverage:
    status: str
    # Query text remains request-local and is never included in trace output.
    supplement: str = ""
    present: int = 0


def assess(diagnostics: Any, sources: list[RetrievedSource], query: str = "") -> Coverage:
    if not isinstance(diagnostics, dict) or diagnostics.get("indexed") is not True:
        return Coverage("unknown")
    concepts = diagnostics.get("concepts")
    requested = diagnostics.get("requested_roles")
    coverage = diagnostics.get("coverage")
    matched = diagnostics.get("matched_concepts")
    if not isinstance(concepts, list) or not concepts or not isinstance(requested, list) or not requested or not isinstance(coverage, dict) or not isinstance(matched, dict):
        return Coverage("unknown")
    intent = diagnostics.get("intent")
    if intent == "concept_exam":
        groups = [{"definition", "explanation"}, {"question"}]
    elif intent == "exam":
        groups = [{"question"}]
        if "answer" in requested:
            groups.append({"answer"} if re.search(r"原答案|标准答案|官方答案", query) else {"answer", "explanation"})
    elif intent in {"concept", "compare"}:
        groups = [{"definition", "explanation"}]
    elif intent == "algorithm":
        groups = [{"explanation", "example", "code", "formula", "question"}]
        if re.search(r"代码|实现|code", query, re.I):
            groups.append({"code"})
        if re.search(r"公式|推导|formula", query, re.I):
            groups.append({"formula"})
    elif intent == "similar":
        groups = [{"question", "example"}]
    elif intent == "review":
        groups = [{"outline", "definition", "explanation", "example"}]
    elif intent == "followup":
        groups = [set(requested)]
    else:
        return Coverage("unknown")
    if set(requested) == {"question"}:
        groups = [{"question"}]
    if re.search(r"原题|真题", query) and not any(group == {"question"} for group in groups):
        groups.append({"question"})
    year = re.search(r"(?<!\d)((?:19|20)\d{2})(?!\d)", query)
    paper = re.search(r"(?i)(?:\b([AB])\s*卷|卷\s*([AB])\b)", query)
    question = re.search(r"第\s*(\d+)\s*题", query)
    constrained = bool(year or paper or question)

    def matches_constraints(source: RetrievedSource) -> bool:
        if year and year.group(1) not in source.source_title:
            return False
        if paper:
            wanted = (paper.group(1) or paper.group(2)).upper()
            match = re.search(r"(?i)(?:\b([AB])\s*卷|卷\s*([AB])\b)", source.source_title)
            if not match or (match.group(1) or match.group(2)).upper() != wanted:
                return False
        if question:
            # A locator must identify the requested question, not merely a
            # passage whose title happens to contain the same digit.
            locator = source.question_id or ""
            if not re.search(r"(?<!\d)" + re.escape(question.group(1)) + r"(?!\d)", locator):
                return False
        return True
    missing, unavailable, present = [], 0, 0
    for concept in concepts:
        if not isinstance(concept, str) or not concept or not isinstance(coverage.get(concept), dict):
            return Coverage("unknown")
        for equivalents in groups:
            found = any(source.evidence_role in equivalents and concept in matched.get(source.chunk_id, [])
                        and matches_constraints(source) for source in sources)
            exists = any(isinstance(coverage[concept].get(r), int) and coverage[concept][r] > 0 for r in equivalents)
            if found:
                present += 1
            elif exists:
                preferred = next((r for r in requested if r in equivalents and coverage[concept].get(r, 0) > 0), None)
                if preferred is None:
                    preferred = next((r for r in sorted(equivalents) if coverage[concept].get(r, 0) > 0), None)
                if preferred in ROLE_QUERY:
                    missing.append((concept, preferred))
            else:
                unavailable += 1
    # Aggregate index counts have no year/paper/question binding. They cannot
    # establish a recoverable gap for this particular exam.
    if constrained and (missing or unavailable):
        return Coverage("unknown", present=present)
    if missing:
        concept, role = missing[0]
        return Coverage("partial" if present else "retrieval_miss", f"{concept} {ROLE_QUERY[role]}", present)
    if unavailable:
        return Coverage("partial" if present else "index_missing_role", present=present)
    return Coverage("sufficient", present=present)


def guidance(status: str) -> str:
    return {
        "sufficient": "仅依据实际给出的原文引用；知识库覆盖统计不证明答案正确或完整。",
        "partial": "证据仅部分覆盖需求。明确已找到与未找到的部分；不要把回忆提纲或只有题干当成原题答案。",
        "index_missing_role": "索引未识别所需类型的证据；这不证明资料不存在。不要编造缺失的原题、答案或校内事实。",
        "retrieval_miss": "本次检索未命中所需原文，不能把推断当作引用；说明材料不足。",
        "unknown": "证据覆盖未知。不要把回忆提纲或只有题干当作完整原题和答案；没有原文时明确说明。",
    }.get(status, "") + " 校内事实须有对应资料；通用知识仅在当前知识范围允许时说明，并与引用和推断分开。"
