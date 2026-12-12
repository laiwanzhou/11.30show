<script setup>
import { onMounted, ref } from 'vue'
import SiteHeader from './components/SiteHeader.vue'
import CoverSection from './components/CoverSection.vue'
import ContentsRail from './components/ContentsRail.vue'
import ProductSection from './components/ProductSection.vue'
import TimelineSection from './components/TimelineSection.vue'
import LocationMap from './components/LocationMap.vue'
import AboutSection from './components/AboutSection.vue'
import WorkLightbox from './components/WorkLightbox.vue'
import { products } from './data/projects'

const viewer = ref({ open: false, kind: 'paper', items: [], index: 0 })

onMounted(() => {
  // Vue 挂载后再定位，保证直接打开章节链接与站内导航的位置一致。
  const target = document.getElementById(window.location.hash.slice(1))
  target?.scrollIntoView({ behavior: 'instant' })
})
</script>

<template>
  <SiteHeader />
  <main>
    <CoverSection />
    <ContentsRail />
    <ProductSection
      v-for="(product, index) in products"
      :key="product.id"
      :product="product"
      :flip="index % 2 === 1"
      @preview="viewer = { open: true, ...$event }"
    />
    <TimelineSection />
    <LocationMap />
  </main>
  <AboutSection />
  <WorkLightbox
    v-bind="viewer"
    @close="viewer.open = false"
    @update:index="viewer.index = $event"
  />
</template>
