<script setup lang="ts">
import { computed, onBeforeUnmount, ref, watch } from "vue";
import type { TraceEvent } from "../contracts";
import { createBottomFollower } from "../scrollFollow";

const props = defineProps<{ events: TraceEvent[]; active: boolean; fresh: boolean }>();
const count = ref(0);
const lingering = ref(false);
const scroller = ref<HTMLElement | null>(null);
const pinned = ref(true);
const follower = createBottomFollower(() => scroller.value, 500, { shouldFollow: () => pinned.value });
let seenLive = props.active || props.fresh;
let timer: ReturnType<typeof setTimeout> | null = null;
let terminalHoldDone = false;
let wasActive = props.active;
const media = typeof window === "undefined" || typeof window.matchMedia !== "function"
  ? null : window.matchMedia("(prefers-reduced-motion: reduce)");
const reduced = ref(media?.matches ?? false);
const visible = computed(() => props.events.slice(0, count.value));
const show = computed(() => props.events.length > 0 && (props.active || count.value < props.events.length || lingering.value));

function clearTimer(): void {
  if (timer !== null) clearTimeout(timer);
  timer = null;
}
function onScroll(): void {
  const el = scroller.value;
  if (el) pinned.value = el.scrollHeight - el.scrollTop - el.clientHeight <= 32;
}
function sync(): void {
  // More real events arriving in the same live interval must not restart
  // the dwell time for an event already being presented.
  if (timer !== null && props.active && wasActive && !reduced.value) return;
  wasActive = props.active;
  clearTimer();
  if (props.active || props.fresh) seenLive = true;
  const total = props.events.length;
  count.value = Math.min(count.value, total);
  if (!total) {
    lingering.value = false;
    terminalHoldDone = false;
    return;
  }
  if (!seenLive || reduced.value || typeof window === "undefined") {
    count.value = total;
    lingering.value = false;
    return;
  }
  // First real event is immediate. Never fabricate a node or skip order.
  if (count.value === 0) count.value = 1;
  if (count.value < total) {
    lingering.value = false;
    const delay = props.active ? Math.random() * 2000
      : Math.min(250, Math.max(80, 1400 / (total - count.value)));
    timer = setTimeout(() => {
      timer = null;
      count.value += 1;
      sync();
    }, delay);
  } else if (!props.active && !terminalHoldDone) {
    // Briefly keep the final real event visible before the full record remains
    // available in the existing evidence disclosure.
    lingering.value = true;
    timer = setTimeout(() => {
      lingering.value = false;
      terminalHoldDone = true;
      timer = null;
    }, 350);
  }
}
watch([() => props.events.length, () => props.active, () => props.fresh, reduced], sync, { immediate: true });
watch(show, (value) => {
  if (value) { pinned.value = true; follower.force(); follower.start(); }
  else follower.stop();
}, { immediate: true });
function onMotion(event: MediaQueryListEvent): void { reduced.value = event.matches; }
media?.addEventListener?.("change", onMotion);
onBeforeUnmount(() => {
  clearTimer();
  follower.stop();
  media?.removeEventListener?.("change", onMotion);
});
</script>

<template>
  <section v-if="show" class="flow" aria-label="实时处理记录">
    <div class="flow-head">
      <span v-if="active || count < events.length" class="flow-dots" aria-hidden="true"><i></i><i></i><i></i></span>
      <span class="flow-label">Trace · 处理记录</span>
    </div>
    <ol ref="scroller" class="flow-trace" @scroll.passive="onScroll">
      <li v-for="(event, index) in visible" :key="event.event_id" class="flow-step"
          :class="{ 'flow-step-on': index === count - 1 }">
        <div class="flow-step-row">
          <strong>{{ event.node }}</strong>
          <span>{{ event.status }} · {{ event.duration_ms }} ms</span>
        </div>
      </li>
    </ol>
  </section>
</template>

<style>
.flow { display: flex; flex-direction: column; gap: 8px; margin: 3px 0; padding: 10px 12px; border: 1px solid var(--line); border-radius: var(--r-sm); background: var(--sunken); }
.flow-head { display: flex; align-items: center; gap: 8px; }
.flow-dots { display: inline-flex; align-items: center; gap: 4px; }
.flow-dots i { width: 5px; height: 5px; border-radius: 50%; background: var(--accent); }
.flow-dots i:nth-child(2) { animation-delay: .2s; }
.flow-dots i:nth-child(3) { animation-delay: .4s; }
.flow-label { font-size: var(--fs-xs); font-weight: 700; white-space: nowrap; }
.flow .flow-trace { padding: 0; }
.flow-step-on { border-color: color-mix(in srgb, var(--accent) 30%, transparent); background: var(--raised); color: var(--text); }
.flow-step-row { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
.flow-step-row strong { font-family: var(--font-mono); font-weight: 650; }
.flow-step-row > span { color: var(--text-soft); }
.flow-step-row .flow-result { flex-basis: 100%; }
@media (prefers-reduced-motion: no-preference) {
  .flow-dots i { animation: flow-dot-breathe 1.2s ease-in-out infinite; }
  .flow-dots i:nth-child(2) { animation-delay: .2s; }
  .flow-dots i:nth-child(3) { animation-delay: .4s; }
  .flow-step-on { animation: flow-enter .25s ease-out; }
  @keyframes flow-dot-breathe { 0%, 100% { opacity: .25; transform: translateY(0); } 50% { opacity: 1; transform: translateY(-2px); } }
  @keyframes flow-enter { from { opacity: .45; transform: translateY(3px); } to { opacity: 1; transform: translateY(0); } }
}
</style>
