<script setup>
import { computed, ref } from 'vue'
import EvidenceTabs from './EvidenceTabs.vue'
import ProductArt from './ProductArt.vue'
import { useReveal } from '../composables/useReveal'

const props = defineProps({ product: { type: Object, required: true } })
defineEmits(['preview'])

const root = ref(null)
const shot = ref(0)
const images = computed(() => [props.product.cover, ...props.product.gallery])
useReveal(root)
</script>

<template>
  <section :id="product.id" ref="root" class="product">
    <div class="showcase">
      <div class="shell">
        <div class="overview">
          <header class="identity" data-reveal>
            <p class="section-label">{{ product.index }} &nbsp; / &nbsp; {{ product.model }}</p>
            <h2>{{ product.name }}</h2>
            <p class="tagline"><span v-for="(clause, index) in product.tagline.split(/(?<=，)/)" :key="index">{{ clause }}</span></p>
          </header>

          <div class="visual" data-reveal>
            <div class="stage">
              <ProductArt v-if="shot === 0" :id="product.id" interactive />
              <img v-else :src="images[shot - 1]" :alt="product.name + ' · 图 ' + shot" />
            </div>
            <div class="gallery" :class="{ diagram: images.length === 1 }">
              <button type="button" :aria-pressed="shot === 0" @click="shot = 0">结构示意</button>
              <button v-for="(image, index) in images" :key="image" type="button"
                :aria-label="product.name + (images.length === 1 ? '原理图' : ' · 图 ' + (index + 1))"
                :aria-pressed="shot === index + 1" @click="shot = index + 1">
                <span v-if="images.length === 1">原理图</span>
                <img v-else :src="image" loading="lazy" alt="" />
              </button>
            </div>
          </div>

          <p class="summary" data-reveal>{{ product.summary }}</p>
          <dl class="metrics" data-reveal>
            <div v-for="spec in product.specs.slice(0, 2)" :key="spec.k">
              <dt>{{ spec.k }}</dt>
              <dd>{{ spec.v }}</dd>
            </div>
          </dl>
        </div>

        <div class="actions">
          <details>
            <summary>技术参数</summary>
            <div class="spec-body">
              <p>{{ product.detail }}</p>
              <dl class="specs">
                <div v-for="spec in product.specs.slice(2)" :key="spec.k">
                  <dt>{{ spec.k }}</dt>
                  <dd>{{ spec.v }}</dd>
                </div>
              </dl>
            </div>
          </details>
          <a :href="'#' + product.id + '-results'">研究成果
            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 3v17m-7-7 7 7 7-7"/></svg>
          </a>
        </div>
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
.showcase {
  position: relative;
  isolation: isolate;
  background: radial-gradient(ellipse 55% 78% at 74% 45%, #133b64, transparent), var(--ink-900);
  padding-block: clamp(3.8rem, 6.5vw, 7rem) clamp(1.75rem, 3vw, 3.5rem);
}
.overview {
  display: grid;
  grid-template-columns: minmax(0, 43fr) minmax(0, 57fr);
  grid-template-areas: "title visual" "summary visual" "metrics visual";
  gap: 1.4rem 4%;
  align-items: center;
}
.identity { grid-area: title; align-self: end; }
h2 { font-size: clamp(2rem, 3.8vw, 3.85rem); line-height: 1.2; }
.tagline { margin-top: 1.2rem; font-size: var(--step-2); line-height: 1.55; }
.tagline span { display: inline-block; max-width: 100%; }
.summary { grid-area: summary; color: var(--steel); line-height: 1.95; text-wrap: pretty; }
.visual { grid-area: visual; min-width: 0; }
.stage { position: relative; aspect-ratio: 3/2; }
.stage > img { width: 100%; height: 100%; object-fit: contain; border-radius: 8px; }
.gallery { display: flex; justify-content: center; gap: .7rem; margin-top: 1rem; }
.gallery button {
  border: 1px solid var(--line-strong);
  height: 44px;
  width: 64px;
  padding: 0;
  color: var(--steel);
  font-size: .84rem;
  overflow: hidden;
  border-radius: 5px;
  transition: color var(--fast), border-color var(--fast);
}
.gallery button:first-child, .diagram button { width: 85px; }
.gallery img { width: 100%; height: 100%; object-fit: cover; opacity: .7; }
.gallery button[aria-pressed=true], .gallery button:hover { color: var(--energy); border-color: var(--energy); }
.gallery button[aria-pressed=true] img { opacity: 1; }
.diagram { gap: 1.75rem; }
.diagram button { border: 0; border-bottom: 2px solid transparent; border-radius: 0; }
dl, dd { margin: 0; }
.metrics { grid-area: metrics; display: flex; gap: 12%; align-self: start; }
.metrics > div { display: flex; flex-direction: column-reverse; gap: .45rem; }
.metrics dd {
  color: var(--energy);
  font: 500 clamp(2rem, 3.5vw, 3.8rem)/1.1 var(--font-display);
  letter-spacing: -.035em;
}
.metrics dt { font-size: .96rem; color: var(--steel); }

/* 传感阵列采用网格底纹，读数紧邻对应的结构示意。 */
#array .showcase {
  background: radial-gradient(ellipse 53% 92% at 24% 41%, #0d4759, transparent), #03121d;
}
#array .showcase::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background-image: radial-gradient(#67c2cb5c 1px, transparent 1px);
  background-size: 22px 22px;
  mask-image: linear-gradient(90deg, black, transparent 64%);
}
#array .overview {
  grid-template-columns: minmax(0, 54fr) minmax(0, 46fr);
  grid-template-areas: "visual title" "visual metrics" "visual summary";
}
#array .metrics { align-self: center; border-block: 1px solid var(--line); padding-block: 1.4rem; }
#array .summary { align-self: start; }

/* 薄膜、参数和说明分列，保留横向弯曲的完整轮廓。 */
#stack .showcase {
  background: radial-gradient(ellipse at 47% 35%, #263a54, transparent 58%), linear-gradient(118deg, #081425, #08172c 65%, #17243a);
}
#stack .overview {
  grid-template-areas: "title visual metrics" "summary visual metrics";
  grid-template-columns: minmax(0, 32fr) minmax(0, 48fr) minmax(0, 20fr);
  column-gap: 2%;
}
#stack .metrics { flex-direction: column; gap: 2.4rem; align-self: center; justify-self: end; }
#stack .metrics dd { font-size: clamp(1.7rem, 2.7vw, 3.1rem); color: #ffdcab; }
#stack h2 { font-size: clamp(1.95rem, 3.1vw, 3.3rem); }
#stack .summary { align-self: start; }

/* 射频链路以延展的脉冲圆弧呼应电路板。 */
#power .showcase {
  background: radial-gradient(ellipse at 30% 60%, #133662, transparent 58%), #040c1c;
}
#power .overview {
  grid-template-areas: "title title" "visual summary" "visual metrics";
  grid-template-columns: minmax(0, 54fr) minmax(0, 46fr);
}
#power .identity {
  display: grid;
  grid-template-columns: 54fr 46fr;
  align-items: end;
  column-gap: 4%;
}
#power .section-label { grid-column: 1/-1; }
#power .tagline { margin-top: 0; }
#power .summary { align-self: end; }
#power .visual { position: relative; }
#power .stage::before {
  content: '';
  position: absolute;
  inset: -6% -4%;
  z-index: -1;
  background: repeating-radial-gradient(ellipse, #6fbbff30 0 1px, transparent 1px 9%);
  mask-image: radial-gradient(ellipse, transparent 34%, black 60%, transparent 73%);
}

/* 展开区在主图和标题的网格之外，只向下增长。 */
.actions { border-top: 1px solid var(--line-strong); margin-top: clamp(2rem, 4vw, 4rem); position: relative; }
summary, .actions a { display: flex; gap: .9rem; align-items: center; min-height: 4rem; cursor: pointer; }
summary { width: fit-content; }
summary::-webkit-details-marker { display: none; }
summary::after { content: '+'; color: var(--energy); font-size: 1.3rem; }
details[open] summary::after { content: '−'; }
.actions a { position: absolute; right: 0; top: 0; color: var(--energy); }
.actions svg { fill: none; stroke: currentColor; stroke-width: 1.65; }
.spec-body { display: grid; grid-template-columns: 1fr 1fr; gap: 5%; padding: .75rem 0 1.8rem; color: var(--steel); line-height: 1.9; }
.specs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .65rem 2rem; }
.specs div { display: flex; justify-content: space-between; gap: .6rem; border-bottom: 1px solid var(--line); }
.specs dd { color: var(--bone); }
.evidence { padding-block: clamp(3rem, 5vw, 5.5rem); }
.evidence h3 { font-size: var(--step-3); margin-bottom: 1.5rem; line-height: 1.3; }
.evidence h3 span { display: inline-block; margin-left: .65em; padding-left: .65em; border-left: 1px solid #9cb4c9; color: var(--blue); }
@media (max-width: 960px) {
  .product .overview, #array .overview, #stack .overview, #power .overview {
    grid-template-columns: minmax(0,1fr);
    grid-template-areas: "title" "visual" "summary" "metrics";
    row-gap: 1.8rem;
  }
  #power .identity { display: block; }
  #power .tagline { margin-top: 1.2rem; }
  #stack .metrics { justify-self: stretch; flex-direction: row; gap: 9%; }
  .visual { width: min(100%, 520px); justify-self: center; }
  .gallery { gap: .45rem; }
  .gallery button:first-child { min-width: 66px; }
  .diagram { gap: 1rem; }
  .spec-body { grid-template-columns: 1fr; gap: 1.4rem; }
}
@media (max-width: 580px) {
  .evidence h3 span { display: block; margin: .45rem 0 0; padding: 0; border: none; font-size: 1.1rem; }
  .specs { grid-template-columns: 1fr; }
  .metrics { gap: 9%; }
  .metrics dd, #stack .metrics dd { font-size: clamp(1.45rem, 6.8vw, 2rem); }
}
</style>
