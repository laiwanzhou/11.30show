<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { navItems, site } from '../data/projects'

const emit = defineEmits(['navigate'])

const scrolled = ref(false)
const open = ref(false)
const activeId = ref('cover')

let observer = null

function onScroll() {
  scrolled.value = window.scrollY > 24
}

function go(id) {
  open.value = false
  emit('navigate', id)
}

/** 用 IntersectionObserver 标记当前所在分区，比监听 scroll 更省。 */
function watchSections() {
  const sections = navItems
    .map((n) => document.getElementById(n.id))
    .filter(Boolean)

  observer = new IntersectionObserver(
    (entries) => {
      const visible = entries
        .filter((e) => e.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)
      if (visible[0]) activeId.value = visible[0].target.id
    },
    { rootMargin: '-45% 0px -45% 0px', threshold: [0, 0.2, 0.6] }
  )
  sections.forEach((s) => observer.observe(s))
}

onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
  watchSections()
})

onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
  observer?.disconnect()
})
</script>

<template>
  <header class="hdr" :class="{ 'is-scrolled': scrolled }">
    <div class="hdr__inner">
      <a class="hdr__brand" href="#cover" @click.prevent="go('cover')">
        <span class="hdr__mark" aria-hidden="true">
          <span class="hdr__bar" />
          <span class="hdr__bar" />
          <span class="hdr__bar" />
        </span>
        <span class="hdr__text">
          <span class="hdr__lab">{{ site.lab }}</span>
          <span class="hdr__sub">{{ site.labLatin }}</span>
        </span>
      </a>

      <nav class="hdr__nav" aria-label="主导航">
        <a
          v-for="item in navItems"
          :key="item.id"
          class="hdr__link"
          :class="{ 'is-active': activeId === item.id }"
          :href="`#${item.id}`"
          @click.prevent="go(item.id)"
        >
          <span v-if="item.index" class="hdr__idx tabular">{{ item.index }}</span>
          {{ item.label }}
        </a>
      </nav>

      <button
        class="hdr__toggle"
        type="button"
        :aria-expanded="open"
        aria-controls="mobile-nav"
        @click="open = !open"
      >
        <span class="sr-only">{{ open ? '收起菜单' : '展开菜单' }}</span>
        <span class="hdr__burger" :class="{ 'is-open': open }" aria-hidden="true">
          <i /><i /><i />
        </span>
      </button>
    </div>

    <nav v-if="open" id="mobile-nav" class="hdr__drawer" aria-label="移动端导航">
      <a
        v-for="item in navItems"
        :key="item.id"
        class="hdr__drawer-link"
        :href="`#${item.id}`"
        @click.prevent="go(item.id)"
      >
        <span v-if="item.index" class="tabular">{{ item.index }}</span>
        {{ item.label }}
      </a>
    </nav>
  </header>
</template>

<style scoped>
.hdr {
  position: fixed;
  inset: 0 0 auto;
  z-index: 40;
  border-bottom: 1px solid transparent;
  transition: background-color 400ms var(--ease), border-color 400ms var(--ease),
    backdrop-filter 400ms var(--ease);
}

.hdr.is-scrolled {
  background: rgba(6, 9, 12, 0.82);
  border-bottom-color: var(--line);
  backdrop-filter: blur(14px) saturate(140%);
}

.hdr__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2rem;
  height: var(--header-h);
  max-width: var(--measure);
  margin-inline: auto;
  padding-inline: var(--gutter);
}

.hdr__brand {
  display: flex;
  align-items: center;
  gap: 0.7rem;
  flex-shrink: 0;
}

/* 品牌标记：三层结构剖面，对应多层俘能薄膜 */
.hdr__mark {
  display: flex;
  flex-direction: column;
  gap: 3px;
  width: 22px;
}

.hdr__bar {
  height: 3px;
  background: var(--bone);
  transition: background-color 300ms var(--ease);
}

.hdr__bar:nth-child(1) {
  width: 22px;
  opacity: 0.9;
}

.hdr__bar:nth-child(2) {
  width: 14px;
  background: var(--energy);
}

.hdr__bar:nth-child(3) {
  width: 18px;
  opacity: 0.55;
}

.hdr__brand:hover .hdr__bar:nth-child(3) {
  background: var(--signal);
  opacity: 1;
}

.hdr__text {
  display: flex;
  flex-direction: column;
  line-height: 1.25;
}

.hdr__lab {
  font-family: var(--font-display);
  font-size: 0.95rem;
  font-weight: 600;
  letter-spacing: 0.02em;
}

.hdr__sub {
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: var(--steel-dim);
}

.hdr__nav {
  display: flex;
  align-items: center;
  gap: 0.15rem;
}

.hdr__link {
  position: relative;
  display: inline-flex;
  align-items: baseline;
  gap: 0.35rem;
  padding: 0.5rem 0.72rem;
  font-size: 0.875rem;
  color: var(--steel);
  border-radius: 2px;
  transition: color 250ms var(--ease);
}

.hdr__link:hover {
  color: var(--bone);
}

.hdr__link.is-active {
  color: var(--bone);
}

.hdr__link.is-active::after {
  content: '';
  position: absolute;
  left: 0.72rem;
  right: 0.72rem;
  bottom: 0.15rem;
  height: 1px;
  background: var(--energy);
}

.hdr__idx {
  font-size: 0.6rem;
  color: var(--energy);
  opacity: 0.85;
}

.hdr__toggle {
  display: none;
  padding: 0.5rem;
}

.hdr__burger {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 5px;
  width: 22px;
  height: 18px;
}

.hdr__burger i {
  display: block;
  height: 1.5px;
  background: var(--bone);
  transition: transform 300ms var(--ease), opacity 200ms var(--ease),
    width 300ms var(--ease);
}

.hdr__burger i:nth-child(2) {
  width: 70%;
}

.hdr__burger.is-open i:nth-child(1) {
  transform: translateY(6.5px) rotate(45deg);
}

.hdr__burger.is-open i:nth-child(2) {
  opacity: 0;
}

.hdr__burger.is-open i:nth-child(3) {
  width: 100%;
  transform: translateY(-6.5px) rotate(-45deg);
}

.hdr__drawer {
  display: none;
  flex-direction: column;
  padding: 0.5rem var(--gutter) 1.25rem;
  background: rgba(6, 9, 12, 0.96);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(14px);
}

.hdr__drawer-link {
  display: flex;
  gap: 0.75rem;
  padding: 0.85rem 0;
  font-size: 1rem;
  color: var(--steel);
  border-bottom: 1px solid var(--line);
}

.hdr__drawer-link:last-child {
  border-bottom: 0;
}

.hdr__drawer-link span {
  font-size: 0.7rem;
  color: var(--energy);
  padding-top: 0.35rem;
}

@media (max-width: 1040px) {
  .hdr__nav {
    display: none;
  }

  .hdr__toggle {
    display: block;
  }

  .hdr__drawer {
    display: flex;
  }
}

@media (max-width: 480px) {
  .hdr__sub {
    display: none;
  }
}
</style>
