<template>
  <section id="locations" class="locations">
    <div class="shell layout">
      <div>
        <h2>城市坐标</h2>
        <ul aria-label="地图图例"><li>成都</li><li>北京</li></ul>
      </div>
      <svg viewBox="-10 -12 720 680" role="img" aria-label="中国地图，成都行政区域为青色，北京行政区域为金色">
        <image :href="land" width="695" height="660" />
        <text x="335" y="328">成都</text>
        <text x="496" y="174">北京</text>
      </svg>
    </div>
  </section>
</template>
<script setup>
const land = import.meta.env.BASE_URL + 'assets/china-regions.svg'
</script>
<style scoped>
.locations { padding: clamp(3rem,7vw,6rem) 0; background: radial-gradient(ellipse at 66% 42%, #162d48, #070f20 75%); }
.layout { display: grid; grid-template-columns: 1fr 2fr; align-items: center; }
h2 { font-size: var(--step-4); }
ul { display: flex; gap: 1.4rem; margin-top: 1.4rem; }
li::before { content: ''; display: inline-block; width: .7rem; height: .7rem; margin-right: .45rem; background: #64eaf3; }
li + li::before { background: #ffbd68; }
svg { width: 100%; max-height: 78svh; }
text { fill: white; font-size: 21px; font-weight: 650; paint-order: stroke; stroke: #101f32; stroke-width: 3px; }
@media(max-width: 700px) { .layout { grid-template-columns: 1fr; gap: 1rem; } }
</style>
