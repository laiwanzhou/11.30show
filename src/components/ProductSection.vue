<script setup>
/**
 * 一条产品线。
 *
 * 交替左右排版，让滚动时视线在两侧之间移动，避免整页变成一列卡片。
 * 每条分区顶部只给三样东西：编号、名称、规格——其余内容往下展开。
 */
import { computed, ref } from 'vue'
import EvidenceTabs from './EvidenceTabs.vue'
import { useReveal } from '../composables/useReveal'

const props = defineProps({
  product: { type: Object, required: true },
  flip: { type: Boolean, default: false }
})

const emit = defineEmits(['preview'])

const shot = ref(0)

const shots = computed(() => [props.product.cover, ...props.product.gallery])

const hasGallery = computed(() => shots.value.length > 1)

const rootRef = ref(null)
useReveal(rootRef)
</script>

<template>
  <section ref="rootRef" :id="product.id" class="prod" :class="{ 'is-flip': flip }">
    <div class="shell prod__page">
      <!-- 分区标记：编号真的代表顺序，所以保留 -->
      <header class="prod__head" data-reveal>
        <span class="prod__index tabular">{{ product.index }}</span>
        <div class="prod__names">
          <h2 class="prod__name">{{ product.name }}</h2>
          <p class="prod__latin">{{ product.latin }}<span class="prod__model tabular">{{ product.model }}</span></p>
        </div>
        <p class="prod__count tabular">
          {{ product.papers.length }} 篇论文 · {{ product.patents.length }} 项专利
        </p>
      </header>

      <div class="prod__body">
        <!-- 图像 -->
        <div class="prod__media" data-reveal>
          <div class="prod__frame">
            <img
              :key="shots[shot]"
              :src="shots[shot]"
              :alt="`${product.name} 实拍与示意`"
              loading="lazy"
            />
            <span class="prod__frame-tag tabular">{{ product.model }}</span>
          </div>

          <div v-if="hasGallery" class="prod__thumbs">
            <button
              v-for="(s, i) in shots"
              :key="s"
              class="prod__thumb"
              :class="{ 'is-on': shot === i }"
              type="button"
              :aria-label="`查看第 ${i + 1} 张图`"
              :aria-pressed="shot === i"
              @click="shot = i"
            >
              <img :src="s" alt="" loading="lazy" />
            </button>
          </div>
        </div>

        <!-- 文字 -->
        <div class="prod__text" data-reveal>
          <p class="prod__tagline">{{ product.tagline }}</p>
          <p class="prod__summary">{{ product.summary }}</p>
          <p class="prod__detail">{{ product.detail }}</p>

          <dl class="prod__specs">
            <div v-for="s in product.specs" :key="s.k" class="prod__spec">
              <dt>{{ s.k }}</dt>
              <dd class="tabular">{{ s.v }}</dd>
            </div>
          </dl>
        </div>
      </div>

    </div>
    <div class="shell prod__page prod__evidence" data-page-start>
        <h3>{{ product.name }} · 研究成果</h3>
        <EvidenceTabs :product="product" @preview="emit('preview', $event)" />
    </div>
  </section>
</template>

<style scoped>
.prod {
  position: relative;

  border-top: 1px solid var(--line);
}

/* 顶部标题行 */
.prod__head {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr) auto;
  align-items: end;
  gap: 1.25rem;
  padding-bottom: 1.5rem;
  margin-bottom: clamp(2rem, 4vw, 3rem);
}

.prod__index {
  font-size: 0.75rem;
  letter-spacing: 0.1em;
  color: var(--energy);
  padding-bottom: 0.75rem;
}

.prod__names {
  min-width: 0;
}

.prod__name {
  font-size: var(--step-3);
  font-weight: 700;
  letter-spacing: 0.01em;
}

.prod__latin {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0.75rem;
  margin-top: 0.5rem;
  font-family: var(--font-mono);
  font-size: 0.66rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--steel-dim);
}

.prod__model {
  padding-left: 0.75rem;
  border-left: 1px solid var(--line-strong);
  color: var(--signal);
  letter-spacing: 0.1em;
}

.prod__count {
  font-size: 0.68rem;
  letter-spacing: 0.08em;
  color: var(--steel-dim);
  padding-bottom: 0.85rem;
  white-space: nowrap;
}

/* 主体两栏 */
.prod__body {
  display: grid;
  grid-template-columns: minmax(0, 1.08fr) minmax(0, 1fr);
  gap: clamp(1.75rem, 4vw, 3.5rem);
  align-items: start;
}

.is-flip .prod__body {
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.08fr);
}

.is-flip .prod__media {
  order: 2;
}

.is-flip .prod__text {
  order: 1;
}

.prod__media {
  min-width: 0;
}

.prod__frame {
  position: relative;
  aspect-ratio: 16 / 11;
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: var(--ink-700);
}

.prod__frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  animation: swap 520ms var(--ease);
}

@keyframes swap {
  from {
    opacity: 0;
    transform: scale(1.02);
  }
}

.prod__frame-tag {
  position: absolute;
  left: 0;
  bottom: 0;
  padding: 0.35rem 0.7rem;
  font-size: 0.6rem;
  letter-spacing: 0.14em;
  color: var(--ink-900);
  background: var(--energy);
}

.prod__thumbs {
  display: flex;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.prod__thumb {
  width: 64px;
  aspect-ratio: 16 / 11;
  overflow: hidden;
  border: 1px solid var(--line);
  opacity: 0.5;
  transition: opacity 220ms var(--ease), border-color 220ms var(--ease);
}

.prod__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.prod__thumb:hover {
  opacity: 0.85;
}

.prod__thumb.is-on {
  opacity: 1;
  border-color: var(--energy);
}

/* 文本 */
.prod__text {
  min-width: 0;
}

/* 一句主张用较大字号，是这段文字的入口 */
.prod__tagline {
  font-family: var(--font-display);
  font-size: var(--step-2);
  font-weight: 600;
  line-height: 1.5;
  letter-spacing: 0.005em;
  color: var(--bone);
  margin-bottom: 1.1rem;
}

.prod__summary {
  font-size: 0.95rem;
  line-height: 1.95;
  color: #b0ada5;
  margin-bottom: 0.9rem;
}

.prod__detail {
  font-size: 0.9rem;
  line-height: 1.95;
  color: var(--steel);
  padding-left: 1rem;
  border-left: 1px solid var(--line-strong);
}

/* 规格表：两列成对，便于扫读 */
.prod__specs {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0;
  margin: clamp(1.5rem, 3vw, 2rem) 0 0;
  border-top: 1px solid var(--line);
}

.prod__spec {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.7rem 0;
  border-bottom: 1px solid var(--line);
}

.prod__spec:nth-child(odd) {
  padding-right: 1.25rem;
}

.prod__spec:nth-child(even) {
  padding-left: 1.25rem;
  border-left: 1px solid var(--line);
}

.prod__spec dt {
  font-size: 0.72rem;
  letter-spacing: 0.04em;
  color: var(--steel-dim);
}

.prod__spec dd {
  margin: 0;
  font-size: 0.8rem;
  color: var(--bone);
}

.prod__page {
  padding-block: clamp(1.5rem, 4vh, 3rem);
}
.prod__evidence h3 { margin-bottom: 1.5rem; font-size: var(--step-2); }
@media (min-width: 901px) {
  .prod__page { min-height: calc(100svh - var(--header-h)); display: flex; flex-direction: column; justify-content: center; }
}

.prod__evidence {

  border-top: 1px solid var(--line);
}

@media (max-width: 900px) {
  .prod__head {
    grid-template-columns: auto minmax(0, 1fr);
    row-gap: 0.5rem;
  }

  .prod__count {
    grid-column: 2;
    padding-bottom: 0;
  }

  .prod__body,
  .is-flip .prod__body {
    grid-template-columns: 1fr;
  }

  .is-flip .prod__media {
    order: 0;
  }

  .is-flip .prod__text {
    order: 1;
  }
}

@media (max-width: 560px) {
  .prod__specs {
    grid-template-columns: 1fr;
  }

  .prod__spec:nth-child(odd),
  .prod__spec:nth-child(even) {
    padding-inline: 0;
    border-left: 0;
  }
}
</style>
