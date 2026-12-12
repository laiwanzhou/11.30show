<script setup>
import { ref } from 'vue'
import ProductArt from './ProductArt.vue'
import { products } from '../data/projects'
import { useReveal } from '../composables/useReveal'

const root = ref(null)
useReveal(root)
</script>

<template>
  <section id="platforms" ref="root" class="toc light-section">
    <div class="shell">
      <h2 data-reveal>四条产品线</h2>
      <ol class="products" data-reveal>
        <li v-for="product in products" :key="product.id">
          <a :href="'#' + product.id">
            <div class="picture"><ProductArt :id="product.id" /></div>
            <div class="title">
              <h3>{{ product.name }}</h3>
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
                <path d="M2 10h16m-7-7 7 7-7 7" />
              </svg>
            </div>
            <span>{{ product.latin }}</span>
          </a>
        </li>
      </ol>
    </div>
  </section>
</template>

<style scoped>
.toc { padding-block: var(--section-pad); }
h2 { font-size: var(--step-4); }
.products {
  display: grid;
  grid-template-columns: repeat(4, minmax(0,1fr));
  gap: 2.4rem clamp(1rem, 1.8vw, 2rem);
  margin-top: clamp(2rem, 4vw, 4rem);
}
a { display: block; }
.picture {
  overflow: hidden;
  display: grid;
  place-items: center;
  aspect-ratio: 1.1;
  border-radius: 10px;
  background: radial-gradient(ellipse at 50% 40%, #214468, #0a182c 75%);
}
.picture svg { transition: transform var(--slow) var(--ease); }
a:hover .picture svg { transform: scale(1.09) translateY(-2%); }
.title { display: flex; align-items: center; justify-content: space-between; gap: .3rem; margin: 1.2rem 0 .3rem; }
.title svg { flex: none; color: var(--blue); }
h3 { font-size: clamp(1.05rem, 1.55vw, 1.45rem); line-height: 1.4; }
a:hover h3 { color: var(--blue); }
span { color: var(--paper-secondary); font-size: .86rem; line-height: 1.35; display: block; }
@media (max-width: 960px) {
  .products { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .picture { aspect-ratio: 1.32; }
}
@media (max-width: 520px) {
  .title { margin-top: .8rem; }
  h3 { font-size: clamp(.84rem, 3.7vw, 1.1rem); }
  .title svg { display: none; }
  span { font-size: .75rem; }
  .products { row-gap: 1.6rem; }
}
</style>
