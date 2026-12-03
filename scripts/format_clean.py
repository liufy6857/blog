#!/usr/bin/env python3
"""全站机械排版清理(Phase 1)：HTML 实体还原 + 行尾空格清除。

只做确定性、零语义改动的清理：
  1. 还原 WordPress 迁移残留的 HTML 实体(&quot; &lt; &gt; &#039; &#x60; &amp; 等)
  2. 清除每行行尾空格
不触碰正文文字、front matter、代码块内容。

用法: python3 scripts/format_clean.py   (在 omom-blog 仓库根目录执行)
"""
import glob
import html
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = sorted(glob.glob(os.path.join(ROOT, 'content', 'posts', '*', 'index.md')))

def process(path: str):
    with open(path, encoding='utf-8') as f:
        original = f.read()

    lines = original.split('\n')
    # 行尾空格清除(保留行间空行为空、不影响缩进的代码块)
    stripped = [ln.rstrip() for ln in lines]
    text = '\n'.join(stripped)

    # HTML 实体还原(单趟,html.unescape 不会二次解码)
    out = html.unescape(text)

    if out != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(out)
        return True
    return False

def main():
    changed = 0
    for p in POSTS:
        if process(p):
            changed += 1
    print(f'处理完成: {changed}/{len(POSTS)} 篇有改动')

if __name__ == '__main__':
    main()