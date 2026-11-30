#!/usr/bin/env python3
"""
生成占位用的论文 / 专利截图与技术示意图。

这些图只是为了让页面在没有任何真实素材时也能完整呈现排版效果。
拿到真实截图后，放进 public/assets/ 下同名覆盖即可，
或直接修改 src/data/projects.js 里的图片路径。

用法：  python3 tools/make_placeholders.py
"""

import os
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "assets")

SERIF = "/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation2/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation2/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
CJK_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def f(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)


def ensure(*parts):
    p = os.path.join(ROOT, *parts)
    os.makedirs(p, exist_ok=True)
    return p


BODY_SENTENCES = [
    "Triboelectric nanogenerators convert mechanical motion into electrical energy through contact electrification and electrostatic induction.",
    "Here we report a self-powered interface in which each keystroke both encodes a symbol and harvests the mechanical energy of the press.",
    "The device stack consists of a patterned fluorinated polymer film facing an aluminium electrode, separated by a compliant spacer.",
    "Open-circuit voltage reaches 42 V under a 3 N impact, while the short-circuit current is 1.8 uA at a contact frequency of 2 Hz.",
    "Charge transfer is quantified by integrating the displacement current, giving a surface charge density of 78 uC per square metre.",
    "A rectifying bridge and a 1 uF storage capacitor supply the radio front end, which transmits a 24-bit frame in 6.4 ms.",
    "Error-free reception is maintained over 12 m in a line-of-sight configuration and across a 15 cm concrete partition.",
    "Repeated cycling over 100 000 presses shows less than 4 percent degradation in the transmitted amplitude.",
    "The energy budget indicates that a continuous typing rate of 4 keystrokes per second yields 0.9 mW of usable average power.",
    "Finite element modelling reproduces the measured potential distribution within the spacer gap to within 8 percent.",
    "These results establish a route to battery-free input devices in which the user action itself sustains communication.",
    "We further demonstrate a four-by-four array that resolves position and pressure simultaneously without external power.",
]


def wrap(draw, text, font, max_w):
    """按像素宽度折行。CJK 无空格，逐字符回退。"""
    if " " not in text:
        lines, cur = [], ""
        for ch in text:
            if draw.textlength(cur + ch, font=font) <= max_w:
                cur += ch
            else:
                lines.append(cur)
                cur = ch
        if cur:
            lines.append(cur)
        return lines

    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    # 中英混排时再按字符兜底
    out = []
    for ln in lines:
        if draw.textlength(ln, font=font) <= max_w:
            out.append(ln)
        else:
            cur = ""
            for ch in ln:
                if draw.textlength(cur + ch, font=font) <= max_w:
                    cur += ch
                else:
                    out.append(cur)
                    cur = ch
            if cur:
                out.append(cur)
    return out


def draw_body(draw, box, font, n_lines, leading, offset=0):
    x, y, w = box
    i = offset
    drawn = 0
    while drawn < n_lines:
        s = BODY_SENTENCES[i % len(BODY_SENTENCES)]
        i += 1
        for ln in wrap(draw, s, font, w):
            if drawn >= n_lines:
                break
            draw.text((x, y), ln, font=font, fill=(28, 26, 24))
            y += leading
            drawn += 1
        y += leading * 0.25


def make_paper(path, journal, vol, year, title, authors, affil, accent=(120, 24, 24), seed=0):
    W, H = 1000, 1294
    img = Image.new("RGB", (W, H), (251, 250, 246))
    d = ImageDraw.Draw(img)
    m = 62

    d.line([(m, 74), (W - m, 74)], fill=(150, 145, 138), width=1)
    d.text((m, 44), journal, font=f(SERIF_B, 17), fill=accent)
    tag = f"VOL. {vol}  ·  {year}"
    d.text((W - m - d.textlength(tag, font=f(SANS, 14)), 46), tag, font=f(SANS, 14), fill=(90, 86, 82))
    d.line([(m, 78), (W - m, 78)], fill=(150, 145, 138), width=1)

    y = 112
    ty = f(SERIF_B, 26)
    for ln in wrap(d, title, ty, W - 2 * m):
        d.text((m, y), ln, font=ty, fill=(20, 18, 16))
        y += 33
    y += 10
    d.text((m, y), authors, font=f(SERIF, 14), fill=(45, 42, 38))
    y += 20
    d.text((m, y), affil, font=f(SERIF_I, 12), fill=(95, 90, 84))
    y += 30
    d.line([(m, y), (W - m, y)], fill=(190, 185, 178), width=1)
    y += 16

    col_w = (W - 2 * m - 26) // 2
    left_x, right_x = m, m + col_w + 26
    top = y

    d.text((left_x, y), "ABSTRACT", font=f(SANS_B, 11), fill=accent)
    yy = y + 20
    for ln in wrap(d, " ".join(BODY_SENTENCES[:3]), f(SERIF_B, 11), col_w):
        d.text((left_x, yy), ln, font=f(SERIF_B, 11), fill=(30, 28, 26))
        yy += 15
    yy += 12
    draw_body(d, (left_x, yy, col_w), f(SERIF, 11), 15, 15, offset=seed)

    fig_top = top
    d.rectangle([right_x, fig_top, right_x + col_w, fig_top + 210], fill=(247, 246, 242), outline=(170, 165, 158))
    bx, by = right_x + 26, fig_top + 26
    bw, bh = col_w - 52, 130
    d.line([(bx, by + bh), (bx + bw, by + bh)], fill=(60, 58, 55), width=2)
    d.line([(bx, by), (bx, by + bh)], fill=(60, 58, 55), width=2)
    pts, pts2 = [], []
    for i in range(61):
        t = i / 60.0
        v = math.exp(-((t - 0.18 - seed * 0.01) ** 2) * 120) + 0.55 * math.exp(-((t - 0.42) ** 2) * 200)
        pts.append((bx + t * bw, by + bh - v * bh * 0.92))
        v2 = 0.6 * math.exp(-((t - 0.55) ** 2) * 150)
        pts2.append((bx + t * bw, by + bh - v2 * bh * 0.92))
    d.line(pts2, fill=(120, 118, 114), width=1)
    d.line(pts, fill=(178, 42, 30), width=2)
    d.line([(bx, by + bh * 0.5), (bx + bw, by + bh * 0.5)], fill=(206, 202, 196), width=1)
    d.text((right_x + 8, fig_top + 6), "a", font=f(SANS_B, 12), fill=(40, 38, 36))
    d.text((bx, fig_top + 178), "Time (ms)", font=f(SANS, 10), fill=(80, 76, 72))
    d.text((right_x + col_w - 100, fig_top + 178), "V_oc = 42 V", font=f(SANS, 10), fill=(178, 42, 30))

    draw_body(d, (right_x, fig_top + 232, col_w), f(SERIF, 11), 11, 15, offset=seed + 4)

    bottom = top + 470
    d.line([(left_x, bottom), (left_x + col_w, bottom)], fill=(206, 202, 196), width=1)
    draw_body(d, (left_x, bottom + 14, col_w), f(SERIF, 11), 13, 15, offset=seed + 7)
    d.line([(right_x, bottom), (right_x + col_w, bottom)], fill=(206, 202, 196), width=1)
    draw_body(d, (right_x, bottom + 14, col_w), f(SERIF, 11), 13, 15, offset=seed + 2)

    d.line([(m, H - 58), (W - m, H - 58)], fill=(150, 145, 138), width=1)
    d.text((m, H - 46), "Downloaded via institutional access. For review only.",
           font=f(SANS, 10), fill=(120, 116, 110))
    d.text((W - m - d.textlength("1", font=f(SERIF, 12)), H - 46), "1", font=f(SERIF, 12), fill=(90, 86, 82))

    img.save(path, quality=90)
    print("paper :", os.path.basename(path))


def make_patent(path, pub_no, apply_no, pub_date, apply_date, title, applicant, inventors, abstract, granted=False):
    W, H = 1000, 1414
    img = Image.new("RGB", (W, H), (252, 251, 248))
    d = ImageDraw.Draw(img)
    m = 58
    ink = (34, 32, 30)
    grey = (120, 116, 110)
    red = (150, 30, 30)

    d.text((m, 40), "中华人民共和国国家知识产权局", font=f(CJK, 15), fill=ink)
    d.text((W - m - d.textlength("CN", font=f(SANS_B, 15)), 40), "CN", font=f(SANS_B, 15), fill=red)

    y = 70
    d.line([(m, y), (W - m, y)], fill=ink, width=2)
    y += 10
    d.text((m, y), "[12] 发明专利说明书" if granted else "[12] 发明专利申请公布说明书",
           font=f(CJK_B, 17), fill=ink)
    if granted:
        badge = "授权公告"
        d.text((W - m - d.textlength(badge, font=f(CJK_B, 14)), y), badge, font=f(CJK_B, 14), fill=red)
    y += 34
    d.text((m, y), f"[43] 公开日  {pub_date}", font=f(CJK, 13), fill=ink)
    d.text((m + 420, y), f"[21] 申请号  {apply_no}", font=f(CJK, 13), fill=ink)
    y += 22
    d.text((m, y), f"[22] 申请日  {apply_date}", font=f(CJK, 13), fill=ink)
    d.text((m + 420, y), "[51] Int. Cl.  H02N 1/04 (2023.01)", font=f(SANS, 12), fill=ink)
    y += 40
    d.line([(m, y), (W - m, y)], fill=(170, 166, 160), width=1)
    y += 18

    d.text((m, y), "[54] 发明名称", font=f(CJK_B, 13), fill=red)
    y += 24
    for ln in wrap(d, title, f(CJK_B, 19), W - 2 * m - 230):
        d.text((m, y), ln, font=f(CJK_B, 19), fill=ink)
        y += 28
    y += 14

    d.text((m, y), "[71] 申请人", font=f(CJK_B, 13), fill=red)
    d.text((m + 120, y), applicant, font=f(CJK, 13), fill=ink)
    y += 22
    d.text((m, y), "[72] 发明人", font=f(CJK_B, 13), fill=red)
    d.text((m + 120, y), inventors, font=f(CJK, 13), fill=ink)
    y += 34

    d.line([(m, y), (W - m, y)], fill=(170, 166, 160), width=1)
    y += 18
    d.text((m, y), "[57] 摘要", font=f(CJK_B, 13), fill=red)
    y += 26
    for ln in wrap(d, abstract, f(CJK, 14), W - 2 * m - 250):
        d.text((m, y), ln, font=f(CJK, 14), fill=ink)
        y += 24

    fx, fy = W - m - 200, 430
    d.rectangle([fx, fy, fx + 200, fy + 210], outline=(150, 146, 140))
    cx, cy = fx + 100, fy + 105
    d.ellipse([cx - 52, cy - 30, cx + 52, cy + 30], outline=(90, 86, 82), width=2)
    for yy in [cy - 46, cy - 12, cy + 22]:
        d.line([(fx + 20, yy), (fx + 180, yy)], fill=(120, 116, 112), width=1)
    d.text((fx + 76, fy + 214), "图 1", font=f(CJK, 11), fill=grey)

    d.line([(m, H - 60), (W - m, H - 60)], fill=(170, 166, 160), width=1)
    d.text((m, H - 46), "权利要求书 1 页  说明书 8 页  说明书附图 3 页", font=f(CJK, 11), fill=grey)
    num = f"CN {pub_no} {'B' if granted else 'A'}"
    d.text((W - m - d.textlength(num, font=f(SANS, 11)), H - 46), num, font=f(SANS, 11), fill=grey)

    img.save(path, quality=90)
    print("patent:", os.path.basename(path))


# ---------------------------------------------------------------- 技术示意图

AMBER = (245, 165, 36)
STEEL = (124, 139, 150)
BONE = (237, 233, 224)
INK = (14, 20, 26)


def make_stack_diagram(path):
    W, H = 1200, 800
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    layers = [
        ("封装层 / Encapsulation", 56, (36, 46, 55)),
        ("顶部电极 / Top electrode", 34, (58, 70, 82)),
        ("摩擦层 / Tribo layer · FEP", 46, (44, 58, 68)),
        ("间隔 / Spacer gap", 62, (22, 30, 38)),
        ("底电极 / Bottom electrode · Al", 34, (58, 70, 82)),
        ("基底 / Substrate · PET", 44, (36, 46, 55)),
    ]
    x0, x1 = 200, 820
    y = 140
    gap_y = 0
    for name, h, fill in layers:
        d.rectangle([x0, y, x1, y + h], fill=fill, outline=(78, 92, 104))
        if name.startswith("间隔"):
            gap_y = y
            for gx in range(x0 + 18, x1 - 10, 26):
                d.line([(gx, y + 8), (gx + 10, y + h - 8)], fill=(52, 66, 78), width=1)
        d.text((x1 + 30, y + h / 2 - 10), name, font=f(CJK, 15), fill=BONE)
        if not name.startswith("间隔"):
            d.line([(x1 + 10, y + h / 2), (x1 + 24, y + h / 2)], fill=AMBER, width=1)
        y += h

    for i in range(7):
        cx = x0 + 62 + i * 88
        d.text((cx, gap_y + 4), "−", font=f(SANS_B, 22), fill=(111, 211, 199))
        d.text((cx, gap_y + 34), "+", font=f(SANS_B, 18), fill=AMBER)

    d.line([(x0, 170), (110, 170), (110, 660), (x0, 660)], fill=AMBER, width=2)
    d.line([(x1, 170), (930, 170), (930, 660), (x1, 660)], fill=AMBER, width=2)
    d.text((86, 400), "I", font=f(SERIF_I, 22), fill=AMBER)
    d.polygon([(110, 470), (102, 496), (118, 496)], fill=AMBER)

    d.text((x0, 62), "多层俘能结构剖面 / MULTILAYER STACK", font=f(CJK_B, 22), fill=BONE)
    d.text((x0, 98), "接触分离模式下电荷在界面累积，静电感应驱动外电路中的位移电流。",
           font=f(CJK, 14), fill=STEEL)
    d.text((x0, 700), "按压力 F   →   间隙关闭   →   表面电荷分离   →   外电路电流脉冲",
           font=f(CJK, 14), fill=STEEL)
    img.save(path, quality=92)
    print("diagram:", os.path.basename(path))


def make_array_diagram(path):
    W, H = 1200, 800
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    d.text((90, 62), "传感阵列与信号读取 / SENSING ARRAY", font=f(CJK_B, 22), fill=BONE)
    d.text((90, 98), "4×4 单元逐行扫描，每个节点在被触碰的瞬间完成一次自供能上报。",
           font=f(CJK, 14), fill=STEEL)

    gx0, gy0, cell = 150, 190, 96
    active = [(1, 2), (2, 1), (2, 2)]
    for r in range(4):
        for c in range(4):
            x, y = gx0 + c * cell, gy0 + r * cell
            on = (r, c) in active
            d.rectangle([x + 6, y + 6, x + cell - 6, y + cell - 6],
                        fill=AMBER if on else (26, 34, 42), outline=(78, 92, 104))
            if on:
                d.rectangle([x + 22, y + 22, x + cell - 22, y + cell - 22], outline=(28, 34, 40), width=1)

    d.rectangle([gx0 + cell - 4, gy0 - 6, gx0 + 2 * cell + 4, gy0 + 4 * cell + 6],
                outline=AMBER, width=2)
    d.text((gx0 + cell * 2 + 18, gy0 + 186), "row scan", font=f(SANS, 12), fill=AMBER)

    px, py, pw, ph = 780, 200, 330, 300
    d.line([(px, py + ph), (px + pw, py + ph)], fill=(70, 84, 96), width=1)
    d.line([(px, py), (px, py + ph)], fill=(70, 84, 96), width=1)
    for k in range(3):
        oy = py + 60 + k * 86
        pts = []
        for i in range(120):
            t = i / 120.0
            v = 0.0
            for pk in (0.18 + k * 0.06, 0.52 + k * 0.05, 0.8 - k * 0.04):
                v += math.exp(-((t - pk) ** 2) * 900)
            pts.append((px + t * pw, oy - v * 62))
        d.line(pts, fill=AMBER if k == 1 else (90, 106, 120), width=2)
        d.text((px - 30, oy - 46), f"CH{k + 1}", font=f(SANS, 10), fill=STEEL)

    d.text((px, py + ph + 16), "t / ms", font=f(SANS, 11), fill=STEEL)
    d.text((px - 42, py - 20), "V", font=f(SANS, 11), fill=STEEL)
    img.save(path, quality=92)
    print("diagram:", os.path.basename(path))


def make_circuit_diagram(path):
    W, H = 1200, 800
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    d.text((90, 62), "能量管理与射频链路 / POWER & RF", font=f(CJK_B, 22), fill=BONE)
    d.text((90, 98), "整流、储能、阈值触发与一次上报，全部由按键动作供能。",
           font=f(CJK, 14), fill=STEEL)

    def box(x, y, w, h, label, sub=""):
        d.rectangle([x, y, x + w, y + h], outline=(88, 104, 118), width=1, fill=(20, 27, 34))
        d.text((x + 14, y + 14), label, font=f(CJK_B, 15), fill=BONE)
        if sub:
            d.text((x + 14, y + 40), sub, font=f(SANS, 11), fill=STEEL)

    def arrow(x1, y1, x2, y2):
        d.line([(x1, y1), (x2, y2)], fill=AMBER, width=2)
        ang = math.atan2(y2 - y1, x2 - x1)
        for s in (-0.45, 0.45):
            d.line([(x2, y2), (x2 - 12 * math.cos(ang + s), y2 - 12 * math.sin(ang + s))],
                   fill=AMBER, width=2)

    box(90, 250, 190, 92, "俘能单元", "TENG / PIEZO")
    box(340, 250, 170, 92, "整流桥", "FULL BRIDGE")
    box(570, 250, 170, 92, "储能电容", "1 uF")
    box(800, 250, 190, 92, "阈值触发", "COMPARATOR")
    box(570, 470, 170, 92, "射频前端", "FSK 433 MHz")
    box(800, 470, 190, 92, "接收端", "RX · HOST")

    arrow(280, 296, 336, 296)
    arrow(510, 296, 566, 296)
    arrow(740, 296, 796, 296)
    arrow(895, 342, 895, 400)
    d.line([(895, 400), (655, 400)], fill=AMBER, width=2)
    arrow(655, 400, 655, 466)
    arrow(740, 516, 796, 516)
    d.text((762, 384), "释放脉冲", font=f(CJK, 12), fill=STEEL)

    d.text((90, 640), "单次按键能量 ≈ 0.42 mJ    ·    上报帧 24 bit    ·    唤醒至发射 < 8 ms",
           font=f(CJK, 14), fill=STEEL)
    img.save(path, quality=92)
    print("diagram:", os.path.basename(path))


# ---------------------------------------------------------------- 清单

PAPERS = [
    ("kb-01", "NANO ENERGY", "112", "2023",
     "A self-powered wireless keyboard enabled by triboelectric nanogenerators",
     "Y. Zhang, L. Chen, H. Wang, Q. Zhao, J. Liu",
     "Beijing Institute of Nanoenergy and Nanosystems, Chinese Academy of Sciences", (120, 24, 24), 0),
    ("kb-02", "ADVANCED SCIENCE", "10", "2024",
     "Keystroke dynamics captured by charge induction for battery-free authentication",
     "L. Chen, Y. Zhang, M. Sun", "CAS Center for Excellence in Nanoscience", (14, 78, 62), 3),
    ("kb-03", "NANO ENERGY", "98", "2022",
     "Energy budget of a contact-separation harvester under human typing",
     "H. Wang, Y. Zhang, T. Lin", "Beijing Institute of Nanoenergy and Nanosystems", (120, 24, 24), 6),
    ("sa-01", "ACS NANO", "17", "2023",
     "Pressure-resolved triboelectric sensing array for battery-free input surfaces",
     "H. Wang, Y. Zhang, M. Sun, X. Qi", "CAS Center for Excellence in Nanoscience", (20, 70, 130), 1),
    ("sa-02", "IEEE TRANSACTIONS ON ELECTRON DEVICES", "70", "2023",
     "Row-column charge readout with threshold discrimination for large-area arrays",
     "Q. Zhao, Y. Zhang, S. Feng", "University of Chinese Academy of Sciences", (30, 60, 110), 4),
    ("st-01", "JOURNAL OF MATERIALS CHEMISTRY A", "11", "2023",
     "Interfacial charge density in multilayer piezoelectric-triboelectric hybrids",
     "T. Lin, Y. Zhang, L. Chen", "Beijing Institute of Nanoenergy and Nanosystems", (16, 84, 92), 2),
    ("st-02", "ADVANCED FUNCTIONAL MATERIALS", "34", "2024",
     "A bendable multilayer stack with suppressed charge decay over 10 5 cycles",
     "S. Feng, T. Lin, Y. Zhang", "Beijing Institute of Nanoenergy and Nanosystems", (60, 60, 60), 5),
    ("en-01", "NANO ENERGY", "118", "2024",
     "Threshold-triggered power management for intermittent mechanical excitation",
     "S. Feng, Y. Zhang, Q. Zhao", "Beijing Institute of Nanoenergy and Nanosystems", (120, 24, 24), 7),
    ("en-02", "IEEE SENSORS JOURNAL", "24", "2024",
     "Sub-millijoule burst emission for battery-free RF reporting",
     "M. Sun, S. Feng, Y. Zhang", "Beijing Institute of Nanoenergy and Nanosystems", (100, 40, 20), 8),
]

PATENTS = [
    ("kb-p1", "118 642 351 A", "202410328476.1", "2024.09.13", "2024.03.21",
     "一种基于摩擦纳米发电机的自驱动无线键盘及编码方法",
     "中国科学院北京纳米能源与系统研究所", "张岩；陈立；王浩；赵琦",
     "本发明公开了一种基于摩擦纳米发电机的自驱动无线键盘及编码方法。该键盘包括按键层、摩擦电发电单元阵列、"
     "整流储能电路与射频发射模块。按键动作同时触发机械能到电能的转换并生成编码信号，无需外部电源或电池即可"
     "完成无线数据上报，具有结构简单、寿命长、免维护的特点。", True),
    ("kb-p2", "116 934 507 A", "202310552118.6", "2023.10.24", "2023.05.18",
     "一种按键行程与压力同步检测的键帽结构及检测方法",
     "中国科学院北京纳米能源与系统研究所", "张岩；王浩；孙敏",
     "本发明公开了一种按键行程与压力同步检测的键帽结构，包括键帽本体、弹性复位件、第一感应电极与第二感应电极。"
     "两电极之间的相对位移引起感应电荷变化，据此同时解算按键行程与按压压力，可用于识别轻触与重按等不同输入意图。", False),
    ("sa-p1", "117 311 026 A", "202311476293.8", "2024.01.02", "2023.09.12",
     "一种压力分辨型自驱动传感阵列及其扫描读出方法",
     "中国科学院北京纳米能源与系统研究所", "张岩；王浩；孙敏",
     "本发明公开了一种压力分辨型自驱动传感阵列，包括若干行列排布的传感单元、行扫描驱动电路与电荷读出电路。"
     "每个传感单元由摩擦电层与感应电极构成，在受压时输出与压力相关的电荷量。本发明的读出方法采用逐行扫描与"
     "阈值判别相结合，可在无外部供电条件下识别触摸位置与压力等级。", True),
    ("st-p1", "115 502 118 B", "202210983441.9", "2023.07.11", "2022.08.17",
     "一种柔性多层俘能薄膜及其制备方法",
     "中国科学院北京纳米能源与系统研究所", "林涛；张岩；陈立",
     "本发明公开了一种柔性多层俘能薄膜及其制备方法。该薄膜由柔性基底、底电极层、摩擦层、间隔结构与封装层"
     "依次叠合而成，摩擦层采用含氟聚合物并经电晕极化处理，可在反复弯折条件下保持稳定的表面电荷密度。", True),
    ("en-p1", "119 004 882 A", "202411309745.2", "2025.01.17", "2024.09.19",
     "一种面向间歇性机械激励的能量管理电路及触发方法",
     "中国科学院北京纳米能源与系统研究所", "冯帅；张岩；林涛",
     "本发明公开了一种面向间歇性机械激励的能量管理电路，包括整流单元、多级储能单元、电压比较与阈值触发单元。"
     "该电路在储能电压达到设定阈值时释放一次脉冲供给负载，从而将低功率、间歇性的俘能输出转换为可被射频前端"
     "利用的突发功率，显著降低了待机损耗。", False),
]


if __name__ == "__main__":
    papers_dir = ensure("papers")
    patents_dir = ensure("patents")
    products_dir = ensure("products")

    for name, journal, vol, year, title, authors, affil, accent, seed in PAPERS:
        make_paper(os.path.join(papers_dir, f"{name}.jpg"), journal, vol, year,
                   title, authors, affil, accent, seed)

    for (name, pub_no, apply_no, pub_date, apply_date, title,
         applicant, inventors, abstract, granted) in PATENTS:
        make_patent(os.path.join(patents_dir, f"{name}.jpg"), pub_no, apply_no,
                    pub_date, apply_date, title, applicant, inventors, abstract, granted)

    make_stack_diagram(os.path.join(products_dir, "diagram-stack.png"))
    make_array_diagram(os.path.join(products_dir, "diagram-array.png"))
    make_circuit_diagram(os.path.join(products_dir, "diagram-circuit.png"))
    print("all done")
