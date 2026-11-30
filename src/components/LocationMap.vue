<template>
  <section id="locations" class="locations">
    <div class="shell">
      <h2>城市坐标</h2>
      <svg viewBox="0 0 1080 435" role="img" aria-label="世界地图，标注成都和北京">
        <image :href="land" width="1080" height="435" />
        <g v-for="city in cities" :key="city.name" :transform="city.transform">
          <circle r="10" fill="#78e3ff" opacity=".2" />
          <circle r="4" fill="#9df2ff" />
          <path :d="city.line" />
          <text :x="city.x" :y="city.y" :text-anchor="city.anchor">{{ city.name }}</text>
        </g>
      </svg>
    </div>
  </section>
</template>

<script setup>
const land = import.meta.env.BASE_URL + 'assets/world-land.svg'
// 同底图的等距圆柱投影，原点为西经 180 度、北纬 85 度。
const cities = [
  { name: '成都', transform: 'translate(852.2 163.0)', line: 'm0 0 -18 20 h-35', x: -24, y: 40, anchor: 'end' },
  { name: '北京', transform: 'translate(889.2 135.3)', line: 'm0 0 18 -20 h35', x: 20, y: -26, anchor: 'start' }
]
</script>

<style scoped>
.locations { padding: clamp(4rem,9vw,9rem) 0; background: radial-gradient(ellipse at 74% 45%, #122b48, #070f20 75%); }
h2 { font-size: var(--step-4); }
svg { display: block; width: 100%; margin-top: 2rem; background-image: linear-gradient(#7ccfff0d 1px,transparent 1px),linear-gradient(90deg,#7ccfff0d 1px,transparent 1px); background-size: 32px 32px; }
path { fill: none; stroke: #9df2ff; }
text { fill: white; font-size: 18px; font-weight: 650; }
@media(max-width: 700px) { svg { width: 185%; margin-left: -82%; } .locations { overflow: hidden; } text { font-size: 24px; } }
</style>
