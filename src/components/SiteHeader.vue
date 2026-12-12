<script setup>
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { navItems, products, site } from '../data/projects'

const mobileOpen = ref(false)
const submenu = ref(false)
const active = ref('cover')
const scrolled = ref(false)
const header = ref(null)
let sections = []
let frame = 0

function update() {
  frame = 0
  scrolled.value = window.scrollY > 20
  const section = sections.findLast(el => el.getBoundingClientRect().top <= window.innerHeight * .36)
  active.value = section?.id ?? 'cover'
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    active.value = 'about'
  }
}

function scheduleUpdate() {
  if (!frame) frame = requestAnimationFrame(update)
}

function close() {
  submenu.value = false
  mobileOpen.value = false
}

function closeOutside(event) {
  if (!header.value.contains(event.target)) close()
}

async function toggleMenu() {
  if (mobileOpen.value) return close()
  mobileOpen.value = true
  await nextTick()
  header.value.querySelector('nav a').focus({ preventScroll: true })
}

function escape() {
  if (submenu.value) {
    submenu.value = false
    header.value.querySelector('.expand').focus()
  } else if (mobileOpen.value) {
    close()
    header.value.querySelector('.menu').focus()
  }
}

onMounted(() => {
  sections = navItems.map(item => document.getElementById(item.id)).filter(Boolean)
  update()
  window.addEventListener('scroll', scheduleUpdate, { passive: true })
  window.addEventListener('resize', scheduleUpdate)
  document.addEventListener('pointerdown', closeOutside)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(frame)
  window.removeEventListener('scroll', scheduleUpdate)
  window.removeEventListener('resize', scheduleUpdate)
  document.removeEventListener('pointerdown', closeOutside)
})
</script>

<template>
  <header ref="header" class="hdr" :class="{ solid: scrolled || mobileOpen }"
    @keydown.esc="escape" @focusout="!$event.currentTarget.contains($event.relatedTarget) && close()">
    <div class="header-inner">
      <a class="brand" href="#cover" @click="close">
        <svg viewBox="0 0 48 44" width="45" height="42" aria-hidden="true">
          <path fill="#45deff" d="M1 29 24 40 47 29 47 34 24 45 1 34Z" />
          <path fill="#8bdaff" d="M1 20 24 31 47 20 47 25 24 36 1 25Z" />
          <path fill="white" d="M1 12 24 1 47 12 24 23Z M1 12 24 23 47 12 47 16 24 27 1 16Z" />
        </svg>
        <span>{{ site.lab }}</span>
      </a>
      <nav id="site-nav" :class="{ open: mobileOpen }" aria-label="主导航">
        <div v-for="item in navItems" :key="item.id" class="item"
          @focusout="!$event.currentTarget.contains($event.relatedTarget) && (submenu = false)">
          <a :href="'#' + item.id" :aria-current="active === item.id ? 'location' : undefined" @click="close">{{ item.label }}</a>
          <template v-if="item.id === 'platforms'">
            <button type="button" class="expand" aria-label="产品目录" :aria-expanded="submenu" aria-controls="product-menu"
              @click="submenu = !submenu">
              <svg width="12" height="8" viewBox="0 0 12 8"><path d="m1 1 5 5 5-5" /></svg>
            </button>
            <div v-show="submenu" id="product-menu" class="product-list">
              <div class="product-row" v-for="p in products" :key="p.id">
                <a :href="'#' + p.id" @click="close"><span>{{ p.index }}</span>{{ p.name }}</a>
                <a :href="'#' + p.id + '-results'" :aria-label="p.name + '研究成果'" @click="close">研究成果</a>
              </div>
            </div>
          </template>
        </div>
      </nav>
      <a class="contact" href="#contact" @click="close">联系我们
        <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 14 14 2M3 2h11v11"/></svg>
      </a>
      <button class="menu" type="button" aria-controls="site-nav" :aria-expanded="mobileOpen"
        :aria-label="mobileOpen ? '收起菜单' : '展开菜单'" @click="toggleMenu">
        <svg width="24" height="24" viewBox="0 0 24 24"><path :d="mobileOpen ? 'M4 4 20 20 M20 4 4 20' : 'M1 8H23M1 16H23'"/></svg>
      </button>
    </div>
  </header>
</template>

<style scoped>
.hdr {
  position: fixed;
  inset: 0 0 auto;
  z-index: 40;
  transition: background var(--medium) var(--ease);
}
.solid {
  background: rgb(4 12 24 / 93%);
  box-shadow: 0 1px var(--line);
  backdrop-filter: blur(16px);
}
.header-inner, .brand, nav, .item, .contact, .menu, .expand { display: flex; align-items: center; }
.header-inner {
  max-width: 1920px;
  margin: auto;
  padding-inline: clamp(1.25rem, 4.5vw, 6rem);
  height: var(--header-h);
  justify-content: space-between;
  gap: 1rem;
}
.brand { gap: .72rem; font-size: clamp(1.2rem, 1.55vw, 1.6rem); font-weight: 700; white-space: nowrap; }
.brand svg { width: 1.75em; height: auto; }
nav { gap: clamp(1.2rem, 2.5vw, 3rem); }
.item { position: relative; height: var(--header-h); }
.item > a { position: relative; font-size: .97rem; font-weight: 500; padding: .6rem 0; color: #d4e0ee; }
.item > a:hover, .item > a[aria-current] { color: white; }
.item > a[aria-current]::after {
  content: '';
  height: 2px;
  position: absolute;
  bottom: 0;
  inset-inline: 0;
  background: var(--energy);
}
svg:not(.brand svg) { fill: none; stroke: currentColor; stroke-width: 1.65; }
.expand { padding: .9rem .45rem; }
.expand[aria-expanded=true] svg { transform: rotate(180deg); }
.product-list {
  position: absolute;
  top: calc(100% - .35rem);
  left: -1.5rem;
  width: 21rem;
  padding: .75rem;
  background: var(--ink-800);
  border: 1px solid var(--line);
  border-radius: .8rem;
  box-shadow: 0 1rem 2rem rgb(0 0 0 / 25%);
}
.product-row { display: grid; grid-template-columns: 1fr auto; align-items: center; }
.product-row + .product-row { border-top: 1px solid var(--line); }
.product-list a { display: block; padding: .8rem .6rem; font-size: .92rem; }
.product-row a:last-child { color: var(--energy); font-size: .82rem; }
.product-list a:hover { background: var(--ink-700); }
.product-list span { color: var(--energy); font-size: .8rem; margin-right: .6rem; }
.contact {
  gap: 1.2rem;
  padding: .52rem 1.25rem;
  border-radius: 2rem;
  border: 1px solid #ffffff85;
  color: white;
  font-size: .9rem;
  transition: background var(--fast), color var(--fast);
}
.contact:hover { background: white; color: var(--ink-900); }
.menu { display: none; }
@media (max-width: 970px) {
  .menu { display: flex; justify-content: center; padding: .6rem 0 .6rem .35rem; }
  .contact { margin-left: auto; gap: .7rem; font-size: .82rem; padding: .4rem .85rem; }
  .contact svg { width: 12px; }
  nav {
    display: none;
    position: absolute;
    inset: var(--header-h) 0 auto;
    background: var(--ink-800);
    padding: 1rem var(--gutter) 2rem;
    max-height: calc(100dvh - var(--header-h));
    overflow-y: auto;
  }
  nav.open { display: block; }
  .item { height: auto; flex-wrap: wrap; justify-content: space-between; padding: .2rem 0; }
  .expand { padding: 1rem; }
  .product-list { position: static; width: 100%; box-shadow: none; border: 0; padding: 0; }
  .product-list a { padding-inline: .3rem; }
}
@media (max-width: 390px) {
  .header-inner { gap: .7rem; }
  .brand { font-size: 1.06rem; gap: .42rem; }
}
</style>
