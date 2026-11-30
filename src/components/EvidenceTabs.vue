<script setup>
/**
 * 论文 / 专利切换。
 *
 * 一个产品线下的两类成果并不是同一件事，所以用标签页分开，
 * 而不是混在一个列表里用角标区分——后者需要逐条辨认，前者一眼可数。
 */
import { computed, ref } from 'vue'

const props = defineProps({
  product: { type: Object, required: true }
})

const emit = defineEmits(['preview'])

const tab = ref('papers')

const counts = computed(() => ({
  papers: props.product.papers.length,
  patents: props.product.patents.length
}))

const activeItems = computed(() =>
  tab.value === 'papers' ? props.product.papers : props.product.patents
)

function open(item, i) {
  emit('preview', { kind: tab.value === 'papers' ? 'paper' : 'patent', items: activeItems.value, index: i })
}
</script>

<template>
  <div class="ev">
    <div class="ev__head">
      <div class="ev__tabs" role="tablist" aria-label="成果类型">
        <button
          class="ev__tab"
          :class="{ 'is-on': tab === 'papers' }"
          type="button"
          role="tab"
          :aria-selected="tab === 'papers'"
          @click="tab = 'papers'"
        >
          论文
          <span class="ev__n tabular">{{ counts.papers }}</span>
        </button>
        <button
          class="ev__tab"
          :class="{ 'is-on': tab === 'patents' }"
          type="button"
          role="tab"
          :aria-selected="tab === 'patents'"
          @click="tab = 'patents'"
        >
          专利
          <span class="ev__n tabular">{{ counts.patents }}</span>
        </button>
      </div>

      <p class="ev__hint">点击查看完整页面</p>
    </div>

    <!-- 论文：横向缩略序列，按年份倒序 -->
    <ul v-if="tab === 'papers'" class="ev__strip" role="tabpanel">
      <li v-for="(p, i) in activeItems" :key="p.id" class="ev__card">
        <button class="ev__thumb" type="button" @click="open(p, i)">
          <img :src="p.image" :alt="`${p.journal} 论文页面：${p.title}`" loading="lazy" />
          <span v-if="p.note" class="ev__badge">{{ p.note }}</span>
          <span class="ev__zoom" aria-hidden="true">
            <svg viewBox="0 0 24 24">
              <circle cx="10.5" cy="10.5" r="6.5" />
              <path d="M15.5 15.5L21 21M10.5 7.5v6M7.5 10.5h6" />
            </svg>
          </span>
        </button>

        <div class="ev__info">
          <p class="ev__title">{{ p.title }}</p>
          <p class="ev__src">
            <span>{{ p.journal }}</span>
            <span class="ev__dot">·</span>
            <span class="tabular">{{ p.year }}</span>
          </p>
        </div>
      </li>
    </ul>

    <!-- 专利：文件名长，用列表更合适 -->
    <ul v-else class="ev__list" role="tabpanel">
      <li v-for="(p, i) in activeItems" :key="p.id" class="ev__row">
        <button class="ev__row-btn" type="button" @click="open(p, i)">
          <span class="ev__row-thumb">
            <img :src="p.image" :alt="`专利文件：${p.title}`" loading="lazy" />
          </span>
          <span class="ev__row-main">
            <span class="ev__row-title">{{ p.title }}</span>
            <span class="ev__row-meta">
              <span class="tabular">{{ p.pubNo }}</span>
              <span class="ev__dot">·</span>
              <span class="tabular">{{ p.date }}</span>
              <span class="ev__dot">·</span>
              <span class="ev__status" :class="{ 'is-granted': p.status === '已授权' }">
                {{ p.status }}
              </span>
            </span>
          </span>
          <span class="ev__row-open" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6" /></svg>
          </span>
        </button>
      </li>
    </ul>
  </div>
</template>

<style scoped>
.ev {
  min-width: 0;
}

.ev__head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1rem;
  padding-bottom: 0.9rem;
  border-bottom: 1px solid var(--line);
  margin-bottom: 1.5rem;
}

.ev__tabs {
  display: flex;
  gap: 0.35rem;
}

.ev__tab {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.45rem 0.9rem;
  font-size: 0.875rem;
  color: var(--steel);
  border: 1px solid transparent;
  transition: color 200ms var(--ease), border-color 200ms var(--ease),
    background-color 200ms var(--ease);
}

.ev__tab:hover {
  color: var(--bone);
}

.ev__tab.is-on {
  color: var(--ink-900);
  background: var(--bone);
  border-color: var(--bone);
}

.ev__n {
  font-size: 0.65rem;
  opacity: 0.6;
}

.ev__hint {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.12em;
  color: var(--steel-dim);
}

/* 论文横向条 */
.ev__strip {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: minmax(180px, min(31%, 34svh));
  gap: 1rem;
  overflow-x: auto;
  padding-bottom: 0.5rem;
  scrollbar-width: thin;
  scrollbar-color: var(--line-strong) transparent;
}

.ev__card {
  min-width: 0;
}

.ev__thumb {
  position: relative;
  display: block;
  width: 100%;
  aspect-ratio: 3 / 4;
  overflow: hidden;
  border: 1px solid var(--line);
  background: #fff;
  transition: border-color 260ms var(--ease), transform 260ms var(--ease);
}

.ev__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top center;
  transition: transform 500ms var(--ease), opacity 300ms var(--ease);
  opacity: 0.94;
}

.ev__thumb:hover {
  border-color: var(--energy);
}

.ev__thumb:hover img {
  transform: scale(1.035);
  opacity: 1;
}

.ev__badge {
  position: absolute;
  top: 0.5rem;
  left: 0.5rem;
  padding: 0.15rem 0.4rem;
  font-family: var(--font-mono);
  font-size: 0.55rem;
  letter-spacing: 0.1em;
  color: var(--ink-900);
  background: var(--energy);
}

.ev__zoom {
  position: absolute;
  right: 0.5rem;
  bottom: 0.5rem;
  display: grid;
  place-items: center;
  width: 26px;
  height: 26px;
  background: rgba(6, 9, 12, 0.8);
  border: 1px solid var(--line-strong);
  opacity: 0;
  transition: opacity 220ms var(--ease);
}

.ev__thumb:hover .ev__zoom,
.ev__thumb:focus-visible .ev__zoom {
  opacity: 1;
}

.ev__zoom svg {
  width: 13px;
  height: 13px;
  fill: none;
  stroke: var(--bone);
  stroke-width: 1.6;
}

.ev__info {
  padding-top: 0.7rem;
}

.ev__title {
  font-size: 0.82rem;
  line-height: 1.5;
  color: #c4c1b8;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.ev__src {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.35rem;
  margin-top: 0.4rem;
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.06em;
  color: var(--steel-dim);
}

.ev__dot {
  opacity: 0.5;
}

/* 专利列表 */
.ev__list {
  display: flex;
  flex-direction: column;
  border-top: 1px solid var(--line);
}

.ev__row {
  border-bottom: 1px solid var(--line);
}

.ev__row-btn {
  display: grid;
  grid-template-columns: 54px minmax(0, 1fr) 24px;
  align-items: center;
  gap: 1rem;
  width: 100%;
  padding: 0.9rem 0.2rem;
  text-align: left;
  transition: background-color 220ms var(--ease);
}

.ev__row-btn:hover {
  background: rgba(255, 255, 255, 0.03);
}

.ev__row-thumb {
  display: block;
  aspect-ratio: 3 / 4;
  overflow: hidden;
  border: 1px solid var(--line);
  background: #fff;
}

.ev__row-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top center;
}

.ev__row-main {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
  min-width: 0;
}

.ev__row-title {
  font-size: 0.9rem;
  line-height: 1.5;
  color: var(--bone);
}

.ev__row-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  font-family: var(--font-mono);
  font-size: 0.62rem;
  letter-spacing: 0.06em;
  color: var(--steel-dim);
}

.ev__status {
  color: var(--steel);
}

.ev__status.is-granted {
  color: var(--energy);
}

.ev__row-open svg {
  width: 17px;
  height: 17px;
  fill: none;
  stroke: var(--steel-dim);
  stroke-width: 1.5;
  transition: transform 240ms var(--ease), stroke 240ms var(--ease);
}

.ev__row-btn:hover .ev__row-open svg {
  transform: translateX(3px);
  stroke: var(--energy);
}

@media (max-width: 640px) {
  .ev__hint {
    display: none;
  }

  .ev__strip {
    grid-auto-columns: 62%;
  }

  .ev__row-btn {
    grid-template-columns: 44px minmax(0, 1fr);
    gap: 0.85rem;
  }

  .ev__row-open {
    display: none;
  }
}
</style>

