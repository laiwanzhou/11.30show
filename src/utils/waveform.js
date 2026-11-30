/**
 * 波形生成。
 *
 * 页面上的曲线不是装饰：封面那条是单次击键的位移电流，
 * 分区标题里的短线是同一信号的压缩表示。
 * 用同一个数据生成器保证全站曲线形态一致。
 */

/** 双指数脉冲，接近实际测得的位移电流峰形。 */
export function pulseAt(t, center, width, height) {
  return height * Math.exp(-(((t - center) / width) ** 2))
}

/**
 * 生成描点字符串。
 * @param {number} count 采样点数量
 * @param {(t:number)=>number} valueOf 归一化时间 -> 幅值(0..1)
 */
export function sample(count, valueOf) {
  const out = []
  for (let i = 0; i <= count; i += 1) {
    const t = i / count
    out.push([t, Math.max(0, Math.min(1, valueOf(t)))])
  }
  return out
}

/** 单次击键：一个主峰加一个较弱的回弹峰。 */
export function keystroke(t) {
  return pulseAt(t, 0.34, 0.055, 1) + pulseAt(t, 0.58, 0.075, 0.32)
}

/** 连续击键：等间隔的脉冲串。 */
export function keystrokeBurst(count = 4, duty = 0.11) {
  return (t) => {
    let v = 0
    for (let i = 0; i < count; i += 1) {
      const c = (i + 0.6) / (count + 0.2)
      v += pulseAt(t, c, duty * 0.55, 0.82 - i * 0.06)
    }
    return v
  }
}

/**
 * 折线路径。以 viewBox 单位输出，y 轴向下。
 */
export function toPath(points, box) {
  const { x, y, w, h } = box
  return points
    .map(([t, v], i) => {
      const px = x + t * w
      const py = y + h - v * h
      return `${i === 0 ? 'M' : 'L'}${px.toFixed(2)} ${py.toFixed(2)}`
    })
    .join(' ')
}
