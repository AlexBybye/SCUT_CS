from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from typing import Protocol
from uuid import UUID

from .contracts import (
    AnswerBlock,
    ConversationDetail,
    ConversationSummary,
    ExternalResource,
    FeedbackRecord,
    PrivateKnowledgeDetail,
    PrivateKnowledgeRecord,
    WorkflowAttempt,
    WorkflowResult,
    WorkflowRunRequest,
    Tone,
)


class CapabilityUnavailable(RuntimeError):
    def __init__(self, capability: str, detail: str):
        super().__init__(detail)
        self.capability = capability
        self.detail = detail


@dataclass(frozen=True, slots=True)
class RetrievedSource:
    chunk_id: str
    course_id: str
    source_id: str
    source_title: str
    text: str
    locator_type: str
    locator_start: int | str | None
    locator_end: int | str | None
    question_id: str | None
    heading_path: tuple[str, ...]
    parent_id: str | None = None
    evidence_ids: tuple[str, ...] = ()
    span_start: int | None = None
    span_end: int | None = None
    evidence_kind: str = "other"
    evidence_role: str = "other"


@dataclass(frozen=True, slots=True)
class RetrievalBatch:
    """One request-local, version-bound set of validated retrieval candidates."""

    sources: tuple[RetrievedSource, ...]
    corpus_version: str
    course_pack_version: str | None = None
    diagnostics: dict = field(default_factory=dict, compare=False)


def fingerprint(batch: RetrievalBatch, source: RetrievedSource) -> str:
    identity = [batch.corpus_version, batch.course_pack_version, source.course_id,
                source.source_id, source.chunk_id, source.text]
    return hashlib.sha256(json.dumps(identity, ensure_ascii=False).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class GeneratedAnswer:
    repository_answer: str
    related_topics: tuple[str, ...] = ()
    related_questions: tuple[str, ...] = ()
    bilibili_search_keywords: tuple[str, ...] = ()
    citation_ids: tuple[str, ...] = ()
    general_supplement: str = ""
    user_material_answer: str = ""
    personalized_analysis: str = ""
    # Optional semantic Bilibili query from the existing answer completion.
    bilibili_search_intent: str = ""
    evidence_assessment: str = ""
    evidence_retry_query: str = ""


@dataclass(frozen=True, slots=True)
class ConversationTurn:
    """One prior user/assistant exchange bound to the same conversation.

    History is derived server-side from persisted attempts only; it is never
    client-controlled and never changes the current request's course, workflow
    or knowledge scope.
    """

    role: str
    content: str
    # Form answers are context for feedback only, never retrieval anchors.
    study_context: str = ""
    share_with_planner: bool = True
    reference_titles: tuple[str, ...] = ()
    reference_keys: tuple[str, ...] = ()
    corpus_version: str = ""
    pack_version: str | None = None
    run_id: str = ""
    exam_review_context: bool = False


class HumanizerGateway(Protocol):
    def humanize(
        self,
        *,
        blocks: list[AnswerBlock],
        protected_terms: tuple[str, ...],
        tone: Tone,
        instructions: str,
        cancel_check: Callable[[], bool] | None = None,
        timeout_seconds: float | None = None,
    ) -> list[AnswerBlock]: ...


@dataclass(frozen=True, slots=True)
class StoredByokModel:
    model_id: str
    display_name: str
    context_length: int = 0
    max_tokens: int | None = None
    reasoning_effort: str | None = None


@dataclass(frozen=True, slots=True)
class StoredModelCredential:
    user_id: UUID
    provider_id: str
    display_name: str
    base_url: str
    model_id: str
    protocol: str
    ciphertext: bytes = field(repr=False)
    nonce: bytes = field(repr=False)
    algorithm: str
    key_version: int
    expires_at: datetime
    updated_at: datetime
    models: tuple[StoredByokModel, ...] = ()


class RetrievalGateway(Protocol):
    def reopen(self, course_id: str, corpus_version: str, pack_version: str | None,
               keys: list[str]) -> RetrievalBatch | None: ...

    def is_course_available(self, course_id: str) -> bool: ...

    def search(self, course_ids: list[str], query: str, *, original: str = "") -> RetrievalBatch: ...


class ModelGateway(Protocol):
    def generate(
        self,
        request: WorkflowRunRequest,
        sources: list[RetrievedSource],
        history: tuple[ConversationTurn, ...] = (),
        *,
        # 迭代 7.5：可取消 transport。实现方应在阻塞等待上游期间周期检查该
        # 标记，置位即放弃等待并抛出取消异常；不支持的实现可以忽略。
        cancel_check: Callable[[], bool] | None = None,
        timeout_seconds: float | None = None,
        repair_context: str | None = None,
        evidence_check: str | None = None,
        retrieval_focus: str = "",
    ) -> GeneratedAnswer: ...


class UserKeyModelGateway(Protocol):
    def generate(
        self,
        *,
        api_key: str,
        connection: StoredModelCredential,
        request: WorkflowRunRequest,
        sources: list[RetrievedSource],
        history: tuple[ConversationTurn, ...] = (),
        cancel_check: Callable[[], bool] | None = None,
        timeout_seconds: float | None = None,
        repair_context: str | None = None,
        evidence_check: str | None = None,
        retrieval_focus: str = "",
    ) -> GeneratedAnswer: ...


class ExternalResourceDiscovery(Protocol):
    def discover(
        self,
        *,
        course_id: str,
        course_title: str,
        keywords: tuple[str, ...],
    ) -> list[ExternalResource]: ...


class WorkflowRepository(Protocol):
    def create_conversation(
        self, user_id: str, course_id: str, title: str
    ) -> ConversationSummary: ...

    def list_conversations(self, user_id: str) -> list[ConversationSummary]: ...

    def get_conversation(
        self, user_id: str, conversation_id: UUID
    ) -> ConversationDetail | None: ...

    def rename_conversation(
        self, user_id: str, conversation_id: UUID, title: str
    ) -> ConversationSummary | None: ...

    def delete_conversation(self, user_id: str, conversation_id: UUID) -> bool: ...

    def save_run(
        self,
        user_id: str,
        request: WorkflowRunRequest,
        result: WorkflowResult,
        *,
        attempt_group_id: UUID | None = None,
        regenerated_from_run_id: UUID | None = None,
        auth_session_id: UUID | None = None,
    ) -> None: ...

    def get_run(self, user_id: str, run_id: UUID) -> WorkflowResult | None: ...

    def get_attempt(self, user_id: str, run_id: UUID) -> WorkflowAttempt | None: ...

    def discard_nonterminal_run(self, user_id: str, run_id: UUID) -> bool: ...

    def append_agent_event(
        self,
        run_id: UUID,
        event: dict[str, object],
        state: dict[str, object],
    ) -> int: ...

    def list_agent_events(self, run_id: UUID) -> list[dict[str, object]]: ...

    def get_agent_snapshot(self, run_id: UUID) -> dict[str, object] | None: ...

    def save_feedback(self, user_id: str, record: FeedbackRecord) -> None: ...

    def list_feedback(self, user_id: str) -> list[FeedbackRecord]: ...

    def list_all_feedback(self) -> list[FeedbackRecord]: ...

    def is_course_plugin_loaded(self, course_id: str) -> bool: ...

    def save_private_knowledge(
        self, *, user_id: str, course_id: str, title: str | None, content: str
    ) -> PrivateKnowledgeRecord: ...

    def list_private_knowledge_sources(
        self, *, user_id: str, course_ids: list[str]
    ) -> list[RetrievedSource]: ...

    def list_private_knowledge(
        self, user_id: str, *, limit: int, offset: int,
        course_id: str | None = None,
    ) -> list[PrivateKnowledgeRecord]: ...

    def get_private_knowledge(
        self, user_id: str, knowledge_id: UUID,
    ) -> PrivateKnowledgeDetail | None: ...

    def delete_private_knowledge(self, user_id: str, knowledge_id: UUID) -> bool: ...

    def renew_private_knowledge(
        self, user_id: str, knowledge_id: UUID,
    ) -> PrivateKnowledgeRecord | None: ...

    def set_course_plugin_loaded(
        self,
        course_id: str,
        loaded: bool,
        updated_by_user_id: str | None = None,
    ) -> None: ...


class ModelCredentialRepository(Protocol):
    def list_model_credentials(self, user_id: UUID) -> list[StoredModelCredential]: ...

    def get_model_credential(
        self, user_id: UUID, provider_id: str
    ) -> StoredModelCredential | None: ...

    def upsert_model_credential(
        self,
        *,
        user_id: UUID,
        provider_id: str,
        display_name: str,
        base_url: str,
        model_id: str,
        protocol: str,
        ciphertext: bytes,
        nonce: bytes,
        algorithm: str,
        key_version: int,
    ) -> StoredModelCredential: ...

    def delete_model_credential(self, user_id: UUID, provider_id: str) -> bool: ...

    def session_is_active(self, user_id: UUID, auth_session_id: UUID) -> bool: ...


class VectorIndex(Protocol):
    def search(self, *_: object, **__: object) -> list[object]: ...


class ObjectStore(Protocol):
    def put(self, *_: object, **__: object) -> str: ...


class TaskQueue(Protocol):
    def enqueue(self, *_: object, **__: object) -> str: ...


class ContributionPublisher(Protocol):
    def create_pull_request(self, *_: object, **__: object) -> str: ...


class DisabledCapability:
    """Explicit placeholder for iteration-0 choices that remain unconfirmed."""

    def __init__(self, capability: str):
        self.capability = capability

    def __getattr__(self, _: str) -> object:
        raise CapabilityUnavailable(
            self.capability,
            f"{self.capability} is disabled until its decision gate is confirmed",
        )
