#!/usr/bin/env python3
"""
静态样式检查（无浏览器环境下的替代方案）。

抓三类真实问题：
1. 使用了但没定义的 CSS 变量；
2. 模板里出现、样式里没有对应的 class（多为拼写错）；
3. 同一个组件内重复定义的 class。
"""
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")

problems = []
warnings = []


def read(p):
    return open(p, encoding="utf-8").read()


# ---------------------------------------------------------------- 收集变量
defined_vars = set()
used_vars = defaultdict(list)

for dirpath, _, names in os.walk(ROOT):
    for n in names:
        if not n.endswith((".css", ".vue")):
            continue
        p = os.path.join(dirpath, n)
        s = read(p)
        for m in re.finditer(r"(--[\w-]+)\s*:", s):
            defined_vars.add(m.group(1))
        for m in re.finditer(r"var\(\s*(--[\w-]+)", s):
            used_vars[m.group(1)].append(os.path.basename(p))

for v, files in used_vars.items():
    if v not in defined_vars:
        problems.append(f"未定义的 CSS 变量 {v} ← {sorted(set(files))}")

# ---------------------------------------------------------------- 每个文件单独看
for dirpath, _, names in os.walk(ROOT):
    for n in names:
        if not n.endswith((".vue", ".css")):
            continue
        p = os.path.join(dirpath, n)
        s = read(p)
        base = os.path.basename(p)

        # 取 style 块（.vue）或全部（.css）
        if n.endswith(".vue"):
            m = re.search(r"<style[^>]*>(.*?)</style>", s, re.S)
            style = m.group(1) if m else ""
            tpl_m = re.search(r"<template>(.*?)</template>", s, re.S)
            tpl = tpl_m.group(1) if tpl_m else ""
        else:
            style = s
            tpl = ""

        # 样式里定义的类名
        styled = set()
        for m in re.finditer(r"\.([a-zA-Z][\w-]*)", style):
            styled.add(m.group(1))

        # 重复定义（同一选择器块出现多次，仅提示）
        seen = defaultdict(int)
        for m in re.finditer(r"^\.([\w-]+)\s*\{", style, re.M):
            seen[m.group(1)] += 1
        for cls, cnt in seen.items():
            if cnt > 1:
                warnings.append(f"{base}: .{cls} 顶层定义 {cnt} 次")

        # 模板里用到的 class
        if tpl:
            used = set()
            # 先剥掉所有 :class / v-* / @ / : 绑定属性，只留静态 class="..."
            stripped = re.sub(r'(?:[:@v][\w.-]*)\s*=\s*"[^"]*"', " ", tpl)
            stripped = re.sub(r"(?:[:@v][\w.-]*)\s*=\s*'[^']*'", " ", stripped)

            for m in re.finditer(r'class\s*=\s*"([^"]*)"', stripped):
                for tok in m.group(1).split():
                    used.add(tok)
            for m in re.finditer(r"class\s*=\s*'([^']*)'", stripped):
                for tok in m.group(1).split():
                    used.add(tok)

            globals_ok = {"sr-only", "tabular", "shell", "grid-field", "is-in",
                          "is-active", "is-on", "is-open", "is-quiet", "is-flip",
                          "is-zoom", "is-granted", "is-turning", "is-struck",
                          "is-ready", "is-scrolled", "is-locked"}
            for cls in sorted(used):
                if cls in styled or cls in globals_ok:
                    continue
                warnings.append(f"{base}: 模板用到 .{cls}，本文件样式未定义")

# ---------------------------------------------------------------- 全局类存在性
base_css = read(os.path.join(ROOT, "styles", "base.css")) + read(
    os.path.join(ROOT, "styles", "tokens.css")
)

if problems:
    print("错误：")
    for p in problems:
        print("  ✗", p)

if warnings:
    print("提示：")
    for w in warnings:
        print("  ·", w)

if not problems and not warnings:
    print("未发现问题")

sys.exit(1 if problems else 0)
