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
