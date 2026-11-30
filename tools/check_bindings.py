#!/usr/bin/env python3
"""
校验 Vue 模板里引用的顶层标识符在 script 中确实存在。
这是无浏览器环境下最接近「跑起来会不会报 undefined」的检查。
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")

problems = []


def top_level_names(script: str) -> set:
    names = set()
    # const / let / var 声明（含解构）
    for m in re.finditer(r"^(?:const|let|var)\s+([A-Za-z_$][\w$]*)", script, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"^(?:const|let|var)\s*\{([^}]*)\}", script, re.M):
        for part in m.group(1).split(","):
            part = part.strip()
            if not part:
                continue
            alias = part.split(":")[-1].strip()
            names.add(alias)
    for m in re.finditer(r"^(?:const|let|var)\s*\[([^\]]*)\]", script, re.M):
        for part in m.group(1).split(","):
            if part.strip():
                names.add(part.strip())
    # function 声明
    for m in re.finditer(r"^function\s+([A-Za-z_$][\w$]*)", script, re.M):
        names.add(m.group(1))
    # import 进来的
    for m in re.finditer(r"^import\s+(?:\{([^}]*)\}|([A-Za-z_$][\w$]*))", script, re.M):
        if m.group(1):
            for part in m.group(1).split(","):
                part = part.strip()
                if not part:
                    continue
                names.add(part.split(" as ")[-1].strip())
        if m.group(2):
            names.add(m.group(2))
    # defineProps / defineEmits 赋值
    for m in re.finditer(r"^(?:const|let)\s+([A-Za-z_$][\w$]*)\s*=\s*define(?:Props|Emits)", script, re.M):
        names.add(m.group(1))

    # defineProps({ a: ..., b: ... }) —— 属性名在模板里可直接使用
    for m in re.finditer(r"defineProps\(\s*\{(.*?)\}\s*\)", script, re.S):
        body = m.group(1)
        for km in re.finditer(r"^\s*([A-Za-z_$][\w$]*)\s*:", body, re.M):
            names.add(km.group(1))
        # defineProps({ a, b }) 简写
        for km in re.finditer(r"^\s*([A-Za-z_$][\w$]*)\s*,?\s*$", body, re.M):
            names.add(km.group(1))

    return names


JS_KEYWORDS = {
    "true", "false", "null", "undefined", "this", "new", "typeof", "return",
    "if", "else", "in", "of", "instanceof", "void", "delete", "await", "async",
    "length", "String", "Number", "Boolean", "Array", "Object", "Math", "JSON",
    "Date", "console", "window", "document", "parseInt", "parseFloat", "isNaN",
    "$", "$event", "$refs", "$emit", "$attrs", "$slots", "event", "key",
}


def check(path):
    src = open(path, encoding="utf-8").read()
    m = re.search(r"<script[^>]*>(.*?)</script>", src, re.S)
    t = re.search(r"<template>(.*?)</template>", src, re.S)
    if not m or not t:
        return
    script, tpl = m.group(1), t.group(1)

    defined = top_level_names(script)

    # 模板中所有 mustache 表达式与指令表达式
    exprs = []
    exprs += re.findall(r"\{\{(.*?)\}\}", tpl, re.S)
    exprs += re.findall(r'(?:v-if|v-else-if|v-for|v-show|v-html|v-text)\s*=\s*"([^"]*)"', tpl)
    exprs += re.findall(r'(?::|v-bind:)[\w.-]+\s*=\s*"([^"]*)"', tpl)
    exprs += re.findall(r'(?:@|v-on:)[\w.-]+\s*=\s*"([^"]*)"', tpl)

    for e in exprs:
        # 模板字符串：${ expr } 保留 expr，去掉定界符
        e = re.sub(r"\$\{([^}]*)\}", r" (\1) ", e)
        # 去掉字符串字面量
        e_clean = re.sub(r"'[^']*'", " ", e)
        e_clean = re.sub(r'"[^"]*"', " ", e_clean)
        # 去掉属性访问的右侧 .foo
        e_clean = re.sub(r"\.\s*[A-Za-z_$][\w$]*", " ", e_clean)
        # 去掉对象字面量的键  key:
        e_clean = re.sub(r"[A-Za-z_$][\w$]*\s*:", " ", e_clean)

        for ident in re.findall(r"[A-Za-z_$][\w$]*", e_clean):
            if ident in defined or ident in JS_KEYWORDS:
                continue
            # v-for 的局部变量与插槽
            if re.search(rf"v-for=\"\(?\s*\(?\s*[^\"=]*\b{ident}\b\s*\)?\s*(?:,|\s+in|\s+of)", tpl):
                continue
            problems.append(f"{os.path.basename(path)}: 模板引用 {ident}（script 中未定义）")


for dirpath, _, names in os.walk(ROOT):
    for n in names:
        if n.endswith(".vue"):
            check(os.path.join(dirpath, n))

if problems:
    seen = set()
    for p in problems:
        if p in seen:
            continue
        seen.add(p)
        print(" ✗", p)
    sys.exit(1)
print("绑定检查通过")
