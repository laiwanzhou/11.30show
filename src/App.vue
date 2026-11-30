<script setup>
import { onMounted, ref } from 'vue'
import LocationMap from './components/LocationMap.vue'
import { useWheelPages } from './composables/useWheelPages'
import IntroReveal from './components/IntroReveal.vue'
import SiteHeader from './components/SiteHeader.vue'
import CoverSection from './components/CoverSection.vue'
import ContentsRail from './components/ContentsRail.vue'
import ProductSection from './components/ProductSection.vue'
import AboutSection from './components/AboutSection.vue'
import WorkLightbox from './components/WorkLightbox.vue'
import { navItems, products } from './data/projects'

const introDone = ref(false)
useWheelPages(() => introDone.value)
const activeId = ref('cover')

const viewer = ref({
  open: false,
  kind: 'paper',
  items: [],
  index: 0
})

function navigate(id) {
  const el = document.getElementById(id)
  if (!el) return
  el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

function onPreview(payload) {
  viewer.value = { open: true, ...payload }
}

function closeViewer() {
  viewer.value = { ...viewer.value, open: false }
}

function setViewerIndex(i) {
  viewer.value = { ...viewer.value, index: i }
}

/** 分区高亮：同时喂给顶栏和目录 */
function watchSections() {
  const sections = navItems.map((n) => document.getElementById(n.id)).filter(Boolean)
  const io = new IntersectionObserver(
    (entries) => {
      const top = entries
        .filter((e) => e.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0]
      if (top) activeId.value = top.target.id
    },
    { rootMargin: '-40% 0px -45% 0px', threshold: [0, 0.15, 0.5] }
  )
  sections.forEach((s) => io.observe(s))
  return io
}

let io = null

onMounted(() => {
  // 直接带锚点进来时跳过开场动画
  if (window.location.hash) introDone.value = true
  io = watchSections()
})
</script>

<template>
  <IntroReveal v-if="!introDone" @done="introDone = true" />

  <div class="page" :class="{ 'is-ready': introDone }">
    <SiteHeader @navigate="navigate" />

    <main>
      <CoverSection @navigate="navigate" />

      <ContentsRail :active-id="activeId" @navigate="navigate" />

      <ProductSection
        v-for="(p, i) in products"
        :key="p.id"
        :product="p"
        :flip="i % 2 === 1"
        @preview="onPreview"
      />
      <LocationMap />
    </main>

    <AboutSection />
  </div>

  <WorkLightbox
    :open="viewer.open"
    :items="viewer.items"
    :index="viewer.index"
    :kind="viewer.kind"
    @close="closeViewer"
    @update:index="setViewerIndex"
  />
</template>

<style scoped>
.page {
  opacity: 0;
}

.page.is-ready {
  opacity: 1;
  transition: opacity 600ms var(--ease);
}

/* 开场动画被跳过时，页面直接显示 */
@media (prefers-reduced-motion: reduce) {
  .page {
    opacity: 1;
  }
}
</style>
