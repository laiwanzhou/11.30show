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

    const header = document.querySelector('.hdr').offsetHeight
    const bottom = Math.max(0, document.documentElement.scrollHeight - innerHeight)
    const stops = [0, bottom]
    for (const section of document.querySelectorAll('main > section, #about')) {
      const start = Math.max(0, section.getBoundingClientRect().top + scrollY - header)
      stops.push(Math.min(start, bottom))
      // 给超出一屏的章节增加中间停靠点，确保成果区也可阅读。
      const stride = Math.max(100, innerHeight - header - 32)
      for (let offset = stride; offset < section.offsetHeight - header - 48; offset += stride) {
        stops.push(Math.min(start + offset, bottom))
      }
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
