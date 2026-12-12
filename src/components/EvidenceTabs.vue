<script setup>
import { computed, ref } from 'vue'

const props = defineProps({
  product: { type: Object, required: true }
})

const emit = defineEmits(['preview'])

const groups = [
  { key: 'papers', kind: 'paper', label: '论文' },
  { key: 'patents', kind: 'patent', label: '专利' }
]
const active = ref(groups[0])
const selected = ref({ papers: 0, patents: 0 })
const current = computed(() => {
  const key = active.value.key
  return props.product[key][selected.value[key]]
})

function selectTab(event, group) {
  active.value = group
  event.currentTarget.querySelector('#' + props.product.id + '-' + group.key).focus()
}

function preview(index) {
  const { key, kind } = active.value
  selected.value[key] = index
  emit('preview', { kind, items: props.product[key], index })
}
</script>

<template>
  <div class="ev">
    <div
      class="ev__tabs"
      role="tablist"
      aria-label="成果类型"
      @keydown.left.right.prevent="selectTab($event, active.key === 'papers' ? groups[1] : groups[0])"
      @keydown.home.prevent="selectTab($event, groups[0])"
      @keydown.end.prevent="selectTab($event, groups[1])"
    >
      <button
        v-for="group in groups"
        :id="product.id + '-' + group.key"
        :key="group.key"
        class="ev__tab"
        type="button"
        role="tab"
        :aria-controls="product.id + '-' + group.key + '-panel'"
        :aria-selected="active.key === group.key"
        :tabindex="active.key === group.key ? 0 : -1"
        @click="active = group"
      >
        {{ group.label }}
        <span>{{ product[group.key].length }}</span>
      </button>
    </div>

    <div class="ev__body">
      <button
        v-if="current"
        class="ev__thumb"
        type="button"
        :aria-label="'放大预览：' + current.title"
        @click="preview(selected[active.key])"
      >
        <img :key="current.id" :src="current.image" alt="" loading="lazy" />
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="10" cy="10" r="7" />
          <path d="M15 15l6 6M7 10h6M10 7v6" />
        </svg>
      </button>
      <div v-else class="ev__thumb">暂无{{ active.label }}</div>

      <div class="ev__lists">
        <div
          v-for="group in groups"
          :id="product.id + '-' + group.key + '-panel'"
          :key="group.key"
          role="tabpanel"
          :aria-labelledby="product.id + '-' + group.key"
          :inert="active.key !== group.key"
        >
          <ul>
            <li
              v-for="(item, index) in product[group.key]"
              :key="item.id"
              class="ev__row"
              :class="{ 'is-current': selected[group.key] === index }"
            >
              <button
                type="button"
                class="ev__select"
                :aria-pressed="selected[group.key] === index"
                @click="selected[group.key] = index"
              >
                <span v-if="group.kind === 'paper'" class="ev__source">
                  {{ item.journal }} · {{ item.year }}
                </span>
                <span v-else class="ev__source">
                  {{ item.pubNo }} · {{ item.date }} · {{ item.status }}
                </span>
                <span class="ev__title">{{ item.title }}</span>
                <span class="ev__authors">{{ item.authors || item.inventors }}</span>
              </button>
              <button
                class="ev__row-btn"
                type="button"
                :aria-label="'打开' + group.label + '：' + item.title"
                @click="preview(index)"
              >
                <svg viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M5 19 19 5M5 5h14v14" />
                </svg>
              </button>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ev {
  --ev-rule: #cbd9e6;
  color: var(--paper-ink);
  min-width: 0;
}

.ev button:focus-visible {
  outline-color: var(--blue);
}

.ev__tabs {
  display: flex;
  gap: 2rem;
  border-bottom: 1px solid var(--ev-rule);
}

.ev__tab {
  display: flex;
  align-items: baseline;
  gap: .5rem;
  padding: .65rem 0;
  margin-bottom: -1px;
  border-bottom: 3px solid transparent;
  color: var(--paper-secondary);
  font-size: 1.125rem;
  font-weight: 600;
  transition: color var(--fast) var(--ease), border-color var(--fast) var(--ease);
}

.ev__tab span {
  font-size: .82rem;
  font-variant-numeric: tabular-nums;
}

.ev__tab:hover,
.ev__tab[aria-selected="true"] {
  color: var(--blue);
  border-color: currentColor;
}

.ev__body {
  display: grid;
  grid-template-columns: minmax(0, 2fr) minmax(0, 3fr);
  gap: clamp(2rem, 5vw, 5rem);
  align-items: start;
  margin-top: clamp(1.5rem, 3vw, 2.75rem);
}

.ev__thumb {
  position: relative;
  display: grid;
  place-items: center;
  width: 100%;
  height: clamp(22rem, 35vw, 29rem);
  padding: clamp(1.25rem, 2.4vw, 2rem);
  background: linear-gradient(140deg, #e8eff6, #d9e6f0);
}

button.ev__thumb {
  cursor: zoom-in;
}

.ev__thumb img {
  position: absolute;
  max-width: 85%;
  max-height: 86%;
  box-shadow: 0 12px 26px #192d481f, 0 2px 6px #192d4812;
  transition: transform var(--medium) var(--ease);
}

.ev__thumb:hover img {
  transform: scale(1.025);
}

.ev svg {
  width: 1.2rem;
  height: 1.2rem;
  stroke: currentColor;
  stroke-width: 1.65;
  fill: none;
}

.ev__thumb svg {
  position: absolute;
  right: 1rem;
  bottom: 1rem;
  padding: .65rem;
  width: 2.75rem;
  height: 2.75rem;
  color: var(--blue);
  background: white;
  border-radius: 50%;
}

/* 两组列表共用网格行，由内容较多的一组决定整体高度。 */
.ev__lists {
  display: grid;
  min-width: 0;
}

.ev__lists [role="tabpanel"] {
  grid-area: 1 / 1;
  min-width: 0;
}

.ev__lists [inert] {
  visibility: hidden;
}

.ev__row {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: center;
  border-bottom: 1px solid var(--ev-rule);
}

.ev__select {
  display: grid;
  gap: .45rem;
  width: 100%;
  padding: 1.25rem 1rem 1.25rem 0;
  text-align: left;
  overflow-wrap: anywhere;
}

.ev__row:first-child .ev__select {
  padding-top: 0;
}

.ev__source,
.ev__authors {
  font-size: .875rem;
  line-height: 1.5;
  color: var(--paper-secondary);
}

.ev__source {
  font-weight: 600;
}

.ev__title {
  font-size: clamp(1.125rem, 1.55vw, 1.375rem);
  font-weight: 600;
  line-height: 1.35;
  transition: color var(--fast) var(--ease);
}

.ev__row-btn {
  width: 2.75rem;
  height: 2.75rem;
  display: grid;
  place-items: center;
  border: 1px solid var(--ev-rule);
  border-radius: 50%;
  transition: color var(--fast) var(--ease), background-color var(--fast) var(--ease);
}

.is-current .ev__title,
.ev__select:hover .ev__title {
  color: var(--blue);
}

.is-current .ev__row-btn,
.ev__row-btn:hover {
  background: var(--blue);
  border-color: var(--blue);
  color: white;
}

@media (max-width: 760px) {
  .ev__body {
    grid-template-columns: minmax(0, 1fr);
    gap: 1.5rem;
  }

  .ev__thumb {
    height: clamp(13rem, 62vw, 20rem);
  }

  .ev__title {
    font-size: 1rem;
  }

  .ev__source,
  .ev__authors {
    font-size: .8125rem;
  }

  .ev__select {
    padding-right: .5rem;
  }
}
</style>
