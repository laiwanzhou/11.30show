# 自供能人机接口 · 课题组成果站

Vue 3 + Vite 的静态站点，用于展示课题组四条产品线及其对应的论文与专利。
数据全部来自 `src/data/projects.js`，替换真实素材时只改这一个文件。

## 运行

需要 Node.js 18 以上。

```bash
npm install
npm run dev
```

浏览器会自动打开 http://127.0.0.1:5173 。

打包成可部署的静态文件：

```bash
npm run build
```

产物在 `dist/`，可以直接丢到任意静态服务器。

## 目录

```
public/assets/
  papers/     论文页面截图
  patents/    专利文件截图
  products/   产品实拍与示意图
  video/      interview.mp4 + poster.jpg
src/
  data/projects.js         ← 全部文案与图片路径都在这里
  components/
    IntroReveal.vue        开场翻页动画
    CoverSection.vue       首屏（左侧主张 + 右侧张老师视频）
    ChargeField.vue        首屏电荷交互
    ContentsRail.vue       目录
    ProductSection.vue     单条产品线
    EvidenceTabs.vue       论文 / 专利标签页
    WorkLightbox.vue       截图查看器
    SiteHeader.vue         顶栏
    AboutSection.vue       关于 + 页脚
  styles/                 设计变量与基础样式
  utils/waveform.js       波形数据（页面上的曲线都用它）
tools/                    生成占位素材、静态自检脚本
```

## 替换成真实内容

**论文与专利。** 打开 `src/data/projects.js`，每个产品线下的 `papers` 与 `patents` 数组就是列表内容。把截图放进 `public/assets/papers/` 或 `public/assets/patents/`，然后改对应条目的 `image` 字段与文字字段即可。字段含义：

- 论文：`title` `journal` `year` `volume` `pages` `authors` `note` `doi` `image`
- 专利：`title` `pubNo` `applyNo` `date` `status` `inventors` `image`

`note` 会显示成缩略图左上角的角标（如「封面论文」），留空则不显示。
`status` 写「已授权」时会用琥珀色标出。

**产品图。** 每条线的 `cover` 是主图，`gallery` 是下方可切换的缩略图。
当前产品图是从 `张老师.mp4` 抽的帧加上生成的技术示意图，换成真实拍摄图直接替换文件即可。

**视频。** 目前用 `张老师.mp4`（MRS TV 专访）。要换片子，把新视频放到 `public/assets/video/interview.mp4`，并同步更新 `site.video.poster` 的封面图。

**规格数字。** 每条产品线的 `specs` 数组是两列规格表，`tagline` 是那句较大的主张，`summary` 与 `detail` 是两段说明。

## 占位素材

`public/assets/` 下的论文与专利截图、技术示意图都是脚本生成的占位图，不是真实数据。重新生成：

```bash
python3 tools/make_placeholders.py
```

需要 Pillow 和系统中文字体。真实素材到位后这个脚本就可以不用了。

## 自检

无浏览器环境下用来快速排查语法与引用问题：

```bash
python3 tools/check_sfc.py       # SFC 块完整性与标签闭合
python3 tools/check_styles.py    # CSS 变量定义、类名遗漏
python3 tools/check_bindings.py  # 模板引用的变量是否存在
```

## 说明

- 开场翻页动画会尊重系统的「减少动态效果」设置，开启时直接进入首页；右下角也可以点「跳过」。
- 视频默认静音自动播放，因为有声自动播放会被浏览器拦截；需要声音时点画面右下角的「开启声音」。
- 页面上的波形曲线由 `src/utils/waveform.js` 生成，形态来自击键位移电流的实测波形，不是随手画的装饰线。
