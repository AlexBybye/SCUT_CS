"""Small, course-scoped terminology bridge and local study passage scoring."""
from __future__ import annotations

import re
from functools import lru_cache
import unicodedata
from .bm25f import term_counts
from .study_passages import passage_ranges

# Groups describe one concept, not evidence or exact anchors. Keep this list
# deliberately bounded and inspectable; word boundaries prevent DFS in identifiers.
DATA_STRUCTURE_ALIASES = (
    ("链表", "linked list", "linked lists", "linked-list"),
    ("avl", "平衡二叉树", "avl tree"),
    ("dfs", "深度优先", "depth first", "depth-first"),
    ("快排", "快速排序", "quick sort", "quicksort", "quick-sort"),
    ("哈夫曼", "霍夫曼", "huffman", "huffmann"),
    ("拓扑排序", "topological sort", "topological ordering"),
)
ACTION_ALIASES = (
    ("手推", "每趟", "逐趟", "trace by hand", "each pass"),
    ("反转", "翻转", "reverse"),
    ("右旋", "right rotation", "rotate right"),
    ("频率", "frequency", "frequencies", "weights"),
    ("遍历次序", "遍历顺序", "traversal order", "traversal sequence"),
    ("最坏", "worst case", "worst-case"),
    ("复杂度", "complexity", "time cost"),
    ("程序实现", "编程", "写程序", "program", "implement", "write a function"),
    ("双向链表", "doubly linked list", "doubly-linked list"),
    ("代码填空", "程序填空", "code completion", "fill in the blanks"),
    ("定长编码", "fixed length code", "fixed-length code"),
)

def _normal(value: str) -> str:
    return unicodedata.normalize("NFKC", value).casefold()

def _contains(text: str, alias: str) -> bool:
    pattern = re.escape(_normal(alias)).replace(r"\ ", r"[\s-]+")
    if alias[0].isascii() and alias[0].isalnum():
        pattern = r"(?<![a-z0-9_])" + pattern + r"(?![a-z0-9_])"
    return re.search(pattern, _normal(text)) is not None

@lru_cache(maxsize=512)
def concept_groups(query: str, course_id: str) -> tuple[tuple[str, ...], ...]:
    if course_id != "data_structure":
        return ()
    return tuple(group for group in DATA_STRUCTURE_ALIASES if any(_contains(query, x) for x in group))

@lru_cache(maxsize=512)
def action_groups(query: str) -> tuple[tuple[str, ...], ...]:
    return tuple(group for group in ACTION_ALIASES if any(_contains(query, x) for x in group))

@lru_cache(maxsize=512)
def _query_terms(query: str) -> frozenset[str]:
    return frozenset(term_counts(query, max_terms=256))

def alias_query(query: str, course_id: str) -> str:
    groups = concept_groups(query, course_id)
    if not groups:
        return query
    actions = action_groups(query)
    aliases = [alias for group in (*groups, *actions) for alias in group if not _contains(query, alias)]
    return " ".join((query, *aliases))

def passage_score(query: str, text: str, course_id: str = "") -> float:
    asked = _query_terms(query)
    found = set(term_counts(text, max_terms=1800))
    coverage = len(asked & found) / max(1, len(asked))
    groups = concept_groups(query, course_id)
    concept = sum(any(_contains(text, alias) for alias in group) for group in groups) / max(1, len(groups))
    # Original words still carry weight, while alternate-language names count
    # only as conceptual relevance, never as exact anchors.
    actions = action_groups(query)
    action = sum(any(_contains(text, alias) for alias in group) for group in actions) / max(1, len(actions))
    return coverage + 1.2 * concept + (0.8 * action if concept else 0)

def best_passage(query: str, text: str, course_id: str = "") -> tuple[int, int]:
    if re.search(r"整(?:张|份|套|卷)|全卷|整篇|全文|完整(?:试卷|上下文)", query):
        return (0, len(text))
    ranges = passage_ranges(text)
    if len(ranges) < 2:
        return (0, len(text))
    scored = [(passage_score(query, text[a:b], course_id), a, b) for a, b in ranges]
    score, start, end = max(scored, key=lambda v: (v[0], -v[1]))
    runner_up = max((item[0] for item in scored if item[1:] != (start, end)), default=0)
    if score < 0.2 or score - runner_up < 0.05:
        return (0, len(text))
    return start, end


# Query planning is deterministic and only controls retrieval; it never turns
# a synonym, inferred role, or missing index entry into a cited fact.
def study_intent(query: str) -> tuple[str, tuple[str, ...], bool]:
    q = _normal(query)
    hint = bool(re.search(r"提示|思路|自测|先别.*答案|不要.*答案|不看答案|hint|quiz", q))
    if re.search(r"对比|区别|差异|比较.{1,20}(?:和|与|及|区别|差异)|compare|difference", q):
        intent, roles = "compare", ("definition", "explanation", "example")
    elif re.search(r"类似题|相似题|同类题|练习|再来一道|similar|practice", q):
        intent, roles = "similar", ("question", "example")
    elif re.search(r"复习|总结|梳理|知识体系|重点|review|overview", q):
        intent, roles = "review", ("outline", "definition", "explanation", "example")
    elif re.search(r"第\s*\d+\s*题|(?:19|20)\d{2}|真题|试卷|哪道题|历年|exam", q):
        intent, roles = "exam", ("question", "answer", "explanation") if re.search(r"答案|解答|解析|怎么做|如何做|解法|solution|answer", q) else ("question",)
    elif re.search(r"怎么做|步骤|实现|算法|复杂度|推导|how|algorithm|implement", q):
        intent, roles = "algorithm", ("explanation", "example", "code", "formula", "question")
    elif re.search(r"什么是|定义|概念|含义|原理|what is|definition", q):
        intent, roles = "concept", ("definition", "explanation", "example")
    elif re.search(r"再来|这道|这题|它|刚才|上述|follow.up", q):
        intent, roles = "followup", ("question", "explanation", "example")
    else:
        intent, roles = "general", ("question", "explanation", "definition", "example")
    # Mixed requests need both explanatory material and an actual question.
    if re.search(r"原理|概念|定义|讲解|解释|如何理解", q) and re.search(r"真题|原题|一道题|试卷|历年", q):
        intent, roles = "compare" if intent == "compare" else "concept_exam", ("definition", "explanation", "question")
    if re.search(r"只要(?:题|题目|原题)|仅(?:要|看)(?:题|题目|原题)|不要答案|不看答案", q):
        roles = ("question",)
        hint = True
    if hint:
        roles = tuple(role for role in roles if role != "answer")
    return intent, roles, hint


def indexed_candidates(query: str, index: dict, sources: dict, lexical: list[str], dense: list[str]):
    """Bounded concept and structured filters over this already authorized course."""
    intent, roles, hint = study_intent(query)
    concepts = index.get("concepts", {}) if isinstance(index, dict) else {}
    metadata = index.get("metadata", {}) if isinstance(index, dict) else {}
    concepts = concepts if isinstance(concepts, dict) else {}
    metadata = metadata if isinstance(metadata, dict) else {}
    named = []
    matched = {}
    concept_rank = []
    seen = set()
    for name, record in concepts.items():
        if not isinstance(name, str) or not isinstance(record, dict):
            continue
        aliases = record.get("aliases", [])
        aliases = aliases if isinstance(aliases, list) else []
        if not any(_contains(query, term) for term in (name, *aliases) if isinstance(term, str) and term):
            continue
        named.append(name)
        ids = record.get("chunk_ids", [])
        if isinstance(ids, list):
            for key in ids:
                if key in sources:
                    matched.setdefault(key, []).append(name)
                    if key not in seen:
                        seen.add(key)
                        concept_rank.append(key)
    # Broader and related terms are one-hop discovery only: they are not
    # counted as direct concept matches or as proof of the asked concept.
    for name in named:
        entry = concepts.get(name, {})
        for relation in ("broader", "related"):
            values = entry.get(relation, [])
            for other in values[:12] if isinstance(values, list) else ():
                linked = concepts.get(other, {})
                ids = linked.get("chunk_ids", []) if isinstance(linked, dict) else []
                for key in ids[:30] if isinstance(ids, list) else ():
                    if key in sources and key not in seen:
                        seen.add(key)
                        concept_rank.append(key)
    support = set(lexical) | set(dense) | set(concept_rank)
    constraints = []
    years = re.findall(r"(?<![0-9])(?:19|20)[0-9]{2}(?![0-9])", query)
    year_map = metadata.get("year", {})
    if years:
        year_ids = set()
        for year in years:
            value = year_map.get(year, []) if isinstance(year_map, dict) else []
            if isinstance(value, list):
                year_ids.update(value)
            year_ids.update(k for k, source in sources.items() if year in source.source_title)
        constraints.append(year_ids)
    paper = re.search(r"(?i)(?:\b([ab])\s*卷|卷\s*([ab])\b|paper\s*([ab])\b)", query)
    if paper:
        letter = next(group for group in paper.groups() if group).casefold()
        constraints.append({k for k, source in sources.items() if re.search(
            rf"(?i)(?:^|[-_\s]){letter}(?:卷|[-_\s（(]|$)|(?:卷|paper)\s*{letter}\b", source.source_title)})
    numbers = re.findall(r"第\s*(\d{1,3})\s*题|\bquestion\s*(\d{1,3})\b", query, re.I)
    if numbers:
        number = next(value for pair in numbers for value in pair if value)
        constraints.append({k for k, source in sources.items() if source.question_id and
                            re.search(rf"(?<!\d)0*{re.escape(number)}(?!\d)", source.question_id)})
    titles = {k for k, source in sources.items() if len(source.source_title) >= 4 and source.source_title.casefold() in query.casefold()}
    if titles:
        constraints.append(titles)
    # Explicit format requests filter the structured metadata channel. General
    # words such as "question" do not inject an entire category by themselves.
    role_filters = []
    if re.search(r"代码|编程|程序(?:题|实现|填空)|write a function|code", query, re.I):
        role_filters.append("code")
    if re.search(r"公式|定理|formula", query, re.I):
        role_filters.append("formula")
    if re.search(r"题目|原题|真题|试题|question", query, re.I):
        role_filters.append("question")
    role_map = metadata.get("role", {})
    kind_map = metadata.get("kind", {})
    typed = set()
    for role in role_filters:
        for mapping in (role_map, kind_map):
            values = mapping.get(role, []) if isinstance(mapping, dict) else []
            if isinstance(values, list):
                typed.update(values)
    if typed:
        constraints.append(typed)
    if constraints:
        narrowed = set.intersection(*constraints) & sources.keys()
        # A year alone is too broad to independently inject arbitrary items.
        if len(constraints) < 2 and not titles:
            narrowed &= support
        metadata_rank = sorted(narrowed, key=lambda k: (k not in support, lexical.index(k) if k in lexical else 999, k))[:50]
    else:
        metadata_rank = []
    coverage = index.get("coverage", {}) if isinstance(index, dict) else {}
    coverage = {name: coverage[name] for name in named if isinstance(coverage, dict) and isinstance(coverage.get(name), dict)}
    return {"intent": intent, "requested_roles": list(roles), "hint": hint,
            "concepts": named, "matched_concepts": matched, "coverage": coverage,
            "concept_rank": concept_rank[:50], "metadata_rank": metadata_rank}


def legacy_study_index(sources):
    """Per-course in-memory compatibility; absence is never exhaustive coverage."""
    from scut_senior_worker.structure_index import _role
    concepts = {}
    metadata = {"year": {}, "role": {}, "source_id": {}, "kind": {}}
    for source in sources:
        for heading in source.heading_path[-3:]:
            if 2 <= len(heading) <= 48:
                entry = concepts.setdefault(heading, {"aliases": [], "chunk_ids": []})
                entry["chunk_ids"].append(source.chunk_id)
        role = _role(source.text, {"source_title": source.source_title})
        for field, value in (("role", role), ("source_id", source.source_id)):
            metadata[field].setdefault(value, []).append(source.chunk_id)
        for year in set(re.findall(r"(?<![0-9])(?:19|20)[0-9]{2}(?![0-9])", source.source_title)):
            metadata["year"].setdefault(year, []).append(source.chunk_id)
        groups = DATA_STRUCTURE_ALIASES if source.course_id == "data_structure" else ()
        for group in groups:
            if any(_contains(source.text, alias) for alias in group):
                entry = concepts.setdefault(group[0], {"aliases": list(group), "chunk_ids": []})
                entry["chunk_ids"].append(source.chunk_id)
    return {"concepts": concepts, "coverage": {}, "metadata": metadata, "parents": {}}
