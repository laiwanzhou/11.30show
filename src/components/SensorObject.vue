<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from 'vue'
const props = defineProps({ paused: Boolean })
const poster = import.meta.env.BASE_URL + 'assets/products/sensor.webp'
const host = ref(null)
const visible = ref(false)
let model
watch(() => props.paused, value => model?.setPaused(value))

onMounted(async () => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return
  try {
    const { createSensor } = await import('../utils/sensorScene')
    if (!host.value) return
    model = createSensor(host.value, () => { visible.value = true })
    if (props.paused) model?.setPaused(true)
  } catch (error) {
    console.warn('三维模型加载失败，保留器件静态图。', error)
  }
})

onBeforeUnmount(() => model?.dispose())
</script>

<template>
  <div ref="host" class="sensor" aria-hidden="true">
    <img v-if="!visible" :src="poster" alt="" fetchpriority="high" />
  </div>
</template>

<style scoped>
.sensor { display: grid; place-items: center; }
.sensor :deep(canvas) { width: 100%; height: 100%; position: absolute; inset: 0; }
.sensor img { width: 100%; }
</style>
