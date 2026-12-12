<script setup>
import { computed, ref } from 'vue'
import EvidenceTabs from './EvidenceTabs.vue'
import ProductArt from './ProductArt.vue'
import { useReveal } from '../composables/useReveal'

const props = defineProps({
  product: { type: Object, required: true },
  flip: Boolean
})
defineEmits(['preview'])

const root = ref(null)
const shot = ref(0)
const images = computed(() => [props.product.cover, ...props.product.gallery])
useReveal(root)
</script>

<template>
  <section :id="product.id" ref="root" class="product" :class="{ flip }">
    <div class="shell overview">
      <div class="identity" data-reveal>
        <p class="section-label">{{ product.index }} &nbsp; / &nbsp; {{ product.model }}</p>
        <h2>{{ product.name }}</h2>
        <p class="tagline">{{ product.tagline }}</p>
      </div>
      <div class="visual" data-reveal>
        <div class="stage">
          <ProductArt v-if="shot === 0" :id="product.id" />
          <img v-else :src="images[shot - 1]" :alt="product.name + ' · 图 ' + shot" />
        </div>
        <div class="gallery">
          <button type="button" :aria-pressed="shot === 0" @click="shot = 0">结构示意</button>
          <button v-for="(image, index) in images" :key="image" type="button"
            :aria-label="product.name + ' · 图 ' + (index + 1)"
            :aria-pressed="shot === index + 1" @click="shot = index + 1">
            <img :src="image" loading="lazy" alt="" />
          </button>
        </div>
      </div>
      <div class="info" data-reveal>
        <p>{{ product.summary }}</p>
        <dl class="metrics">
          <div v-for="spec in product.specs.slice(0, 2)" :key="spec.k">
            <dd>{{ spec.v }}</dd>
            <dt>{{ spec.k }}</dt>
          </div>
        </dl>
        <details>
          <summary>技术参数</summary>
          <p>{{ product.detail }}</p>
          <dl class="specs">
            <div v-for="spec in product.specs.slice(2)" :key="spec.k">
              <dt>{{ spec.k }}</dt>
              <dd>{{ spec.v }}</dd>
            </div>
          </dl>
        </details>
      </div>
    </div>
    <div class="light-section evidence" :id="product.id + '-results'">
      <div class="shell">
        <h3>{{ product.name }}<span>研究成果</span></h3>
        <EvidenceTabs :product="product" @preview="$emit('preview', $event)" />
      </div>
    </div>
  </section>
</template>

<style scoped>
.product {
  --light-x: 72%;
  background: radial-gradient(ellipse 54% 50% at var(--light-x) 22%, #143455, transparent), var(--ink-900);
}
.overview {
  display: grid;
  grid-template-columns: minmax(0, 43fr) minmax(0, 57fr);
  grid-template-areas: "title visual" "details visual";
  align-content: center;
  column-gap: 5%;
  min-height: min(100svh, 990px);
  padding-block: var(--section-pad);
}
.flip { --light-x: 26%; }
.flip .overview {
  grid-template-columns: minmax(0, 57fr) minmax(0, 43fr);
  grid-template-areas: "visual title" "visual details";
}
.identity { grid-area: title; align-self: end; }
h2 { font-size: clamp(2rem, 3.8vw, 3.85rem); line-height: 1.18; }
.tagline { margin-top: 1.4rem; font-size: var(--step-2); line-height: 1.5; font-weight: 500; text-wrap: pretty; }
.info { grid-area: details; color: var(--steel); line-height: 1.9; margin-top: .95rem; }
.visual { grid-area: visual; align-self: center; min-width: 0; }
.stage { display: grid; place-items: center; aspect-ratio: 1.5; }
.stage img { width: 100%; height: 100%; object-fit: contain; border-radius: 8px; min-height: 0; }
.gallery { display: flex; align-items: center; justify-content: center; gap: .7rem; margin-top: 1.5rem; }
.gallery button {
  border: 1px solid var(--line-strong);
  height: 44px;
  width: 64px;
  padding: 0;
  color: var(--steel);
  font-size: .8rem;
  overflow: hidden;
  border-radius: 5px;
}
.gallery button:first-child { width: 85px; }
.gallery img { width: 100%; height: 100%; object-fit: cover; opacity: .7; }
.gallery button[aria-pressed=true], .gallery button:hover { color: var(--energy); border-color: var(--energy); }
.gallery button[aria-pressed=true] img { opacity: 1; }
dl, dd { margin: 0; }
.metrics { display: flex; gap: 12%; margin: 2rem 0 1.6rem; }
.metrics dd { color: var(--energy); font: 600 clamp(1.8rem, 3vw, 3.3rem)/1.15 var(--font-display); letter-spacing: -.035em; }
.metrics dt { margin-top: .3rem; font-size: .9rem; }
details { border-top: 1px solid var(--line-strong); font-size: .92rem; }
summary { display: flex; justify-content: space-between; padding-block: .8rem; cursor: pointer; color: var(--bone); }
summary::-webkit-details-marker { display: none; }
summary::after { content: '+'; font-size: 1.4rem; line-height: 1.2; }
details[open] summary::after { content: '−'; }
.specs { display: grid; grid-template-columns: repeat(2, 1fr); gap: .5rem 2rem; margin-top: 1rem; }
.specs div { display: flex; justify-content: space-between; border-top: 1px solid var(--line); padding-top: .5rem; }
.evidence { padding-block: clamp(3.5rem, 6vw, 6.5rem); }
.evidence h3 { font-size: var(--step-3); margin-bottom: 1.5rem; line-height: 1.3; }
.evidence h3 span { display: inline-block; margin-left: .65em; padding-left: .65em; border-left: 1px solid #9cb4c9; color: var(--blue); }
@media (max-width: 920px) {
  .overview, .flip .overview { grid-template-columns: minmax(0,1fr); grid-template-areas: "title" "visual" "details"; }
  .visual { width: min(100%, 560px); justify-self: center; margin: 1.5rem 0; }
  .gallery { margin-top: .5rem; gap: .45rem; }
  .gallery button { height: 40px; }
  .gallery button:first-child { min-width: 66px; }
  .info { margin-top: .5rem; }
}
@media (max-width: 580px) {
  .evidence h3 span { display: block; margin: .45rem 0 0; padding: 0; border: none; font-size: 1.1rem; }
  .specs { grid-template-columns: 1fr; }
  .metrics { gap: 9%; }
  .metrics dd { font-size: clamp(1.45rem, 6.8vw, 2rem); }
}
</style>
