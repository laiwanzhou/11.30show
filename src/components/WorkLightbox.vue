<script setup>
/**
 * 截图查看器。
 *
 * 论文与专利的截图在列表里必然被缩得很小，这个弹层负责把字还给人。
 * 支持左右切换与 Esc 关闭，因为使用者很可能连着看好几张。
 */
import { computed, onBeforeUnmount, ref, watch } from 'vue'

const props = defineProps({
  items: { type: Array, required: true },
  index: { type: Number, default: 0 },
  open: { type: Boolean, default: false },
  kind: { type: String, default: 'paper' }
})

const emit = defineEmits(['close', 'update:index'])

const viewer = ref(null)
const zoom = ref(false)
const stage = ref(null)
let previousOverflow = ''

const current = computed(() => props.items[props.index] || null)

function close() {
  emit('close')
}

function step(dir) {
  if (!props.items.length) return
  const next = (props.index + dir + props.items.length) % props.items.length
  zoom.value = false
  emit('update:index', next)
}

function dismiss() {
  if (!viewer.value?.open) return
  document.body.style.overflow = previousOverflow
  viewer.value.close()
  zoom.value = false
}

watch([() => props.index, zoom], () => {
  stage.value?.scrollTo({ top: 0, left: 0, behavior: 'instant' })
}, { flush: 'post' })

watch(
  () => props.open,
  (open) => {
    if (!open) return dismiss()
    previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    viewer.value.showModal()
  },
  { flush: 'post' }
)

onBeforeUnmount(dismiss)
</script>

<template>
  <Teleport to="body">
    <dialog
      ref="viewer"
      class="lb"
      :aria-label="kind === 'patent' ? '专利文件' : '论文页面'"
      @cancel.prevent="close"
      @keydown.right.prevent="step(1)"
      @keydown.left.prevent="step(-1)"
      @click.self="close"
    >
      <div class="lb__bar">
        <div class="lb__nav">
          <button v-if="items.length > 1" class="lb__arrow" type="button" aria-label="上一张" @click="step(-1)">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" /></svg>
          </button>
          <p class="lb__count tabular" aria-live="polite">
            {{ String(index + 1).padStart(2, '0') }} / {{ String(items.length).padStart(2, '0') }}
          </p>
          <button v-if="items.length > 1" class="lb__arrow" type="button" aria-label="下一张" @click="step(1)">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" /></svg>
          </button>
        </div>
        <div class="lb__bar-actions">
          <button class="lb__btn" type="button" :aria-label="zoom ? '适应窗口' : '原始尺寸'" @click="zoom = !zoom">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <circle cx="10" cy="10" r="7" />
              <path d="M15 15l6 6M7 10h6" />
              <path v-if="!zoom" d="M10 7v6" />
            </svg>
            <span>{{ zoom ? '适应窗口' : '原始尺寸' }}</span>
          </button>
          <button class="lb__btn" type="button" autofocus aria-label="关闭" @click="close">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M5 19 19 5" /></svg>
            <span>关闭</span>
          </button>
        </div>
      </div>

      <div v-if="current" ref="stage" class="lb__stage" :class="{ 'is-zoom': zoom }" @click.self="close">
        <img
          :key="current.id"
          class="lb__img"
          :src="current.image"
          :alt="current.title"
          @click="zoom = !zoom"
        />
      </div>

      <div v-if="current" class="lb__foot">
        <div v-for="(item, i) in items" :key="item.id" class="lb__meta" :aria-hidden="i !== index">
          <p class="lb__title">{{ item.title }}</p>
          <p class="lb__sub">
            <template v-if="kind === 'patent'">
              <span class="tabular">{{ item.pubNo }}</span>
              <span class="lb__sep">·</span>
              <span :class="{ 'lb__ok': item.status === '已授权' }">{{ item.status }}</span>
            </template>
            <template v-else>
              <span>{{ item.journal }}</span>
              <span class="lb__sep">·</span>
              <span class="tabular">{{ item.year }}</span>
            </template>
          </p>
        </div>
      </div>
    </dialog>
  </Teleport>
</template>

<style scoped>
.lb[open] {
  position: fixed;
  inset: 0;
  width: 100%;
  max-width: 100%;
  height: 100%;
  max-height: 100%;
  margin: 0;
  padding: 0;
  border: 0;
  color: var(--paper);
  display: grid;
  grid-template-rows: auto minmax(0, 1fr) auto;
  background: rgba(5, 14, 26, 0.97);
  backdrop-filter: blur(12px);
  animation: lb-in var(--fast) var(--ease);
}

@keyframes lb-in {
  from {
    opacity: 0;
  }
}

.lb__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1rem clamp(1rem, 4vw, 2.5rem);
  border-bottom: 1px solid var(--line);
}

.lb__count {
  font-size: 0.85rem;
  letter-spacing: 0.14em;
  color: var(--steel);
}

.lb__bar-actions {
  display: flex;
  gap: 0.5rem;
}

.lb__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: .5rem;
  font-size: 0.875rem;
  color: var(--steel);
  padding: 0.5rem 1rem;
  min-height: 44px;
  border-radius: 2rem;
  border: 1px solid var(--line);
  transition: color var(--fast) var(--ease), border-color var(--fast) var(--ease);
}

.lb__btn:hover {
  color: var(--bone);
  border-color: var(--line-strong);
}

.lb__stage {
  overflow: auto;
  overscroll-behavior: contain;
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
  place-items: center;
  padding: clamp(1rem, 3vw, 2rem);
}

.lb__img {
  max-width: min(760px, 94%);
  max-height: 100%;
  object-fit: contain;
  border: 1px solid var(--line);
  background: #fff;
  cursor: zoom-in;
}

.lb__stage.is-zoom {
  place-items: start safe center;
}

.lb__stage.is-zoom .lb__img {
  max-width: none;
  max-height: none;
  cursor: zoom-out;
}

.lb__foot {
  display: grid;
  padding: 1rem clamp(1rem, 4vw, 2.5rem) 1.25rem;
  border-top: 1px solid var(--line);
}

.lb__meta {
  grid-area: 1 / 1;
  min-width: 0;
}

.lb__meta[aria-hidden="true"] {
  visibility: hidden;
}

.lb__title {
  font-family: var(--font-display);
  font-size: 0.975rem;
  font-weight: 600;
  max-width: 74ch;
}

.lb__sub {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
  margin-top: 0.35rem;
  font-size: 0.78rem;
  color: var(--steel);
}

.lb__sep {
  color: var(--line-strong);
}

.lb__ok {
  color: var(--energy);
}

.lb__nav {
  display: flex;
  gap: .8rem;
  align-items: center;
  flex-shrink: 0;
}

.lb__arrow {
  display: grid;
  place-items: center;
  width: 44px;
  height: 44px;
  border: 1px solid var(--line);
  border-radius: 50%;
  transition: border-color var(--fast) var(--ease), background-color var(--fast) var(--ease);
}

.lb__arrow:hover {
  border-color: var(--line-strong);
  background: rgba(255, 255, 255, 0.04);
}

.lb__bar svg {
  width: 20px;
  height: 20px;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.6;
}

@media (max-width: 640px), (max-height: 540px) {
  .lb__bar {
    padding: .375rem .75rem;
    gap: .375rem;
  }

  .lb__nav, .lb__bar-actions {
    gap: .375rem;
  }

  .lb__btn {
    padding: 0;
    width: 44px;
  }

  .lb__btn span { display: none; }
  .lb__count { font-size: .75rem; letter-spacing: .04em; }
  .lb__stage { padding: .625rem; }
  .lb__img { max-width: 100%; }
}

@media (max-height: 540px) {
  .lb[open] { grid-template-rows: auto minmax(0, 1fr); }
  .lb__foot { display: none; }
}
</style>
