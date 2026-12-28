"""Retrieval orchestration for one workflow execution.

This module owns only the request-local retrieval sequence: primary search,
bounded recovery searches, corpus-version consistency and source authorization.
It accepts narrow callbacks for the lifecycle decisions and trace sink so it
does not depend on the service facade or model-generation code.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
import re
from time import perf_counter

from ..action_registry import ACTION_REGISTRY
from ..config import Settings
from ..contracts import TraceEvent, TraceEventStatus, WorkflowRunRequest
from ..ports import fingerprint, ConversationTurn, RetrievedSource, RetrievalBatch, RetrievalGateway, WorkflowRepository
from .errors import ContractConflict
from .selection import StudyPlanner
from ..thesis.evidence import Plan
from .evidence_budget import assess, guidance
from .evidence_selection import allowed_content, choose_evidence, locator_matches


TraceSink = Callable[..., TraceEvent]
Decision = Callable[..., str]
ActionRecorder = Callable[[str], None]
ObservationRecorder = Callable[[], None]
OptionalWorkAllowed = Callable[[], bool]


@dataclass(frozen=True, slots=True)
class RetrievalOutcome:
    sources: tuple[RetrievedSource, ...]
    corpus_version: str
    course_pack_version: str | None
    generation_decision_ready: bool
    coverage_guidance: str = ""
    diagnostics: dict = field(default_factory=dict)
    coverage_query: str = ""


@dataclass(slots=True)
class RetrievalCoordinator:
    """Execute retrieval without exposing candidates outside authorized scope."""

    settings: Settings
    retrieval: RetrievalGateway
    repository: WorkflowRepository
    trace: TraceSink

    def retrieve(
        self,
        *,
        user_id: str,
        request: WorkflowRunRequest,
        course_ids: list[str],
        course_display_name: str,
        retrieval_query: str,
        history: tuple[ConversationTurn, ...],
        has_exam_plan: bool,
        use_user_key: bool,
        initial_corpus_version: str,
        initial_course_pack_version: str | None,
        decide: Decision,
        record_action: ActionRecorder,
        record_observation: ObservationRecorder,
        optional_work_allowed: OptionalWorkAllowed,
        model_query: bool = False,
        exam_topic: str = "",
        plan: Plan | None = None,
        selection: StudyPlanner | None = None,
    ) -> RetrievalOutcome:
        """Return only course-authorized, version-bound evidence sources."""

        if model_query:
            self.trace(node="local_corpus_retrieval", status=TraceEventStatus.SKIPPED,
                       result={"reason_code": "direct"})
            return RetrievalOutcome((), "not-requested", None, False,
                                    "仅回答模型身份问题。未知的模型信息请明确说明，不引用课程资料。")
        corpus_version = initial_corpus_version
        course_pack_version = initial_course_pack_version
        generation_decision_ready = False
        augmentation_used = False
        coverage_stop = "no_retry_needed"
        started = perf_counter()
        targeted = plan is not None and plan.action in {"reuse", "supplement"}
        study = selection.choice if selection else None
        semantic = self.settings.semantic_retrieval
        evidence = selection.evidence_request() if selection and semantic else None
        if study and study.route in {"direct", "clarify"}:
            selection.executed = study.route
            if study.clarify:
                record_action("ask_clarification")
            self.trace(node="local_corpus_retrieval", status=TraceEventStatus.SKIPPED,
                       result={"reason_code": study.route})
            return RetrievalOutcome((), "not-requested", None, study.route == "direct")
        def search_current():
            if evidence is not None:
                return self.retrieval.search(course_ids, retrieval_query,
                                             original=request.workflow_payload.question, evidence=evidence)
            if study and not exam_topic:
                return self.retrieval.search(course_ids, retrieval_query,
                                             original=request.workflow_payload.question.strip()[:1200])
            return self.retrieval.search(course_ids, retrieval_query)

        if selection:
            selection.executed = "search"
        if selection and selection.reference:
            if targeted or len(course_ids) != 1 or self.settings.thesis_arm is not None:
                raise ContractConflict("invalid evidence scope")
            ref = selection.reference
            batch = self.retrieval.reopen(course_ids[0], ref.corpus_version, ref.pack_version,
                                          list(ref.reference_keys))
            record_action("reopen_evidence")
            record_observation()
            self.trace(node="study_reopen", result={"hit_count": len(batch.sources) if batch else 0})
            if batch:
                _assert_authorized_sources(list(batch.sources), course_ids)
                if (batch.corpus_version != ref.corpus_version or batch.course_pack_version != ref.pack_version
                        or tuple(fingerprint(batch, s) for s in batch.sources) != ref.reference_keys):
                    raise ContractConflict("reopened evidence mismatch")
            if batch and study.route == "revisit":
                retrieval_batch = batch
                selection.executed = "revisit"
            else:
                decide("retrieve", "retrieve")
                fresh = search_current()
                record_action("retrieve")
                retrieval_batch = fresh
                if batch:
                    extra = self._resolve_rewrite_batch(
                        fresh, corpus_version=batch.corpus_version, course_pack_version=batch.course_pack_version)
                    _assert_authorized_sources(extra, course_ids)
                    combined = dedupe_sources([*batch.sources[:4], *extra, *batch.sources[4:]])[:8]
                    if evidence is not None:
                        combined = choose_evidence(combined, limit=self.retrieval.limit, request=evidence)
                    retrieval_batch = RetrievalBatch(tuple(combined), batch.corpus_version, batch.course_pack_version,
                                                     fresh.diagnostics if semantic else {})
                    selection.executed = "extend"
        elif targeted:
            if self.settings.thesis_arm != "A3" or len(course_ids) != 1 or not plan.batch:
                raise ContractConflict("invalid evidence plan")
            _assert_authorized_sources(list(plan.batch.sources), course_ids)
            retrieval_batch = plan.batch
            if retrieval_batch.sources:
                # The assessment may have waited on a provider. Recheck the
                # active pack before passing any previous text to generation.
                verified = self.retrieval.reopen(
                    course_ids[0], retrieval_batch.corpus_version, retrieval_batch.course_pack_version,
                    [fingerprint(retrieval_batch, src) for src in retrieval_batch.sources],
                )
                if verified != retrieval_batch:
                    raise ContractConflict("reuse evidence changed during assessment")
            if plan.action == "supplement":
                fresh = self.retrieval.search(course_ids, plan.query)
                record_action("retrieve_with_query_rewrite")
                extra = self._resolve_rewrite_batch(
                    fresh, corpus_version=plan.batch.corpus_version,
                    course_pack_version=plan.batch.course_pack_version,
                )
                _assert_authorized_sources(extra, course_ids)
                # Preserve both sides of the support relation under the eight-source cap.
                merged = dedupe_sources([*plan.batch.sources, *extra])[:8]
                retrieval_batch = RetrievalBatch(tuple(merged), fresh.corpus_version, fresh.course_pack_version)
                self.trace(node="a3_supplement_result", result={
                    "hit_count": len(extra), "accepted_count": len(merged)-len(plan.batch.sources),
                })
            elif not retrieval_batch.sources:
                raise ContractConflict("empty evidence reuse")
        else:
            retrieval_batch = search_current()
            record_action("retrieve")
        sources, corpus_version, course_pack_version = self._resolve_batch(
            retrieval_batch,
            corpus_version=corpus_version,
            course_pack_version=course_pack_version,
        )
        diagnostic = retrieval_batch.diagnostics if isinstance(retrieval_batch, RetrievalBatch) else {}
        original_question = (request.workflow_payload.question or "").strip()[:1200]
        coverage_query = (original_question + " " + retrieval_query).strip()
        if exam_topic:
            diagnostic = {**diagnostic, "exam_topic": exam_topic}
        coverage = assess(diagnostic, sources, coverage_query)
        eligible_study = not semantic and (not study or study.route == "search")
        if semantic:
            for row in diagnostic.get("reranking", ()):
                self.trace(node="evidence_reranking", result={"reason_code": row["status"],
                           "candidate_count": row["candidate_count"], "accepted_count": row["selected_count"]})
        if (
            not targeted
            and not exam_topic
            and not re.match(r"^(?:换个问题|换个话题|换一道|另问|转到)", retrieval_query.strip())
            and eligible_study
            and (coverage.status == "unknown" or bool(coverage.supplement))
            and (self.settings.agent_decision_mode in {"rule", "shadow"}
                 or self.settings.agent_decision_mode == "model")
            and (not sources or is_followup_reference_query(retrieval_query))
            and history
            and not has_exam_plan
            and self.settings.retrieval_mode == "local_corpus"
        ):
            context_query = compose_context_carry_query(retrieval_query, history)
            if context_query:
                if not optional_work_allowed():
                    coverage_stop = "budget_or_cancelled"
                    self.trace(
                        node="retrieval_context_carry",
                        status=TraceEventStatus.SKIPPED,
                        result={
                            "hit_count": 0,
                            "candidate_count": 0,
                            "reason_code": "runtime_soft_limit",
                        },
                    )
                else:
                    augmentation_used = True
                    coverage_stop = "context_retry"
                    retry_started = perf_counter()
                    record_action("retrieve_with_query_rewrite")
                    try:
                        context_batch = self.retrieval.search(course_ids, context_query)
                        context_sources = self._resolve_rewrite_batch(
                            context_batch,
                            corpus_version=corpus_version,
                            course_pack_version=course_pack_version,
                        )
                        _assert_authorized_sources(context_sources, course_ids)
                    except Exception:
                        # With legal primary evidence, historical anchoring is
                        # optional: retain the first version-bound batch rather
                        # than making a short follow-up fail wholesale.
                        if not sources:
                            raise
                        self.trace(
                            node="retrieval_context_carry",
                            status=TraceEventStatus.FAILED,
                            duration_ms=_elapsed_ms(retry_started),
                            result={
                                "candidate_count": len(sources),
                                "failure_code": "retrieval_augmentation_failed",
                            },
                        )
                    else:
                        # Avoid burying the contextual match behind five ambiguous hits.
                        sources = dedupe_sources([*context_sources[:2], *sources, *context_sources[2:]])[:8]
                        if isinstance(context_batch, RetrievalBatch) and diagnostic.get("indexed"):
                            diagnostic = _merge_diagnostics(diagnostic, context_batch.diagnostics)
                            coverage = assess(diagnostic, sources, coverage_query)
                        self.trace(
                            node="retrieval_context_carry",
                            result={
                                "hit_count": len(context_sources),
                                "candidate_count": len(sources),
                            },
                            duration_ms=_elapsed_ms(retry_started),
                        )

        supplement_query = compose_coverage_query(retrieval_query, original_question, coverage.supplement)
        if exam_topic and coverage.supplement:
            from ..exam_search import exam_query
            supplement_query = exam_query(original_question, exam_topic, retry=True, answer=bool(coverage.present))
        if (not targeted and eligible_study and not augmentation_used and supplement_query
                and self.settings.retrieval_mode == "local_corpus"
                and ACTION_REGISTRY.admits(request.workflow_type.value, "retrieve_with_query_rewrite", "post_retrieval")
                and optional_work_allowed()):
            augmentation_used = True
            coverage_stop = "coverage_retry"
            decide("retrieve_with_query_rewrite", "retrieve_with_query_rewrite")
            record_action("retrieve_with_query_rewrite")
            try:
                supplement = self.retrieval.search(course_ids, supplement_query)
                extra = self._resolve_rewrite_batch(supplement, corpus_version=corpus_version,
                                                    course_pack_version=course_pack_version)
                _assert_authorized_sources(extra, course_ids)
                merged_diagnostic = _merge_diagnostics(diagnostic, supplement.diagnostics if isinstance(supplement, RetrievalBatch) else {})
                combined, after = list(sources), coverage
                accepted = 0
                if exam_topic:
                    # Evaluate stems before their linked solutions, even if the
                    # answer ranked first. Preserve the gateway's original cap.
                    extra = sorted(extra, key=lambda s: s.evidence_role == "answer")
                for candidate in extra:
                    if any(s.chunk_id == candidate.chunk_id for s in combined):
                        continue
                    cap = getattr(self.retrieval, "limit", 5) if exam_topic else 8
                    if len(combined) < cap:
                        proposals = [[*combined, candidate]]
                    elif exam_topic:
                        proposals = [combined[:i] + [candidate] + combined[i+1:]
                                     for i in reversed(range(len(combined)))]
                    else:
                        break
                    for proposed in proposals:
                        evaluation = assess(merged_diagnostic, proposed, coverage_query)
                        if evaluation.present > after.present:
                            combined, after = proposed, evaluation
                            accepted += 1
                            break
                if accepted:
                    sources, coverage, diagnostic = combined, after, merged_diagnostic
                self.trace(node="evidence_coverage_retry", result={"reason_code": "coverage_gain" if accepted else "no_coverage_gain",
                           "candidate_count": len(extra), "accepted_count": accepted})
            except Exception:
                if not sources:
                    raise
                self.trace(node="evidence_coverage_retry", status=TraceEventStatus.FAILED,
                           result={"reason_code": "retrieval_augmentation_failed", "candidate_count": 0, "accepted_count": 0})
        elif coverage.supplement and not augmentation_used:
            if targeted or not eligible_study:
                coverage_stop = "existing_plan"
            elif not supplement_query:
                coverage_stop = "duplicate_query"
            else:
                coverage_stop = "budget_or_cancelled"

        private_search = getattr(self.repository, "list_private_knowledge_sources", None)
        if self.settings.thesis_arm is None and callable(private_search) and not (selection and selection.executed == "revisit"):
            private_sources = private_search(user_id=user_id, course_ids=course_ids)
            if evidence is None or not evidence.hide_answers:
                sources.extend(_select_relevant_private_sources(retrieval_query, private_sources))
        _assert_authorized_sources(sources, course_ids)
        sources = dedupe_sources(sources)[:8]
        if semantic and evidence is None:
            sources = sources[:self.retrieval.limit]
        if evidence is not None:
            eligible = [s for s in sources if allowed_content(s, evidence)
                        and locator_matches(original_question, s)
                        and (not evidence.past_exam or not s.chunk_id.startswith("private:"))]
            sources = choose_evidence(eligible, limit=self.retrieval.limit, request=evidence)
        record_observation()

        if (
            self.settings.agent_decision_mode in {"shadow", "deterministic"}
            and not augmentation_used
            and not targeted and eligible_study and coverage.status == "unknown"
            and ACTION_REGISTRY.admits(request.workflow_type.value, "retrieve_with_query_rewrite", "post_retrieval")
        ):
            if optional_work_allowed():
                phase = "post_retrieval"
                next_action = decide(
                    phase,
                    "generate_answer",
                    sources=sources,
                    allow_model=True,
                    accepted_actions=frozenset(ACTION_REGISTRY.allowed_actions(
                        request.workflow_type.value, phase
                    )),
                )
                generation_decision_ready = next_action == "generate_answer"
                if next_action == "retrieve_with_query_rewrite":
                    augmentation_used = True
                    coverage_stop = "legacy_retry"
                    rewritten_query = compose_agent_rewrite_query(retrieval_query, history, course_display_name)
                    rewrite_started = perf_counter()
                    record_action("retrieve_with_query_rewrite")
                    try:
                        rewritten_batch = self.retrieval.search(course_ids, rewritten_query)
                        rewritten_sources = self._resolve_rewrite_batch(
                            rewritten_batch,
                            corpus_version=corpus_version,
                            course_pack_version=course_pack_version,
                        )
                        _assert_authorized_sources(rewritten_sources, course_ids)
                    except Exception:
                        # A second search is an enhancement only when the
                        # first search already produced authorized evidence.
                        # Retain that ledger on timeout, provider failure, or
                        # corpus-version drift; never combine uncertain new
                        # candidates with the first version-bound batch.
                        if not sources:
                            raise
                        self.trace(
                            node="agent_query_rewrite",
                            status=TraceEventStatus.FAILED,
                            duration_ms=_elapsed_ms(rewrite_started),
                            result={
                                "candidate_count": len(sources),
                                "failure_code": "retrieval_augmentation_failed",
                            },
                        )
                    else:
                        sources = dedupe_sources([*sources, *rewritten_sources])[:8]
                        record_observation()
                        self.trace(
                            node="agent_query_rewrite",
                            duration_ms=_elapsed_ms(rewrite_started),
                            result={
                                "hit_count": len(rewritten_sources),
                                "candidate_count": len(sources),
                            },
                        )
            else:
                self.trace(
                    node="agent_query_rewrite",
                    status=TraceEventStatus.SKIPPED,
                    result={
                        "candidate_count": len(sources),
                        "reason_code": "runtime_soft_limit",
                    },
                )

        if exam_topic:
            self.trace(node="retrieval_exam_focus", result={"reason_code": "topic_anchored"})
        if semantic:
            coverage_stop = "model_assessment_pending"
        if self.settings.thesis_arm is None and coverage_stop == "no_retry_needed" and coverage.status != "sufficient":
            coverage_stop = "no_targeted_query" if not augmentation_used else "agent_rewrite"
        self.trace(node="evidence_coverage", result={"reason_code": "coverage_" + coverage.status,
                   "candidate_count": len(sources), "accepted_count": coverage.present})
        self.trace(node="evidence_coverage_stop", result={"reason_code": coverage_stop,
                   "candidate_count": len(sources), "accepted_count": int(augmentation_used)})
        self._append_retrieval_trace(
            sources=sources, started=started,
            node="study_reused_sources" if selection and selection.executed == "revisit"
            else "local_corpus_retrieval",
        )
        return RetrievalOutcome(
            sources=tuple(sources),
            corpus_version=corpus_version,
            course_pack_version=course_pack_version,
            generation_decision_ready=generation_decision_ready,
            coverage_guidance=("" if semantic else guidance(coverage.status)) + (
                "区分自拟题、同类真题和完全相同的原题。仅凭标题或知识点清单不能认定考过。"
                "按试卷原文核实年份和卷别，公式残缺时不要补写；相似题型不能证明指定解法是唯一考点。"
                if exam_topic else ""
            ),
            diagnostics=diagnostic, coverage_query=coverage_query,
        )

    def retry_with_model_query(
        self, *, course_ids, original, query, outcome, evidence,
    ) -> list[RetrievedSource]:
        batch = self.retrieval.search(course_ids, query, original=original, evidence=evidence)
        extra = self._resolve_rewrite_batch(batch, corpus_version=outcome.corpus_version,
                                            course_pack_version=outcome.course_pack_version)
        _assert_authorized_sources(extra, course_ids)
        for row in batch.diagnostics.get("reranking", ()):
            self.trace(node="evidence_reranking", result={"reason_code": row["status"],
                       "candidate_count": row["candidate_count"], "accepted_count": row["selected_count"]})
        previous = {source.chunk_id for source in outcome.sources}
        if not any(source.chunk_id not in previous for source in extra):
            return list(outcome.sources)
        return choose_evidence(dedupe_sources(extra + list(outcome.sources)),
                               limit=self.retrieval.limit, request=evidence)

    def _resolve_batch(
        self,
        retrieval_batch: RetrievalBatch | list[RetrievedSource],
        *,
        corpus_version: str,
        course_pack_version: str | None,
    ) -> tuple[list[RetrievedSource], str, str | None]:
        if not isinstance(retrieval_batch, RetrievalBatch):
            if self.settings.retrieval_mode == "local_corpus":
                raise ContractConflict(
                    "local corpus retrieval returned an unversioned candidate set"
                )
            return list(retrieval_batch), corpus_version, course_pack_version
        resolved_corpus_version = retrieval_batch.corpus_version
        resolved_course_pack_version = retrieval_batch.course_pack_version
        _validate_version_binding(
            resolved_corpus_version,
            resolved_course_pack_version,
            require_course_pack=self.settings.retrieval_mode == "local_corpus",
        )
        return (
            list(retrieval_batch.sources),
            resolved_corpus_version,
            resolved_course_pack_version,
        )

    def _resolve_rewrite_batch(
        self,
        retrieval_batch: RetrievalBatch | list[RetrievedSource],
        *,
        corpus_version: str,
        course_pack_version: str | None,
    ) -> list[RetrievedSource]:
        if isinstance(retrieval_batch, RetrievalBatch):
            if (
                retrieval_batch.corpus_version != corpus_version
                or retrieval_batch.course_pack_version != course_pack_version
            ):
                raise ContractConflict("query rewrite retrieval changed corpus version")
            return list(retrieval_batch.sources)
        if self.settings.retrieval_mode == "local_corpus":
            raise ContractConflict(
                "local corpus query rewrite returned an unversioned candidate set"
            )
        return list(retrieval_batch)

    def _append_retrieval_trace(
        self, *, sources: list[RetrievedSource], started: float, node: str = "local_corpus_retrieval"
    ) -> None:
        retrieval_node = node
        self.trace(
            node=retrieval_node,
            duration_ms=_elapsed_ms(started),
            result={
                "hit_count": len(sources),
                "candidate_order": [f"S{index}" for index in range(1, len(sources) + 1)],
                "sources": [
                    {
                        "course_id": source.course_id,
                        "title": "私人资料" if self.settings.semantic_retrieval
                        and source.chunk_id.startswith("private:") else source.source_title,
                        "locator": source.locator_start,
                    }
                    for source in sources
                ],
            },
        )
        self.trace(
            node="source_authorization_guard",
            result={"candidate_count": len(sources), "accepted_count": len(sources)},
        )
        self.trace(
            node="cache_policy",
            status=TraceEventStatus.SKIPPED,
            result={"cache_hit": False, "reason_code": "runtime_cache_not_configured"},
        )


def _merge_diagnostics(base: dict, extra: dict) -> dict:
    merged = dict(base)
    matches = {key: list(value) for key, value in base.get("matched_concepts", {}).items()}
    for key, values in extra.get("matched_concepts", {}).items():
        matches[key] = list(dict.fromkeys([*matches.get(key, []), *values]))
    merged["matched_concepts"] = matches
    return merged


def compose_coverage_query(base: str, original: str, supplement: str) -> str:
    if not supplement:
        return ""
    concept, _, role = supplement.rpartition(" ")
    # If the original search already asked for this same type and concept,
    # repeating it with synonyms has no justified expected gain.
    role_terms = {"题目": r"真题|原题|试题|题目|试卷", "答案解析": r"答案|解答|解析",
                  "解释解析": r"解释|讲解|解析", "定义": r"定义|概念",
                  "例题": r"例题|示例", "代码": r"代码|实现|code",
                  "公式": r"公式|推导|formula", "提纲": r"提纲|复习|总结"}
    if concept and concept.casefold() in base.casefold() and re.search(role_terms.get(role, re.escape(role)), base, re.I):
        return ""
    # Keep the student's exact year, paper, question number and hint limits.
    constraints = " ".join(re.findall(r"(?:19|20)\d{2}|第\s*\d+\s*题|(?i:\b[AB]\s*卷|卷\s*[AB]\b)|只要题目|不要答案|不看答案|只给提示", original))
    return " ".join(part for part in (original[:800], constraints, base[:150], supplement[:200]) if part)[:1200]


def _validate_version_binding(
    corpus_version: object,
    course_pack_version: object,
    *,
    require_course_pack: bool,
) -> None:
    if (
        not isinstance(corpus_version, str)
        or not corpus_version.strip()
        or (
            course_pack_version is not None
            and (
                not isinstance(course_pack_version, str)
                or not course_pack_version.strip()
            )
        )
    ):
        raise ContractConflict("retrieval returned an invalid corpus version binding")
    if require_course_pack and course_pack_version is None:
        raise ContractConflict("local corpus retrieval returned no course pack version")


def _assert_authorized_sources(
    sources: list[RetrievedSource], course_ids: list[str]
) -> None:
    if any(source.course_id not in course_ids for source in sources):
        raise ContractConflict(
            "source authorization guard rejected a source outside the selected courses"
        )


def dedupe_sources(sources: list[RetrievedSource]) -> list[RetrievedSource]:
    """Keep the first occurrence of each chunk in the evidence ledger."""

    seen: set[str] = set()
    unique: list[RetrievedSource] = []
    for source in sources:
        chunk_id = getattr(source, "chunk_id", None)
        if not isinstance(chunk_id, str) or not chunk_id:
            unique.append(source)
            continue
        if chunk_id in seen:
            continue
        seen.add(chunk_id)
        unique.append(source)
    return unique


def _select_relevant_private_sources(
    query: str, sources: list[RetrievedSource], *, limit: int = 3
) -> list[RetrievedSource]:
    """Keep private notes within the shared evidence budget by lexical overlap.

    Private notes remain user-owned, non-authoritative evidence.  This small
    deterministic filter is intentionally separate from the course-corpus
    ranker and never indexes conversation history or other users' material.
    """

    query_pairs = _meaningful_pairs(query)
    if not query_pairs:
        return []
    scored: list[tuple[int, int, RetrievedSource]] = []
    for index, source in enumerate(sources):
        source_pairs = _meaningful_pairs(f"{source.source_title} {source.text}")
        overlap = len(query_pairs & source_pairs)
        if overlap:
            scored.append((overlap, -index, source))
    scored.sort(reverse=True, key=lambda item: (item[0], item[1]))
    return [source for _, _, source in scored[:limit]]


def _meaningful_pairs(text: str) -> set[str]:
    compact = re.sub(r"\s+", "", text.casefold())
    return {
        compact[index : index + 2]
        for index in range(len(compact) - 1)
        if compact[index : index + 2].strip()
    }


_CONTEXT_CARRY_QUERY_CHARS = 1_200
_CONTEXT_CARRY_USER_TURNS = 2
_FOLLOWUP_REFERENCE_RE = re.compile(
    r"(?:这道题|上一题|上题|这一步|上一步|第二步|第[一二三四五六七八九十0-9]+步|"
    r"这个条件|上述条件|继续讲|重新讲|接着讲|第二种情况|^(?:那它|它的|那这|改成|换句话|再举|刚才|前面))"
)


def is_followup_reference_query(query: str) -> bool:
    """Identify explicit references that benefit from the prior question anchor."""

    return bool(_FOLLOWUP_REFERENCE_RE.search(query))


def compose_context_carry_query(
    current_query: str, history: tuple[ConversationTurn, ...]
) -> str:
    """Retain the current question first and append the two latest user turns."""

    prior = [
        turn.content[:400]
        for turn in reversed(history)
        if turn.role == "user" and turn.content.strip()
    ][:_CONTEXT_CARRY_USER_TURNS]
    if not prior:
        return ""
    # Preserve the current question even when the history is long.
    context = " ".join(reversed(prior))
    return (current_query + " " + context)[:_CONTEXT_CARRY_QUERY_CHARS].strip()


def compose_agent_rewrite_query(
    current_query: str,
    history: tuple[ConversationTurn, ...],
    course_title: str,
) -> str:
    """Build the bounded query executed when the model selects rewrite."""

    base = compose_context_carry_query(current_query, history) or current_query
    return f"{base} {course_title}"[:_CONTEXT_CARRY_QUERY_CHARS].strip()


def _elapsed_ms(started: float) -> int:
    return max(int((perf_counter() - started) * 1000), 0)
