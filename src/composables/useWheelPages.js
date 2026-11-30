import { onMounted, onBeforeUnmount } from 'vue'

export function useWheelPages(enabled) {
  let accumulated = 0
  let lastEvent = 0
  let lockedUntil = 0
  let consumed = false

  function onWheel(event) {
    if (!enabled() || !matchMedia('(any-pointer: fine)').matches ||
        event.ctrlKey || event.shiftKey || Math.abs(event.deltaX) > Math.abs(event.deltaY) ||
        !event.cancelable || document.querySelector('[role="dialog"], #mobile-nav')) return

    const delta = event.deltaY * (event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? innerHeight : 1)
    if (!delta) return
    const header = document.querySelector('.hdr').offsetHeight
    const pages = [...document.querySelectorAll('main > section, [data-page-start], #about')]
    const bounds = pages.map(page => page.getBoundingClientRect().top - header)
    const next = bounds.find(offset => offset > 4)
    const previous = bounds.filter(offset => offset < -4).at(-1)
    const available = innerHeight - header
    // 小窗口或放大字体时，先让超出视口的内容可连续阅读。
    if (performance.now() > lockedUntil && ((delta > 0 && next > available + 8) ||
        (delta < 0 && previous < -available - 8))) return
    event.preventDefault()
    const now = performance.now()
    if (now - lastEvent > 150) {
      accumulated = 0
      consumed = false
    }
    lastEvent = now
    if (consumed || now < lockedUntil) return
    if (Math.sign(delta) !== Math.sign(accumulated)) accumulated = 0
    accumulated += delta
    if (Math.abs(accumulated) < 80) return

    const bottom = Math.max(0, document.documentElement.scrollHeight - innerHeight)
    const stops = [0, bottom]
    for (const section of pages) {
      const start = Math.max(0, section.getBoundingClientRect().top + scrollY - header)
      stops.push(Math.min(start, bottom))
    }
    stops.sort((a, b) => a - b)
    const target = delta > 0 ? stops.find(y => y > scrollY + 4) : stops.reverse().find(y => y < scrollY - 4)
    consumed = true
    if (target === undefined) return
    lockedUntil = now + 650
    window.scrollTo({ top: target, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' })
  }

  onMounted(() => window.addEventListener('wheel', onWheel, { passive: false }))
  onBeforeUnmount(() => window.removeEventListener('wheel', onWheel))
}
