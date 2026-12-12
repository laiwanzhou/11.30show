<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import SensorObject from './SensorObject.vue'
import EnergyField from './EnergyField.vue'
import { site } from '../data/projects'

const story = ref(null)
const interview = ref(null)
const video = ref(null)
const started = ref(false)
const playing = ref(false)
const error = ref(false)
let frame = 0
let videoObserver

function smoothStep(start, end, value) {
  const t = Math.min(1, Math.max(0, (value - start) / (end - start)))
  return t * t * (3 - 2 * t)
}

// 文案退场、器件移动、专访出现依次进行，停在中间也能看到完整画面。
function positionModel() {
  frame = 0
  const distance = Math.max(1, interview.value.offsetTop)
  const travel = Math.min(distance, Math.max(0, -story.value.getBoundingClientRect().top))
  const progress = travel / distance
  const style = story.value.style
  style.setProperty('--progress', smoothStep(.29, .72, progress))
  style.setProperty('--intro-alpha', 1 - smoothStep(.14, .32, progress))
  style.setProperty('--film-alpha', smoothStep(.68, .86, progress))
  style.setProperty('--intro-offset', travel + 'px')
  style.setProperty('--film-offset', travel - distance + 'px')
  style.setProperty('--intro-visibility', progress >= .32 ? 'hidden' : 'visible')
  style.setProperty('--film-visibility', progress <= .68 ? 'hidden' : 'visible')
  // 反向滚动时专访会原地淡出，位置观察器无法感知这一状态。
  if (playing.value && progress <= .68 && !document.fullscreenElement &&
      getComputedStyle(video.value).visibility === 'hidden') {
    video.value.pause()
  }
}

function scheduleModel() {
  if (!frame) frame = requestAnimationFrame(positionModel)
}

async function play() {
  error.value = false
  const player = video.value
  try {
    await player.play()
    player.focus({ preventScroll: true })
  } catch (reason) {
    if (reason.name !== 'AbortError') error.value = true
  }
}

onMounted(() => {
  positionModel()
  window.addEventListener('scroll', scheduleModel, { passive: true })
  window.addEventListener('resize', scheduleModel)
  videoObserver = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting && !document.fullscreenElement) video.value?.pause()
  })
  videoObserver.observe(video.value)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(frame)
  videoObserver?.disconnect()
  window.removeEventListener('scroll', scheduleModel)
  window.removeEventListener('resize', scheduleModel)
})
</script>

<template>
  <div ref="story" class="story" :class="{ playing }">
    <div class="stage">
      <div class="atmosphere"></div>
      <EnergyField />
      <SensorObject class="device" :paused="playing" />
    </div>

    <section id="cover" class="hero">
      <div class="copy">
        <p class="section-label">自供能人机接口</p>
        <h1>{{ site.principleLines[0] }}<br/><span>{{ site.principleLines[1] }}</span></h1>
        <p class="institute">{{ site.institute }}</p>
        <a class="primary" href="#interview">课题组专访
          <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true">
            <path d="M3 12h17m-7-7 7 7-7 7"/>
          </svg>
        </a>
      </div>
      <a class="model-link" href="#interview" aria-label="进入课题组专访" tabindex="-1"></a>
    </section>

    <section id="interview" ref="interview" class="interview">
      <div class="film">
        <p class="section-label">{{ site.video.title }}</p>
        <h2>自供能无线键盘</h2>
        <div class="screen">
          <video ref="video" :src="site.video.src" :poster="site.video.poster"
            :controls="started" playsinline preload="none" :tabindex="started ? 0 : -1"
            :aria-label="site.video.caption"
            @play="started = true" @playing="playing = true" @pause="playing = false" @ended="started = false" />
          <button v-if="!started" type="button" aria-label="播放张岩教授专访" @click="play">
            <svg viewBox="0 0 36 36" width="36" height="36" fill="currentColor" aria-hidden="true"><path d="M11 6 30 18 11 30Z"/></svg>
          </button>
        </div>
        <p v-if="error" role="alert">视频暂时无法播放，请重试。</p>
        <p class="source">{{ site.video.source }}</p>
      </div>
    </section>
  </div>
</template>

<style scoped>
.story {
  --progress: 0;
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  background: #030912;
  isolation: isolate;
}
.stage {
  grid-area: 1 / 1 / 3 / 2;
  align-self: start;
  height: 100svh;
  position: sticky;
  top: 0;
  pointer-events: none;
  overflow: hidden;
}
.atmosphere {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 48% 60% at calc(73% - 47% * var(--progress)) 49%, #144570 0%, #092443 42%, transparent 93%),
    radial-gradient(ellipse 100% 85% at 60% 115%, #082543, transparent 75%),
    linear-gradient(124deg, #03070f, #05101f 70%, #061c32);
}
.device {
  position: absolute;
  width: min(61vw, 107svh);
  aspect-ratio: 1;
  left: calc(71% - 46% * var(--progress));
  top: 51%;
  transform: translate(-50%, -50%) scale(calc(1 - .34 * var(--progress)));
  transition: filter var(--slow);
}
.playing .device { filter: brightness(.68); }
.hero, .interview {
  min-height: 100svh;
  position: relative;
  overflow: clip;
  display: flex;
  align-items: center;
  padding: calc(var(--header-h) + 1.8rem) 8.5vw 4rem;
}
.hero { grid-area: 1 / 1; }
.copy { position: relative; }
.section-label { font-size: clamp(.95rem,1.25vw,1.25rem); font-weight: 500; letter-spacing: .18em; margin-bottom: 1.65rem; }
h1 { font-size: var(--step-5); line-height: 1.11; font-weight: 700; letter-spacing: -.01em; }
h1 span {
  background: linear-gradient(105deg,#e7fcff, #70d8fc 90%);
  background-clip: text;
  color: transparent;
}
.institute { font-size: clamp(.96rem,1.25vw,1.25rem); margin-top: 1.9rem; color: var(--steel); letter-spacing: .045em; }
.primary {
  margin-top: clamp(2rem, 4.8vh, 3.5rem);
  display: inline-flex;
  align-items: center;
  gap: 1.7rem;
  font-size: 1rem;
  font-weight: 600;
  background: var(--energy);
  color: var(--ink-900);
  padding: .85rem 1.65rem;
  border-radius: 3rem;
  transition: background var(--fast) var(--ease);
}
.primary:hover { background: #acf2ff; }
.primary svg { transition: transform var(--medium) var(--ease); }
.primary:hover svg { transform: translateX(4px); }
.model-link { position: absolute; right: 5%; top: 18%; width: 45%; height: 66%; border-radius: 40%; }
.interview { grid-area: 2 / 1; justify-content: flex-end; padding-inline: 6.25vw; scroll-margin-top: calc(-1 * var(--header-h)); }
.film { width: 55%; max-width: 920px; }
.film .section-label { margin-bottom: 1rem; }
h2 { font-size: var(--step-4); margin-bottom: 2rem; }
.screen { position: relative; overflow: hidden; border-radius: .75rem; background: var(--ink-800); }
video { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: contain; }
.screen button {
  position: absolute;
  inset: 0;
  background: linear-gradient(transparent 60%, #03112570);
  display: flex;
  align-items: end;
  padding: 4%;
}
.screen button svg {
  box-sizing: content-box;
  width: clamp(26px, 2.6vw, 36px);
  height: auto;
  padding: clamp(.7rem, 1vw, 1rem);
  color: var(--ink-900);
  background: #f4fbffed;
  border-radius: 50%;
  transition: transform var(--medium) var(--ease);
}
.screen button:hover svg { transform: scale(1.1); }
.screen button:focus-visible { outline-offset: -4px; }
.source { margin-top: 1rem; color: var(--steel-dim); font-size: .88rem; }
@media (min-width: 621px) and (aspect-ratio > 1/1) and (prefers-reduced-motion: no-preference) {
  .hero, .interview { overflow: visible; pointer-events: none; }
  .copy, .model-link, .film { pointer-events: auto; }
  .copy, .model-link {
    transform: translateY(var(--intro-offset, 0px));
    opacity: var(--intro-alpha, 1);
    visibility: var(--intro-visibility, visible);
  }
  .film {
    transform: translateY(var(--film-offset, 0px));
    opacity: var(--film-alpha, 0);
    visibility: var(--film-visibility, hidden);
  }
}
@media (min-width: 621px) and (max-height: 560px) and (orientation: landscape) {
  .hero, .interview { padding: calc(var(--header-h) + .75rem) 6vw 1rem; }
  .stage { height: max(100svh, 360px); }
  .device { top: 56%; width: min(53vw, 95svh); }
  h1 { font-size: clamp(2.6rem, 13svh, 4rem); }
  h2 { font-size: 1.7rem; margin-bottom: 1rem; }
  .section-label, .film .section-label { margin-bottom: .6rem; font-size: .85rem; }
  .primary { margin-top: 1rem; font-size: .85rem; padding: .5rem 1rem; }
  .institute { margin-top: .8rem; font-size: .8rem; }
}
@media (max-width: 620px), (max-aspect-ratio: 1/1) {
  .hero { display: block; padding: calc(var(--header-h) + 6svh) var(--gutter) 0; min-height: max(100svh, 680px); }
  .stage { height: max(100svh, 680px); position: relative; }
  .device { width: min(105vw, 62svh); left: 51%; top: 73%; transform: translate(-50%, -50%); }
  .model-link { top: 52%; width: 90%; height: 46%; }
  .atmosphere { background: radial-gradient(ellipse 95% 53% at 52% 72%, #123f65, #030912 90%); }
  h1 { font-size: clamp(3.1rem, 8svh, 5rem); }
  .institute { margin-top: 1rem; font-size: .9rem; }
  .section-label { font-size: .9rem; margin-bottom: 1rem; }
  .primary { margin-top: 1.35rem; padding: .65rem 1.25rem; gap: 1rem; font-size: .9rem; }
  .interview { padding: 4rem var(--gutter); min-height: auto; scroll-margin-top: 0; }
  .film { width: 100%; max-width: none; }
  h2 { font-size: var(--step-3); margin-bottom: 1.45rem; }
}
@media (prefers-reduced-motion: reduce) {
  .stage { position: relative; }
  .device { left: 71%; transform: translate(-50%, -50%); }
  .interview { justify-content: center; }
  .film { width: min(100%, 820px); }
}
@media (max-width: 620px) and (max-height: 730px) {
  .hero { padding-top: calc(var(--header-h) + 3svh); }
  .device { width: min(98vw, 56svh); top: 74%; }
}
@media (prefers-reduced-motion: reduce) and (max-width: 620px), (prefers-reduced-motion: reduce) and (max-aspect-ratio: 1/1) {
  .device { left: 51%; }
}
</style>
