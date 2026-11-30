/**
 * 滚动揭示。
 *
 * 全站只在「进入视口」时出现一次，不做视差、不做跟随。
 * 每个分区共享同一个 observer，避免几十个监听器。
 */
import { onBeforeUnmount, onMounted } from 'vue'

let observer = null
let targets = 0

function ensureObserver() {
  if (observer) return observer
  observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return
        entry.target.classList.add('is-in')
        observer.unobserve(entry.target)
        targets -= 1
      })
    },
    { rootMargin: '0px 0px -12% 0px', threshold: 0.06 }
  )
  return observer
}

/**
 * @param {import('vue').Ref<HTMLElement|null>} rootRef
 */
export function useReveal(rootRef) {
  let localObserver = null

  onMounted(() => {
    const root = rootRef.value
    if (!root) return

    const items = root.querySelectorAll('[data-reveal]')
    if (!items.length) return

    // 尊重系统设置：直接显示，不做动画
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      items.forEach((el) => el.classList.add('is-in'))
      return
    }

    const io = ensureObserver()
    localObserver = io
    items.forEach((el) => {
      io.observe(el)
      targets += 1
    })
  })

  onBeforeUnmount(() => {
    const root = rootRef.value
    if (root && localObserver) {
      root.querySelectorAll('[data-reveal]').forEach((el) => localObserver.unobserve(el))
    }
    if (targets <= 0 && observer) {
      observer.disconnect()
      observer = null
      targets = 0
    }
  })
}
