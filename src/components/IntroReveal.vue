<script setup>
/**
 * 开场翻页。
 *
 * 整块深色纸面沿着左缘向外翻起，露出首页。
 * 不叠加 loading 百分比、不叠加多余的过场文案——
 * 只在翻起的这一下之前，让署名短暂出现。
 */
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { site } from '../data/projects'

const emit = defineEmits(['done'])

const phase = ref('mark') // mark -> turn -> done
const skipped = ref(false)

const reduceMotion =
  typeof window !== 'undefined' &&
  window.matchMedia('(prefers-reduced-motion: reduce)').matches

let timers = []

function finish() {
  if (phase.value === 'done') return
  phase.value = 'done'
  emit('done')
}

function skip() {
  if (phase.value === 'done') return
  skipped.value = true
  finish()
}

function onKey(e) {
  if (e.key === 'Escape' || e.key === 'Enter' || e.key === ' ') skip()
}

onMounted(() => {
  if (reduceMotion) {
    finish()
    return
  }

  document.body.classList.add('is-locked')
  window.addEventListener('keydown', onKey)

  timers.push(
    setTimeout(() => {
      phase.value = 'turn'
    }, 760)
  )

  timers.push(
    setTimeout(() => {
      document.body.classList.remove('is-locked')
      finish()
    }, 1980)
  )
})

onBeforeUnmount(() => {
  timers.forEach(clearTimeout)
  window.removeEventListener('keydown', onKey)
  document.body.classList.remove('is-locked')
})
</script>

<template>
  <div
    v-if="phase !== 'done'"
    class="intro"
    :class="{ 'is-turning': phase === 'turn' }"
  >
    <!-- 翻起的纸面 -->
    <div class="intro__sheet" aria-hidden="true">
      <div class="intro__face">
        <div class="intro__mark">
          <span class="intro__bar" />
          <span class="intro__bar" />
          <span class="intro__bar" />
        </div>
        <p class="intro__lab">{{ site.lab }}</p>
        <p class="intro__latin">{{ site.labLatin }}</p>
        <span class="intro__rule" />
      </div>
      <span class="intro__edge" />
    </div>

    <!-- 纸下的首页透出来，翻起过程中不遮黑 -->
    <div class="intro__under" aria-hidden="true" />

    <button class="intro__skip" type="button" @click="skip">跳过</button>

    <p class="sr-only">{{ site.lab }}，{{ site.labLatin }}，正在进入</p>
  </div>
</template>

<style scoped>
.intro {
  position: fixed;
  inset: 0;
  z-index: 200;
  perspective: 2400px;
  perspective-origin: 50% 50%;
  background: transparent;
}

/* 纸面：沿左缘翻转 */
.intro__sheet {
  position: absolute;
  inset: 0;
  transform-origin: left center;
  transform: rotateY(0deg);
  opacity: 1;
  transition: transform 1180ms cubic-bezier(0.62, 0.02, 0.34, 1),
    opacity 260ms var(--ease) 940ms;
  transform-style: preserve-3d;
  backface-visibility: visible;
}

.intro.is-turning .intro__sheet {
  transform: rotateY(-96deg);
  opacity: 0;
}

.intro__face {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.35rem;
  background: radial-gradient(circle at 50% 46%, #101a21 0%, #06090c 62%);
  border-right: 1px solid var(--line-strong);
  box-shadow: 40px 0 80px -40px rgba(0, 0, 0, 0.9);
}

.intro__mark {
  display: flex;
  flex-direction: column;
  gap: 7px;
  width: 52px;
  margin-bottom: 1.6rem;
}

.intro__bar {
  height: 5px;
  background: var(--bone);
  transform-origin: left center;
  animation: bar-in 620ms var(--ease) backwards;
}

.intro__bar:nth-child(1) {
  width: 52px;
  animation-delay: 60ms;
}

.intro__bar:nth-child(2) {
  width: 32px;
  background: var(--energy);
  animation-delay: 160ms;
}

.intro__bar:nth-child(3) {
  width: 42px;
  opacity: 0.55;
  animation-delay: 260ms;
}

@keyframes bar-in {
  from {
    transform: scaleX(0);
    opacity: 0;
  }
}

.intro__lab {
  font-family: var(--font-display);
  font-size: clamp(1.1rem, 2.4vw, 1.5rem);
  font-weight: 600;
  letter-spacing: 0.1em;
  animation: rise 700ms var(--ease) 240ms backwards;
}

.intro__latin {
  font-family: var(--font-mono);
  font-size: 0.66rem;
  letter-spacing: 0.26em;
  text-transform: uppercase;
  color: var(--steel-dim);
  animation: rise 700ms var(--ease) 340ms backwards;
}

.intro__rule {
  display: block;
  width: 120px;
  height: 1px;
  margin-top: 1.5rem;
  background: linear-gradient(to right, transparent, var(--energy), transparent);
  transform-origin: center;
  animation: rule-in 900ms var(--ease) 460ms backwards;
}

@keyframes rise {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
}

@keyframes rule-in {
  from {
    transform: scaleX(0);
    opacity: 0;
  }
}

/* 翻起时被照亮的纸缘 */
.intro__edge {
  position: absolute;
  top: 0;
  right: 0;
  width: 2px;
  height: 100%;
  background: linear-gradient(
    to bottom,
    transparent,
    rgba(242, 160, 61, 0.5) 22%,
    rgba(230, 226, 216, 0.8) 50%,
    rgba(242, 160, 61, 0.5) 78%,
    transparent
  );
  opacity: 0;
  transition: opacity 300ms var(--ease) 120ms;
}

.intro.is-turning .intro__edge {
  opacity: 1;
}

.intro__under {
  position: absolute;
  inset: 0;
  z-index: -1;
  background: transparent;
}

.intro__skip {
  position: absolute;
  right: clamp(1.25rem, 5vw, 5rem);
  bottom: 2.5rem;
  z-index: 2;
  font-family: var(--font-mono);
  font-size: 0.62rem;
  letter-spacing: 0.18em;
  color: var(--steel-dim);
  padding: 0.4rem 0.1rem;
  border-bottom: 1px solid transparent;
  transition: color 200ms var(--ease), border-color 200ms var(--ease);
}

.intro__skip:hover {
  color: var(--bone);
  border-bottom-color: var(--line-strong);
}
</style>
