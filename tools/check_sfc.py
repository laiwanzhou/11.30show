#!/usr/bin/env python3
"""轻量 SFC 校验：块完整性 + 模板标签闭合 + 常见错误。不依赖 vue 编译器。"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}

TAG_RE = re.compile(r"<(/?)([a-zA-Z][\w-]*)([^>]*?)(/?)>", re.S)
problems = []


def check_template(path, tpl):
    stack = []
    # 去掉注释与 mustache 里的内容，避免误判
    tpl = re.sub(r"<!--.*?-->", "", tpl, flags=re.S)
    tpl = re.sub(r"\{\{.*?\}\}", "", tpl, flags=re.S)
    for m in TAG_RE.finditer(tpl):
        closing, name, attrs, selfclose = m.groups()
        low = name.lower()
        if low in VOID or selfclose:
            continue
        if closing:
            if not stack:
                problems.append(f"{path}: </{name}> 多余")
            elif stack[-1][0] != low:
                problems.append(f"{path}: </{name}> 与 <{stack[-1][0]}> 不匹配")
                stack.pop()
            else:
                stack.pop()
        else:
            stack.append((low, name))
    for low, name in stack:
        problems.append(f"{path}: <{name}> 未闭合")


def check_sfc(path):
    src = open(path, encoding="utf-8").read()
    has_tpl = "<template>" in src
    has_script = "<script" in src
    if not (has_tpl or has_script):
        problems.append(f"{path}: 缺少 template/script")

    if has_tpl:
        start = src.index("<template>") + len("<template>")
        # 找最外层 </template>：从末尾往回数
        end = src.rindex("</template>")
        check_template(path, src[start:end])

    # <script setup> 与 defineProps/defineEmits 是否配对使用
    if "defineEmits" in src and "const emit" not in src:
        problems.append(f"{path}: defineEmits 未赋值给 emit")

    # defineProps 解构赋值到 props 变量
    if "defineProps" in src and "const props" not in src and "defineProps({" in src:
        # 允许 <script setup> 中用 props.xxx；若使用了 props. 则需赋值
        if "props." in src:
            problems.append(f"{path}: 使用 props. 但 defineProps 未赋值")

    # 检查 emits 声明的对象形式
    return src


def check_js(path):
    src = open(path, encoding="utf-8").read()
    # 简单括号平衡（忽略字符串内的，够用）
    cleaned = re.sub(r"//[^\n]*", "", src)
    cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.S)
    cleaned = re.sub(r"'(?:\\.|[^'\\])*'", "''", cleaned)
    cleaned = re.sub(r'"(?:\\.|[^"\\])*"', '""', cleaned)
    cleaned = re.sub(r"`(?:\\.|[^`\\])*`", "``", cleaned, flags=re.S)
    for open_c, close_c in [("{", "}"), ("(", ")"), ("[", "]")]:
        if cleaned.count(open_c) != cleaned.count(close_c):
            problems.append(
                f"{path}: {open_c}{close_c} 不平衡 "
                f"({cleaned.count(open_c)} vs {cleaned.count(close_c)})"
            )


files = []
for dirpath, _, names in os.walk(ROOT):
    for n in names:
        files.append(os.path.join(dirpath, n))

for f in sorted(files):
    if f.endswith(".vue"):
        check_sfc(f)
        # 同时校验 script 块
        src = open(f, encoding="utf-8").read()
        m = re.search(r"<script[^>]*>(.*?)</script>", src, re.S)
        if m:
            cleaned = re.sub(r"//[^\n]*", "", m.group(1))
            cleaned = re.sub(r"'(?:\\.|[^'\\])*'", "''", cleaned)
            cleaned = re.sub(r'"(?:\\.|[^"\\])*"', '""', cleaned)
            cleaned = re.sub(r"`(?:\\.|[^`\\])*`", "``", cleaned, flags=re.S)
            for o, c in [("{", "}"), ("(", ")"), ("[", "]")]:
                if cleaned.count(o) != cleaned.count(c):
                    problems.append(f"{f}: script {o}{c} 不平衡")
    elif f.endswith(".js"):
        check_js(f)

if problems:
    print("发现问题：")
    for p in problems:
        print("  -", p)
    sys.exit(1)

print(f"校验通过：{len(files)} 个文件，未发现标签或括号问题")
