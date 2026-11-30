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
  <section ref="rootRef" class="toc" aria-label="目录">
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
              <span class="toc__num tabular">{{ p.index }}</span>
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
  position: relative;
  padding-block: clamp(3rem, 7vw, 5.5rem);
  border-top: 1px solid var(--line);
  background: linear-gradient(to bottom, var(--ink-800), var(--ink-900));
}

.toc__grid {
  display: grid;
  grid-template-columns: minmax(0, 200px) minmax(0, 1fr);
  gap: clamp(1.5rem, 4vw, 4rem);
}

.toc__aside {
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  padding-top: 1.1rem;
}

.toc__aside-cn {
  font-size: 0.875rem;
  color: var(--bone);
}

.toc__aside-en {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--steel-dim);
}

.toc__item {
  min-width: 0;
}

.toc__list {
  border-top: 1px solid var(--line-strong);
}

.toc__link {
  display: grid;
  grid-template-columns: 2.5rem minmax(0, 1fr) auto 1.5rem;
  align-items: center;
  gap: 1rem;
  padding: 1.15rem 0.25rem;
  border-bottom: 1px solid var(--line);
  transition: background-color 240ms var(--ease), padding-left 240ms var(--ease);
}

.toc__link:hover {
  background: rgba(255, 255, 255, 0.025);
  padding-left: 0.75rem;
}

.toc__num {
  font-size: 0.75rem;
  color: var(--steel-dim);
  transition: color 240ms var(--ease);
}

.toc__link.is-active .toc__num,
.toc__link:hover .toc__num {
  color: var(--energy);
}

.toc__main {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  min-width: 0;
}

.toc__name {
  font-family: var(--font-display);
  font-size: clamp(1.05rem, 2vw, 1.35rem);
  font-weight: 600;
  letter-spacing: 0.01em;
}

.toc__latin {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--steel-dim);
}

.toc__meta {
  font-size: 0.66rem;
  letter-spacing: 0.06em;
  color: var(--steel-dim);
  white-space: nowrap;
}

.toc__arrow svg {
  width: 18px;
  height: 18px;
  fill: none;
  stroke: var(--steel-dim);
  stroke-width: 1.5;
  transition: transform 240ms var(--ease), stroke 240ms var(--ease);
}

.toc__link:hover .toc__arrow svg {
  transform: translateX(4px);
  stroke: var(--energy);
}

@media (max-width: 900px) {
  .toc__grid {
    grid-template-columns: 1fr;
    gap: 1.25rem;
  }

  .toc__aside {
    flex-direction: row;
    align-items: baseline;
    gap: 0.75rem;
    padding-top: 0;
  }
}

@media (max-width: 600px) {
  .toc__link {
    grid-template-columns: 2rem minmax(0, 1fr) 1.25rem;
    gap: 0.75rem;
  }

  .toc__meta {
    display: none;
  }
}
</style>
