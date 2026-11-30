<script setup>
/**
 * 截图查看器。
 *
 * 论文与专利的截图在列表里必然被缩得很小，这个弹层负责把字还给人。
 * 支持左右切换与 Esc 关闭，因为使用者很可能连着看好几张。
 */
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'

const props = defineProps({
  items: { type: Array, required: true },
  index: { type: Number, default: 0 },
  open: { type: Boolean, default: false },
  kind: { type: String, default: 'paper' }
})

const emit = defineEmits(['close', 'update:index'])

const closeBtn = ref(null)
const zoom = ref(false)
let lastFocused = null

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

function onKey(e) {
  if (!props.open) return
  if (e.key === 'Escape') close()
  if (e.key === 'ArrowRight') step(1)
  if (e.key === 'ArrowLeft') step(-1)
}

watch(
  () => props.open,
  async (v) => {
    document.body.style.overflow = v ? 'hidden' : ''
    if (v) {
      lastFocused = document.activeElement
      await nextTick()
      closeBtn.value?.focus()
    } else {
      zoom.value = false
      lastFocused?.focus?.()
    }
  }
)

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
  document.body.style.overflow = ''
})
</script>

<template>
  <Teleport to="body">
    <div
      v-if="open && current"
      class="lb"
      role="dialog"
      aria-modal="true"
      :aria-label="kind === 'patent' ? '专利文件' : '论文页面'"
      @click.self="close"
    >
      <div class="lb__bar">
        <p class="lb__count tabular">
          {{ String(index + 1).padStart(2, '0') }} / {{ String(items.length).padStart(2, '0') }}
        </p>
        <div class="lb__bar-actions">
          <button class="lb__btn" type="button" @click="zoom = !zoom">
            {{ zoom ? '适应窗口' : '原始尺寸' }}
          </button>
          <button ref="closeBtn" class="lb__btn" type="button" @click="close">关闭</button>
        </div>
      </div>

      <div class="lb__stage" :class="{ 'is-zoom': zoom }">
        <img
          :key="current.id"
          class="lb__img"
          :src="current.image"
          :alt="current.title"
          @click="zoom = !zoom"
        />
      </div>

      <div class="lb__foot">
        <div class="lb__meta">
          <p class="lb__title">{{ current.title }}</p>
          <p class="lb__sub">
            <template v-if="kind === 'patent'">
              <span class="tabular">{{ current.pubNo }}</span>
              <span class="lb__sep">·</span>
              <span :class="{ 'lb__ok': current.status === '已授权' }">{{ current.status }}</span>
            </template>
            <template v-else>
              <span>{{ current.journal }}</span>
              <span class="lb__sep">·</span>
              <span class="tabular">{{ current.year }}</span>
            </template>
          </p>
        </div>

        <div v-if="items.length > 1" class="lb__nav">
          <button class="lb__arrow" type="button" @click="step(-1)">
            <span class="sr-only">上一张</span>
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" /></svg>
          </button>
          <button class="lb__arrow" type="button" @click="step(1)">
            <span class="sr-only">下一张</span>
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" /></svg>
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.lb {
  position: fixed;
  inset: 0;
  z-index: 120;
  display: grid;
  grid-template-rows: auto minmax(0, 1fr) auto;
  background: rgba(4, 7, 9, 0.96);
  backdrop-filter: blur(12px);
  animation: lb-in 200ms var(--ease);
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
  font-size: 0.7rem;
  letter-spacing: 0.14em;
  color: var(--steel-dim);
}

.lb__bar-actions {
  display: flex;
  gap: 0.5rem;
}

.lb__btn {
  font-family: var(--font-mono);
  font-size: 0.66rem;
  letter-spacing: 0.12em;
  color: var(--steel);
  padding: 0.4rem 0.8rem;
  border: 1px solid var(--line);
  transition: color 200ms var(--ease), border-color 200ms var(--ease);
}

.lb__btn:hover {
  color: var(--bone);
  border-color: var(--line-strong);
}

.lb__stage {
  overflow: auto;
  display: grid;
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
  place-items: start center;
}

.lb__stage.is-zoom .lb__img {
  max-width: none;
  max-height: none;
  cursor: zoom-out;
}

.lb__foot {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.5rem;
  padding: 1rem clamp(1rem, 4vw, 2.5rem) 1.25rem;
  border-top: 1px solid var(--line);
}

.lb__meta {
  min-width: 0;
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
  gap: 0.5rem;
  flex-shrink: 0;
}

.lb__arrow {
  display: grid;
  place-items: center;
  width: 40px;
  height: 40px;
  border: 1px solid var(--line);
  transition: border-color 200ms var(--ease), background-color 200ms var(--ease);
}

.lb__arrow:hover {
  border-color: var(--line-strong);
  background: rgba(255, 255, 255, 0.04);
}

.lb__arrow svg {
  width: 18px;
  height: 18px;
  fill: none;
  stroke: var(--bone);
  stroke-width: 1.6;
}

@media (max-width: 640px) {
  .lb__foot {
    flex-direction: column;
    align-items: stretch;
    gap: 0.85rem;
  }

  .lb__nav {
    justify-content: flex-end;
  }
}
</style>
