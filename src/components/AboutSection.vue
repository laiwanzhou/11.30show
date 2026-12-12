<script setup>
import { ref } from 'vue'
import { site, products } from '../data/projects'
import { useReveal } from '../composables/useReveal'

const root = ref(null)
useReveal(root)
</script>

<template>
  <section id="about" ref="root" class="about">
    <div class="shell">
      <div class="intro" data-reveal>
        <div class="portrait">
          <img :src="site.labPhoto" alt="张岩教授在实验室接受专访" loading="lazy" />
        </div>
        <div class="prose">
          <p class="section-label">{{ site.lab }}</p>
          <h2>让输入本身<br/>成为能源</h2>
          <p>{{ site.statement }}</p>
          <p>{{ site.statementRest }}</p>
        </div>
      </div>
      <dl data-reveal>
        <div v-for="stat in site.stats" :key="stat.k">
          <dt>{{ stat.k }}</dt>
          <dd>{{ stat.v }}</dd>
          <dd class="note">{{ stat.note }}</dd>
        </div>
      </dl>
      <p class="note">论文、专利及统计数据为静态示例，正式内容整理中。</p>
    </div>
    <footer id="contact">
      <div class="shell foot">
        <div>
          <h3>{{ site.lab }}</h3>
          <p>{{ site.institute }}</p>
        </div>
        <div>
          <h4>产品系列</h4>
          <a v-for="product in products" :key="product.id" :href="'#' + product.id">{{ product.name }}</a>
        </div>
        <div>
          <h4>联系我们</h4>
          <a class="mail" :href="'mailto:' + site.contact.email">{{ site.contact.email }}</a>
          <p>{{ site.contact.address }}<br/>{{ site.contact.postal }}</p>
        </div>
      </div>
    </footer>
  </section>
</template>

<style scoped>
.about { background: var(--ink-800); padding-top: var(--section-pad); }
.intro { display: grid; grid-template-columns: 1.1fr 1fr; gap: 6%; align-items: center; }
.portrait { position: relative; overflow: hidden; border-radius: .65rem; aspect-ratio: 1.34; }
.portrait img { position: absolute; width: 100%; height: 117%; object-fit: cover; object-position: 24% top; }
h2 { font-size: var(--step-4); line-height: 1.14; color: var(--bone); margin-bottom: 1.6rem; }
.prose { color: var(--steel); line-height: 2; font-size: 1.05rem; }
.prose p + p { margin-top: 1rem; }
dl { margin: 4.5rem 0 2rem; padding-top: 3rem; border-top: 1px solid var(--line-strong); display: grid; grid-template-columns: repeat(4,1fr); }
dl > div { display: flex; flex-direction: column; }
dt { font-size: 1.1rem; }
dd { margin: 0; }
dd:first-of-type { order: -1; font: 500 clamp(3rem, 6vw, 6.5rem)/1 var(--font-display); letter-spacing: -.035em; color: var(--energy); margin-bottom: 1rem; }
.note { color: var(--steel-dim); font-size: .85rem; }
footer { margin-top: var(--section-pad); padding-block: 4rem; color: var(--steel); background: #030913; }
.foot { display: grid; grid-template-columns: 1.3fr .8fr 1.15fr; gap: 2rem; font-size: .93rem; }
h3 { font-size: 2rem; color: white; margin-bottom: .8rem; }
h4 { font-size: 1rem; color: white; margin-bottom: 1rem; }
a { display: block; width: fit-content; padding-block: .15rem; }
a:hover { text-decoration: underline; text-underline-offset: .25em; }
.mail { color: var(--energy); font-size: 1.13rem; margin-bottom: .65rem; }
@media(max-width: 800px) {
  .intro, .foot { grid-template-columns: 1fr; gap: 2rem; }
  .portrait { aspect-ratio: 1.78; }
  dl { grid-template-columns: 1fr 1fr; gap: 2rem; margin-top: 2rem; }
}
</style>
