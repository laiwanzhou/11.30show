<script setup>
import { milestones, products } from '../data/projects'

const chapters = milestones.map(milestone => ({
  year: milestone.year,
  products: products.filter(product => milestone.ids.includes(product.id))
}))
</script>

<template>
  <section id="timeline" class="timeline">
    <div class="shell">
      <header>
        <h2>研发历程</h2>
        <p>示例时间轴 · 按现有论文示例年份排列</p>
      </header>
      <ol>
        <li v-for="chapter in chapters" :key="chapter.year">
          <time>{{ chapter.year }}</time>
          <div class="illustrations" aria-hidden="true">
            <svg v-for="product in chapter.products" :key="product.id" viewBox="0 0 780 520">
              <use :href="'#catalog-art-' + product.id" />
            </svg>
          </div>
          <div class="line" aria-hidden="true"></div>
          <a v-for="product in chapter.products" :key="product.id" :href="'#' + product.id">
            {{ product.name }}
            <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path d="M3 17 17 3M4 3H17V16"/></svg>
          </a>
        </li>
      </ol>
    </div>
  </section>
</template>

<style scoped>
.timeline {
  background: radial-gradient(ellipse at 50% 57%, #1a3957, transparent 72%), var(--ink-800);
  padding-block: var(--section-pad);
}
header { display: flex; align-items: baseline; gap: 1rem; flex-wrap: wrap; justify-content: space-between; }
h2 { font-size: var(--step-4); }
p { color: var(--steel-dim); margin-top: .8rem; font-size: .9rem; }
ol { display: grid; grid-template-columns: repeat(3, 1fr); margin-top: clamp(3rem,5vw,5rem); }
time { font: 500 clamp(2.7rem, 5vw, 5.5rem)/1 var(--font-display); color: var(--energy); letter-spacing: -.055em; }
.illustrations {
  height: clamp(10rem, 16vw, 15rem);
  display: flex;
  align-items: center;
  margin: 1.5rem 0 0;
}
.illustrations svg { width: 88%; height: 100%; }
.illustrations svg:not(:only-child) { width: 53%; }
.illustrations svg + svg { margin-left: -11%; transform: translateY(16%); }
.line { height: 1px; background: var(--line-strong); margin: 2rem 0; position: relative; }
.line::before {
  content: '';
  position: absolute;
  width: 11px;
  height: 11px;
  border-radius: 100%;
  background: var(--energy);
  box-shadow: 0 0 0 6px #59dffd17, 0 0 20px #59dffd7a;
  top: -5px;
}
a { display: flex; align-items: center; gap: 1rem; font-size: clamp(1rem, 1.5vw, 1.38rem); margin-top: .65rem; width: fit-content; }
a:hover { color: var(--energy); }
a svg { fill: none; stroke: currentColor; stroke-width: 1.5; }
@media (max-width: 760px) {
  ol { grid-template-columns: 1fr; padding-left: .5rem; }
  li { position: relative; padding: 0 0 2.8rem 2.2rem; }
  li:last-child { padding-bottom: 0; }
  .line { position: absolute; width: 1px; height: 100%; left: 0; top: 1.5rem; margin: 0; }
  .line::before { left: -5px; }
  li:last-child .line { height: 0; }
  header { display: block; }
  .illustrations { height: min(43vw, 13rem); margin-top: .5rem; }
}
</style>
