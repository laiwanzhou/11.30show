<script setup>
import { ref } from 'vue'
import { site } from '../data/projects'
import { useReveal } from '../composables/useReveal'

const rootRef = ref(null)
useReveal(rootRef)
</script>

<template>
  <section ref="rootRef" id="about" class="about">
    <div class="shell">
      <div class="about__head" data-reveal>
        <p class="about__kicker">关于</p>
        <h2 class="about__title">让输入本身<br />成为能源</h2>
      </div>

      <div class="about__body">
        <div class="about__prose" data-reveal>
          <p class="about__lede">{{ site.statement }}</p>
          <p class="about__rest">{{ site.statementRest }}</p>

          <p class="about__note">
            页面上的论文与专利信息为占位示例，用于确认排版与交互，正式内容仍在整理中。
          </p>
        </div>

        <aside class="about__side" data-reveal>
          <dl class="about__stats">
            <div v-for="s in site.stats" :key="s.k" class="about__stat">
              <dt class="about__stat-k">{{ s.k }}</dt>
              <dd class="about__stat-v tabular">{{ s.v }}</dd>
              <dd class="about__stat-n">{{ s.note }}</dd>
            </div>
          </dl>

          <div class="about__contact">
            <p class="about__contact-k">联系</p>
            <a class="about__mail" :href="`mailto:${site.contact.email}`">
              {{ site.contact.email }}
            </a>
            <p class="about__addr">
              {{ site.contact.address }}<br />
              <span class="tabular">{{ site.contact.postal }}</span>
            </p>
          </div>
        </aside>
      </div>
    </div>

    <footer class="foot">
      <div class="shell foot__inner">
        <p class="foot__lab">{{ site.lab }} · {{ site.labLatin }}</p>
        <p class="foot__inst">{{ site.institute }}</p>
        <p class="foot__year tabular">2026</p>
      </div>
    </footer>
  </section>
</template>

<style scoped>
.about {
  position: relative;
  padding-top: clamp(4rem, 9vw, 7rem);
  border-top: 1px solid var(--line);
  background: linear-gradient(to bottom, var(--ink-900), #04070a);
}

.about__head {
  display: grid;
  grid-template-columns: minmax(0, 200px) minmax(0, 1fr);
  gap: clamp(1.5rem, 4vw, 4rem);
  align-items: start;
  padding-bottom: clamp(2rem, 4vw, 3rem);
}

.about__kicker {
  font-family: var(--font-mono);
  font-size: 0.62rem;
  letter-spacing: 0.2em;
  color: var(--steel-dim);
  padding-top: 0.9rem;
}

.about__title {
  font-size: var(--step-4);
  font-weight: 700;
  line-height: 1.12;
  letter-spacing: 0.02em;
}

.about__body {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr);
  gap: clamp(2rem, 5vw, 4.5rem);
  padding-block: clamp(1rem, 3vw, 2rem) clamp(3rem, 6vw, 5rem);
}

.about__prose,
.about__side {
  min-width: 0;
}

.about__lede {
  font-size: clamp(1rem, 1.5vw, 1.1rem);
  line-height: 1.95;
  color: #c4c1b8;
  margin-bottom: 1rem;
}

.about__rest {
  font-size: 0.95rem;
  line-height: 1.95;
  color: var(--steel);
}

.about__note {
  margin-top: 1.75rem;
  padding: 0.85rem 1rem;
  font-size: 0.8rem;
  line-height: 1.8;
  color: var(--steel-dim);
  border-left: 2px solid var(--line-strong);
}

/* 统计与联系 */
.about__stats {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0;
  margin: 0;
  border-top: 1px solid var(--line-strong);
}

.about__stat {
  padding: 1rem 0;
  border-bottom: 1px solid var(--line);
}

.about__stat:nth-child(odd) {
  padding-right: 1rem;
}

.about__stat:nth-child(even) {
  padding-left: 1rem;
  border-left: 1px solid var(--line);
}

.about__stat-k {
  font-size: 0.7rem;
  letter-spacing: 0.04em;
  color: var(--steel-dim);
}

.about__stat-v {
  margin: 0.25rem 0 0;
  font-family: var(--font-display);
  font-size: clamp(1.6rem, 3vw, 2.1rem);
  font-weight: 600;
  line-height: 1.1;
  color: var(--bone);
}

.about__stat-n {
  margin: 0.2rem 0 0;
  font-size: 0.66rem;
  color: var(--steel-dim);
}

.about__contact {
  margin-top: 2rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--line);
}

.about__contact-k {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.2em;
  color: var(--steel-dim);
  margin-bottom: 0.5rem;
}

.about__mail {
  font-size: 0.9rem;
  color: var(--bone);
  border-bottom: 1px solid var(--line-strong);
  transition: border-color 220ms var(--ease);
}

.about__mail:hover {
  border-bottom-color: var(--energy);
}

.about__addr {
  margin-top: 0.75rem;
  font-size: 0.78rem;
  line-height: 1.8;
  color: var(--steel-dim);
}

/* 页脚 */
.foot {
  border-top: 1px solid var(--line);
  padding-block: 1.5rem;
}

.foot__inner {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.5rem 1.5rem;
}

.foot__lab {
  font-size: 0.78rem;
  color: var(--steel);
}

.foot__inst {
  font-size: 0.7rem;
  color: var(--steel-dim);
}

.foot__year {
  font-size: 0.7rem;
  color: var(--steel-dim);
}

@media (max-width: 900px) {
  .about__head {
    grid-template-columns: 1fr;
    gap: 0.5rem;
  }

  .about__kicker {
    padding-top: 0;
  }

  .about__body {
    grid-template-columns: 1fr;
  }
}
</style>
