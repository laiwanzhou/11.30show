<script setup>
/**
 * 目录。
 *
 * 产品线本来就是有顺序的，所以这里用编号而不是装饰性的短线；
 * 悬停时显示该线下的成果数量，让人在跳转前知道下面有多少东西。
 */
import { ref } from 'vue'
import { products } from '../data/projects'
import { useReveal } from '../composables/useReveal'

defineProps({
  activeId: { type: String, default: '' }
})

const emit = defineEmits(['navigate'])

const rootRef = ref(null)
useReveal(rootRef)
</script>

<template>
  <section id="platforms" ref="rootRef" class="toc" aria-label="目录">
    <div class="shell">
      <div class="toc__grid">
        <p class="toc__aside" data-reveal>
          <span class="toc__aside-cn">四条产品线</span>
          <span class="toc__aside-en">Four Platforms</span>
        </p>

        <ol class="toc__list" data-reveal>
          <li v-for="p in products" :key="p.id" class="toc__item">
            <a
              class="toc__link"
              :class="{ 'is-active': activeId === p.id }"
              :href="`#${p.id}`"
              @click.prevent="emit('navigate', p.id)"
            >
              <img class="toc__image" :src="p.cover" alt="" loading="lazy" />
              <span class="toc__main">
                <span class="toc__name">{{ p.name }}</span>
                <span class="toc__latin">{{ p.latin }}</span>
              </span>
              <span class="toc__meta tabular">
                {{ p.papers.length }} 论文 / {{ p.patents.length }} 专利
              </span>
              <span class="toc__arrow" aria-hidden="true">
                <svg viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6" /></svg>
              </span>
            </a>
          </li>
        </ol>
      </div>
    </div>
  </section>
</template>

<style scoped>
.toc {
  padding-block: clamp(4rem, 8vw, 8rem);
  background: #f4f2ed;
  color: #172321;
}
.toc__aside { margin-bottom: 2.25rem; }
.toc__aside-cn { display: block; font-size: var(--step-4); font-weight: 700; letter-spacing: -.04em; }
.toc__aside-en, .toc__latin, .toc__meta { color: #52615b; font-size: .8rem; }
.toc__list { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 2rem); }
.toc__link { position: relative; display: grid; gap: .8rem; height: 100%; align-content: start; border-top: 2px solid #28443c; padding-top: .8rem; }
.toc__image { width: 100%; aspect-ratio: 4/3; object-fit: contain; background: #10171a; }
.toc__main { display: grid; gap: .4rem; }
.toc__name { font-weight: 700; font-size: clamp(1.05rem, 1.6vw, 1.5rem); }
.toc__arrow { align-self: end; justify-self: end; }
.toc__arrow svg { width: 22px; fill: none; stroke: currentColor; stroke-width: 1.5; }
.toc__link:hover .toc__name { text-decoration: underline; text-underline-offset: .25em; }
@media (max-width: 900px) { .toc__list { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 420px) { .toc__list { grid-template-columns: 1fr; } }
</style>
