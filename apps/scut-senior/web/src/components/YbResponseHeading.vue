<script setup lang="ts">
defineProps<{ showThinking: boolean; hasAnswer?: boolean; streamPhase?: string }>();
</script>
<template>
<h2 class="run-head-label">
        <span class="yb-mark" :class="{ 'yb-mark-recalling': showThinking }" role="img" aria-label="Yb"></span>
        <span v-if="showThinking" class="recalling-status" role="status" aria-live="polite">
          <span class="visually-hidden">正在回忆…</span>
          <span aria-hidden="true"><span
            v-for="(glyph, index) in Array.from('正在回忆…')"
            :key="index"
            class="recalling-glyph"
            :style="{ '--recall-index': index }"
          >{{ glyph }}</span></span>
        </span>
        <span v-else-if="hasAnswer">有话说</span>
        <span v-else-if="streamPhase === 'interrupted'">本轮已中止</span>
        <span v-else-if="streamPhase === 'failed'">本轮未完成</span>
      </h2>
</template>
<style>
.run {
  display: grid;
  gap: 10px;
}

.run-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 5px;
  padding-bottom: 7px;
  border-bottom: 1px solid var(--line);
}

.run-head-label {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-right: auto;
  color: var(--text-muted);
  font-size: var(--fs-sm);
  font-weight: 600;
  line-height: 1.35;
}

/* Yb: the user-provided silhouette with its cyan wedge preserved.
   Real APNG (continuous alpha 28%–100%, 2.16s left-to-right wave).
   The recalling glyphs use the same rhythm and only opacity changes.
   The answer header always uses the static transparent mark. */
:root {
  --yb-static: url("../assets/yb/yb-light.png");
  --yb-recalling: url("../assets/yb/yb-recalling-light.png");
}

:root[data-theme="dark"] {
  --yb-static: url("../assets/yb/yb-dark.png");
  --yb-recalling: url("../assets/yb/yb-recalling-dark.png");
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --yb-static: url("../assets/yb/yb-dark.png");
    --yb-recalling: url("../assets/yb/yb-recalling-dark.png");
  }
}

.yb-mark {
  display: inline-block;
  width: 32px;
  height: 20px;
  flex: none;
  background-image: var(--yb-static);
  background-repeat: no-repeat;
  background-position: center;
  background-size: contain;
}

.yb-mark-recalling {
    background-image: var(--yb-recalling);
  }

.recalling-glyph {
    animation: recall-opacity 2160ms linear infinite;
    animation-delay: calc(-1080ms + var(--recall-index) * 180ms);
  }

  /* Samples of one cosine cycle, shared with the logo's 36 APNG frames.
     Advancing per-glyph phase means the visible crest sweeps left to right. */
  @keyframes recall-opacity {
    0%, 100% { opacity: 1; }
    10%, 90% { opacity: .931; }
    20%, 80% { opacity: .751; }
    30%, 70% { opacity: .529; }
    40%, 60% { opacity: .349; }
    50% { opacity: .28; }
  }

/* Explicit app-level choice: these two gentle opacity cues remain visible even
   when Windows disables general UI transitions. Leave all other motion alone. */
@media (prefers-reduced-motion: reduce) {
  .recalling-status .recalling-glyph {
    animation-duration: 2160ms !important;
    animation-iteration-count: infinite !important;
  }
}
</style>
