<script setup>
import { onMounted, onBeforeUnmount, ref } from 'vue'

const canvas = ref(null)
let observer

// 一次绘制微弱的光纤和粒子，滚动中只移动上层器件。
function paint() {
  const node = canvas.value
  const width = node.clientWidth
  const height = node.clientHeight
  const scale = Math.min(2, devicePixelRatio)
  node.width = Math.round(width * scale)
  node.height = Math.round(height * scale)
  const ctx = node.getContext('2d')
  ctx.scale(scale, scale)
  ctx.globalCompositeOperation = 'lighter'
  let seed = 2731
  function random() {
    seed = (seed * 16807) % 2147483647
    return seed / 2147483647
  }

  const color = ctx.createLinearGradient(0, 0, width, 0)
  color.addColorStop(0, '#1064db')
  color.addColorStop(.35, '#14b8fa')
  color.addColorStop(.72, '#1586ff')
  color.addColorStop(1, '#31c8ff')
  const mobile = width < height
  ctx.strokeStyle = color
  for (let i = 0; i < 105; i++) {
    const t = (i / 105) ** 1.9
    ctx.shadowColor = '#00bcff'
    ctx.shadowBlur = i < 8 ? 16 * scale : 0
    ctx.lineWidth = random() * 1.15 + .25
    ctx.globalAlpha = (.06 + .15 * random()) * (1 - t * .9)
    ctx.beginPath()
    ctx.moveTo(-15, height * (.88 + t * .21))
    ctx.bezierCurveTo(width * .23, height * (.68 - t * .12), width * .3, height * (1.1 - t * .16), width * .63, height * (.68 + t * .06))
    ctx.bezierCurveTo(width * .86, height * (.39 + t * .38), width * .9, height * (.66 - t * .08), width * 1.08, height * ((mobile ? .32 : .01) - t * .33))
    ctx.stroke()
  }
  ctx.shadowBlur = 0
  for (let i = 0; i < 1700; i++) {
    const x = random()
    const y = random()
    if (x < .45 && y < .74) continue
    const radius = random() ** 4 * 1.1 + .16
    ctx.globalAlpha = random() * .55
    ctx.fillStyle = '#62c7ff'
    ctx.beginPath()
    ctx.arc(x * width, y * height, radius, 0, Math.PI * 2)
    ctx.fill()
  }
}

onMounted(() => {
  observer = new ResizeObserver(paint)
  observer.observe(canvas.value)
})
onBeforeUnmount(() => observer?.disconnect())
</script>

<template>
  <canvas ref="canvas" aria-hidden="true" />
</template>

<style scoped>
canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  mask-image: linear-gradient(black 88%, transparent);
  transform-origin: 64% 66%;
  animation: drift 11s ease-in-out infinite alternate;
}
@keyframes drift {
  from { opacity: .72; transform: scale(1.01); }
  to { opacity: 1; transform: scale(1.095) rotate(-1deg); }
}
:global(.story.playing) canvas { animation-play-state: paused; }
</style>
