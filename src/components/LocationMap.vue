<script setup>
const land = import.meta.env.BASE_URL + 'assets/china-regions.svg'
</script>

<template>
  <section id="locations" class="locations" aria-label="城市坐标">
    <div class="atlas" role="img" aria-label="中国地图，成都以青色标注，北京以金色标注">
      <div class="atlas__canvas">
        <img :src="land" alt="" width="695" height="660" loading="lazy" />
        <span class="city city--chengdu">成都</span>
        <span class="city city--beijing">北京</span>
      </div>

      <!-- 横屏单列南海诸岛，让大陆与岛屿都能在一屏内完整呈现。 -->
      <svg class="atlas__inset" viewBox="367 417 174 250" aria-hidden="true">
        <image :href="land" width="695" height="660" />
      </svg>
    </div>
  </section>
</template>

<style scoped>
.locations {
  --map-height: calc(100svh - var(--header-h));
  display: grid;
  place-items: center;
  min-height: var(--map-height);
  background: radial-gradient(ellipse at center, #fff, #f1f6fb);
  position: relative;
  isolation: isolate;
}

.locations::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background-image: radial-gradient(#759ab552 0.8px, transparent 1px);
  background-size: 18px 18px;
  mask-image: radial-gradient(ellipse at center, transparent 25%, #000 95%);
}

.atlas {
  position: relative;
  width: min(98%, calc((var(--map-height) - 2rem) * 695 / 478));
  aspect-ratio: 695 / 478;
  overflow: hidden;
  container-type: inline-size;
}

.atlas__canvas {
  position: relative;
  width: 100%;
  aspect-ratio: 695 / 660;
}

.atlas__canvas img {
  width: 100%;
  height: auto;
}

.atlas__inset {
  position: absolute;
  bottom: 2%;
  left: 3%;
  width: 12%;
  border: 1px solid #bdd0df;
  background: #f8fbfe;
}

.city {
  position: absolute;
  display: flex;
  align-items: center;
  gap: 0.4em;
  transform: translate(-50%, -50%);
  width: 5.8cqw;
  height: 5.8cqw;
  color: #0a2036;
  font: 700 clamp(0.95rem, 2cqw, 1.65rem) / 1 var(--font-display);
  white-space: nowrap;
  text-shadow: 0 0 4px white, 0 0 8px white;
}

.city::before {
  content: '';
  flex: 0 0 100%;
  height: 100%;
  border: 1px solid var(--halo);
  border-radius: 50%;
  box-shadow: 0 0 0 0.9cqw var(--glow);
}

/* 城市中心使用原始底图的坐标系，宽窄屏共用同一组位置。 */
.city--chengdu {
  left: calc(340 / 695 * 100%);
  top: calc(302 / 660 * 100%);
  --halo: #00a7c69c;
  --glow: #00b7d315;
}

.city--beijing {
  left: calc(478 / 695 * 100%);
  top: calc(179 / 660 * 100%);
  --halo: #f59d22b3;
  --glow: #ffb12d1f;
}

@media (max-aspect-ratio: 1/1) {
  .atlas {
    width: 98%;
    aspect-ratio: 695 / 660;
  }

  .atlas__inset {
    display: none;
  }
}
</style>
