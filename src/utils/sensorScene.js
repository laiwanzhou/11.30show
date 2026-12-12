import {
  AdditiveBlending, AmbientLight, BoxGeometry, CanvasTexture,
  DirectionalLight, DoubleSide, EquirectangularReflectionMapping, Group,
  Mesh, MeshBasicMaterial, MeshStandardMaterial, PerspectiveCamera,
  PlaneGeometry, Scene, SRGBColorSpace, WebGLRenderer
} from 'three'
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js'

function texture(width, height, draw) {
  const canvas = document.createElement('canvas')
  canvas.width = width
  canvas.height = height
  draw(canvas.getContext('2d'), width, height)
  const map = new CanvasTexture(canvas)
  map.colorSpace = SRGBColorSpace
  return map
}

// 长条柔光箱的倒影随观察角度移动，勾勒薄膜边缘。
function studio() {
  const sky = texture(1024, 512, (ctx, width, height) => {
    const fill = ctx.createLinearGradient(0, 0, 0, height)
    for (const [stop, color] of [
      [0, '#a2bcd5'], [.23, '#344e69'], [.4, '#10192b'], [.46, '#b7e1ff'],
      [.49, '#23405d'], [.55, '#090e14'], [.73, '#46668b'], [1, '#152437']
    ]) fill.addColorStop(stop, color)
    ctx.fillStyle = fill
    ctx.fillRect(0, 0, width, height)
    ctx.fillStyle = '#fff'
    ctx.fillRect(58, 95, 105, 124)
    ctx.fillRect(220, 0, 38, 300)
    ctx.fillRect(490, 205, 415, 17)
    ctx.fillRect(500, 100, 210, 65)
    ctx.fillRect(885, 8, 34, 240)
    ctx.fillStyle = '#4eeaff'
    ctx.fillRect(322, 18, 87, 300)
  })
  sky.mapping = EquirectangularReflectionMapping
  return sky
}

// 电极阵列、引出走线、焊盘与表面的微细纹理。
function electrodes() {
  return texture(1024, 768, ctx => {
    const glaze = ctx.createLinearGradient(0, 768, 920, 0)
    glaze.addColorStop(0, '#166085')
    glaze.addColorStop(.42, '#093854')
    glaze.addColorStop(.72, '#28648b')
    glaze.addColorStop(1, '#0b283c')
    ctx.fillStyle = glaze
    ctx.fillRect(0, 0, 1024, 768)
    ctx.strokeStyle = '#80c5e7'
    ctx.lineWidth = 2
    ctx.strokeRect(14, 14, 996, 740)
    ctx.lineWidth = 1
    ctx.strokeRect(22, 22, 980, 724)
    for (let row = 0; row < 6; row++) {
      for (let col = 0; col < 8; col++) {
        const x = 84 + 108 * col
        const y = 61 + 108 * row
        ctx.fillStyle = '#061e3699'
        ctx.fillRect(x, y, 99, 99)
        ctx.strokeStyle = '#65cef6ac'
        ctx.strokeRect(x, y, 99, 99)
        ctx.fillStyle = '#97d8ed82'
        for (let k = 0; k < 13; k++) ctx.fillRect(x + 7 + 6.8 * k, y + 7, 2.4, 85)
        ctx.fillStyle = '#dcf9ff'
        ctx.fillRect(x + 46, y + 101, 7, 5)
      }
    }
    for (let side = 0; side < 2; side++) {
      ctx.save()
      if (side) {
        ctx.translate(1024, 768)
        ctx.rotate(Math.PI)
      }
      for (let i = 0; i < 6; i++) {
        const x = 34 + 7 * i
        const y = 114 + 108 * i
        ctx.beginPath()
        ctx.moveTo(x, 715)
        ctx.lineTo(x, y + 15)
        ctx.lineTo(x + 15, y)
        ctx.lineTo(86, y)
        ctx.strokeStyle = '#97eaff'
        ctx.lineWidth = 2.8
        ctx.stroke()
      }
      ctx.fillStyle = '#fcd392'
      for (let i = 0; i < 36; i++) ctx.fillRect(46 + i * 12, 721, 8, 19)
      ctx.restore()
    }
  })
}

function glowMap() {
  return texture(256, 256, ctx => {
    const light = ctx.createRadialGradient(128, 128, 0, 128, 128, 128)
    light.addColorStop(0, 'white')
    light.addColorStop(.16, '#4afaffac')
    light.addColorStop(.42, '#0bbdff48')
    light.addColorStop(1, '#0770ff00')
    ctx.fillStyle = light
    ctx.fillRect(0, 0, 256, 256)
  })
}

function coating() {
  return texture(1024, 768, (ctx, width, height) => {
    const gloss = ctx.createLinearGradient(140, 0, 850, height)
    gloss.addColorStop(0, '#dbf4ff55')
    gloss.addColorStop(.25, '#4f779733')
    gloss.addColorStop(.38, '#061a3880')
    gloss.addColorStop(.54, '#95dbff33')
    gloss.addColorStop(.6, '#e4f7ff8f')
    gloss.addColorStop(.61, '#fcffffaa')
    gloss.addColorStop(.64, '#ebfaff66')
    gloss.addColorStop(.79, '#14375933')
    gloss.addColorStop(1, '#0c234080')
    ctx.fillStyle = gloss
    ctx.fillRect(0, 0, width, height)
    ctx.lineWidth = 2
    ctx.strokeStyle = '#87dcffab'
    ctx.strokeRect(4, 4, width - 8, height - 8)
    ctx.fillStyle = '#d7f9ff66'
    for (let x = 18; x < width; x += 10) {
      for (let y = 18; y < height; y += 10) ctx.fillRect(x, y, 1.5, 1.5)
    }
  })
}

export function createSensor(host, onReady) {
  const canvas = document.createElement('canvas')
  const context = canvas.getContext('webgl2', { alpha: true, antialias: true })
  if (!context) return null
  const renderer = new WebGLRenderer({ canvas, context, alpha: true, antialias: true })
  host.appendChild(canvas)
  const scene = new Scene()
  scene.environment = studio()
  const camera = new PerspectiveCamera(22, 1, .1, 50)
  camera.position.z = 20.4
  const body = new Group()
  body.rotation.order = 'ZXY'
  body.rotation.x = .49
  body.rotation.z = -.11
  scene.add(body)
  const key = new DirectionalLight(0xe2f2ff, 2.6)
  key.position.set(5, 8, 4)
  const rim = new DirectionalLight(0x48baff, 2.2)
  rim.position.set(-4, 1, 3)
  scene.add(new AmbientLight(0xe1f1ff, .48), key, rim)

  const width = 5
  const depth = 3.8
  const layers = []
  const traces = electrodes()
  const glow = glowMap()
  const finish = coating()

  function plate(offset, thickness, color, metalness, opacity = 1) {
    const layer = new Group()
    body.add(layer)
    layers.push({ layer, offset })
    const material = new MeshStandardMaterial({
      color, metalness, roughness: .2, transparent: opacity < 1, opacity,
      depthWrite: opacity === 1, envMapIntensity: 1.55
    })
    const edge = new RoundedBoxGeometry(width, thickness, depth, 3, .045)
    layer.add(new Mesh(edge, material))
    return layer
  }

  function surface(layer, map, y, opacity) {
    const material = new MeshBasicMaterial({ map, transparent: true, opacity, depthWrite: false })
    const face = new Mesh(new PlaneGeometry(width - .11, depth - .11), material)
    face.rotation.x = -Math.PI / 2
    face.position.y = y
    layer.add(face)
  }

  function perimeter(layer, y, color) {
    const material = new MeshBasicMaterial({ color })
    for (const side of [-1, 1]) {
      const long = new Mesh(new BoxGeometry(width - .065, .012, .013), material)
      long.position.set(0, y, side * (depth / 2 - .009))
      const short = new Mesh(new BoxGeometry(.013, .012, depth - .065), material)
      short.position.set(side * (width / 2 - .009), y, 0)
      layer.add(long, short)
    }
  }

  const substrate = plate(-1.42, .19, 0x406782, .82)
  perimeter(substrate, -.045, 0x9ec8e8)
  surface(substrate, traces, .1, .85)
  const lowerConductor = plate(-.93, .064, 0xffbd73, .83)
  surface(lowerConductor, finish, .034, .8)
  perimeter(lowerConductor, .008, 0xffd79f)
  const dielectric = plate(-.53, .115, 0x178dc8, .36, .78)
  perimeter(dielectric, .025, 0x70efff)
  const upperConductor = plate(.38, .105, 0x89c2dc, .77)
  surface(upperConductor, finish, .054, .95)
  perimeter(upperConductor, -.02, 0xbceeff)
  const matrix = plate(.87, .13, 0x195481, .6)
  surface(matrix, traces, .07, 1)
  perimeter(matrix, .022, 0x68eaff)
  const glass = plate(1.42, .145, 0x9ce2ff, .47, .25)
  surface(glass, finish, .075, .85)
  perimeter(glass, .04, 0xc9f8ff)
  perimeter(glass, -.04, 0x61cefa)

  const flare = new MeshBasicMaterial({
    map: glow, depthWrite: false, transparent: true, blending: AdditiveBlending, side: DoubleSide
  })
  for (const side of [-1, 1]) {
    const stripe = new Mesh(new PlaneGeometry(width * 1.25, .64), flare)
    stripe.position.set(0, -.2, side * depth / 2)
    body.add(stripe)
    const cross = new Mesh(new PlaneGeometry(depth * 1.25, .64), flare)
    cross.rotation.y = Math.PI / 2
    cross.position.set(side * width / 2, -.2, 0)
    body.add(cross)
  }

  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  let active = false
  let frame = 0
  let time = 0
  let lastFrame = 0
  function render(now) {
    if (!active || document.hidden) return
    if (!motion.matches) frame = requestAnimationFrame(render)
    if (now && now - lastFrame < 1000 / 40) return
    time += Math.min(.05, (now - lastFrame) / 1000)
    lastFrame = now
    const separation = .94 + Math.sin(time * 1.25) * .085
    body.rotation.y = -.67 + time * Math.PI / 14
    body.position.y = .07 * Math.sin(time * .92)
    for (const { layer, offset } of layers) layer.position.y = offset * separation
    flare.opacity = .58 + .36 * Math.cos(1.25 * time)
    renderer.render(scene, camera)
    if (onReady) {
      onReady()
      onReady = null
    }
  }
  function resume() {
    cancelAnimationFrame(frame)
    lastFrame = 0
    render(0)
  }
  const resize = new ResizeObserver(() => {
    const size = Math.min(1500, Math.round(host.clientWidth * Math.min(1.6, devicePixelRatio)))
    renderer.setSize(size, size, false)
    resume()
  })
  const visibility = new IntersectionObserver(([entry]) => {
    active = entry.isIntersecting
    resume()
  })
  resize.observe(host)
  visibility.observe(host)
  document.addEventListener('visibilitychange', resume)
  motion.addEventListener('change', resume)

  return {
    dispose() {
      cancelAnimationFrame(frame)
      resize.disconnect()
      visibility.disconnect()
      document.removeEventListener('visibilitychange', resume)
      motion.removeEventListener('change', resume)
      scene.traverse(node => {
        node.geometry?.dispose()
        node.material?.dispose()
      })
      traces.dispose()
      glow.dispose()
      finish.dispose()
      scene.environment.dispose()
      renderer.dispose()
      canvas.remove()
    }
  }
}
