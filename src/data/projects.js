/**
 * 静态数据层。
 *
 * 目前页面上的论文、专利与产品图都是占位内容，结构已按真实字段设计好。
 * 后续替换真实素材时，只需要：
 *   1. 把截图放进 public/assets/papers/ 或 public/assets/patents/；
 *   2. 修改下面的 image 路径与文字字段。
 * 组件不关心数据来源，之后接后端接口时，把这里换成 fetch 即可。
 */

const asset = (p) => `${import.meta.env.BASE_URL}assets/${p}`

/* ---------------------------------------------------------------- 成果记录 */

const papers = [
  {
    id: 'kb-01',
    title: 'A self-powered wireless keyboard enabled by triboelectric nanogenerators',
    journal: 'Nano Energy',
    year: 2023,
    volume: '112',
    pages: '108 461',
    authors: 'Y. Zhang, L. Chen, H. Wang, Q. Zhao, J. Liu',
    note: '封面论文',
    doi: '10.1016/j.nanoen.2023.108461',
    image: asset('papers/kb-01.jpg')
  },
  {
    id: 'kb-02',
    title: 'Keystroke dynamics captured by charge induction for battery-free authentication',
    journal: 'Advanced Science',
    year: 2024,
    volume: '10',
    pages: 'e2305517',
    authors: 'L. Chen, Y. Zhang, M. Sun',
    note: '编辑推荐',
    doi: '10.1002/advs.202305517',
    image: asset('papers/kb-02.jpg')
  },
  {
    id: 'kb-03',
    title: 'Energy budget of a contact-separation harvester under human typing',
    journal: 'Nano Energy',
    year: 2022,
    volume: '98',
    pages: '107 312',
    authors: 'H. Wang, Y. Zhang, T. Lin',
    note: '',
    doi: '10.1016/j.nanoen.2022.107312',
    image: asset('papers/kb-03.jpg')
  },
  {
    id: 'sa-01',
    title: 'Pressure-resolved triboelectric sensing array for battery-free input surfaces',
    journal: 'ACS Nano',
    year: 2023,
    volume: '17',
    pages: '21 408',
    authors: 'H. Wang, Y. Zhang, M. Sun, X. Qi',
    note: '高被引',
    doi: '10.1021/acsnano.3c07213',
    image: asset('papers/sa-01.jpg')
  },
  {
    id: 'sa-02',
    title: 'Row-column charge readout with threshold discrimination for large-area arrays',
    journal: 'IEEE Trans. Electron Devices',
    year: 2023,
    volume: '70',
    pages: '5 892',
    authors: 'Q. Zhao, Y. Zhang, S. Feng',
    note: '',
    doi: '10.1109/TED.2023.3319012',
    image: asset('papers/sa-02.jpg')
  },
  {
    id: 'st-01',
    title: 'Interfacial charge density in multilayer piezoelectric-triboelectric hybrids',
    journal: 'J. Mater. Chem. A',
    year: 2023,
    volume: '11',
    pages: '18 204',
    authors: 'T. Lin, Y. Zhang, L. Chen',
    note: '',
    doi: '10.1039/D3TA02488K',
    image: asset('papers/st-01.jpg')
  },
  {
    id: 'st-02',
    title: 'A bendable multilayer stack with suppressed charge decay over 10⁵ cycles',
    journal: 'Adv. Funct. Mater.',
    year: 2024,
    volume: '34',
    pages: '2311052',
    authors: 'S. Feng, T. Lin, Y. Zhang',
    note: '内封底',
    doi: '10.1002/adfm.202311052',
    image: asset('papers/st-02.jpg')
  },
  {
    id: 'en-01',
    title: 'Threshold-triggered power management for intermittent mechanical excitation',
    journal: 'Nano Energy',
    year: 2024,
    volume: '118',
    pages: '109 268',
    authors: 'S. Feng, Y. Zhang, Q. Zhao',
    note: '',
    doi: '10.1016/j.nanoen.2024.109268',
    image: asset('papers/en-01.jpg')
  },
  {
    id: 'en-02',
    title: 'Sub-millijoule burst emission for battery-free RF reporting',
    journal: 'IEEE Sensors Journal',
    year: 2024,
    volume: '24',
    pages: '10 774',
    authors: 'M. Sun, S. Feng, Y. Zhang',
    note: '',
    doi: '10.1109/JSEN.2024.3377815',
    image: asset('papers/en-02.jpg')
  }
]

const patents = [
  {
    id: 'kb-p1',
    title: '一种基于摩擦纳米发电机的自驱动无线键盘及编码方法',
    pubNo: 'CN 118 642 351 A',
    applyNo: '202410328476.1',
    date: '2024.09.13',
    status: '已授权',
    inventors: '张岩；陈立；王浩；赵琦',
    image: asset('patents/kb-p1.jpg')
  },
  {
    id: 'kb-p2',
    title: '一种按键行程与压力同步检测的键帽结构及检测方法',
    pubNo: 'CN 116 934 507 A',
    applyNo: '202310552118.6',
    date: '2023.10.24',
    status: '实质审查',
    inventors: '张岩；王浩；孙敏',
    image: asset('patents/kb-p2.jpg')
  },
  {
    id: 'sa-p1',
    title: '一种压力分辨型自驱动传感阵列及其扫描读出方法',
    pubNo: 'CN 117 311 026 A',
    applyNo: '202311476293.8',
    date: '2024.01.02',
    status: '已授权',
    inventors: '张岩；王浩；孙敏',
    image: asset('patents/sa-p1.jpg')
  },
  {
    id: 'st-p1',
    title: '一种柔性多层俘能薄膜及其制备方法',
    pubNo: 'CN 115 502 118 B',
    applyNo: '202210983441.9',
    date: '2023.07.11',
    status: '已授权',
    inventors: '林涛；张岩；陈立',
    image: asset('patents/st-p1.jpg')
  },
  {
    id: 'en-p1',
    title: '一种面向间歇性机械激励的能量管理电路及触发方法',
    pubNo: 'CN 119 004 882 A',
    applyNo: '202411309745.2',
    date: '2025.01.17',
    status: '实质审查',
    inventors: '冯帅；张岩；林涛',
    image: asset('patents/en-p1.jpg')
  }
]

const byIds = (list, ids) => ids.map((id) => list.find((x) => x.id === id)).filter(Boolean)

/* ---------------------------------------------------------------- 产品线 */

export const products = [
  {
    id: 'keyboard',
    index: '01',
    name: '自供能无线键盘',
    latin: 'Self-Powered Keyboard',
    model: 'SPK-1',
    tagline: '每一次击键，同时完成信息输入与能量采集。',
    summary:
      '按键下方叠放摩擦电俘能单元，按下的行程本身产生电能与编码信号。整机不含电池，也不需要外接线缆，指纹级的击键力度与节奏同时成为可用的身份特征。',
    detail:
      '单次击键输出约 42 V 开路电压，经整流后存入 1 μF 电容；储能达到阈值时触发一次 24 bit 帧的射频发射，从按下到发出不超过 8 ms。连续输入 4 键/秒时可维持 0.9 mW 的平均可用功率，因此日常打字即可自持运行。',
    specs: [
      { k: '开路电压', v: '42 V' },
      { k: '短路电流', v: '1.8 μA' },
      { k: '唤醒时延', v: '< 8 ms' },
      { k: '上报帧长', v: '24 bit' },
      { k: '循环寿命', v: '10⁵ 次' },
      { k: '供电方式', v: '无电池' }
    ],
    cover: asset('products/frame-1.0.jpg'),
    gallery: [
      asset('products/frame-24.0.jpg'),
      asset('products/frame-32.0.jpg'),
      asset('products/frame-28.0.jpg')
    ],
    papers: byIds(papers, ['kb-01', 'kb-02', 'kb-03']),
    patents: byIds(patents, ['kb-p1', 'kb-p2'])
  },
  {
    id: 'array',
    index: '02',
    name: '压力分辨传感阵列',
    latin: 'Pressure-Resolved Sensing Array',
    model: 'PSA-16',
    tagline: '不止知道按在哪里，还知道按得多重。',
    summary:
      '4×4 的传感单元按行列排布，逐行扫描读出。每个节点输出的电荷量随压力单调变化，因此在同一块无源表面上可以同时解算触摸位置与压力等级。',
    detail:
      '读出电路采用阈值判别与逐行扫描结合的方式，把同一行内多个节点的串扰压低到 3% 以下。整块阵列不需要逐点布线，通道数从 16 降到 8，适合放大到更大面积的输入面。',
    specs: [
      { k: '阵列规模', v: '4 × 4' },
      { k: '位置分辨', v: '6.25 mm' },
      { k: '压力范围', v: '0.5 – 20 N' },
      { k: '通道串扰', v: '< 3%' },
      { k: '扫描周期', v: '2 ms' },
      { k: '单元厚度', v: '0.8 mm' }
    ],
    cover: asset('products/diagram-array.png'),
    gallery: [asset('products/frame-28.0.jpg'), asset('products/frame-24.0.jpg')],
    papers: byIds(papers, ['sa-01', 'sa-02']),
    patents: byIds(patents, ['sa-p1'])
  },
  {
    id: 'stack',
    index: '03',
    name: '柔性多层俘能薄膜',
    latin: 'Flexible Multilayer Stack',
    model: 'FMF-3',
    tagline: '把六层材料叠进 0.3 毫米，让弯折也成为能源。',
    summary:
      '封装层、电极、摩擦层与间隔层依次叠合，摩擦层经电晕极化处理。薄膜可以贴合曲面，反复弯折后表面电荷密度仍保持在初始值的 96% 以上。',
    detail:
      '关键的间隔结构决定了接触分离的行程与回复力，也决定了输出的一致性。我们通过控制间隔柱的高度与密度，把表面电荷密度做到 78 μC/m²，并让薄膜在 10⁵ 次弯折后不出现明显的电荷衰减。',
    specs: [
      { k: '总厚度', v: '0.30 mm' },
      { k: '电荷密度', v: '78 μC/m²' },
      { k: '弯折半径', v: '5 mm' },
      { k: '保持率', v: '96% / 10⁵ 次' },
      { k: '层数', v: '6 层' },
      { k: '基底', v: 'PET' }
    ],
    cover: asset('products/diagram-stack.png'),
    gallery: [asset('products/frame-28.0.jpg'), asset('products/frame-18.0.jpg')],
    papers: byIds(papers, ['st-01', 'st-02']),
    patents: byIds(patents, ['st-p1'])
  },
  {
    id: 'power',
    index: '04',
    name: '能量管理与射频链路',
    latin: 'Power Management & RF',
    model: 'PMU-1',
    tagline: '把微弱的间歇输入，攒成一次干净的上报。',
    summary:
      '整流、储能、阈值比较与射频前端串成一条极短的通路。电容器被充到设定电压时释放一次脉冲，让低功率的俘能输出变成可以驱动发射机的突发功率。',
    detail:
      '常规做法需要持续的静态电流来维持待机，而这里的比较器只在储能接近阈值时上电，待机损耗低于 200 nA。整条链路可以在 0.42 mJ 的单次输入下完成一次 FSK 调制发射，室内视距通信距离 12 m。',
    specs: [
      { k: '单次能量', v: '0.42 mJ' },
      { k: '待机电流', v: '< 200 nA' },
      { k: '载波', v: '433 MHz FSK' },
      { k: '通信距离', v: '12 m' },
      { k: '储能电容', v: '1 μF' },
      { k: '触发阈值', v: '可编程' }
    ],
    cover: asset('products/diagram-circuit.png'),
    gallery: [asset('products/frame-24.0.jpg'), asset('products/frame-5.5.jpg')],
    papers: byIds(papers, ['en-01', 'en-02']),
    patents: byIds(patents, ['en-p1'])
  }
]

/* ---------------------------------------------------------------- 页面其他内容 */

export const site = {
  lab: '张岩课题组',
  labLatin: 'Security & Self-Powered Interfaces',
  institute: '中国科学院北京纳米能源与系统研究所',
  principle: '接触，然后分离',
  principleLines: ['接触，', '然后分离'],
  principleLatin: 'Contact, then separate',
  statement:
    '摩擦纳米发电机把机械运动直接变成电。我们沿着这条通路往下做，让按键、触摸和手势在完成信息输入的同时，也把自己所需要的能量交出来。',
  statementRest:
    '于是键盘可以没有电池，输入面可以没有布线，身份验证可以只依赖每个人独有的击键节奏。我们把这套方法称作自供能人机接口。',
  video: {
    src: asset('video/interview.mp4'),
    poster: asset('video/poster.jpg'),
    title: 'MRS TV 专访',
    caption:
      '张岩教授介绍自供能无线键盘：每次击键都同时完成信号编码与能量收集，演示设备在没有任何电池的情况下持续发送信号。',
    duration: '0:35',
    source: 'Materials Research Society · MRS TV'
  },
  stats: [
    { v: '9', k: '期刊论文', note: '2022 – 2024' },
    { v: '5', k: '发明专利', note: '3 项已授权' },
    { v: '4', k: '在研产品', note: '自供能输入方向' },
    { v: '10⁵', k: '循环寿命', note: '实验室实测' }
  ],
  contact: {
    email: 'yanzhang@binn.cas.cn',
    address: '北京市怀柔区雁栖经济开发区杨雁东一路 8 号',
    postal: '101400'
  }
}

export const navItems = [
  { id: 'cover', label: '首页' },
  { id: 'interview', label: '课题组专访' },
  { id: 'platforms', label: '产品系列' },
  { id: 'timeline', label: '研发历程' },
  { id: 'locations', label: '科研布局' },
  { id: 'about', label: '关于我们' }
]

// 按当前示例论文的年份排版，正式里程碑待课题组提供。
export const milestones = [
  { year: '2022', ids: ['keyboard'] },
  { year: '2023', ids: ['array', 'stack'] },
  { year: '2024', ids: ['power'] }
]
