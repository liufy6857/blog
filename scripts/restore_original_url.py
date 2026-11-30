#!/usr/bin/env python3
"""把被误改的 original_url 从 Joplin 源文件的 source 字段还原。

fix_internal_links.py 的 ?p= 正则误伤了 front matter 的 original_url,
把 'https://omom.cc:4433/?p=NNN' 改成了 '/NNN.html'。此脚本按 alias 里的 post ID
回查 Joplin 源文件里的原始 source URL 并还原。
"""
import re, os, glob

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"
JP = "/Users/liufengyuan/Documents/默认项目/session-neon-river/Joplin导入/omom博客"

# 1) pid -> 原始 source URL(来自 Joplin 源)
pid2src = {}
for jf in glob.glob(os.path.join(JP, "*.md")):
    txt = open(jf, encoding="utf-8").read()
    m = re.search(r'^source:\s*"?([^"]+)"?\s*$', txt, re.M)
    if not m:
        continue
    src = m.group(1).strip().strip('"').strip("'")
    mm = re.search(r'[?&]p=(\d+)', src)
    if mm:
        pid2src[mm.group(1)] = src

restored = 0
for p in glob.glob(os.path.join(SITE, "content/posts/*/index.md")):
    txt = open(p, encoding="utf-8").read()
    m = re.search(r'aliases:\s*\n\s*-\s*"/(\d+)\.html"', txt)
    if not m:
        continue
    pid = m.group(1)
    if pid in pid2src:
        src = pid2src[pid]
        new = re.sub(r'^(\s*original_url:\s*)"?[^"]*"?\s*$',
                     lambda mm: f'{mm.group(1)}"{src}"', txt, count=1, flags=re.M)
        if new != txt:
            open(p, "w", encoding="utf-8").write(new)
            restored += 1

print(f"original_url 已还原: {restored} 篇")
print(f"pid 映射总数: {len(pid2src)}")