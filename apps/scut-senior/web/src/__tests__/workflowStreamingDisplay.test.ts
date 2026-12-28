// @vitest-environment jsdom
import { createApp, h, nextTick, ref } from "vue";
import { afterEach, describe, expect, it, vi } from "vitest";
import WorkflowResult from "../components/WorkflowResult.vue";
import workflowResultSource from "../components/WorkflowResult.vue?raw";
import { createInitialWorkflowStreamState, type WorkflowStreamState } from "../workflowStream";

let app: ReturnType<typeof createApp> | undefined;
let root: HTMLElement | undefined;
afterEach(() => {
  app?.unmount();
  root?.remove();
  vi.useRealTimers();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

function mount(reducedMotion = false, initial?: WorkflowStreamState) {
  const matchMedia = vi.fn(() => ({
    matches: reducedMotion,
    addEventListener: vi.fn(), removeEventListener: vi.fn(),
  }));
  vi.stubGlobal("matchMedia", matchMedia);
  const stream = ref<WorkflowStreamState>(initial ?? createInitialWorkflowStreamState());
  const running = ref(!initial);
  root = document.createElement("div");
  document.body.append(root);
  app = createApp({
    render: () => h(WorkflowResult, { result: null, streamState: stream.value, isRunning: running.value }),
  });
  app.mount(root);
  return {
    stream, running, el: root,
    text: () => Array.from(root!.querySelectorAll(".markdown-body")).map((el) => el.textContent!.trim()),
  };
}
describe("WorkflowResult live presentation", () => {
  it("shows a thinking status before first real answer even after trace starts", async () => {
    const ui = mount();
    expect(ui.el.querySelector(".recalling-status")?.textContent).toContain("正在回忆");
    expect(ui.el.querySelector(".yb-mark")?.getAttribute("aria-label")).toBe("Yb");
    expect(ui.el.querySelectorAll(".yb-mark")).toHaveLength(1);
    expect(ui.el.querySelector(".yb-mark-recalling")).not.toBeNull();
    const glyphs = [...ui.el.querySelectorAll<HTMLElement>(".recalling-glyph")];
    expect(glyphs.map((glyph) => glyph.textContent).join("")).toBe("正在回忆…");
    expect(glyphs.map((glyph) => glyph.style.getPropertyValue("--recall-index"))).toEqual(["0", "1", "2", "3", "4"]);
    expect(ui.el.querySelector(".recalling-status .visually-hidden")?.textContent).toBe("正在回忆…");
    expect(glyphs[0]?.parentElement?.getAttribute("aria-hidden")).toBe("true");
    expect(ui.el.querySelector(".run-head")?.textContent).not.toContain("Yb");
    expect(ui.el.querySelector(".run-head")?.textContent).not.toContain("老学长");
    ui.stream.value = { ...ui.stream.value, phase: "running" };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")?.getAttribute("role")).toBe("status");
    ui.stream.value = { ...ui.stream.value, answerBlocks: [{ type: "repository", content: "  " }] };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).not.toBeNull();
    expect(ui.text()).toEqual([]);
  });

  it("restores the historical 2-character/70ms live rhythm and never replays earlier blocks", async () => {
    vi.useFakeTimers();
    const ui = mount();
    const first = "矩阵的秩等于非零奇异值的数量。".repeat(4);
    ui.stream.value = { ...ui.stream.value, phase: "running", answerBlocks: [{ type: "repository", content: first }] };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.el.querySelector(".yb-mark-recalling")).toBeNull();
    expect(ui.el.querySelectorAll(".recalling-glyph")).toHaveLength(0);
    expect(ui.el.querySelector(".run-head")?.textContent).toContain("有话说");
    expect(ui.el.querySelectorAll(".yb-mark")).toHaveLength(1);
    expect(ui.text()[0]).toBe(first.slice(0, 2));
    expect(ui.el.querySelectorAll(".caret")).toHaveLength(1);
    await vi.advanceTimersByTimeAsync(69);
    await nextTick();
    expect(ui.text()[0]).toBe(first.slice(0, 2));
    await vi.advanceTimersByTimeAsync(1);
    await nextTick();
    expect(ui.text()[0]).toBe(first.slice(0, 4));
    const second = "补充例子：".repeat(8);
    ui.stream.value = { ...ui.stream.value, answerBlocks: [{ type: "repository", content: first }, { type: "general", content: second }] };
    await nextTick();
    expect(ui.text()[0]).toBe(first);
    expect(ui.text()[1]).toBe(second.slice(0, 2));
    expect(ui.el.querySelectorAll(".caret")).toHaveLength(1);
    await vi.advanceTimersByTimeAsync(70);
    await nextTick();
    expect(ui.text()[1]).toBe(second.slice(0, 4));
    await vi.advanceTimersByTimeAsync(second.length * 70);
    await nextTick();
    expect(ui.text()).toEqual([first, second]);
  });

  it("flushes immediately on cancellation or error and bounds the successful finishing tail", async () => {
    vi.useFakeTimers();
    const ui = mount();
    const content = "第一段已经收到。".repeat(100);
    ui.stream.value = { ...ui.stream.value, phase: "running", answerBlocks: [{ type: "general", content }] };
    await nextTick();
    expect(ui.text()[0]!.length).toBeLessThan(content.length);
    ui.stream.value = { ...ui.stream.value, phase: "interrupted", error: { code: "client_interrupted", detail: "已取消" } };
    await nextTick();
    expect(ui.text()).toEqual([content]);
    expect(ui.el.querySelector(".caret")).toBeNull();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.el.textContent).toContain("已取消");
    expect(vi.getTimerCount()).toBe(0);

    ui.stream.value = { ...createInitialWorkflowStreamState(), phase: "running" };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).not.toBeNull();
    ui.stream.value = { ...ui.stream.value, phase: "failed", error: { code: "stream_request_failed", detail: "连接失败" } };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.el.querySelector(".yb-mark-recalling")).toBeNull();
    expect(ui.el.querySelector(".run-head")?.textContent).toContain("本轮未完成");
    expect(ui.el.textContent).toContain("连接失败");

    ui.stream.value = { ...createInitialWorkflowStreamState(), phase: "running", answerBlocks: [{ type: "general", content }] };
    await nextTick();
    ui.stream.value = { ...ui.stream.value, phase: "completed" };
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.text()[0]!.length).toBeLessThan(content.length);
    await vi.advanceTimersByTimeAsync(1260);
    await nextTick();
    expect(ui.text()).toEqual([content]);
    expect(ui.el.querySelector(".caret")).toBeNull();
    expect(vi.getTimerCount()).toBe(0);
  });

  it("keeps the bounded effect when answer deltas and terminal arrive in one render", async () => {
    vi.useFakeTimers();
    const ui = mount();
    const content = "本轮检索得到的答案。".repeat(150);
    ui.stream.value = { ...ui.stream.value, phase: "completed", answerBlocks: [{ type: "general", content }] };
    ui.running.value = false;
    await nextTick();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.text()[0]!.length).toBeGreaterThan(0);
    const initial = ui.text()[0]!.length;
    expect(initial).toBeLessThan(content.length);
    await vi.advanceTimersByTimeAsync(350);
    await nextTick();
    expect(ui.text()[0]!.length).toBeGreaterThan(initial);
    expect(ui.text()[0]!.length).toBeLessThan(content.length);
    await vi.advanceTimersByTimeAsync(910);
    await nextTick();
    expect(ui.text()).toEqual([content]);
    expect(vi.getTimerCount()).toBe(0);
  });

  it("retains the historical minimum 2-character step for short output without splitting surrogate pairs", async () => {
    vi.useFakeTimers();
    const ui = mount();
    const content = "矩🌟阵学习";
    ui.stream.value = { ...ui.stream.value, phase: "completed", answerBlocks: [{ type: "general", content }] };
    ui.running.value = false;
    await nextTick();
    expect(ui.text()[0]).toBe("矩🌟");
    expect(ui.text()[0]).not.toMatch(/[\uD800-\uDBFF]$/);
    await vi.advanceTimersByTimeAsync(140);
    await nextTick();
    expect(ui.text()).toEqual([content]);
    expect(vi.getTimerCount()).toBe(0);
  });

  it("uses the historic remaining/18 acceleration on the first terminal tick", async () => {
    vi.useFakeTimers();
    const ui = mount();
    const content = "学".repeat(2000);
    ui.stream.value = { ...ui.stream.value, phase: "completed", answerBlocks: [{ type: "general", content }] };
    ui.running.value = false;
    await nextTick();
    expect(ui.text()[0]!.length).toBe(2);
    await vi.advanceTimersByTimeAsync(70);
    await nextTick();
    expect(ui.text()[0]!.length).toBe(2 + Math.ceil((2000 - 2) / 18));
    await vi.advanceTimersByTimeAsync(1190);
    await nextTick();
    expect(ui.text()).toEqual([content]);
  });

  it("preserves the current Markdown/KaTeX renderer and never replays historical content", async () => {
    vi.useFakeTimers();
    const content = "**结论**：$x^2$。";
    const ui = mount(false, { ...createInitialWorkflowStreamState(), phase: "completed",
      answerBlocks: [{ type: "repository", content }] });
    await nextTick();
    expect(ui.el.querySelector(".markdown-body strong")?.textContent).toBe("结论");
    expect(ui.el.querySelector(".markdown-body .katex")).not.toBeNull();
    expect(ui.el.querySelector(".caret")).toBeNull();
    expect(ui.el.querySelector(".recalling-status")).toBeNull();
    expect(ui.el.querySelector(".yb-mark-recalling")).toBeNull();
    expect(ui.el.querySelector(".run-head")?.textContent).toContain("有话说");
    expect(vi.getTimerCount()).toBe(0);
  });

  it("defines transparent mark assets for both explicit and system themes and only animates recalling with motion allowed", () => {
    expect(workflowResultSource).toContain('--yb-static: url("../assets/yb/yb-light.png")');
    expect(workflowResultSource).toContain('--yb-static: url("../assets/yb/yb-dark.png")');
    expect(workflowResultSource).toContain('--yb-recalling: url("../assets/yb/yb-recalling-light.png")');
    expect(workflowResultSource).toContain('--yb-recalling: url("../assets/yb/yb-recalling-dark.png")');
    expect(workflowResultSource).toContain(':root[data-theme="dark"]');
    expect(workflowResultSource).toContain(':root:not([data-theme="light"])');
    expect(workflowResultSource).toMatch(/@media \(prefers-reduced-motion: no-preference\)\s*\{\s*\.yb-mark-recalling\s*\{\s*background-image: var\(--yb-recalling\)/);
    expect(workflowResultSource).not.toContain('thinking-dots');
    expect(workflowResultSource).toMatch(/\.recalling-glyph\s*\{\s*animation: recall-opacity 2160ms linear infinite;/);
    expect(workflowResultSource).toContain('animation-delay: calc(-1080ms + var(--recall-index) * 180ms)');
    expect(workflowResultSource).toContain('50% { opacity: .28; }');
  });

  it("honors reduced motion and renders previous answers without replay", async () => {
    vi.useFakeTimers();
    const ui = mount(true);
    const content = "内容不因降低动态效果而丢失。".repeat(8);
    ui.stream.value = { ...ui.stream.value, phase: "running", answerBlocks: [{ type: "general", content }] };
    await nextTick();
    expect(ui.text()).toEqual([content]);
    expect(vi.getTimerCount()).toBe(0);
    ui.running.value = false;
    await nextTick();
    expect(ui.el.querySelector(".caret")).toBeNull();
    expect(ui.text()).toEqual([content]);
  });
});
