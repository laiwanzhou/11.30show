<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { milestones } from '../data/projects'

const section = ref(null)
const stage = ref(null)
const active = ref(0)
const pinned = ref(false)
const last = milestones.length - 1
// 每段开始和结束时留出一小段阅读距离，滚轮也能停在完整的节点上。
const hold = .1
// 首尾节点也各有一整段停留时间，避免最后一次滚动直接带出产品目录。
const distance = last + 2 * hold
let frame = 0
let inset = 0
let travel = 0
let resize
const motion = matchMedia('(prefers-reduced-motion: reduce)')

function update() {
  frame = 0
  if (!pinned.value) return
  const offset = inset - section.value.getBoundingClientRect().top
  const position = Math.max(0, Math.min(last, offset / travel * distance - hold))
  const index = Math.floor(position)
  const part = Math.max(0, Math.min(1, (position - index - hold) / (1 - 2 * hold)))
  // 节点之间连续移动，靠近年份时自然减速。
  const progress = index + part * part * (3 - 2 * part)
  active.value = Math.round(position)
  stage.value.style.setProperty('--step', progress)
}

function schedule() {
  if (pinned.value && !frame) frame = requestAnimationFrame(update)
}

function measure() {
  const style = getComputedStyle(stage.value)
  travel = section.value.offsetHeight - stage.value.offsetHeight
  pinned.value = style.position === 'sticky' && travel > 0
  if (pinned.value) {
    inset = parseFloat(style.top)
    schedule()
  }
}

function goToYear(index) {
  const start = window.scrollY + section.value.getBoundingClientRect().top - inset
  window.scrollTo({ top: start + travel * (index + hold) / distance, behavior: 'smooth' })
}

onMounted(() => {
  measure()
  resize = new ResizeObserver(measure)
  resize.observe(section.value)
  resize.observe(stage.value)
  motion.addEventListener('change', measure)
  window.addEventListener('scroll', schedule, { passive: true })
})

onBeforeUnmount(() => {
  cancelAnimationFrame(frame)
  resize.disconnect()
  motion.removeEventListener('change', measure)
  window.removeEventListener('scroll', schedule)
})
</script>

<template>
  <section id="timeline" ref="section" class="timeline" aria-labelledby="timeline-title"
    :style="{ '--segments': last, '--distance': distance }">
    <div ref="stage" class="stage">
      <header class="shell">
        <h2 id="timeline-title">研发历程</h2>
        <span>示例时间轴</span>
      </header>

      <ol class="track">
        <li v-for="(item, index) in milestones" :key="item.year" :inert="pinned && active !== index">
          <div class="shell milestone">
            <div class="copy">
              <time :datetime="item.year">{{ item.year }}</time>
              <a :href="'#' + item.productId">
                {{ item.name }}
                <svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true">
                  <path d="M3 17 17 3M4 3H17V16" />
                </svg>
              </a>
            </div>
            <svg class="illustration" viewBox="0 0 780 520" aria-hidden="true">
              <use :href="'#catalog-art-' + item.productId" />
            </svg>
          </div>
        </li>
      </ol>

      <div class="shell controls" role="group" aria-label="研发年份">
        <div class="rail">
          <button v-for="(item, index) in milestones" :key="item.year" type="button"
            :aria-label="item.year + '年，' + item.name" :aria-current="index === active ? 'step' : undefined"
            :class="{ passed: index < active }" @click="goToYear(index)">
            {{ item.year }}
          </button>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.timeline {
  --panel: calc(100svh - var(--header-h));
  background: var(--ink-800);
}
.stage {
  --step: 0;
  padding-block: var(--section-pad);
  background: radial-gradient(ellipse at 70% 50%, #1b3f62, transparent 62%), var(--ink-800);
}
header { display: flex; gap: 1rem; align-items: baseline; justify-content: space-between; }
h2 { font-size: var(--step-4); }
header span { font-size: .9rem; color: var(--steel-dim); }
.milestone {
  display: grid;
  grid-template-columns: 40% 60%;
  align-items: center;
  padding-block: 2rem;
}
time {
  display: block;
  font: 500 clamp(3rem, 9vw, 8rem)/1 var(--font-display);
  font-variant-numeric: tabular-nums;
  letter-spacing: -.055em;
  color: var(--energy);
}
a {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-top: 1.25rem;
  width: fit-content;
  font-size: var(--step-2);
  color: var(--bone);
}
a svg { fill: none; stroke: currentColor; stroke-width: 1.5; transition: transform var(--medium) var(--ease); }
a:hover { color: var(--energy); }
a:hover svg { transform: translate(3px, -3px); }
.illustration { width: 100%; max-height: 22rem; }
.controls { display: none; }

/* 使用文档本身的滚动距离；高度不足或减少动态效果时按普通列表阅读。 */
@media (min-height: 540px) and (prefers-reduced-motion: no-preference) {
  .timeline { height: calc(var(--panel) + var(--distance) * max(640px, 88svh)); }
  .stage {
    position: sticky;
    top: var(--header-h);
    height: var(--panel);
    display: grid;
    grid-template-rows: auto minmax(0, 1fr) auto;
    grid-template-columns: minmax(0, 1fr);
    padding-block: clamp(1.5rem, 6svh, 5rem) clamp(1rem, 4.5svh, 4rem);
    overflow: clip;
  }
  h2 { font-size: clamp(2rem, min(4vw, 6.3svh), 4rem); }
  .track {
    display: flex;
    transform: translate3d(calc(-100% * var(--step)), 0, 0);
  }
  li { flex: 0 0 100%; min-width: 0; }
  .milestone { height: 100%; padding-block: 0; grid-template-rows: minmax(0, 1fr); }
  .copy { padding-left: 4%; }
  time { font-size: min(12vw, 21svh, 12rem); }
  a { font-size: clamp(1.5rem, min(2.7vw, 4.2svh), 2.65rem); }
  .illustration { height: 95%; max-height: 60svh; }
  .controls { display: block; }
  .rail {
    display: flex;
    position: relative;
    justify-content: space-between;
    margin-inline: 1.75rem;
    background: linear-gradient(90deg, transparent calc(50% - .5px), #92abc3 50%, transparent calc(50% + 1px))
      0 8px / calc(100% / var(--segments)) 10px repeat-x;
  }
  .rail::before, .rail::after {
    content: '';
    position: absolute;
    inset: 12px 0 auto;
    height: 2px;
    background: var(--line-strong);
  }
  .rail::after {
    background: var(--energy);
    transform-origin: left;
    transform: scaleX(calc(var(--step) / var(--segments)));
  }
  button {
    position: relative;
    z-index: 1;
    width: 3.5rem;
    padding: 1.8rem 0 .25rem;
    margin-inline: -1.75rem;
    color: var(--steel-dim);
    font-size: 1rem;
    font-variant-numeric: tabular-nums;
    transition: color var(--fast);
  }
  button::before {
    content: '';
    position: absolute;
    top: 13px;
    left: 50%;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #708da8;
    transform: translate(-50%, -50%);
    transition: box-shadow var(--medium), background var(--fast);
  }
  button.passed::before, button[aria-current]::before { background: var(--energy); }
  button[aria-current]::before {
    box-shadow: 0 0 0 7px #59dffd24, 0 0 18px var(--energy);
  }
  button[aria-current] { color: var(--signal); }
  @media (hover: hover) {
    button:hover { color: var(--bone); }
  }
}

@media (max-aspect-ratio: 1/1) and (min-height: 540px), (max-width: 660px) and (min-height: 540px) {
  .milestone { grid-template-columns: 1fr; grid-template-rows: auto minmax(0, 1fr); padding-top: 6svh; }
  .copy { padding-left: 0; display: flex; align-items: center; justify-content: space-between; }
  time { font-size: min(19vw, 12svh); }
  a { margin-top: 0; font-size: 1.3rem; gap: .65rem; }
  .illustration { max-height: 48svh; transform: scale(1.08); }
  button { font-size: .9rem; }
}
</style>
