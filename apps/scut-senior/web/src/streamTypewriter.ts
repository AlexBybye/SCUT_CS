import { computed, onBeforeUnmount, ref, watch, type ComputedRef } from "vue";

const TICK_MS = 70;
const LIVE_STEP = 2;
const FINISH_TICKS = 18;
export type TypewriterMode = "live" | "completed" | "static";

/**
 * Restores the historical typewriter (4faf5a0f, 04c0b983, 5be028a9):
 * 2 characters / 70ms during generation; accelerate by remaining / 18 on
 * successful completion. The original taper is deliberately not a fixed
 * 18-tick deadline: it decelerates naturally instead of dumping the last page.
 * A local fresh-run marker also covers a lazy component mounting after the
 * terminal event. Never replay a historical answer.
 */
export function useStreamTypewriter(
  target: ComputedRef<string>,
  blockKey: ComputedRef<string>,
  mode: ComputedRef<TypewriterMode>,
  fresh = computed(() => false),
) {
  const typedLength = ref(0);
  const media = typeof window === "undefined" || typeof window.matchMedia !== "function"
    ? null : window.matchMedia("(prefers-reduced-motion: reduce)");
  const reduced = ref(media?.matches ?? false);
  let typeTimer: ReturnType<typeof setInterval> | null = null;
  let typewriterFinishing = false;
  let sawLive = fresh.value;
  let lastKey = "";
  let previousTarget = "";

  function stopTypeTimer(): void {
    if (typeTimer !== null) clearInterval(typeTimer);
    typeTimer = null;
    typewriterFinishing = false;
  }

  function advance(step: number): void {
    const text = target.value;
    let end = Math.min(text.length, typedLength.value + step);
    // Preserve the historic UTF-16 step but never reveal half a surrogate pair.
    if (end < text.length && /[\uD800-\uDBFF]/.test(text.charAt(end - 1))
        && /[\uDC00-\uDFFF]/.test(text.charAt(end))) end += 1;
    typedLength.value = end;
  }

  function beginFinishing(): void {
    if (typewriterFinishing) return;
    typewriterFinishing = true;
  }

  function tick(): void {
    const remaining = target.value.length - typedLength.value;
    if (remaining > 0) {
      if (typewriterFinishing) {
        // 5be028a9: Math.max(2, Math.ceil(remaining / 18)).
        advance(Math.max(LIVE_STEP, Math.ceil(remaining / FINISH_TICKS)));
      } else {
        advance(LIVE_STEP);
      }
    }
    if (typedLength.value >= target.value.length) {
      if (typewriterFinishing) sawLive = false;
      stopTypeTimer();
    }
  }

  function sync(): void {
    const currentMode = mode.value;
    if (currentMode === "live") sawLive = true;
    if (blockKey.value !== lastKey || !target.value.startsWith(previousTarget.slice(0, typedLength.value))) {
      stopTypeTimer();
      lastKey = blockKey.value;
      typedLength.value = 0;
    }
    previousTarget = target.value;
    if (!target.value) {
      typedLength.value = 0;
      stopTypeTimer();
      return;
    }
    if (currentMode === "static" || (currentMode === "completed" && !sawLive)
        || reduced.value || typeof window === "undefined") {
      stopTypeTimer();
      typedLength.value = target.value.length;
      if (currentMode !== "live") sawLive = false;
      return;
    }
    if (currentMode === "live" && typewriterFinishing) stopTypeTimer();
    if (typedLength.value >= target.value.length) {
      if (currentMode === "completed") sawLive = false;
      stopTypeTimer();
      return;
    }
    if (currentMode === "completed") beginFinishing();
    if (typeTimer === null) {
      // Do not leave the new thinking state on-screen for the first 70ms.
      if (typedLength.value === 0) advance(LIVE_STEP);
      if (typedLength.value < target.value.length) typeTimer = setInterval(tick, TICK_MS);
      else {
        if (typewriterFinishing) sawLive = false;
        stopTypeTimer();
      }
    }
  }

  function onMotion(event: MediaQueryListEvent): void { reduced.value = event.matches; }
  media?.addEventListener?.("change", onMotion);
  watch([target, blockKey, mode, reduced], sync, { immediate: true });
  onBeforeUnmount(() => {
    stopTypeTimer();
    media?.removeEventListener?.("change", onMotion);
  });
  return computed(() => target.value.slice(0, typedLength.value));
}
