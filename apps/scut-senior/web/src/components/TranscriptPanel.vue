<script setup lang="ts">
import { computed, defineAsyncComponent, onBeforeUnmount, reactive, ref, watch } from "vue";
import {
  courseAvailabilitySummary,

} from "../courseAvailability";
import type { AnswerMode, Tone, WorkflowRunResult } from "../contracts";
import { createBottomFollower } from "../scrollFollow";
import { useAppStore } from "../composables/useAppStore";
import YbResponseHeading from "./YbResponseHeading.vue";

// 路由级按需加载：WorkflowResult 是唯一消费 KaTeX 渲染管线（markdown.ts）的
// 视图。用 defineAsyncComponent 动态引入后，KaTeX JS+CSS 只随该视图的异步块
// 在首条回答真正要渲染时下载；空态首屏（无历史、未运行）完全不加载它。
const WorkflowResult = defineAsyncComponent({
  loader: () => import("./WorkflowResult.vue"),
});

const store = useAppStore();
const canSuggest = computed(() => Boolean(store.selectedCourse?.selectable)
  && !store.isRunning && !store.userInput.trim() && store.workflowType === "knowledge_qa");
const starters = [
  { label: "安排考前复习", text: "我还有两小时复习。结合这门课现有的资料和历年题，帮我排个顺序，告诉我每一步怎么检查自己会了。" },
  { label: "先做一道题", text: "从本课材料中选一个基础知识点，给我出一道自测题，等我回答后再讲解。请说明题目来自真题还是自拟。" },
];
const followups = [
  { label: "换个例子", text: "围绕刚才这个知识点，换一个更小的例子，说明关键条件起了什么作用。" },
  { label: "只给提示", text: "接着刚才那道题，只提示我下一步该检查什么，先不要说出答案。" },
  { label: "出一道变式", text: "把刚才的条件改一处，给我出一道变式题。先不要给解答，等我作答。" },
];
function draft(text: string): void {
  if (!canSuggest.value) return;
  store.userInput = text;
  document.getElementById("user-input")?.focus();
}

type TranscriptTurn = {
  id: string;
  key: string;
  ask: string;
  result: WorkflowRunResult | null;
  answerMode: AnswerMode;
  tone: Tone;
  live: boolean;
};

// A server run ID is not available until the first NDJSON event. Use a stable
// locally issued presentation key from submission through history hydration.
// The answer component must not remount and lose its typing cursor at either
// boundary (initial request -> flow, or final result -> saved conversation).
let sequence = 0;
const localKey = ref("");
const activeRunId = ref<string | null>(null);
const submittedAsk = ref("");
const terminalTurn = ref<TranscriptTurn | null>(null);
const runKeys = reactive(new Map<string, string>());
const freshKeys = reactive(new Set<string>());
watch(() => store.isRunning, (running) => {
  if (!running) {
    if (!terminalTurn.value && !store.completedTurns.some(t => t.id === activeRunId.value)) {
      freshKeys.delete(localKey.value);
    }
    return;
  }
  submittedAsk.value = store.transcriptAsk;
  terminalTurn.value = null;
  localKey.value = `__local_turn_${++sequence}`;
  activeRunId.value = null;
  freshKeys.add(localKey.value);
}, { immediate: true, flush: "sync" });
watch(() => store.workflowStreamState?.workflowRunId, (id) => {
  if (!id || !store.isRunning || !localKey.value) return;
  activeRunId.value = id;
  runKeys.set(id, localKey.value);
}, { immediate: true, flush: "sync" });
watch(() => store.workflowStreamState?.result, (result) => {
  if (!result || !localKey.value) return;
  terminalTurn.value = {
    id: result.workflow_run_id,
    key: localKey.value,
    ask: submittedAsk.value || store.transcriptAsk,
    result,
    answerMode: store.answerMode,
    tone: store.tone,
    live: false,
  };
}, { flush: "sync" });
function markPresentationFinished(key: string): void { freshKeys.delete(key); }

const turns = computed<TranscriptTurn[]>(() => {
  const completed: TranscriptTurn[] = store.completedTurns.map((turn) => ({
    id: turn.id,
    key: runKeys.get(turn.id) ?? turn.id,
    ask: turn.ask,
    result: turn.result,
    answerMode: turn.answerMode,
    tone: turn.tone,
    live: false,
  }));

  if (!store.isRunning) {
    // If terminal result arrived but conversation refresh failed, keep the
    // result already received rather than dropping the just-rendered response.
    if (terminalTurn.value && !completed.some(t => t.id === terminalTurn.value?.id)
        && store.result?.workflow_run_id === terminalTurn.value.id) {
      completed.push(terminalTurn.value);
    }
    return completed;
  }

  const liveRunId = store.workflowStreamState?.workflowRunId ?? activeRunId.value;
  const liveIndex = liveRunId ? completed.findIndex((turn) => turn.id === liveRunId) : -1;

  // applyConversationDetail 之后、isRunning=false 之前，run 可能已进入 completedTurns，
  // 复用那份而不是重复追加，避免同一 key 出现两次。
  if (liveIndex >= 0) {
    const existing = completed[liveIndex]!;
    completed[liveIndex] = { ...existing, live: true };
    return completed;
  }

  completed.push({
    id: liveRunId ?? "__live__",
    key: localKey.value || liveRunId || "__live__",
    ask: submittedAsk.value || store.transcriptAsk,
    result: store.workflowStreamState?.result ?? terminalTurn.value?.result ?? null,
    answerMode: store.answerMode,
    tone: store.tone,
    live: true,
  });

  return completed;
});

// The lightweight header belongs to the turn, outside the lazy result body.
// Keep its APNG and CSS animations mounted through first event and lazy import.
function turnPhase(turn: TranscriptTurn): string {
  return turn.result?.run_status ?? (turn.live ? store.workflowStreamState?.phase : null) ?? "idle";
}
function turnHasAnswer(turn: TranscriptTurn): boolean {
  const blocks = turn.result?.answer_blocks ?? (turn.live ? store.workflowStreamState?.answerBlocks : []) ?? [];
  return Boolean(turn.result || blocks.some(block => block.content.trim().length > 0));
}
function turnThinking(turn: TranscriptTurn): boolean {
  const phase = turnPhase(turn);
  return turn.live && !turnHasAnswer(turn) && (phase === "idle" || phase === "running");
}

const transcriptEl = ref<HTMLElement | null>(null);
const pinnedToBottom = ref(true);
const transcriptFollower = createBottomFollower(() => transcriptEl.value, 1000, {
  shouldFollow: () => pinnedToBottom.value,
});

function updateScrollPin(): void {
  const el = transcriptEl.value;
  if (el) pinnedToBottom.value = el.scrollHeight - el.scrollTop - el.clientHeight <= 64;
}

// Historical typewriter scroll tail (b12c05b3): 1s live follow, then
// two 650ms catch-up scrolls. User can still scroll back without being pulled down.
let transcriptGraceTimer: number | null = null;
function stopGraceTimer(): void {
  if (transcriptGraceTimer !== null) {
    window.clearInterval(transcriptGraceTimer);
    transcriptGraceTimer = null;
  }
}
const transcriptContentSignature = computed(() => ({
  turns: store.completedTurns
    .map((turn) => `${turn.id}:${turn.result?.answer_blocks.length ?? 0}`)
    .join("|"),
  running: store.isRunning,
  events: store.workflowStreamState?.traceEvents.length ?? 0,
  blocks: store.workflowStreamState?.answerBlocks.length ?? 0,
  result: store.result?.workflow_run_id ?? "",
}));

watch(transcriptContentSignature, () => {
  transcriptFollower.force();
});

watch(
  () => store.isRunning || turns.value.some((turn) => freshKeys.has(turn.key)),
  (running) => {
    transcriptFollower.stop();
    stopGraceTimer();
    if (running) {
      pinnedToBottom.value = true;
      transcriptFollower.force();
      transcriptFollower.start();
      return;
    }
    transcriptFollower.force();
    if (typeof window === "undefined") return;
    let graceTicks = 2;
    transcriptGraceTimer = window.setInterval(() => {
      transcriptFollower.force();
      if (--graceTicks <= 0) stopGraceTimer();
    }, 650);
  },
  { immediate: true },
);

onBeforeUnmount(() => {
  transcriptFollower.stop();
  stopGraceTimer();
});
</script>

<template>
  <div id="transcript" ref="transcriptEl" class="transcript" @scroll.passive="updateScrollPin">
    <p v-if="store.authMessage" class="note note-bad" role="alert">{{ store.authMessage }}</p>

    <div v-if="!turns.length && !store.isRunning" class="transcript-blank">
      <h2>{{ store.selectedCourse?.display_name || "选一门课开始复习" }}</h2>
      <p>{{ store.activeWorkflow.description }}</p>
      <p v-if="store.studyPlanner !== null && !store.crossCourseSearchEnabled && !store.workflowHasExtraFields">
        {{ store.studyPlanner ? "模型会结合上下文判断是否需要查资料。每轮最多使用两次模型调用。" : "当前未开启模型规划。可在启动器选择 Model 模式。" }}
      </p>
      <div v-if="canSuggest" class="study-prompts" aria-label="写入提问草稿">
        <button v-for="item in starters" :key="item.label" type="button"
                class="btn" @click="draft(item.text)">{{ item.label }}</button>
      </div>
      <p v-if="store.selectedCourse">{{ courseAvailabilitySummary(store.selectedCourse) }}</p>
    </div>

    <div v-else class="transcript-inner">
      <article
        v-for="turn in turns"
        :key="turn.key"
        class="turn"
        :class="{ 'turn-live': turn.live }"
      >
        <div class="turn-ask">
          <div class="turn-ask-head">
            <span>我</span>
          </div>
          <p>{{ turn.ask }}</p>
        </div>
        <section class="run" aria-label="Yb 回答">
          <header class="run-head">
            <YbResponseHeading :show-thinking="turnThinking(turn)" :has-answer="turnHasAnswer(turn)" :stream-phase="turnPhase(turn)" />
          </header>
          <Suspense>
        <WorkflowResult
          :external-heading="true"
          :result="turn.result"
          :is-running="turn.live"
          :stream-state="turn.live ? store.workflowStreamState : null"
          :answer-mode="turn.answerMode"
          :tone="turn.tone"
          :fresh-presentation="freshKeys.has(turn.key)"
          @presentation-finished="markPresentationFinished(turn.key)"
          :course-names="Object.fromEntries(store.courses.map((course) => [course.course_id, course.display_name]))"
          @migrate="store.migrateWorkflowOutputToNewConversation"
          @save-private="store.saveWorkflowOutputToPrivateKnowledge"
          @contribute="store.prepareWorkflowOutputForContribution"
        />
        <template #fallback>
          <span hidden aria-hidden="true"></span>
        </template>
          </Suspense>
        </section>
      </article>
      <div v-if="canSuggest && !freshKeys.has(turns[turns.length - 1]?.key ?? '') && turns[turns.length - 1]?.result?.run_status === 'completed'
               && turns[turns.length - 1]?.result?.answer_status === 'answered'"
           class="study-prompts" aria-label="继续复习，写入草稿">
        <button v-for="item in followups" :key="item.label" type="button" class="btn"
                @click="draft(item.text)">{{ item.label }}</button>
      </div>
    </div>
  </div>
</template>

<style>
.transcript {
  min-height: 0;
  overflow-y: auto;
  padding: 16px;
  scroll-behavior: auto;
}

.transcript-inner {
  display: grid;
  gap: 14px;
  width: 100%;
  margin: 0 auto;
}

/* 空态：没有卡片框，只有排版。 */
.transcript-blank {
  display: grid;
  align-content: center;
  gap: 10px;
  min-height: 100%;
  width: min(560px, 100%);
  margin: 0 auto;
  padding: 32px 0;
}

.transcript-blank h2 {
  font-size: var(--fs-xl);
  font-weight: 650;
  letter-spacing: -0.02em;
}

.transcript-blank p {
  max-width: 52ch;
  color: var(--text-muted);
  font-size: var(--fs-sm);
  line-height: 1.7;
}

.study-prompts {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 4px 0;
}
.study-prompts .btn {
  font-size: var(--fs-sm);
}

/* 连续对话：每一轮（提问 + 回答）作为一个区块。 */
.turn {
  display: grid;
  gap: 10px;
  min-width: 0;
}

/* 用户提问：右侧收缩气泡，与回答形成对话节奏。 */
.turn-ask {
  justify-self: end;
  max-width: 80%;
  padding: 8px 11px;
  border: 1px solid var(--line);
  border-radius: var(--r-md);
  background: var(--raised);
}

.turn-ask-head {
  display: flex;
  align-items: baseline;
  gap: 7px;
  margin-bottom: 3px;
  color: var(--text-muted);
  font-size: var(--fs-2xs);
}

.turn-ask p {
  white-space: pre-wrap;
  font-size: var(--fs-sm);
  line-height: 1.65;
  overflow-wrap: anywhere;
}

@media (max-width: 719px) {
  .transcript {
    padding-inline: 11px;
  }

  .turn-ask {
    max-width: 92%;
  }
}

/* 低矮窗口：保证记录区可滚动。 */
@media (max-height: 640px) {
  .transcript {
    padding-block: 10px;
  }
}
</style>
