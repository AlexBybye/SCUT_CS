import type { HelpLevel, WorkflowPayloadMap, WorkflowType } from "./contracts";

export interface WorkflowRoute {
  workflowType: WorkflowType;
  confidence: null;
  reason: string;
}

export interface WorkflowFieldDraft {
  syllabus: string;
  examDate: string;
  availableHours?: number;
  goals: string[];
  weakTopics: string[];
  userAnswer: string;
  helpLevel: HelpLevel;
  problemSource: string;
  originalAnswer: string;
  referenceAnswer: string;
  reviewFocus: string;
  materialTitle: string;
  readingGoal: string;
}

/** Legacy callers can supply an explicit form. Text no longer selects a workflow. */
export function routeWorkflow(_input: string, form: WorkflowType = "knowledge_qa"): WorkflowRoute {
  return { workflowType: form, confidence: null, reason: "仅由学生选择输入形式" };
}

export function buildRoutedWorkflowPayload<T extends WorkflowType>(
  workflowType: T,
  input: string,
  fields: WorkflowFieldDraft,
): WorkflowPayloadMap[T] {
  switch (workflowType) {
    case "knowledge_qa":
      return { question: input } as WorkflowPayloadMap[T];
    case "exam_review":
      return {
        syllabus: fields.syllabus,
        exam_date: fields.examDate,
        available_hours: fields.availableHours,
        goals: fields.goals,
        weak_topics: fields.weakTopics,
      } as WorkflowPayloadMap[T];
    case "problem_tutor":
      return {
        problem: input,
        user_answer: fields.userAnswer,
        help_level: fields.helpLevel,
        problem_source: fields.problemSource,
      } as WorkflowPayloadMap[T];
    case "mistake_review":
      return {
        problem: input,
        original_answer: fields.originalAnswer,
        reference_answer: fields.referenceAnswer,
        review_focus: fields.reviewFocus,
      } as WorkflowPayloadMap[T];
    case "temporary_material_reading":
      return {
        material_title: fields.materialTitle,
        material_text: input,
        reading_goal: fields.readingGoal,
      } as WorkflowPayloadMap[T];
    default:
      throw new Error(`不支持的 workflow_type: ${String(workflowType)}`);
  }
}
