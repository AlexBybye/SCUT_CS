"""Select whole, verifiable evidence from a request-local ranking."""

from dataclasses import dataclass
import re

from ..ports import RetrievedSource

_YEAR = re.compile(r"(?<!\d)(?:19|20)\d{2}(?!\d)")
_PAPER = re.compile(r"(?i)(?<![a-zA-Z])([AB])\s*卷|卷\s*([AB])(?![a-zA-Z])|paper\s*([AB])\b")
_NUMBER = re.compile(r"第\s*(\d{1,3})\s*题")
_PAPER_TITLE = re.compile(r"(?i)(?:19|20)\d{2}.{0,45}?(?:试卷|考试|期末|真题|(?<![a-z])[AB](?![a-z]))")
_ANSWER_HEADING = re.compile(r"(?im)^[ \t]*(?:[#>*]+\s*)*(?:参考答案|答案|解答|解析|解|solution|answer)(?:\*\*)?[ \t]*[:：]")


@dataclass(frozen=True, slots=True)
class EvidenceRequest:
    roles: tuple[str, ...] = ()
    past_exam: bool = False
    hide_answers: bool = False
    review_overview: bool = False


def has_locator(text: str) -> bool:
    return bool(_YEAR.search(text) and (_PAPER.search(text) or _NUMBER.search(text)))


def locator_matches(text: str, source: RetrievedSource) -> bool:
    years = set(_YEAR.findall(text))
    papers = {next(p for p in match if p).upper() for match in _PAPER.findall(text)}
    numbers = {int(number) for number in _NUMBER.findall(text)}
    title = source.source_title
    if years and years.isdisjoint(_YEAR.findall(title)):
        return False
    if papers and not any(re.search(r"(?i)(?<![a-z])" + p + r"(?![a-z])", title) for p in papers):
        return False
    locator = source.question_id or ""
    return not numbers or any(
        re.search(rf"(?<!\d)0*{n}(?!\d)", locator) for n in numbers
    )


def past_paper(source: RetrievedSource) -> bool:
    return bool(_PAPER_TITLE.search(source.source_title)
                and not re.search(r"回忆|提纲|知识点|模拟|自测|练习", source.source_title))


def answer_link(stem: RetrievedSource, answer: RetrievedSource) -> bool:
    return bool(
        stem.course_id == answer.course_id and stem.evidence_role == "question"
        and answer.evidence_role == "answer"
        and stem.chunk_id in answer.evidence_ids and answer.chunk_id in stem.evidence_ids
        and (
            (stem.source_id == answer.source_id and stem.parent_id and stem.parent_id == answer.parent_id
             and stem.question_id == answer.question_id)
            or (stem.source_id != answer.source_id and stem.question_id
                and answer.question_id == stem.question_id
                and set(_YEAR.findall(stem.source_title)) & set(_YEAR.findall(answer.source_title)))
        )
    )


def hide_requested_answers(text: str) -> bool:
    return bool(re.search(r"只给.{0,6}提示|仅.{0,4}提示|(?:不要|别|不看|不告诉).{0,4}答案|只(?:给|要|出)题", text))


def citations_match_locators(markdown: str, indexed: dict[str, RetrievedSource]) -> bool:
    """Check explicit paper references next to citations in the same sentence."""
    for sentence in re.split(r"[。！？；\n]+", markdown):
        keys = re.findall(r"\[(S[1-9]\d*)\]", sentence)
        if not keys or not has_locator(sentence):
            continue
        if not any(key in indexed and locator_matches(sentence, indexed[key]) for key in keys):
            return False
    return True


def allowed_content(source: RetrievedSource, request: EvidenceRequest) -> bool:
    if not request.hide_answers:
        return True
    return source.evidence_role not in {"answer", "explanation"} and not _ANSWER_HEADING.search(source.text)


def role_match(source: RetrievedSource, role: str, request: EvidenceRequest) -> bool:
    if "\ufffd" in source.text or re.search(r"\(cid:\d+\)", source.text):
        return False
    if role == "question" and _ANSWER_HEADING.match(source.text):
        return False
    if source.evidence_role != role:
        return False
    return not (request.past_exam and role == "question") or past_paper(source)


def supports_requirements(sources: list[RetrievedSource], request: EvidenceRequest, original: str) -> bool:
    candidates = [s for s in sources if locator_matches(original, s) and allowed_content(s, request)]
    if request.past_exam and not any(role_match(s, "question", request) for s in candidates):
        return False
    if not candidates:
        return False
    if not all(any(role_match(s, role, request) for s in candidates) for role in request.roles):
        return False
    if {"question", "answer"} <= set(request.roles):
        return any(role_match(stem, "question", request) and role_match(answer, "answer", request)
                   and answer_link(stem, answer) for stem in candidates for answer in candidates)
    return True


def choose_evidence(
    candidates: list[RetrievedSource],
    *,
    limit: int,
    request: EvidenceRequest = EvidenceRequest(),
    authorized: dict[str, RetrievedSource] | None = None,
) -> list[RetrievedSource]:
    """Balance rank, missing evidence roles and duplicate passages."""
    left = [s for s in candidates if allowed_content(s, request)]
    rank = {s.chunk_id: i for i, s in enumerate(left)}
    result: list[RetrievedSource] = []
    seen_text: set[str] = set()
    counts: dict[str, int] = {}
    missing = set(request.roles)
    if request.past_exam:
        missing.add("question")

    def add(source: RetrievedSource, normalized: str) -> None:
        result.append(source)
        seen_text.add(normalized)
        counts[source.source_id] = counts.get(source.source_id, 0) + 1
        missing.difference_update([role for role in missing if role_match(source, role, request)])

    while left and len(result) < limit:
        best = min(left, key=lambda s: (
            # Broad exam reviews need varied authorized examples, not five fragments
            # of one paper. Prefer new sources after required evidence roles.
            (not any(role_match(s, role, request) for role in missing),
             not role_match(s, "question", request), bool(counts.get(s.source_id)))
            if request.review_overview else (False, False, False),
            rank[s.chunk_id] + min(6, 3 * counts.get(s.source_id, 0))
            - 4 * any(role_match(s, role, request) for role in missing)
        ))
        left.remove(best)
        normalized = " ".join(best.text.casefold().split())
        if not normalized or normalized in seen_text or any(s.chunk_id == best.chunk_id for s in result):
            continue
        add(best, normalized)
        if authorized is None or len(result) >= limit or not role_match(best, "question", request):
            continue
        for key in best.evidence_ids:
            linked = authorized.get(key)
            if linked is None:
                continue
            question_context = (
                linked.evidence_role == "question" and best.course_id == linked.course_id
                and best.source_id == linked.source_id and bool(best.question_id)
                and best.question_id == linked.question_id and bool(best.parent_id)
                and best.parent_id == linked.parent_id and best.chunk_id in linked.evidence_ids
            )
            requested_answer = "answer" in request.roles and not request.hide_answers and answer_link(best, linked)
            if question_context or requested_answer:
                text = " ".join(linked.text.casefold().split())
                if text and text not in seen_text:
                    add(linked, text)
                    break
    return result
