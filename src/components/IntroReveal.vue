<script setup>
import { onMounted, onBeforeUnmount, ref } from 'vue'
const emit = defineEmits(['done'])
const leaving = ref(false)
const target = ref({})
let timer
let touchY = 0

function enter() {
  if (leaving.value) return
  const dock = document.getElementById('object-dock').getBoundingClientRect()
  target.value = {
    '--dx': dock.left + dock.width / 2 - innerWidth / 2 + 'px',
    '--dy': dock.top + dock.height / 2 - innerHeight / 2 + 'px',
    '--scale': String(dock.width / document.querySelector('.flight').offsetWidth)
  }
  leaving.value = true
  timer = setTimeout(() => emit('done'), 960)
}
function wheel(e) {
  if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return
  e.preventDefault()
  if (e.deltaY > 0) enter()
}
function key(e) {
  if (['ArrowDown','PageDown','Enter',' ','Escape'].includes(e.key)) { e.preventDefault(); enter() }
}
onMounted(() => {
  document.body.classList.add('is-locked')
  window.addEventListener('wheel', wheel, { passive: false })
  window.addEventListener('keydown', key)
})
onBeforeUnmount(() => {
  clearTimeout(timer)
  document.body.classList.remove('is-locked')
  window.removeEventListener('wheel', wheel)
  window.removeEventListener('keydown', key)
})
</script>
<template>
  <div class="intro" :class="{ leaving }" :style="target"
    @touchstart="touchY = $event.touches[0].clientY"
    @touchend="touchY - $event.changedTouches[0].clientY > 32 && enter()">
    <div class="veil"></div>
    <div class="flight"><SensorObject /></div>
    <div class="caption"><p>自供能人机接口</p><button @click="enter">向下探索 ↓</button></div>
  </div>
</template>
<script>
import SensorObject from './SensorObject.vue'
export default { components: { SensorObject } }
</script>
<style scoped>
.intro { position: fixed; inset: 0; z-index: 200; touch-action: none; }
.veil { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 48%, #173a58, #091a2d 45%, #050b16 80%); transition: opacity .9s; }
.flight { width: min(42vw, 360px); aspect-ratio: 1; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); transition: transform .95s cubic-bezier(.64,.01,.18,1); }
.leaving .flight { transform: translate(-50%, -50%) translate(var(--dx),var(--dy)) scale(var(--scale)); }
.leaving .veil,.leaving .caption { opacity: 0; }
.caption { position: absolute; bottom: 9%; width: 100%; text-align: center; transition: opacity .25s; }
.caption p { font-size: clamp(1.2rem,3vw,2rem); letter-spacing: .12em; }
button { margin-top: 1rem; color: #9de8ff; }
</style>
