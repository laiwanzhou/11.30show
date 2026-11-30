<script setup>
/**
 * 封面上的电荷场。
 *
 * 这个组件是整页最想让人记住的一处，因此只做一件事：
 * 指针按下时，在落点激起一圈电荷，电荷扩散、回落，并沿网格向外传一份电流。
 * 不做背景粒子、不做鼠标跟随光晕——那会和封面的人像争注意力。
 */
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { keystroke, sample, toPath } from '../utils/waveform'

const canvasRef = ref(null)
const tracerRef = ref(null)

let ctx = null
let raf = 0
let width = 0
let height = 0
let dpr = 1

/** 一朵正在扩散的电荷 */
const blooms = []

const tracerPath = toPath(sample(120, keystroke), { x: 0, y: 4, w: 300, h: 40 })

function resize() {
  const el = canvasRef.value
  if (!el) return
  const rect = el.getBoundingClientRect()
  dpr = Math.min(window.devicePixelRatio || 1, 2)
  width = rect.width
  height = rect.height
  el.width = Math.floor(width * dpr)
  el.height = Math.floor(height * dpr)
  ctx = el.getContext('2d')
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
}

function spawn(x, y) {
  blooms.push({
    x,
    y,
    r: 0,
    life: 1,
    /** 每一圈略带随机，避免整齐得像动画 */
    tilt: (Math.random() - 0.5) * 0.5
  })
  if (blooms.length > 8) blooms.shift()
}

function draw() {
  if (!ctx) return
  ctx.clearRect(0, 0, width, height)

  for (let i = blooms.length - 1; i >= 0; i -= 1) {
    const b = blooms[i]
    b.r += (Math.max(width, height) * 0.9 - b.r) * 0.045 + 0.6
    b.life -= 0.014
    if (b.life <= 0) {
      blooms.splice(i, 1)
      continue
    }

    const alpha = Math.max(0, b.life) ** 1.8
    const tilt = b.tilt

    // 主环：琥珀色，代表被激励出来的电荷
    ctx.beginPath()
    ctx.ellipse(b.x, b.y, b.r, b.r * (0.72 + tilt * 0.3), tilt, 0, Math.PI * 2)
    ctx.strokeStyle = `rgba(242, 160, 61, ${alpha * 0.55})`
    ctx.lineWidth = 1.6
    ctx.stroke()

    // 第二环：青色，代表沿外电路流出的位移电流
    if (b.r > 36) {
      ctx.beginPath()
      ctx.ellipse(b.x, b.y, b.r * 0.68, b.r * 0.68 * (0.72 + tilt * 0.3), -tilt * 1.6, 0, Math.PI * 2)
      ctx.strokeStyle = `rgba(95, 201, 217, ${alpha * 0.34})`
      ctx.lineWidth = 1
      ctx.stroke()
    }

    // 落点余辉
    const glowR = 90
    const g = ctx.createRadialGradient(b.x, b.y, 0, b.x, b.y, glowR)
    g.addColorStop(0, `rgba(242, 160, 61, ${alpha * 0.16})`)
    g.addColorStop(1, 'rgba(242, 160, 61, 0)')
    ctx.fillStyle = g
    ctx.beginPath()
    ctx.arc(b.x, b.y, glowR, 0, Math.PI * 2)
    ctx.fill()
  }

  raf = requestAnimationFrame(draw)
}

function onPointerDown(e) {
  const el = canvasRef.value
  if (!el) return
  const rect = el.getBoundingClientRect()
  const x = e.clientX - rect.left
  const y = e.clientY - rect.top
  // 只在首屏范围内响应，否则页面往下滚之后点任何地方都会溅出电荷
  if (x < 0 || y < 0 || x > rect.width || y > rect.height) return

  spawn(x, y)
  if (tracerRef.value) {
    tracerRef.value.classList.remove('is-struck')
    // 强制回流，让同一元素可以连续触发同一条动画
    void tracerRef.value.offsetWidth
    tracerRef.value.classList.add('is-struck')
  }
}

onMounted(() => {
  resize()
  draw()
  window.addEventListener('resize', resize)
  window.addEventListener('pointerdown', onPointerDown)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  window.removeEventListener('resize', resize)
  window.removeEventListener('pointerdown', onPointerDown)
})
</script>

<template>
  <div class="charge">
    <canvas ref="canvasRef" class="charge__canvas" aria-hidden="true" />
    <div ref="tracerRef" class="charge__tracer" aria-hidden="true">
      <svg viewBox="0 0 300 48" preserveAspectRatio="none">
        <path :d="tracerPath" />
      </svg>
    </div>
  </div>
</template>

<style scoped>
.charge {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 3;
}

.charge__canvas {
  display: block;
  width: 100%;
  height: 100%;
}

/* 击键示波器：只在按下时划出一道脉冲，然后归零 */
.charge__tracer {
  position: absolute;
  left: 50%;
  bottom: 4.5rem;
  width: min(300px, 46vw);
  height: 48px;
  transform: translateX(-50%);
  opacity: 0;
  pointer-events: none;
}

.charge__tracer svg {
  width: 100%;
  height: 100%;
  overflow: visible;
}

.charge__tracer path {
  fill: none;
  stroke: var(--energy);
  stroke-width: 1.5;
  vector-effect: non-scaling-stroke;
  stroke-dasharray: 460;
  stroke-dashoffset: 460;
}

.charge__tracer.is-struck {
  animation: tracer-fade 1100ms var(--ease) forwards;
}

.charge__tracer.is-struck path {
  animation: tracer-draw 620ms var(--ease) forwards;
}

@keyframes tracer-draw {
  from {
    stroke-dashoffset: 460;
  }
  to {
    stroke-dashoffset: 0;
  }
}

@keyframes tracer-fade {
  0%,
  60% {
    opacity: 0.9;
  }
  100% {
    opacity: 0;
  }
}

@media (max-width: 640px) {
  .charge__tracer {
    bottom: 3rem;
  }
}
</style>
