<script setup>
import { useId } from 'vue'

defineProps({ id: { type: String, required: true } })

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
const filmContour = 'M58 147 C240 -98 426 340 612 74 L715 169 C529 435 343 -3 161 242 Z'
</script>

<template>
  <svg class="product-art" viewBox="0 0 780 520" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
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
          <g v-for="(row, r) in keyboardRows" :key="r" :transform="`translate(0 ${16 + r * 37})`">
            <g v-for="key in row" :key="key.left" :transform="`translate(${key.left} 0)`">
              <path :d="`M0 3 H${key.width} V29 L${key.width-9} 42 H-8 Q-10 42 -10 39 V13Z`" fill="#071623" stroke="#61899f" stroke-width=".8" />
              <path :d="`M1 31 H${key.width} L${key.width-9} 42 H-8Z`" fill="#223d53" />
              <rect :width="key.width" height="31" rx="3.5" :fill="paint('silicon')" stroke="#b4d8e8" stroke-width="1" />
              <rect x="2" y="2" :width="key.width - 4" height="27" rx="3" fill="#60869e" fill-opacity=".26" stroke="#799bb1" stroke-width=".6" />
              <path d="M5 5H12" stroke="#d2eeff" stroke-opacity=".68" stroke-width="1.5" stroke-linecap="round" />
            </g>
          </g>
          <circle cx="313" cy="106" r="90" :fill="paint('light')" opacity=".72" />
          <g transform="translate(297 90)">
            <path d="M0 30 H32 L72 -22 H40Z M0 0 V30 L40 -22 V-52Z" fill="#31cefc" fill-opacity=".36" />
            <path d="M0 0 40 -52 M0 30 40 -22 M32 30 72 -22" stroke="#a6f8ff" stroke-width="1.6" stroke-dasharray="3 3" />
            <rect width="32" height="31" rx="3" :fill="paint('gold')" />
            <rect x="5" y="5" width="22" height="21" rx="2" fill="#e5fcff" />
            <g transform="translate(40 -52)">
              <path d="M0 2 H32 V30 L23 42 H-10 V14Z" fill="#007cae" stroke="#99f6ff" />
              <path d="M0 30 H32 L23 42 H-10Z" fill="#10bbdf" />
              <rect width="32" height="31" rx="3" :fill="paint('blue')" stroke="white" stroke-width="1.5" />
            </g>
          </g>
        </g>
        <path d="M443 215h29m5 0h17" stroke="#02eaff" stroke-width="2" />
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
        <g v-for="r in 4" :key="r">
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
        <g transform="translate(216 134)">
          <circle r="114" :fill="paint('light')" />
          <circle v-for="r in [24, 32, 48, 75]" :key="r" :r="r" fill="none" stroke="#cefcff" :opacity="1-r/100" stroke-width="2" />
          <rect x="-19" y="-19" width="38" height="38" rx="8" fill="#ffc574" stroke="#ffecb8" stroke-width="3" />
        </g>
      </g>
      <g transform="translate(377 231)">
        <path d="M-36 -115V0A36 18 0 0 0 36 0V-115" :fill="paint('glass')" opacity=".45" />
        <ellipse cy="-115" rx="36" ry="18" :fill="paint('steel')" stroke="#cdedfb" />
        <ellipse cy="-115" rx="26" ry="12" :fill="paint('silicon')" stroke="#5fa2bc" />
        <path d="M-36 -115V0A36 18 0 0 0 36 0V-115" fill="none" stroke="#c4f5ff" stroke-width="1.5" />
        <path d="M-26 -102V11 M-20 -100V13 M19 -100V13" stroke="#edfaff" opacity=".68" />
        <ellipse cy="-5" rx="36" ry="18" fill="none" stroke="#bbfbff" stroke-width="2" />
      </g>
    </g>

    <g v-else-if="id === 'stack'">
      <ellipse cx="394" cy="413" rx="339" ry="78" :fill="paint('shadow')" />
      <g v-for="(material, index) in films" :key="index" :transform="`translate(0 ${(5 - index)*38})`">
        <path :d="filmContour" transform="translate(0 6)" :fill="paint('rim')" stroke="#446a83" :opacity="material === 'glass' ? .42 : 1" />
        <path :d="filmContour" :fill="paint(material)" :stroke="material === 'gold' ? '#ffdf91' : '#baf1ff'" stroke-width="1.6" />
        <path v-if="material !== 'steel'" :d="filmContour" :fill="paint('lattice')" :opacity="material === 'gold' ? .32 : .78" />
        <path d="M161 242 C343 -3 529 435 715 169" fill="none" :stroke="material === 'gold' ? '#ffdda3' : '#c8f8ff'" stroke-width="2" />
        <path v-if="material === 'glass'" d="M60 147 C240 -98 426 340 612 74" fill="none" stroke="#e7fcff" stroke-width="2" />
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
          <g v-for="angle in [0,90,180,270]" :key="angle" :transform="`rotate(${angle})`">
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
        </g>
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
</style>
