<template>
  <div class="scene" aria-hidden="true"><div class="tilt"><div class="rotor">
    <i v-for="layer in 6" :key="layer" :style="{ '--z': ((layer - 3.5) * 9) + 'cqw' }" />
  </div></div></div>
</template>
<style scoped>
.scene { width: 100%; height: 100%; container-type: inline-size; display: grid; place-items: center; perspective: 800px; }
.tilt { width: 70%; aspect-ratio: 1; transform: rotateX(57deg); transform-style: preserve-3d; }
.rotor { width: 100%; height: 100%; transform-style: preserve-3d; animation: spin 14s linear infinite; }
i { position: absolute; inset: 0; transform: translateZ(var(--z)); border: 1px solid #91edff; border-radius: 9%; background: repeating-linear-gradient(90deg, transparent 0 7%, #a2efff66 7% 8%), linear-gradient(135deg,#4985abdd,#134460d9 54%,#78c9dce6); box-shadow: inset 0 0 2cqw #9df0ff80; }
i:nth-child(even) { background: repeating-linear-gradient(0deg,transparent 0 9%,#98e8ff55 9% 10%),linear-gradient(135deg,#22617fdd,#10384ce6); }
@keyframes spin { from { transform: rotateZ(-28deg); } to { transform: rotateZ(332deg); } }
@media(prefers-reduced-motion: reduce) { .rotor { animation: none; } }
</style>
