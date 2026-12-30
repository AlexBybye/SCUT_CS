<script setup lang="ts">
import { computed, onBeforeUnmount, ref, watch } from "vue";
import type {
  AnswerBlock,
  AnswerBlockType,
  AnswerMode,
  Citation,
  FeedbackType,
  Tone,
  WorkflowRunResult,
} from "../contracts";
import { submitFeedback } from "../api";
import { copyWorkflowOutput, formatWorkflowOutputForCopy } from "../workflowOutputCopy";
import {
  examReviewPathLabel,
  examDocumentRoleLabel,
  locatorLabel as examLocatorLabel,
  parseExamReviewPlan,
  priorityStepLabel,
} from "../examReviewPlan";
import { renderAnswerMarkdown } from "../markdown";
import type { WorkflowStreamState } from "../workflowStream";
import { useStreamTypewriter, type TypewriterMode } from "../streamTypewriter";
import YbResponseHeading from "./YbResponseHeading.vue";
import LiveTrace from "./LiveTrace.vue";

const props = defineProps<{
  result: WorkflowRunResult | null;
  isRunning: boolean;
  streamState: WorkflowStreamState | null;
  answerMode?: AnswerMode | null;
  tone?: Tone | null;
  courseNames?: Record<string, string>;
  freshPresentation?: boolean;
  externalHeading?: boolean;
}>();

const emit = defineEmits<{
  (event: "migrate", result: WorkflowRunResult): void;
  (event: "save-private", result: WorkflowRunResult): void;
  (event: "contribute", result: WorkflowRunResult): void;
  (event: "presentation-finished"): void;
}>();

const feedbackType = ref<FeedbackType | null>(null);
const feedbackNote = ref("");
const feedbackSubmitted = ref(false);
const feedbackError = ref("");
const feedbackBusy = ref(false);
const copyMessage = ref("");
const copyError = ref("");
let copyMessageTimer: number | null = null;

async function copyCurrentOutput(): Promise<void> {
  const text = formatWorkflowOutputForCopy(answerBlocks.value, citations.value);
  copyError.value = "";
  copyMessage.value = "";
  try {
    await copyWorkflowOutput(text);
    copyMessage.value = "已复制";
    if (copyMessageTimer !== null) window.clearTimeout(copyMessageTimer);
    copyMessageTimer = window.setTimeout(() => {
      copyMessage.value = "";
      copyMessageTimer = null;
    }, 1800);
  } catch (error) {
    copyError.value = error instanceof Error ? error.message : "复制失败，请手动选择回答文本。";
  }
}

async function sendFeedback(): Promise<void> {
  if (!props.result || !feedbackType.value) return;
  feedbackBusy.value = true;
  feedbackError.value = "";
  try {
    await submitFeedback(
      props.result.workflow_run_id,
      feedbackType.value,
      feedbackNote.value,
    );
    feedbackSubmitted.value = true;
  } catch (error) {
    feedbackError.value = error instanceof Error ? error.message : "反馈提交失败。";
  } finally {
    feedbackBusy.value = false;
  }
}

function resetFeedback(): void {
  feedbackType.value = null;
  feedbackNote.value = "";
  feedbackSubmitted.value = false;
  feedbackError.value = "";
}

const feedbackOptions = [
  ["helpful", "有帮助"],
  ["not_helpful", "没帮助"],
  ["knowledge_error", "知识错误"],
  ["did_not_answer", "没回答问题"],
] as const;

const citations = computed(() => props.result?.citations ?? []);
const externalResources = computed(() => props.result?.external_resources ?? []);
const coverageGaps = computed(() => props.result?.coverage_gaps ?? []);
// 迭代 5：备考复习计划（系统生成）。形状不符时为 null，面板整体隐藏。
const examPlan = computed(() =>
  parseExamReviewPlan(props.result?.workflow_output?.exam_review ?? null),
);
const trace = computed(() => props.result?.trace ?? props.streamState?.traceEvents ?? []);
const streamError = computed(() => props.result ? null : props.streamState?.error ?? null);
const streamPhase = computed(() => props.result?.run_status ?? props.streamState?.phase ?? "idle");
const hasStreamActivity = computed(() => Boolean(
  props.streamState && (
    props.streamState.phase !== "idle" ||
    props.streamState.answerBlocks.length ||
    props.streamState.traceEvents.length
  ),
));

onBeforeUnmount(() => {
  if (copyMessageTimer !== null) window.clearTimeout(copyMessageTimer);
});

// 只展示后端已发出的事件和正文，不模拟进度。
const studyNotice = computed(() => {
  const plan = props.result?.workflow_output?.study;
  if (!plan || typeof plan !== "object") return "";
  const data = plan as Record<string, unknown>;
  if (data.status === "fallback") return "本轮学习规划未通过校验或调用失败，已按原问题作答。";
  if (data.status === "skipped") return "本轮未进行额外的模型规划。";
  if (data.exam_requested && !data.exam_loaded) return "本轮没有可用的历年题统计。";
  if (data.executed === "direct") return "本轮直接根据对话作答，未检索课程资料。";
  if (data.executed === "revisit") return "已重读之前引用的课程原文。";
  if (data.executed === "extend") return "已重读之前引用的原文，并针对新条件补查。";
  if (data.executed === "search" && ["revisit", "extend"].includes(String(data.requested))) {
    return "原引用已无法定位，已重新查找当前版本的课程资料。";
  }
  return "";
});

const answerBlocks = computed<AnswerBlock[]>(() => {
  if (props.result?.answer_blocks.length) return props.result.answer_blocks;
  if (props.streamState?.answerBlocks.length) {
    return props.streamState.answerBlocks.filter((block) => block.content.length > 0);
  }
  const legacyBlocks: AnswerBlock[] = [];
  if (props.result?.repository_answer) {
    legacyBlocks.push({ type: "repository", content: props.result.repository_answer });
  }
  if (props.result?.general_supplement) {
    legacyBlocks.push({ type: "general", content: props.result.general_supplement });
  }
  return legacyBlocks;
});

const streamActive = computed(() => props.isRunning && !props.result
  && (streamPhase.value === "idle" || streamPhase.value === "running"));
const hasAnswer = computed(() => answerBlocks.value.some((block) => block.content.trim().length > 0));
const showThinking = computed(() => streamActive.value && !hasAnswer.value);
// One cursor covers the whole response, not just the latest block. Fast
// batches may include multiple blocks and the terminal result in the same tick.
const typewriterTarget = computed(() => answerBlocks.value.map((block) => block.content).join(""));
const typewriterKey = computed(() => "answer");
const typewriterMode = computed<TypewriterMode>(() => streamActive.value ? "live"
  : streamPhase.value === "completed" ? "completed" : "static");
const typedText = useStreamTypewriter(typewriterTarget, typewriterKey, typewriterMode,
  computed(() => Boolean(props.freshPresentation)));
const revealingText = computed(() => streamActive.value || typedText.value !== typewriterTarget.value);
// A backend terminal event is not a finished presentation: the printer may
// still have text queued. Reveal all final controls/evidence in one render.
const finalDetails = computed(() => !props.isRunning && !revealingText.value && Boolean(props.result || streamPhase.value === "completed" || streamPhase.value === "failed" || streamPhase.value === "interrupted"));
const visibleAnswerBlocks = computed(() => {
  let remaining = typedText.value.length;
  return answerBlocks.value.map((block) => {
    const content = block.content.slice(0, remaining);
    remaining = Math.max(0, remaining - block.content.length);
    return { ...block, content };
  }).filter((block) => block.content.length > 0);
});
watch([streamActive, revealingText], ([active, revealing]) => {
  if (!active && !revealing && props.freshPresentation) emit("presentation-finished");
}, { flush: "post", immediate: true });

const answerBlockLabels: Record<AnswerBlockType, string> = {
  repository: "课程资料回答",
  user_material: "用户材料",
  general: "通用知识补充",
  personalized_analysis: "个性化分析",
};

const answerModeLabels: Record<AnswerMode, string> = {
  concise: "简短",
  detailed: "详细",
  example: "举例",
  step_by_step: "分步骤",
};

const answerModeLabel = computed(() => (
  props.answerMode ? answerModeLabels[props.answerMode] : null
));

const toneLabels: Record<Tone, string> = {
  teaching_assistant: "助教",
  senior_student: "学长",
  study_partner: "复习搭子",
};

const toneLabel = computed(() => (
  props.tone ? toneLabels[props.tone] : null
));

const enhancementLabel = computed(() => {
  const outcome = props.result?.persona_enhancement_outcome;
  if (!outcome) return null;
  if (outcome === "applied" || outcome === "no_change") return "已应用";
  if (outcome === "not_requested") return "未开启";
  if (outcome.startsWith("skipped_")) return "已跳过";
  return "已回退";
});

const enhancementFallback = computed(() =>
  props.result?.persona_enhancement_outcome?.startsWith("fallback_") ?? false,
);

const selectedCourseIds = computed(() => props.result?.trace
  ?.flatMap((event) => {
    const value = event.result?.course_ids;
    return Array.isArray(value) ? value.filter((id): id is string => typeof id === "string") : [];
  })
  .filter((id, index, all) => all.indexOf(id) === index) ?? []);
const citedCourseIds = computed(() => citations.value
  .map((citation) => citation.course_id)
  .filter((id, index, all) => all.indexOf(id) === index));
function courseLabel(courseId: string): string {
  return props.courseNames?.[courseId] ?? courseId;
}

const answerBlockNotes: Record<AnswerBlockType, string> = {
  repository: "可展开引用核对原文位置",
  user_material: "仅基于你提供的材料",
  general: "未引用本课原文",
  personalized_analysis: "结合本次作答或学习目标生成",
};

function renderedAnswer(content: string): string {
  return renderAnswerMarkdown(content);
}

function citationLocator(citation: Citation): string {
  const parts: string[] = [];
  if (citation.locator_start !== undefined && citation.locator_start !== null) {
    const end = citation.locator_end;
    const range = end !== undefined && end !== null && end !== citation.locator_start
      ? `${citation.locator_start}-${end}`
      : `${citation.locator_start}`;
    if (citation.locator_type === "page") parts.push(`页码 ${range}`);
    if (citation.locator_type === "slide") parts.push(`幻灯片 ${range}`);
    if (citation.locator_type === "question" && !citation.question_id) parts.push(`题号 ${range}`);
    if (citation.locator_type === "heading" && !citation.heading_path?.length) parts.push(`章节 ${range}`);
  }
  if (citation.question_id) parts.push(`题号 ${citation.question_id}`);
  if (citation.heading_path?.length) {
    parts.push(`章节 ${citation.heading_path.join(" / ")}`);
  }
  return parts.length ? parts.join(" · ") : "资料名定位";
}

</script>

<template>
  <section class="run" :aria-label="externalHeading ? undefined : 'Yb 回答'" data-response-body>
    <header v-if="!externalHeading" class="run-head">
      <YbResponseHeading :show-thinking="showThinking" :has-answer="hasAnswer || Boolean(result)" :stream-phase="streamPhase" />
    </header>
    <p v-if="!streamActive && !result && !hasStreamActivity" class="empty-line">
      本次会话还没有回答记录。
    </p>

    <template v-else>
      <p
        v-if="streamError"
        class="note"
        :class="streamPhase === 'interrupted' ? 'note-warn' : 'note-bad'"
        role="alert"
      >
        {{ streamError.detail }}
      </p>

      <LiveTrace v-if="!finalDetails" :events="trace" :active="streamActive" :fresh="Boolean(freshPresentation)" />

      <article
        v-for="(block, index) in (showThinking ? [] : visibleAnswerBlocks)"
        :key="`${block.type}-${index}`"
        class="block"
        :class="`block-${block.type}`"
      >
        <div class="block-head">
          <strong>{{ answerBlockLabels[block.type] }}</strong>
          <span class="block-note">{{ answerBlockNotes[block.type] }}</span>
        </div>
        <div class="block-body">
          <div class="markdown-body" v-html="renderedAnswer(block.content)"></div>
          <span v-if="revealingText && hasAnswer && index === visibleAnswerBlocks.length - 1" class="caret" aria-hidden="true"></span>
        </div>
      </article>
      <p v-if="finalDetails && result?.answer_status === 'needs_clarification'" class="block-body">
        {{ coverageGaps.join(" ") }}
      </p>
      <p v-else-if="!streamActive && !answerBlocks.length && !coverageGaps.length && !streamError" class="empty-line">
        本次没有返回回答内容。
      </p>

    <p v-if="finalDetails && studyNotice" class="note note-plain">{{ studyNotice }}</p>

    <p v-if="finalDetails && enhancementFallback" class="note note-plain" role="status">
      本次表达增强未完成，已返回原始回答。
    </p>

      <div v-if="finalDetails && result && (citations.length || result.answer_status === 'insufficient_evidence' || result.answer_status === 'partial' || result.run_status !== 'completed')" class="result-badges">
      <span v-if="citations.length" class="chip">{{ citations.length }} 条引用</span>
      <span v-if="result?.answer_status === 'insufficient_evidence'" class="chip">课程资料不足</span>
      <span v-if="result?.answer_status === 'partial'" class="chip">部分回答</span>
      <span v-if="result && result.run_status !== 'completed'" class="chip">{{ result.run_status }}</span>
      </div>
      <p v-if="finalDetails && result && selectedCourseIds.length && result.corpus_version !== 'not-requested'" class="course-coverage" aria-label="本次检索课程范围">
        本次检索：{{ selectedCourseIds.map(courseLabel).join("、") }}；实际引用：{{ citedCourseIds.length ? citedCourseIds.map(courseLabel).join("、") : "暂无" }}
      </p>

      <div v-if="finalDetails && result && !isRunning && answerBlocks.length" class="result-actions" aria-label="本轮回答操作">
        <button type="button" class="btn btn-quiet" @click="copyCurrentOutput">复制本轮输出</button>
        <button type="button" class="btn btn-quiet" @click="emit('migrate', result)">迁出到新对话</button>
        <button type="button" class="btn btn-quiet" @click="emit('contribute', result)">我要贡献</button>
        <button type="button" class="btn btn-quiet" @click="emit('save-private', result)">加入私人知识库</button>
        <span v-if="copyMessage" class="note note-ok" role="status">{{ copyMessage }}</span>
        <span v-if="copyError" class="note note-bad" role="alert">{{ copyError }}</span>
      </div>

      <section
        v-if="finalDetails && coverageGaps.length && result?.answer_status !== 'needs_clarification'"
        class="note note-warn"
        aria-labelledby="coverage-gap-heading"
      >
        <h3 id="coverage-gap-heading">资料覆盖说明</h3>
        <ul>
          <li v-for="gap in coverageGaps" :key="gap">{{ gap }}</li>
        </ul>
      </section>

      <div v-if="finalDetails" class="evidence">
        <details v-if="trace.length" class="evidence-group">
          <summary>查看处理记录</summary>
          <p>{{ answerModeLabel }} · {{ toneLabel }} · {{ enhancementLabel || "标准表达" }}</p>
          <pre v-if="result?.workflow_output?.study">{{ JSON.stringify(result.workflow_output.study, null, 2) }}</pre>
          <ol class="flow-trace">
            <li v-for="event in trace" :key="event.event_id" class="flow-step">
              <details class="flow-result">
                <summary>{{ event.node }} · {{ event.status }} · {{ event.duration_ms }} ms</summary>
                <pre>{{ JSON.stringify(event.result, null, 2) }}</pre>
              </details>
            </li>
          </ol>
        </details>
        <details v-if="result" class="evidence-group">
          <summary>
            <span>仓库引用</span>
            <span class="chip">{{ citations.length }}</span>
          </summary>
          <div class="evidence-body">
            <div v-if="citations.length" class="cites">
              <article v-for="citation in citations" :key="citation.citation_id" class="cite">
                <strong>{{ citation.source_title }}</strong>
                <span>{{ citation.course_title }}</span>
                <span>{{ citationLocator(citation) }}</span>
                <code>{{ citation.citation_id }}</code>
              </article>
            </div>
            <p v-else class="empty-line">本次没有仓库引用。</p>
          </div>
        </details>

        <details v-if="result && examPlan" class="evidence-group">
          <summary>
            <span>备考复习计划（系统生成）</span>
            <span class="chip">{{ examPlan.knowledge_points.length }}</span>
          </summary>
          <p class="evidence-group-note">{{ examPlan.scope_statement }}</p>
          <div class="evidence-body exam-plan" aria-label="备考复习计划详情">
            <p class="exam-plan-path">
              <strong>{{ examReviewPathLabel(examPlan.path) }}</strong>
              <span v-if="examPlan.priority_order.length" class="exam-plan-chain">
                证据顺序：{{ examPlan.priority_order.map(priorityStepLabel).join(" → ") }}
              </span>
            </p>
            <div v-if="examPlan.past_exam_stats.question_count" class="exam-plan-stats">
              <p>
                样本年份 {{ examPlan.past_exam_stats.sample_years.join("、") }}
                （{{ examPlan.past_exam_stats.year_count }} 个年份、{{
                  examPlan.past_exam_stats.question_count
                }}
                条题目记录，非去重题量）
              </p>
              <p v-if="examPlan.past_exam_stats.distinct_exam_question_count !== null">
                独立真题题量（去重后）：{{ examPlan.past_exam_stats.distinct_exam_question_count }} 道
              </p>
              <p v-else>独立真题题量：未统计（未完成跨文档去重）</p>
              <ul v-if="examPlan.past_exam_stats.record_role_distribution.length" aria-label="材料角色分布">
                <li v-for="item in examPlan.past_exam_stats.record_role_distribution" :key="item.key">
                  {{ item.label }}：{{ item.count }} 条题目记录（{{ item.source_count }} 份材料）
                </li>
              </ul>
              <ul v-if="examPlan.past_exam_stats.year_coverage.length">
                <li v-for="item in examPlan.past_exam_stats.year_coverage" :key="item.year">
                  {{ item.year }}：{{ item.count }} 条题目记录
                </li>
              </ul>
              <p v-if="examPlan.past_exam_stats.type_distribution.length">全部材料题型记录</p>
              <ul v-if="examPlan.past_exam_stats.type_distribution.length">
                <li v-for="item in examPlan.past_exam_stats.type_distribution" :key="item.key">
                  {{ item.label }}：{{ item.count }} 条题目记录
                </li>
              </ul>
              <p v-if="examPlan.past_exam_stats.paper_type_distribution.length">仅真题卷题型记录</p>
              <ul v-if="examPlan.past_exam_stats.paper_type_distribution.length">
                <li v-for="item in examPlan.past_exam_stats.paper_type_distribution" :key="item.key">
                  {{ item.label }}：{{ item.count }} 条题目记录
                </li>
              </ul>
            </div>
            <ol v-if="examPlan.knowledge_points.length" class="exam-plan-points">
              <li v-for="(point, index) in examPlan.knowledge_points" :key="point.topic + index">
                <strong>【第 {{ point.layer }} 层】{{ point.topic }}</strong>
                <small v-if="point.order_reasons.length">
                  （{{ point.order_reasons.join("、") }}）
                </small>
                <ul>
                  <li v-for="(loc, locIndex) in point.material_locations.slice(0, 3)" :key="locIndex">
                    《{{ loc.source_title }}》{{ examLocatorLabel(loc.locator_type, loc.locator_start) }}
                  </li>
                  <li v-for="question in point.questions.slice(0, 4)" :key="question.question_id">
                    真题 {{ question.question_id }}<template v-if="question.year">（{{ question.year }}）</template>
                  </li>
                </ul>
              </li>
            </ol>
            <div
              v-else-if="examPlan.past_exam_stats.question_groups.length"
              class="exam-plan-groups"
            >
              <p class="empty-line">
                当前历年题语料没有可按知识点归组的标题；以下题组是仅有的客观结构，题型不是知识点。
              </p>
              <ul>
                <li v-for="group in examPlan.past_exam_stats.question_groups" :key="group.source_id">
                  《{{ group.source_title }}》
                  <template v-if="group.year">（{{ group.year }}）</template>
                  ：共 {{ group.question_count || group.questions.length }} 条题目记录（{{ examDocumentRoleLabel(group.document_role) }}）
                  <small v-if="group.questions.length">
                    代表题号：{{ group.questions.map((q) => q.question_id).join("、") }}
                  </small>
                </li>
              </ul>
            </div>
            <ul v-if="examPlan.review_suggestions.length" class="exam-plan-suggestions">
              <li v-for="suggestion in examPlan.review_suggestions" :key="suggestion">
                {{ suggestion }}
              </li>
            </ul>
            <div v-if="examPlan.uncovered_items.length" class="note note-warn exam-plan-uncovered">
              <h4>未覆盖内容</h4>
              <ul>
                <li v-for="item in examPlan.uncovered_items" :key="item">{{ item }}</li>
              </ul>
            </div>
            <p class="exam-plan-boundary">{{ examPlan.ai_sample_policy }}</p>
          </div>
        </details>

        <details v-if="result" class="evidence-group">
          <summary>
            <span>B站延伸学习</span>
            <span class="chip">{{ externalResources.length }}</span>
          </summary>
          <p class="evidence-group-note">
            聚焦词只生成 B站匿名搜索入口；搜索结果未经本项目审核，也不属于仓库引用或回答证据。
          </p>
          <div class="evidence-body">
            <div v-if="externalResources.length" class="links">
              <a
                v-for="resource in externalResources"
                :key="resource.resource_id || resource.url"
                :href="resource.url"
                target="_blank"
                rel="noopener noreferrer"
                class="link-row"
              >
                <span>
                  <strong>{{ resource.title }}</strong>
                  <small>{{ resource.matched_topic }} </small>
                </span>
                <span aria-hidden="true">查看搜索结果</span>
              </a>
            </div>
            <p v-else class="empty-line">本次没有返回外部资源。</p>
          </div>
        </details>
      </div>

      <details v-if="finalDetails && result && !isRunning" class="evidence-group" aria-labelledby="feedback-heading">
        <summary>
          <span id="feedback-heading">回答反馈</span>
          <span v-if="feedbackSubmitted" class="chip chip-ok">已提交</span>
        </summary>
        <p class="evidence-group-note">反馈只进入待处理列表，不会自动修改知识库或后续回答。</p>
        <div class="evidence-body">
          <div v-if="!feedbackSubmitted" class="fb">
            <div class="seg" role="group" aria-label="回答反馈类型">
              <label v-for="option in feedbackOptions" :key="option[0]" class="seg-item">
                <input
                  v-model="feedbackType"
                  type="radio"
                  name="feedback-type"
                  :value="option[0]"
                />
                <span>{{ option[1] }}</span>
              </label>
            </div>
            <label class="visually-hidden" for="feedback-note">反馈说明</label>
            <textarea
              id="feedback-note"
              v-model="feedbackNote"
              class="fb-note"
              rows="2"
              maxlength="2000"
              placeholder="可选：简短说明，例如具体错误位置"
            ></textarea>
            <div class="fb-row">
              <button
                type="button"
                class="btn btn-primary"
                :disabled="!feedbackType || feedbackBusy"
                @click="sendFeedback"
              >
                {{ feedbackBusy ? "提交中" : "提交反馈" }}
              </button>
              <span v-if="feedbackError" class="note note-bad" role="alert">
                {{ feedbackError }}
              </span>
            </div>
          </div>
          <div v-else class="fb-row">
            <p class="empty-line">感谢反馈。修复问题后重新运行会生成新的回答尝试。</p>
            <button type="button" class="btn btn-quiet" @click="resetFeedback">再提交一条</button>
          </div>
        </div>
      </details>
    </template>
  </section>
</template>

<style>
.result-badges { display: flex; flex-wrap: wrap; align-items: center; gap: 5px; }

.result-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.result-actions .note {
  margin: 0;
  padding: 4px 8px;
  font-size: var(--fs-2xs);
}

/* 回答块：左侧色条区分证据来源，无卡片框。 */
.block {
  padding: 2px 0 2px 12px;
  border-left: 2px solid var(--line-strong);
}

.block-repository {
  border-left-color: var(--accent);
}

.block-user_material {
  border-left-color: var(--warn-line);
}

.block-personalized_analysis {
  border-left-color: var(--ok-line);
}

.block-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 7px;
  margin-bottom: 2px;
}

.block-head strong {
  font-size: var(--fs-xs);
  font-weight: 650;
}

.block-note {
  color: var(--text-soft);
  font-size: var(--fs-2xs);
}

.block-body {
  font-size: var(--fs-md);
  line-height: 1.75;
  overflow-wrap: anywhere;
}

.markdown-body > :first-child {
  margin-top: 0;
}

.markdown-body > :last-child {
  margin-bottom: 0;
}

.markdown-body p,
.markdown-body ul,
.markdown-body ol,
.markdown-body pre,
.markdown-body blockquote {
  margin: 0.55em 0;
}

.markdown-body blockquote {
  padding: 0.5rem 0.75rem;
  border-inline-start: 3px solid var(--accent);
  border-radius: var(--r-sm);
  background: var(--accent-wash);
  color: var(--text);
}

.markdown-body blockquote > p {
  margin: 0;
}

.markdown-body pre,
.markdown-body code {
  font-family: var(--font-mono);
}

.markdown-body pre {
  padding: 0.6rem 0.75rem;
  overflow-x: auto;
  background: var(--sunken);
  border: 1px solid var(--line);
  border-radius: var(--r-sm);
}

.markdown-body :not(pre) > code {
  padding: 0.08em 0.3em;
  background: var(--sunken);
  border-radius: var(--r-xs);
}

.markdown-body .katex-display {
  overflow-x: auto;
  overflow-y: hidden;
  margin: 0.75em 0;
}

.caret {
  display: inline-block;
  width: 2px;
  height: 1em;
  margin-left: 2px;
  vertical-align: -0.14em;
  background: var(--accent);
}

.caret[hidden] {
  display: none;
}

@media (prefers-reduced-motion: no-preference) {
  .caret {
    animation: caret 1.1s steps(2, jump-none) infinite;
  }

  @keyframes caret {
    50% {
      opacity: 0.2;
    }
  }
}

/* 证据区：可折叠，默认收起，避免抢走回答的注意力。 */
.evidence {
  display: grid;
  gap: 2px;
}

.evidence-group {
  border-top: 1px solid var(--line);
}

.evidence-group > summary {
  display: flex;
  align-items: center;
  gap: 7px;
  padding: 7px 2px;
  color: var(--text-muted);
  font-size: var(--fs-xs);
  font-weight: 600;
  list-style: none;
}

.evidence-group > summary::-webkit-details-marker {
  display: none;
}

.evidence-group > summary::before {
  content: "";
  width: 0;
  height: 0;
  flex: 0 0 auto;
  border-top: 4px solid transparent;
  border-bottom: 4px solid transparent;
  border-left: 5px solid currentColor;
}

.evidence-group[open] > summary::before {
  transform: rotate(90deg);
}

.evidence-group > summary:hover {
  color: var(--text);
}

.evidence-group-note {
  padding: 0 2px 8px;
  color: var(--text-soft);
  font-size: var(--fs-2xs);
  line-height: 1.55;
}

.evidence-body {
  padding-bottom: 10px;
}

/* 备考复习计划：系统生成的结构化统计，紧凑列表，不做落地页造型。 */
.exam-plan {
  display: grid;
  gap: 9px;
  font-size: var(--fs-xs);
}

.exam-plan-path {
  display: grid;
  gap: 2px;
}

.exam-plan-chain {
  color: var(--text-muted);
  font-size: var(--fs-2xs);
}

.exam-plan-stats ul,
.exam-plan-points ul,
.exam-plan-suggestions {
  margin: 4px 0 0;
  padding-left: 18px;
  display: grid;
  gap: 3px;
  color: var(--text-soft);
}

.exam-plan-points > li + li,
.exam-plan-suggestions li + li {
  margin-top: 5px;
}

/* 题组：语料没有知识点标题时的客观回退结构。 */
.exam-plan-groups ul {
  margin: 4px 0 0;
  padding-left: 18px;
  display: grid;
  gap: 4px;
  color: var(--text-soft);
}

.exam-plan-groups small {
  color: var(--text-muted);
}

.exam-plan-uncovered h4 {
  font-size: var(--fs-xs);
  font-weight: 650;
  margin-bottom: 4px;
}

.exam-plan-boundary {
  color: var(--text-muted);
  font-size: var(--fs-2xs);
  line-height: 1.55;
}

/* 引用：两列网格，紧凑。 */
.cites {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(232px, 1fr));
  gap: 6px;
}

.cite {
  display: grid;
  gap: 2px;
  min-width: 0;
  padding: 7px 9px;
  border-radius: var(--r-sm);
  background: var(--sunken);
}

.cite strong {
  font-size: var(--fs-xs);
  font-weight: 650;
}

.cite span {
  color: var(--text-muted);
  font-size: var(--fs-2xs);
}

.cite code {
  color: var(--text-soft);
  font-size: var(--fs-2xs);
  overflow-wrap: anywhere;
}

/* 外部资源：行式链接。 */
.links {
  display: grid;
  gap: 4px;
}

.link-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 7px 9px;
  border: 1px solid var(--line);
  border-radius: var(--r-sm);
  background: var(--raised);
  text-decoration: none;
}

.link-row:hover {
  border-color: var(--accent);
}

.link-row > span:first-child {
  display: grid;
  gap: 1px;
  min-width: 0;
}

.link-row strong {
  font-size: var(--fs-xs);
  font-weight: 650;
}

.link-row small,
.link-row > span:last-child {
  color: var(--text-muted);
  font-size: var(--fs-2xs);
}

.link-row > span:last-child {
  flex: 0 0 auto;
  margin-left: auto;
  color: var(--accent);
}

.empty-line {
  color: var(--text-muted);
  font-size: var(--fs-xs);
}

/* 反馈：一行分段 + 可选备注。 */
.fb {
  display: grid;
  gap: 7px;
}

.fb-row {
  display: flex;
  align-items: center;
  gap: 7px;
}

.fb-note {
  min-height: 46px;
}

.flow-trace {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin: 0;
  list-style: none;
  /* 限高内滚：完成瞬间整段揭示全部 trace，也不会把记录区顶得一泻千里地跳动；
     滚到边界不 chaining，内滚不会突然带动整页。 */
  max-height: 240px;
  overflow-y: auto;
  overscroll-behavior: contain;
}

.flow-step {
  border: 1px solid transparent;
  border-radius: var(--r-sm);
  padding: 6px 8px;
  color: var(--text-muted);
  font-size: var(--fs-xs);
}

.flow-result summary {
  cursor: pointer;
  color: var(--accent);
  font-size: var(--fs-xs);
}

.flow-result pre {
  margin: 6px 0 0;
  padding: 8px;
  border-radius: var(--r-sm);
  background: var(--sunken);
  color: var(--text);
  font-family: var(--font-mono);
  font-size: var(--fs-2xs);
  overflow: auto;
  white-space: pre-wrap;
}

@media (max-width: 719px) {
  .cites {
    grid-template-columns: 1fr;
  }
}

/* 低矮窗口：trace 列表限高更紧。 */
@media (max-height: 640px) {
  .flow-trace {
    max-height: 22vh;
  }
}
</style>
