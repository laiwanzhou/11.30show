<script setup>
import { ref } from 'vue'
import { useReveal } from '../composables/useReveal'

const land = import.meta.env.BASE_URL + 'assets/china-regions.svg'
const section = ref(null)
useReveal(section)
</script>

<template>
  <section id="locations" ref="section" class="locations light-section" aria-label="城市坐标">
    <div class="atlas" data-reveal role="img" aria-label="中国地图，成都以青色标注，北京以金色标注">
      <img class="atlas__land" :src="land" alt="" width="695" height="660" loading="lazy" />
      <span class="city city--chengdu">成都</span>
      <span class="city city--beijing">北京</span>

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
  background: radial-gradient(ellipse at 50% 45%, #fff 22%, #edf5fb);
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
  /* 横屏主图与南海附图的交界位于两段海域线之间。 */
  --view-height: 478;
  position: relative;
  width: min(98%, calc((var(--map-height) - 2rem) * 695 / var(--view-height)));
  aspect-ratio: 695 / var(--view-height);
  container-type: inline-size;
}

.atlas__land {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top;
  filter: drop-shadow(0 1px 0 #a6c1d6) drop-shadow(0 2px 0 #bfd3e2)
    drop-shadow(0 0.65cqw 0.8cqw rgb(42 84 118 / 16%));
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
  color: var(--paper-ink);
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
  box-shadow: inset 0 0 1.3cqw var(--glow), 0 0 0.85cqw 0.35cqw var(--glow);
}

/* 城市中心使用原始底图的坐标系，宽窄屏共用同一组位置。 */
.city--chengdu {
  left: calc(340 / 695 * 100%);
  top: calc(302 / var(--view-height) * 100%);
  --halo: #00a7c69c;
  --glow: #00b7d346;
}

.city--beijing {
  left: calc(478 / 695 * 100%);
  top: calc(179 / var(--view-height) * 100%);
  --halo: #f59d22b3;
  --glow: #ffb12d59;
}

@media (max-aspect-ratio: 1/1) {
  .locations {
    min-height: auto;
    padding-block: clamp(1.5rem, 7vw, 4rem);
  }

  .atlas {
    --view-height: 660;
  }

  .atlas__inset {
    display: none;
  }
}

@media (prefers-reduced-motion: no-preference) {
  .atlas[data-reveal] {
    transition: opacity var(--slow) var(--ease), transform 1000ms var(--ease);
  }

  .atlas:not(.is-in) {
    transform: scale(0.96);
  }

  .is-in .city::before {
    animation: breathe 4.5s ease-in-out infinite;
  }

  .is-in .city--beijing::before {
    animation-delay: -1.8s;
  }
}

@keyframes breathe {
  0%, 100% { transform: scale(0.94); opacity: 0.6; }
  50% { transform: scale(1.1); opacity: 1; }
}
</style>
