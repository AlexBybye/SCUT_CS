from __future__ import annotations

import re
import unicodedata
from datetime import datetime, timezone
from typing import Callable, Sequence
from urllib.parse import quote, urlencode

from ..contracts import ExternalResource
from ..url_safety import contains_url_like_text

BILIBILI_SEARCH_URL = "https://search.bilibili.com/all"
MAX_KEYWORDS = 3
MAX_KEYWORD_LENGTH = 32
MAX_COURSE_TITLE_LENGTH = 40

_QUESTION_SPLIT_RE = re.compile(r"[,，。；、！？?!]+")
_QUESTION_PREFIX_RE = re.compile(
    r"^(?:请(?:帮我)?|麻烦(?:你)?|能否|可以|为什么|如何|怎么(?:样)?|什么是|"
    r"解释(?:一下)?|讲解(?:一下)?|说明(?:一下)?|我想知道)\s*"
)
_EXAMPLE_PREFIX_RE = re.compile(
    r"^(?:并且|并|再|以及)?(?:给出|举(?:一个|个)?例(?:说明)?|提供)"
    r"(?:一个|一[个种])?\s*"
)
_GENERIC_SEARCH_PART_RE = re.compile(
    r"^(?:我还有[^，,。；;]*考试|这(?:门|科)目怎么学|这科怎么学|帮我安排复习)$"
)


class BilibiliLinkDiscoveryAdapter:
    """Build one anonymous Bilibili search link from focused keywords.

    This adapter never fetches Bilibili pages or APIs. The fixed search URL is
    opened by the user, so Bilibili supplies the current results. Keywords are
    treated only as URL-encoded query text and can never select a host or path.

    The project does not maintain or read a video catalog, so concrete video
    links cannot enter answers.
    """

    def __init__(
        self,
        *,
        clock: Callable[[], datetime] | None = None,
    ):
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def discover(
        self,
        *,
        course_id: str,
        course_title: str,
        keywords: Sequence[str],
    ) -> list[ExternalResource]:
        normalized_course_id = _normalize_text(course_id, max_length=100)
        normalized_course_title = _normalize_text(
            course_title, max_length=MAX_COURSE_TITLE_LENGTH
        )
        if not normalized_course_id:
            raise ValueError("course_id must remain non-empty after normalization")
        if not normalized_course_title:
            raise ValueError("course_title must remain non-empty after normalization")

        normalized_keywords = normalize_keywords(keywords)
        if not normalized_keywords:
            return []

        search_query = " ".join(normalized_keywords)
        search_resource = ExternalResource(
            resource_id=None,
            course_id=normalized_course_id,
            platform="bilibili",
            resource_type="search",
            title=f"在哔哩哔哩搜索：{search_query}",
            url=_search_url(search_query),
            matched_topic="、".join(normalized_keywords),
            review_status="unreviewed_live_search",
            catalog_version=None,
            query_keywords=list(normalized_keywords),
            generated_at=self._clock(),
            evidence_role="supplementary_only",
        )
        return [search_resource]


def normalize_keywords(keywords: Sequence[str]) -> tuple[str, ...]:
    """Normalize, deduplicate, and cap model-provided Bilibili search terms."""

    if isinstance(keywords, str):
        values: Sequence[object] = (keywords,)
    else:
        values = keywords

    normalized: list[str] = []
    seen: set[str] = set()
    for value in values:
        if not isinstance(value, str):
            continue
        keyword = _normalize_text(value, max_length=MAX_KEYWORD_LENGTH)
        if not keyword or contains_url_like_text(value):
            continue
        dedupe_key = keyword.casefold()
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)
        normalized.append(keyword)
        if len(normalized) >= MAX_KEYWORDS:
            break
    return tuple(normalized)


# A topic is a search-ready nominal phrase, never a conversation or instruction.
_SENTENCE_MARK_RE = re.compile(r"[，。？！!?；;、\n\r]")
_CONVERSATIONAL_RE = re.compile(
    r"^(?:请|麻烦|能否|能不能|是否|什么|如何|怎么|为什么|为何|我(?:想|要|不|是|的)|"
    r"你(?:说|能|可|帮)|帮我|给我|这个|那个|它(?:是|的|和)?|刚才|上面|前面|再讲|继续)|"
    r"(?:什么意思|怎么(?:办|样|理解|做|学)|为什么|有(?:什么|没有)|能不能|可以吗|"
    r"是不是|对不对|呢|吗|吧)$",
    re.IGNORECASE,
)
_ENGLISH_QUESTION_RE = re.compile(r"^(?:what|why|how|can|could|would|please|i|you|it|this|that)\b", re.IGNORECASE)
_GENERIC_TOPIC_RE = re.compile(
    r"^(?:结论|答案|解析|原理与解释|原理解释|推导与判断规则|步骤|解答|小结|总结|示例|举例|"
    r"举一个例子|常见误区|适用边界|相关知识点|核心知识点|知识点|学习方法|复习|"
    r"一般性解释|介绍|讲解|概念|原理|原因|区别|对比|注意事项|补充说明)(?:\d+)?$",
    re.IGNORECASE,
)
_TECHNICAL_TERM_RE = re.compile(
    r"(?:[A-Z][A-Z0-9+.#-]{1,15}(?:[ ]|$)|[A-Za-z][A-Za-z0-9.+#_-]*[+#][+#]?"
    r"|[0-9]+-[0-9]+\s*[^ ]+|(?:算法|矩阵|向量|方程|函数|定理|协议|模型|结构|机制|"
    r"操作|体系|关系|网络|集合|概率|分布|编程|指针|进程|线程|死锁|编码|变换|"
    r"排序|查找|背包|秩|图论|微积分|线性相关|线性无关|数据库|缓存|信号|电路|原理|区别|含义|计算|推导|证明|应用|实例|定义)$)"
)
_ANSWER_HEADING_RE = re.compile(r"^[ \t]{0,3}#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.MULTILINE)


def normalize_search_intent(value: object) -> str:
    """Accept one bounded semantic search phrase without truncating an essay.

    This is only a safety/shape gate; semantics are produced in the existing
    answer-model completion, not by a second keyword-extraction pipeline.
    """
    if not isinstance(value, str) or _SENTENCE_MARK_RE.search(value):
        return ""
    phrase = _normalize_text(value, max_length=MAX_KEYWORD_LENGTH + 1)
    if (
        not phrase or not any(char.isalnum() for char in phrase) or len(phrase) > MAX_KEYWORD_LENGTH
        or contains_url_like_text(value)
        or "@" in phrase or "<" in phrase or ">" in phrase
        or re.search(r"(?<!\d)\d{7,}(?!\d)", phrase)
        or _CONVERSATIONAL_RE.search(phrase)
        or _ENGLISH_QUESTION_RE.search(phrase)
        or _GENERIC_TOPIC_RE.fullmatch(phrase)
    ):
        return ""
    return phrase


def compact_user_topic(value: str) -> str:
    """Retain a clearly standalone technical term, not a shortened sentence.

    Failure is intentionally conservative: no splitting, phrase construction,
    pronoun inference, or truncation of typed input takes place here.
    """
    phrase = normalize_search_intent(value)
    if len(phrase) > 20 or not _TECHNICAL_TERM_RE.search(phrase):
        return ""
    return phrase


def model_answer_topics(markdown: str) -> tuple[str, ...]:
    """Return explicit model headings only as a last semantic fallback."""
    topics: list[str] = []
    for heading in _ANSWER_HEADING_RE.findall(markdown):
        heading = re.sub(r"^\d+[.)、．]\s*", "", heading).strip("* ")
        topic = normalize_search_intent(heading)
        if topic and topic not in topics:
            topics.append(topic)
    return tuple(topics)


def derive_question_keywords(question: str) -> tuple[str, ...]:
    """Legacy keyword-combination helper retained only for historical tests.

    Production Bilibili discovery no longer calls this helper because removing
    conversational words is not semantic intent extraction.
    """

    normalized = _normalize_text(question, max_length=MAX_KEYWORD_LENGTH * 8)
    if not normalized or contains_url_like_text(normalized):
        return ()

    parts: list[str] = []
    for raw_part in _QUESTION_SPLIT_RE.split(normalized):
        part = raw_part
        while True:
            stripped = _QUESTION_PREFIX_RE.sub("", part)
            if stripped == part:
                break
            part = stripped
        part = _EXAMPLE_PREFIX_RE.sub("", part)
        part = re.sub(r"^(?:比如|例如|譬如)\s*", "", part)
        part = re.sub(r"(?:之类的)?考纲$", "", part).strip()
        part = part.strip()
        if (
            not part
            or _GENERIC_SEARCH_PART_RE.fullmatch(part)
            or contains_url_like_text(part)
        ):
            continue
        separator = " " if parts else ""
        if len(" ".join(parts)) + len(separator) + len(part) > MAX_KEYWORD_LENGTH:
            if not parts:
                parts.append(part[:MAX_KEYWORD_LENGTH].strip())
            break
        parts.append(part)

    return normalize_keywords((" ".join(parts),)) if parts else ()


def _normalize_text(value: str, *, max_length: int) -> str:
    normalized = unicodedata.normalize("NFKC", value)
    without_controls = "".join(
        " " if unicodedata.category(character).startswith("C") else character
        for character in normalized
    )
    collapsed = " ".join(without_controls.split())
    return collapsed[:max_length].strip()


def _search_url(query: str) -> str:
    encoded_query = urlencode({"keyword": query}, quote_via=quote, safe="")
    return f"{BILIBILI_SEARCH_URL}?{encoded_query}"
