#!/usr/bin/env python3
"""
一次性整理文章排版(heading 层级 / 标题尾冒号)。
规则(仅作用于代码块之外):
1. 每篇文章正文的最浅一级标题统一规整到 H2(文章标题独占 H1):
   - 若文章用了 H1(最浅=1),整体降一级(# -> ## -> ### ...);
   - 若最浅已是 H2,保持不变;
   - 若最浅是 H3+,整体升到 H2(### -> ##)。
   这样正文分段全部以 H2 开头、H3 衬次级,且 H2/H3 正好落入
   Hugo 目录范围(startLevel:2/endLevel:3),目录自动可点。
2. 去掉标题末尾的冒号(半角 ':' / 全角 '：')。
只改 markdown 标题的 '#' 标记与尾冒号,不动正文文字 / 代码块 / 图片 / front matter。
"""
import re
import glob

COLON = re.compile(r"[：:]\s*$")
HEAD = re.compile(r"^(\s*)(#{1,6})([ \t]+)(.*)$")


def min_heading_level(body):
    lvl = None
    in_code = False
    fence = None
    for line in body.split("\n"):
        s = line.strip()
        if not in_code and (s.startswith("```") or s.startswith("~~~")):
            in_code = True
            fence = s[:3]
            continue
        if in_code:
            if s.startswith(fence):
                in_code = False
                fence = None
            continue
        m = HEAD.match(line)
        if m and m.group(4).strip():
            l = len(m.group(2))
            lvl = l if lvl is None else min(lvl, l)
    return lvl


def transform_body(body, shift):
    out = []
    in_code = False
    fence = None
    for line in body.split("\n"):
        s = line.strip()
        if not in_code and (s.startswith("```") or s.startswith("~~~")):
            out.append(line)
            in_code = True
            fence = s[:3]
            continue
        if in_code:
            out.append(line)
            if s.startswith(fence):
                in_code = False
                fence = None
            continue

        m = HEAD.match(line)
        if m and m.group(4).strip():
            indent, hashes, _, content = m.group(1), m.group(2), m.group(3), m.group(4)
            clean = COLON.sub("", content.rstrip())
            n = min(6, max(1, len(hashes) + shift))
            out.append(f"{indent}{'#' * n} {clean}")
            continue
        out.append(line)
    return "\n".join(out)


def main():
    files = sorted(glob.glob("content/posts/*/index.md"))
    changed = 0
    for f in files:
        text = open(f, encoding="utf-8").read()
        m = re.match(r"^---\s*\n.*?\n---\s*\n", text, re.S)
        if not m:
            continue
        body = text[m.end():]
        ml = min_heading_level(body)
        if ml is None:
            continue  # 无标题,不动
        shift = 2 - ml
        if shift == 0:
            # 层级已正确,但仍需处理尾冒号
            new_body = transform_body(body, 0)
        else:
            new_body = transform_body(body, shift)
        if new_body != body:
            open(f, "w", encoding="utf-8").write(text[:m.end()] + new_body)
            changed += 1
    print(f"共 {len(files)} 篇,修改 {changed} 篇")


if __name__ == "__main__":
    main()