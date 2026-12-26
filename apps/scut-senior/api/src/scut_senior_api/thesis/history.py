"""Recover the branch recorded at admission, never infer parents from adjacent rows."""
from dataclasses import dataclass
import re
from uuid import UUID

from ..contracts import WorkflowAttempt, WorkflowRunRequest
from .delta import IntentDelta, IntentState, reduce_intent
from .intent import extract_intent_frame

_SWITCH = re.compile(r"^(?:那|现在|接下来|先)?(?:换(?:个|一个|道|一道)(?:问题|话题|题)|另问|转到|改问|现在看|不谈.+?了[，,])")
_RESET = re.compile(r"(?:回到原题|改回(?:最初|开始|原来|原题)|恢复(?:最初|原题|原来))")
_UNDO = re.compile(r"(?:撤回|取消|撤销)(?:上一步|刚才的?(?:改动|修改)|上一轮的?修改)")


@dataclass(frozen=True)
class Snapshot:
    chain: tuple[WorkflowAttempt, ...]
    state: IntentState
    delta: IntentDelta
    reason: str

    @property
    def parent(self):
        return self.chain[-1].workflow_run_id if self.chain else None


def context(attempt):
    return next((e.result for e in attempt.result.trace if e.node == "a3_context"), None)


def eligible(req):
    return (req.workflow_type == "knowledge_qa" and req.course_scope == "single"
            and req.model_source == "platform_default" and not req.attachments
            and not req.context_refs and req.persona_enhancement == "standard")


def snapshot(request: WorkflowRunRequest, runs, regenerate: UUID | None = None) -> Snapshot:
    """The repository has already scoped the immutable request snapshot to the owner."""
    rows = {a.workflow_run_id: a for a in runs
            if a.request.conversation_id == request.conversation_id}
    done = [a for a in rows.values() if a.result.run_status == "completed"]
    head = max(done, key=lambda a: (a.updated_at, str(a.workflow_run_id)), default=None)
    if regenerate is not None:
        original = rows.get(regenerate)
        marker = context(original) if original else None
        head = rows.get(marker.a3_parent_id) if marker else None
    chain = []
    visited = set()
    reason = "first" if head is None else "followup"
    while head is not None and len(chain) < 6:
        mark = context(head)
        if (head.workflow_run_id in visited or head.result.run_status != "completed"
                or not mark or not eligible(head.request)
                or head.request.course_id != request.course_id
                or head.result.course_ids != [request.course_id]
                or head.request.knowledge_scope != request.knowledge_scope):
            chain.clear()
            reason = "invalid_branch"
            break
        visited.add(head.workflow_run_id)
        chain.append(head)
        if not mark.a3_parent_id:
            break
        head = rows.get(mark.a3_parent_id)
        if head is None:
            chain.clear()
            reason = "missing_parent"
    chain.reverse()
    frame = extract_intent_frame(request)
    text = frame.primary_text.strip()
    if _SWITCH.search(text):
        chain, reason = [], "switch"
    elif _RESET.search(text) and len(chain) > 1:
        if context(chain[0]).a3_parent_id:
            chain, reason = [], "missing_parent"
        else:
            chain, reason = chain[:1], "restore"
    elif _UNDO.search(text) and len(chain) > 1:
        chain, reason = chain[:-1], "restore"
    state = IntentState()
    for prior in chain:
        _, state = reduce_intent(state, extract_intent_frame(prior.request),
                                 turn_id=str(prior.workflow_run_id), course_ids=(request.course_id,))
    delta, state = reduce_intent(state, frame, turn_id="current", course_ids=(request.course_id,))
    return Snapshot(tuple(chain), state, delta, reason)
