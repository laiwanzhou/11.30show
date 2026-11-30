<script setup>
/**
 * 首屏。
 *
 * 左侧是主张与两条入口，右侧就是张老师的那段影像本身——
 * 它不是背景，是这一屏的主图，因此给它边框、角标和播放控件。
 */
import { onBeforeUnmount, onMounted, ref } from 'vue'
import SensorObject from './SensorObject.vue'
import { site } from '../data/projects'

const emit = defineEmits(['navigate'])

const videoRef = ref(null)
const muted = ref(true)
const playing = ref(false)

const showVideo = ref(false)

function toggleSound() {
  const v = videoRef.value
  if (!v) return
  muted.value = !muted.value
  v.muted = muted.value
}

function playWithSound() {
  const v = videoRef.value
  if (!v) return
  muted.value = false
  v.muted = false
  v.play().catch(() => {})
}

function openVideo() {
  showVideo.value = true
}

function closeVideo() {
  showVideo.value = false
}

function onKeydown(e) {
  if (e.key === 'Escape' && showVideo.value) closeVideo()
}

onMounted(() => {
  const v = videoRef.value
  if (v) {
    v.muted = true
    v.play().catch(() => { playing.value = false })
    v.addEventListener('playing', () => (playing.value = true))
    v.addEventListener('pause', () => (playing.value = false))
  }
  window.addEventListener('keydown', onKeydown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <section id="cover" class="cover">


    <div class="cover__inner">
      <!-- 左：主张 -->
      <div class="cover__copy">
        <div id="object-dock" aria-hidden="true"><SensorObject /></div>
        <p class="cover__kicker">{{ site.institute }}</p>

        <h1 class="cover__title">
          <span
            v-for="(line, i) in site.principleLines"
            :key="line"
            class="cover__line"
            :class="{ 'is-quiet': i === 1 }"
          >{{ line }}</span>
        </h1>

        <p class="cover__latin">{{ site.principleLatin }}</p>

        <p class="cover__lede">{{ site.statement }}</p>

        <div class="cover__actions">
          <button class="cover__cta" type="button" @click="emit('navigate', 'platforms')">
            探索四条产品线
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path d="M5 12h13M13 6l6 6-6 6" />
            </svg>
          </button>
          <a class="cover__ghost" href="#about" @click.prevent="emit('navigate', 'about')">
            关于课题组
          </a>
        </div>
      </div>

      <!-- 右：张老师的影像作为主图 -->
      <figure class="cover__figure">
        <div class="cover__frame">
          <img class="cover__poster" :src="site.video.poster" alt="" />
          <video
            ref="videoRef"
            class="cover__video"
            :class="{ 'is-ready': playing }"
            :poster="site.video.poster"
            muted
            :muted="muted"
            autoplay
            loop
            playsinline
            preload="metadata"
            aria-label="张岩教授介绍自供能无线键盘"
          >
            <source :src="site.video.src" type="video/mp4" />
          </video>

          <span class="cover__corner cover__corner--tl" aria-hidden="true" />
          <span class="cover__corner cover__corner--tr" aria-hidden="true" />
          <span class="cover__corner cover__corner--bl" aria-hidden="true" />
          <span class="cover__corner cover__corner--br" aria-hidden="true" />

          <div class="cover__controls">
            <button class="cover__pill" type="button" @click="toggleSound">
              {{ muted ? '开启声音' : '静音' }}
            </button>
            <button class="cover__pill" type="button" @click="openVideo">
              全屏观看
            </button>
          </div>

          <button
            v-if="!playing"
            class="cover__resume"
            type="button"
            @click="playWithSound"
          >
            播放专访
          </button>
        </div>

        <figcaption class="cover__caption">
          <span class="cover__caption-title">{{ site.video.title }}</span>
          <span class="cover__caption-meta">{{ site.video.source }}</span>
        </figcaption>
      </figure>
    </div>

    <!-- 底部：滚动 + 一条实测信号 -->
    <div class="cover__foot">
      <a class="cover__scroll" href="#platforms" @click.prevent="emit('navigate', 'platforms')">
        <svg viewBox="0 0 16 34" aria-hidden="true">
          <line x1="8" y1="0" x2="8" y2="26" />
          <path d="M3 21l5 6 5-6" />
        </svg>
        <span>向下浏览</span>
      </a>

      <div class="cover__signal">
        <span class="cover__signal-label">击键位移电流 / 单次</span>
        <svg class="cover__wave" viewBox="0 0 200 40" preserveAspectRatio="none" aria-hidden="true">
          <line x1="0" y1="36" x2="200" y2="36" />
          <path d="M0 36 L14 36 L20 35 L26 10 L32 31 L38 36 L46 36 L52 35 L58 24 L64 35 L70 36 L200 36" />
        </svg>
      </div>
    </div>

    <Teleport to="body">
      <div
        v-if="showVideo"
        class="lightbox"
        role="dialog"
        aria-modal="true"
        aria-label="专访视频"
        @click.self="closeVideo"
      >
        <div class="lightbox__panel">
          <div class="lightbox__head">
            <p class="lightbox__title">{{ site.video.title }}</p>
            <button class="lightbox__close" type="button" @click="closeVideo">关闭</button>
          </div>
          <video
            class="lightbox__video"
            :src="site.video.src"
            :poster="site.video.poster"
            controls
            autoplay
            playsinline
          />
          <p class="lightbox__caption">{{ site.video.caption }}</p>
        </div>
      </div>
    </Teleport>
  </section>
</template>

<style scoped>
.cover {
  position: relative;
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  overflow: hidden;
  padding-top: calc(var(--header-h) + 2rem);
  background: radial-gradient(ellipse 80% 60% at 72% 34%, #101d25 0%, var(--ink-900) 68%);
}

.cover__inner {
  position: relative;
  z-index: 4;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.02fr);
  align-items: center;
  gap: clamp(2rem, 5vw, 4.5rem);
  width: 100%;
  max-width: var(--measure);
  margin-inline: auto;
  padding: clamp(1.5rem, 4vh, 3rem) var(--gutter);
}

/* 左栏：标题按行断开，"分离"两字落在第二行，形成呼吸 */
.cover__title {
  font-family: var(--font-display);
  font-size: var(--step-5);
  font-weight: 700;
  line-height: 0.96;
  letter-spacing: 0.04em;
  margin-bottom: 1rem;
}

.cover__line {
  display: block;
}

.cover__line.is-quiet {
  color: var(--bone);
  opacity: 0.55;
  margin-left: 0.08em;
}

.cover__kicker {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  letter-spacing: 0.14em;
  color: var(--steel-dim);
  margin-bottom: clamp(1.25rem, 3vh, 2rem);
  padding-left: 0.9rem;
  border-left: 2px solid var(--energy);
  line-height: 1.6;
}

.cover__latin {
  font-family: var(--font-mono);
  font-size: clamp(0.68rem, 1vw, 0.78rem);
  letter-spacing: 0.3em;
  text-transform: uppercase;
  color: var(--energy);
  margin-bottom: clamp(1.5rem, 4vh, 2.5rem);
}

.cover__lede {
  max-width: 38ch;
  font-size: clamp(0.975rem, 1.35vw, 1.075rem);
  line-height: 1.9;
  color: #b9b6ad;
}

.cover__actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.85rem 1.75rem;
  margin-top: clamp(1.75rem, 4vh, 2.75rem);
}

.cover__cta {
  display: inline-flex;
  align-items: center;
  gap: 0.7rem;
  padding: 0.9rem 1.7rem;
  font-size: 0.925rem;
  font-weight: 600;
  color: var(--ink-900);
  background: var(--energy);
  transition: background-color 220ms var(--ease), transform 220ms var(--ease);
}

.cover__cta:hover {
  background: #ffb65a;
  transform: translateY(-1px);
}

.cover__cta svg {
  width: 17px;
  height: 17px;
  fill: none;
  stroke: currentColor;
  stroke-width: 2;
  transition: transform 260ms var(--ease);
}

.cover__cta:hover svg {
  transform: translateX(4px);
}

.cover__ghost {
  font-size: 0.925rem;
  color: var(--bone);
  padding-bottom: 0.3rem;
  border-bottom: 1px solid var(--line-strong);
  transition: border-color 220ms var(--ease);
}

.cover__ghost:hover {
  border-bottom-color: var(--energy);
}

/* 右侧视频主图 */
.cover__figure {
  margin: 0;
  min-width: 0;
}

.cover__frame {
  position: relative;
  aspect-ratio: 16 / 10;
  background: #05080a;
  border: 1px solid var(--line-strong);
  overflow: hidden;
}

.cover__poster { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.cover__video {
  position: relative;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 58% 46%;
  filter: saturate(0.78) contrast(1.05);
  opacity: 0;
  transition: opacity 1200ms var(--ease);
}

.cover__video.is-ready {
  opacity: 1;
}

/* 四角标记：仪器取景框的语汇 */
.cover__corner {
  position: absolute;
  width: 16px;
  height: 16px;
  border-color: var(--energy);
  border-style: solid;
  border-width: 0;
  opacity: 0.85;
}

.cover__corner--tl {
  top: 10px;
  left: 10px;
  border-top-width: 1px;
  border-left-width: 1px;
}

.cover__corner--tr {
  top: 10px;
  right: 10px;
  border-top-width: 1px;
  border-right-width: 1px;
}

.cover__corner--bl {
  bottom: 10px;
  left: 10px;
  border-bottom-width: 1px;
  border-left-width: 1px;
}

.cover__corner--br {
  bottom: 10px;
  right: 10px;
  border-bottom-width: 1px;
  border-right-width: 1px;
}

.cover__controls {
  position: absolute;
  right: 0.85rem;
  bottom: 0.85rem;
  display: flex;
  gap: 0.4rem;
}

.cover__pill {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.12em;
  color: var(--bone);
  padding: 0.35rem 0.65rem;
  background: rgba(6, 9, 12, 0.72);
  border: 1px solid var(--line-strong);
  backdrop-filter: blur(6px);
  transition: background-color 200ms var(--ease), border-color 200ms var(--ease);
}

.cover__pill:hover {
  background: rgba(6, 9, 12, 0.92);
  border-color: var(--energy);
}

.cover__resume {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  padding: 0.7rem 1.4rem;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--ink-900);
  background: var(--bone);
}

.cover__caption {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.35rem 1rem;
  padding-top: 0.85rem;
  border-top: 1px solid var(--line);
  margin-top: 0.85rem;
}

.cover__caption-title {
  font-family: var(--font-display);
  font-size: 0.9rem;
  font-weight: 600;
}

.cover__caption-meta {
  font-family: var(--font-mono);
  font-size: 0.62rem;
  letter-spacing: 0.1em;
  color: var(--steel-dim);
}

/* 底栏 */
.cover__foot {
  position: relative;
  z-index: 4;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 2rem;
  width: 100%;
  max-width: var(--measure);
  margin-inline: auto;
  padding: 0 var(--gutter) 2rem;
}

.cover__scroll {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-family: var(--font-mono);
  font-size: 0.62rem;
  letter-spacing: 0.2em;
  color: var(--steel-dim);
  transition: color 250ms var(--ease);
}

.cover__scroll:hover {
  color: var(--bone);
}

.cover__scroll svg {
  width: 14px;
  height: 30px;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.2;
  animation: drift 2.8s var(--ease) infinite;
}

@keyframes drift {
  0%,
  100% {
    transform: translateY(-3px);
    opacity: 0.45;
  }
  50% {
    transform: translateY(4px);
    opacity: 1;
  }
}

.cover__signal {
  text-align: right;
}

.cover__signal-label {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.14em;
  color: var(--steel-dim);
  margin-bottom: 0.45rem;
}

.cover__wave {
  width: 200px;
  height: 40px;
  overflow: visible;
}

.cover__wave line {
  stroke: var(--line-strong);
  stroke-width: 1;
}

.cover__wave path {
  fill: none;
  stroke: var(--energy);
  stroke-width: 1.3;
  stroke-linejoin: round;
  vector-effect: non-scaling-stroke;
}

/* 弹窗 */
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 100;
  display: grid;
  place-items: center;
  padding: var(--gutter);
  background: rgba(3, 5, 7, 0.93);
  backdrop-filter: blur(10px);
  animation: fade-in 220ms var(--ease);
}

@keyframes fade-in {
  from {
    opacity: 0;
  }
}

.lightbox__panel {
  width: min(960px, 100%);
}

.lightbox__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 0.9rem;
}

.lightbox__title {
  font-family: var(--font-display);
  font-size: var(--step-1);
  font-weight: 600;
}

.lightbox__close {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  letter-spacing: 0.14em;
  color: var(--steel);
  border: 1px solid var(--line);
  padding: 0.4rem 0.8rem;
}

.lightbox__close:hover {
  color: var(--bone);
  border-color: var(--line-strong);
}

.lightbox__video {
  width: 100%;
  aspect-ratio: 16 / 9;
  background: #000;
  border: 1px solid var(--line);
}

.lightbox__caption {
  margin-top: 0.9rem;
  font-size: 0.875rem;
  line-height: 1.75;
  color: var(--steel);
  max-width: 72ch;
}

@media (max-width: 980px) {
  .cover__inner {
    grid-template-columns: 1fr;
    gap: 2.25rem;
  }

  .cover__figure {
    order: 2;
  }

  .cover__copy {
    order: 1;
  }

  .cover__foot {
    padding-bottom: 1.5rem;
  }
}

@media (max-width: 640px) {
  .cover__signal {
    display: none;
  }

  .cover__frame {
    aspect-ratio: 4 / 3;
  }
}
.cover {
  background: linear-gradient(115deg, #050c20, #102144 66%, #13355a);
}
.cover__line.is-quiet { color: #71ddff; opacity: 1; margin-left: 0; }
.cover__inner { max-width: 1560px; }
.cover__kicker, .cover__lede { color: #d6e2da; }
.cover__cta { border-radius: 2rem; }
.cover__corner, .cover__signal { display: none; }
@media (min-width: 981px) {
  .cover__inner { grid-template-columns: minmax(0, 4fr) minmax(0, 6fr); gap: 3vw; padding-right: 0; }
  .cover__frame { border: 0; aspect-ratio: 1.55; }
  .cover__caption { padding-right: var(--gutter); }
}
#object-dock { width: 76px; height: 64px; margin-bottom: .5rem; }
.page[inert] #object-dock { opacity: 0; }
</style>

