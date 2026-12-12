<script setup>
import { computed, ref, useId, watch } from 'vue'

const props = defineProps({
  id: { type: String, required: true },
  interactive: Boolean
})

// 目录和详情会同时显示相同器件，渐变、纹理与复用图形只在当前实例生效。
const prefix = useId()
const refId = name => `${prefix}-${name}`
const paint = name => `url(#${refId(name)})`

// 每行十五个标准键宽。按远近绘制，使凸起的键帽正确遮挡后排。
const keyboardRows = [
  [...Array(13).fill(1), 2],
  [1.5, ...Array(12).fill(1), 1.5],
  [1.75, ...Array(11).fill(1), 2.25],
  [2.25, ...Array(10).fill(1), 2.75],
  [1.25, 1.25, 1.25, 6.25, 1.25, 1.25, 1.25, 1.25]
].map(row => {
  let left = 18
  return row.map(units => {
    const key = { left, width: 36 * units - 4 }
    left += 36 * units
    return key
  }).reverse()
})

const films = ['steel', 'gold', 'silicon', 'glass', 'gold', 'glass']
const art = ref(null)
const pulse = ref(0)
const labels = {
  keyboard: '按下键帽，展示能量采集与信号输出',
  array: '压力传感阵列，用方向键选择感应位置',
  stack: '切换薄膜的弯曲与展开状态',
  power: '演示蓄能、传输与射频发射'
}

const selected = ref(6)
const pads = Array.from({ length: 4 }, (_, row) =>
  Array.from({ length: 4 }, (_, col) => ({
    index: row * 4 + col,
    x: 11 + col * 82,
    label: `第${row + 1}行，第${col + 1}列`
  }))
)
const sensor = computed(() => {
  const x = 52 + (selected.value % 4) * 82
  const y = 52 + Math.floor(selected.value / 4) * 82
  // 把感应单元的局部坐标投影到直立压头所在的视图平面。
  return {
    pad: `translate(${x}px, ${y}px)`,
    probe: `translate(${64 + .94*x + .82*y}px, ${263 - .455*x + .5*y}px)`
  }
})

const spread = ref(1)
const folded = ref(false)
const filmShape = computed(() => {
  const bend = folded.value ? 0 : spread.value
  const up = Math.round(112 - 210 * bend)
  const down = Math.round(97 + 243 * bend)
  const back = `M58 147 C240 ${up} 426 ${down} 612 74`
  const front = `M161 242 C343 ${up + 95} 529 ${down + 95} 715 169`
  const outline = `${back} L715 169 C529 ${down + 95} 343 ${up + 95} 161 242 Z`
  return { outline, back, front, gap: `${8 + bend * 30}px` }
})

function activate() {
  if (props.id === 'stack') folded.value = !folded.value
  else if (props.id !== 'array') pulse.value++
}

function onKey(event) {
  if (props.id === 'array') {
    const steps = { ArrowUp: -4, ArrowDown: 4, ArrowRight: 1, ArrowLeft: -1 }
    if (!(event.key in steps)) return
    event.preventDefault()
    selected.value = (selected.value + steps[event.key] + 16) % 16
  } else if (event.key === 'Enter' || event.key === ' ') {
    event.preventDefault()
    if (!event.repeat) activate()
  }
}

// 只有主图位于视口中时才采样滚动，所有薄膜共用同一条动态轮廓。
watch([art, () => props.interactive, () => props.id], ([svg, enabled, id], previous, onCleanup) => {
  if (!svg || !enabled || (id !== 'stack' && id !== 'power')) return
  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  let frame = 0
  function update() {
    frame = 0
    const { top, height } = svg.getBoundingClientRect()
    const distance = (innerHeight - top) / (innerHeight / 2 + height / 2)
    spread.value = motion.matches ? 1 : Math.min(1, Math.max(0, distance))
  }
  function schedule() {
    if (!frame) frame = requestAnimationFrame(update)
  }
  function stop() {
    window.removeEventListener('scroll', schedule)
    window.removeEventListener('resize', schedule)
    motion.removeEventListener('change', schedule)
    cancelAnimationFrame(frame)
    frame = 0
  }
  const observer = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) {
      stop()
      return
    }
    if (id === 'power') {
      if (!motion.matches && !pulse.value) activate()
      observer.disconnect()
      return
    }
    schedule()
    window.addEventListener('scroll', schedule, { passive: true })
    window.addEventListener('resize', schedule)
    motion.addEventListener('change', schedule)
  }, { threshold: id === 'power' ? .5 : 0 })
  observer.observe(svg)
  onCleanup(() => {
    stop()
    observer.disconnect()
  })
}, { flush: 'post' })
</script>

<template>
  <svg ref="art" class="product-art" viewBox="0 0 780 520" xmlns="http://www.w3.org/2000/svg"
    :id="interactive ? undefined : 'catalog-art-' + id"
    :class="{ interactive, active: interactive && pulse % 2 }"
    :aria-hidden="!interactive" :tabindex="interactive ? 0 : undefined"
    :role="interactive ? (id === 'array' ? 'grid' : 'button') : undefined"
    :aria-label="interactive ? labels[id] : undefined"
    :aria-pressed="interactive && id === 'stack' ? folded : undefined"
    :aria-activedescendant="interactive && id === 'array' ? refId('pad-' + selected) : undefined"
    v-on="interactive ? { click: activate, keydown: onKey } : {}">
    <defs>
      <linearGradient :id="refId('steel')" x2=".91" y2=".42">
        <stop stop-color="#4c6b85" />
        <stop offset=".12" stop-color="#bdced9" />
        <stop offset=".23" stop-color="#effaff" />
        <stop offset=".42" stop-color="#7895aa" />
        <stop offset=".62" stop-color="#3b5a72" />
        <stop offset=".89" stop-color="#adcad8" />
        <stop offset="1" stop-color="#5c7c96" />
      </linearGradient>
      <linearGradient :id="refId('rim')" x2="1" y2=".12">
        <stop stop-color="#7398b2" />
        <stop offset=".12" stop-color="#234257" />
        <stop offset=".26" stop-color="#b4d3e0" />
        <stop offset=".36" stop-color="#3d5d76" />
        <stop offset=".55" stop-color="#102638" />
        <stop offset=".94" stop-color="#416482" />
        <stop offset="1" stop-color="#bbd6e0" />
      </linearGradient>
      <linearGradient :id="refId('silicon')" x1="0" y1="1" x2=".85" y2=".1">
        <stop stop-color="#071827" />
        <stop offset=".4" stop-color="#193b55" />
        <stop offset=".65" stop-color="#0b1e30" />
        <stop offset="1" stop-color="#315875" />
      </linearGradient>
      <linearGradient :id="refId('gold')" x2=".93" y2=".13">
        <stop stop-color="#886239" />
        <stop offset=".23" stop-color="#ffe4a8" />
        <stop offset=".64" stop-color="#b47e41" />
        <stop offset=".88" stop-color="#f4ce89" />
        <stop offset="1" stop-color="#ffefc9" />
      </linearGradient>
      <linearGradient :id="refId('glass')" x2=".9" y2=".3">
        <stop stop-color="#60d2f4" stop-opacity=".58" />
        <stop offset=".17" stop-color="#d2faff" stop-opacity=".9" />
        <stop offset=".32" stop-color="#53c5ec" stop-opacity=".55" />
        <stop offset=".6" stop-color="#15769e" stop-opacity=".38" />
        <stop offset=".83" stop-color="#6bdcff" stop-opacity=".74" />
        <stop offset="1" stop-color="#e0faff" stop-opacity=".85" />
      </linearGradient>
      <linearGradient :id="refId('blue')" x2=".14" y2="1">
        <stop stop-color="#c7fbff" />
        <stop offset=".38" stop-color="#4bd8fa" />
        <stop offset="1" stop-color="#0089ce" />
      </linearGradient>
      <radialGradient :id="refId('light')">
        <stop stop-color="#dcfeff" stop-opacity=".95" />
        <stop offset=".25" stop-color="#31dafa" stop-opacity=".7" />
        <stop offset="1" stop-color="#00a5f5" stop-opacity="0" />
      </radialGradient>
      <radialGradient :id="refId('shadow')">
        <stop stop-color="#000b1a" stop-opacity=".75" />
        <stop offset="1" stop-color="#000912" stop-opacity="0" />
      </radialGradient>
      <pattern :id="refId('lattice')" width="8" height="8" patternUnits="userSpaceOnUse">
        <path d="M0 0H8V8" stroke="#c4efff" fill="none" stroke-opacity=".42" stroke-width=".8" />
      </pattern>
      <path v-if="id === 'stack'" :id="refId('film')" :d="filmShape.outline" />
      <radialGradient v-if="interactive && id === 'array'" :id="refId('pressure')">
        <stop stop-color="#fff8ad" />
        <stop offset=".24" stop-color="#fdb854" />
        <stop offset=".5" stop-color="#66f5de" stop-opacity=".86" />
        <stop offset="1" stop-color="#27bbff" stop-opacity="0" />
      </radialGradient>
      <clipPath v-if="id === 'array'" :id="refId('surface')">
        <rect x="8" y="8" width="336" height="336" rx="10" />
      </clipPath>
    </defs>

    <g v-if="id === 'keyboard'">
      <ellipse cx="395" cy="318" rx="383" ry="118" transform="rotate(-17 395 318)" :fill="paint('shadow')" />
      <g transform="matrix(.917 -.368 .744 .616 43 300)">
        <rect x="-21" y="26" width="580" height="220" rx="15" fill="#0e2030" stroke="#638699" />
        <path d="M0 15 Q0 0 15 0 H565 Q580 0 580 15 V205 Q580 211 576 215
                 L558 238 Q554 244 546 244 H-5 Q-19 244 -19 229 V39 Q-19 33 -15 28Z"
          :fill="paint('rim')" stroke="#b6d6e4" />
        <rect x="-8" y="10" width="580" height="220" rx="14" fill="none" stroke="#02233e" stroke-width="2" />
        <rect x="-5" y="6" width="580" height="220" rx="14" fill="none" stroke="#89e5ff" stroke-width="1.5" />
        <rect width="580" height="220" rx="14" :fill="paint('steel')" stroke="#e1f6ff" stroke-width="2" />
        <rect x="9" y="10" width="562" height="200" rx="8" fill="#081a2c" stroke="#506c81" stroke-width="2" />
        <rect x="14" y="14" width="552" height="191" rx="5" :fill="paint('lattice')" />
        <g transform="translate(12 -12)">
          <g v-for="(row, r) in keyboardRows" :key="r" v-memo="[]" :transform="`translate(0 ${16 + r * 37})`">
            <g v-for="key in row" :key="key.left" :transform="`translate(${key.left} 0)`">
              <path :d="`M0 3 H${key.width} V29 L${key.width-9} 42 H-8 Q-10 42 -10 39 V13Z`" fill="#071623" stroke="#61899f" stroke-width=".8" />
              <path :d="`M1 31 H${key.width} L${key.width-9} 42 H-8Z`" fill="#223d53" />
              <rect :width="key.width" height="31" rx="3.5" :fill="paint('silicon')" stroke="#b4d8e8" stroke-width="1" />
              <rect x="2" y="2" :width="key.width - 4" height="27" rx="3" fill="#60869e" fill-opacity=".26" stroke="#799bb1" stroke-width=".6" />
              <path d="M5 5H12" stroke="#d2eeff" stroke-opacity=".68" stroke-width="1.5" stroke-linecap="round" />
            </g>
          </g>
          <circle cx="313" cy="106" r="90" :fill="paint('light')" opacity=".72" />
          <g :key="pulse" transform="translate(297 90)" :class="{ strike: interactive && pulse }">
            <g class="shaft">
              <path d="M0 30 H32 L72 -22 H40Z M0 0 V30 L40 -22 V-52Z" fill="#31cefc" fill-opacity=".36" />
              <path d="M0 0 40 -52 M0 30 40 -22 M32 30 72 -22" stroke="#a6f8ff" stroke-width="1.6" stroke-dasharray="3 3" />
            </g>
            <rect width="32" height="31" rx="3" :fill="paint('gold')" />
            <rect x="5" y="5" width="22" height="21" rx="2" fill="#e5fcff" />
            <g class="keycap" transform="translate(40 -52)">
              <path d="M0 2 H32 V30 L23 42 H-10 V14Z" fill="#007cae" stroke="#99f6ff" />
              <path d="M0 30 H32 L23 42 H-10Z" fill="#10bbdf" />
              <rect width="32" height="31" rx="3" :fill="paint('blue')" stroke="white" stroke-width="1.5" />
            </g>
            <g v-if="interactive && pulse" class="spark">
              <circle cx="16" cy="16" r="98" :fill="paint('light')" />
              <circle cx="16" cy="16" r="46" stroke="#c9ffff" stroke-width="2" fill="none" />
            </g>
          </g>
        </g>
        <path d="M443 215h29m5 0h17" stroke="#02eaff" stroke-width="2" />
        <g v-if="interactive && pulse" :key="pulse" class="charge">
          <path d="M325 94V127L362 164H426L451 189V215H494" class="travel" pathLength="1" />
          <path d="M443 215h29m5 0h17" stroke="#ffdb7f" stroke-width="6" stroke-linecap="round" class="indicator" />
        </g>
      </g>
      <g v-if="interactive && pulse" :key="pulse">
        <path class="wave" d="M656 251V330L617 369H540L530 375L519 342L508 400L497 350L488 369H420"
          pathLength="1" fill="none" stroke="#8ff4ff" stroke-linejoin="round" stroke-width="3" />
      </g>
    </g>

    <g v-else-if="id === 'array'">
      <ellipse cx="396" cy="339" rx="337" ry="140" :fill="paint('shadow')" />
      <g transform="matrix(.94 -.455 .82 .5 64 263)">
        <path d="M116 331H236V449H116Z" :fill="paint('gold')" stroke="#ffde98" />
        <rect x="116" y="429" width="120" height="21" fill="#163249" />
        <path v-for="i in 16" :key="i" :d="`M${116 + i*7} 338 V449`" stroke="#ffe3a5" stroke-width="3" />
        <path d="M0 14Q0 0 14 0H338Q352 0 352 14V338Q352 345 338 359L327 370H0Q-15 370 -15 355V32Z"
          :fill="paint('rim')" stroke="#8dbaca" />
        <rect width="352" height="352" rx="15" :fill="paint('steel')" stroke="#d4f2ff" stroke-width="2" />
        <rect x="8" y="8" width="336" height="336" rx="10" :fill="paint('silicon')" stroke="#20445a" stroke-width="3" />
        <g v-for="r in 4" :key="r" v-memo="[]">
          <g v-for="c in 4" :key="c" :transform="`translate(${13+(4-c)*82} ${13+(r-1)*82})`">
            <rect x="-2" y="2" width="80" height="80" rx="7" fill="#0a2338" stroke="#4b7e99" />
            <rect width="78" height="78" rx="6" :fill="paint('glass')" stroke="#abeaff" />
            <rect x="4" y="4" width="70" height="70" rx="4" :fill="paint('silicon')" />
            <rect v-for="s in 7" :key="s" :x="s*4+3" :y="s*4+3" :width="72-s*8" :height="72-s*8"
              rx="3" fill="none" :stroke="c === 2 && r === 2 ? '#ffcf7e' : '#6fcfee'" stroke-width="1.5" opacity=".75" />
            <rect x="32" y="32" width="14" height="14" rx="2" :fill="paint('gold')" />
          </g>
        </g>
        <rect x="6" y="6" width="340" height="340" rx="12" :fill="paint('glass')" opacity=".36" />
        <g :clip-path="paint('surface')">
          <g class="sensing" :style="{ transform: sensor.pad }">
            <circle r="114" :fill="paint(interactive ? 'pressure' : 'light')" />
            <circle v-for="r in [24, 32, 48, 75]" :key="r" :r="r" fill="none" stroke="#cefcff" :opacity="1-r/100" stroke-width="2" />
            <rect x="-19" y="-19" width="38" height="38" rx="8" fill="#ffc574" stroke="#ffecb8" stroke-width="3" />
          </g>
        </g>
        <g v-if="interactive" role="rowgroup">
          <g v-for="(row, r) in pads" :key="r" role="row">
            <rect v-for="pad in row" :id="refId('pad-' + pad.index)" :key="pad.index"
              :x="pad.x" :y="11 + r*82" width="82" height="82" fill="transparent"
              role="gridcell" :aria-label="pad.label" :aria-selected="selected === pad.index"
              @pointerenter="selected = pad.index" @click="selected = pad.index" />
          </g>
        </g>
      </g>
      <g class="sensing" :style="{ transform: sensor.probe }" pointer-events="none">
        <path d="M-36 -115V0A36 18 0 0 0 36 0V-115" :fill="paint('glass')" opacity=".45" />
        <ellipse cy="-115" rx="36" ry="18" :fill="paint('steel')" stroke="#cdedfb" />
        <ellipse cy="-115" rx="26" ry="12" :fill="paint('silicon')" stroke="#5fa2bc" />
        <path d="M-36 -115V0A36 18 0 0 0 36 0V-115" fill="none" stroke="#c4f5ff" stroke-width="1.5" />
        <path d="M-26 -102V11 M-20 -100V13 M19 -100V13" stroke="#edfaff" opacity=".68" />
        <ellipse cy="-5" rx="36" ry="18" fill="none" stroke="#bbfbff" stroke-width="2" />
      </g>
    </g>

    <g v-else-if="id === 'stack'" :style="{ '--gap': filmShape.gap }">
      <ellipse cx="394" cy="413" rx="339" ry="78" :fill="paint('shadow')" />
      <g v-for="(material, index) in films" :key="index" class="film-layer" :style="{ '--layer': 2.5 - index }">
        <use :href="'#' + refId('film')" transform="translate(0 6)" :fill="paint('rim')" stroke="#446a83" :opacity="material === 'glass' ? .42 : 1" />
        <use :href="'#' + refId('film')" :fill="paint(material)" :stroke="material === 'gold' ? '#ffdf91' : '#baf1ff'" stroke-width="1.6" />
        <use v-if="material !== 'steel'" :href="'#' + refId('film')" :fill="paint('lattice')" :opacity="material === 'gold' ? .32 : .78" />
        <path :d="filmShape.front" fill="none" :stroke="material === 'gold' ? '#ffdda3' : '#c8f8ff'" stroke-width="2" />
        <path v-if="material === 'glass'" :d="filmShape.back" fill="none" stroke="#e7fcff" stroke-width="2" />
      </g>
    </g>

    <g v-else-if="id === 'power'">
      <ellipse cx="385" cy="337" rx="352" ry="136" :fill="paint('shadow')" />
      <g transform="matrix(.93 -.426 .82 .52 43 280)">
        <path d="M0 16 16 0H424L440 16V320L409 355H-2L-17 340V36Z" fill="#102439" stroke="#48819c" stroke-width="2" />
        <path d="M0 16 16 0H424L440 16V320L424 336H16L0 320Z" :fill="paint('silicon')" stroke="#8fc6d8" stroke-width="2" />
        <path d="M8 20 20 8H420L432 20V316L420 328H20L8 316Z" fill="none" stroke="#73bace" />
        <g v-for="x in [29,411]" :key="x">
          <g v-for="y in [29,307]" :key="y">
            <circle :cx="x" :cy="y" r="12" :fill="paint('gold')" />
            <circle :cx="x" :cy="y" r="7" fill="#081521" />
          </g>
        </g>
        <g transform="translate(220 168)">
          <g v-for="angle in [0,90,180,270]" :key="angle" v-memo="[]" :transform="`rotate(${angle})`">
            <g v-for="i in 15" :key="i" :transform="`translate(${(i-8)*10} 0)`">
              <path :d="`M0 -85V-110 l${(i-8)*7} -20v${i%3 === 0 ? -19 : -9}`"
                :stroke="i%3 ? '#4c8aa3' : '#58dcff'" stroke-width="1.8" fill="none" />
              <circle :cx="(i-8)*7" :cy="i%3 === 0 ? -149 : -139" r="3.5" :fill="paint('gold')" />
              <rect x="-3.5" y="-108" width="7" height="25" rx="1.5" :fill="paint('gold')" />
            </g>
          </g>
          <g v-for="side in [-1,1]" :key="side" :transform="`scale(${side} 1)`">
            <g v-for="i in 7" :key="i" :transform="`translate(155 ${(i-4)*29})`">
              <path d="M-14 -3 h14 v-12 h23 v12 h18" stroke="#62afd0" fill="none" />
              <rect width="33" height="15" rx="2" :fill="paint('steel')" />
              <rect x="6" width="21" height="15" fill="#132337" stroke="#4e6e8a" />
            </g>
          </g>
          <rect x="-90" y="-90" width="180" height="180" rx="8" fill="#081b2b" stroke="#628da1" stroke-width="3" />
          <path d="M-90 -90 -73 -108H107V72L90 90H-90Z" :fill="paint('rim')" />
          <g transform="translate(17 -18)">
            <rect x="-90" y="-90" width="180" height="180" rx="5" :fill="paint('steel')" stroke="#e2f6ff" stroke-width="2" />
            <rect x="-82" y="-82" width="164" height="164" rx="4" fill="#102339" stroke="#689ab3" />
            <g v-for="side in [0,90,180,270]" :key="side" :transform="`rotate(${side})`">
              <path v-for="i in 17" :key="i" :d="`M${(i-9)*8} -75Q${(i-9)*7} -69 ${(i-9)*6} -54`"
                stroke="#edbf77" fill="none" stroke-width="1.6" />
            </g>
            <rect x="-56" y="-56" width="112" height="112" :fill="paint('blue')" stroke="#beefff" stroke-width="2" />
            <rect x="-52" y="-52" width="104" height="104" :fill="paint('silicon')" />
            <rect x="-52" y="-52" width="104" height="104" :fill="paint('lattice')" />
            <circle r="94" :fill="paint('light')" opacity=".7" />
            <path d="M-40 40V-40H-8V-10H36V40Z M1 -40H40V-20H1Z" fill="#198cbd" stroke="#b0f6ff" stroke-width="1.5" />
            <path d="M-35 33H28V-4H-16V-31H-29V23H18V6H-8" stroke="#b9f7ff" stroke-width="3" fill="none" />
          </g>
          <g v-if="interactive && pulse" :key="pulse" class="circuit">
            <rect v-for="i in 5" :key="i" class="capacitor" :style="{ '--step': i }"
              x="-189" :y="(i-3)*29" width="35" height="15" rx="3" :fill="paint('gold')" />
            <path d="M-171 8H-141L-133 0H-91" class="travel input" pathLength="1" />
            <circle class="die" cx="17" cy="-18" r="114" :fill="paint('light')" />
            <path d="M108 -37H122L145 -60H173V-121L191 -139" class="travel output" pathLength="1" />
          </g>
        </g>
      </g>
      <g v-if="interactive && pulse" :key="pulse" transform="translate(449 120) rotate(-45)">
        <circle class="antenna" r="28" :fill="paint('light')" />
        <path v-for="i in 3" :key="i" d="M21 -21 A30 30 0 0 1 21 21" class="radio"
          :style="{ '--step': i }" :transform="`scale(${i})`" fill="none"
          stroke="#8af6ff" stroke-linecap="round" stroke-width="3" vector-effect="non-scaling-stroke" />
      </g>
    </g>
  </svg>
</template>

<style scoped>
.product-art {
  display: block;
  width: 100%;
  height: auto;
}

.interactive {
  cursor: pointer;
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
}

.interactive:focus:not(:focus-visible) { outline: none; }

.interactive:focus-visible {
  outline: 2px solid #83e9ff;
  outline-offset: 3px;
  border-radius: 8px;
}

.film-layer {
  transform: translateY(calc(95px + var(--layer) * var(--gap)));
}

.travel {
  fill: none;
  stroke: #a2fbff;
  stroke-width: 5;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.spark, .travel, .indicator, .wave, .capacitor, .die, .antenna, .radio {
  opacity: 0;
  pointer-events: none;
}

@media (prefers-reduced-motion: no-preference) {
  .sensing { transition: transform 180ms cubic-bezier(.38, 0, 0, 1); }
  .strike .keycap { animation: strike 510ms ease-in-out; }
  .strike .shaft { animation: retract 510ms ease-in-out; }
  .spark { animation: flash 650ms 125ms ease-out; }
  .travel { stroke-dasharray: .42 1; animation: trace 580ms 190ms linear; }
  .indicator { animation: flash 850ms 520ms ease-out; }
  .wave { stroke-dasharray: 1; animation: trace 1.15s 580ms linear; }

  .capacitor { animation: accumulate 1.45s calc(var(--step) * 115ms) ease-out; }
  .input { animation-delay: 1.2s; }
  .die { animation: flash 1s 1.54s ease-out; }
  .output { animation-delay: 1.92s; }
  .antenna { animation: flash 1s 2.2s ease-out; }
  .radio { animation: flash 1s calc(2.2s + var(--step) * 170ms) ease-out; }
}

@keyframes strike {
  0%, 100% { transform: translate(40px, -52px); }
  32%, 48% { transform: translate(0, 0); }
  82% { transform: translate(42px, -55px); }
}
@keyframes retract {
  0%, 100% { opacity: 1; }
  23%, 56% { opacity: 0; }
}
@keyframes flash {
  0%, 100% { opacity: 0; }
  18%, 48% { opacity: 1; }
}
@keyframes accumulate {
  0%, 100% { opacity: 0; }
  12%, 74% { opacity: 1; }
}
@keyframes trace {
  0% { stroke-dashoffset: 1; opacity: 0; }
  16%, 80% { opacity: 1; }
  100% { stroke-dashoffset: -1; opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .active .keycap { transform: translate(0, 0); }
  .active .shaft { opacity: 0; }
  .active :is(.spark, .travel, .indicator, .wave, .capacitor, .die, .antenna, .radio) { opacity: .9; }
}
</style>
