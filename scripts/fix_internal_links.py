#!/usr/bin/env python3
"""修博客正文里的站内链接:
A. 文章内链 https://<bloghost>/<ID>.html 或 /?p=<ID>  ->  /<ID>.html(命中 alias)
B. wp-content/uploads 附件(PDF 等)本地化到 static/wp-uploads/ 并重写
"""
import re, os, glob, urllib.parse, shutil

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"
POSTS = sorted(glob.glob(f"{SITE}/content/posts/*/index.md"))
UP = "/Volumes/web/WordPress/wp-content/uploads"
OUT = os.path.join(SITE, "static", "wp-uploads")

# --- 收集附件映射 ---
att_pat = re.compile(r"https?://[^\s()]+?/wp-content/uploads/([^\s()]+)")
att_map = {}      # url -> href
att_missing = []
for p in POSTS:
    txt = open(p, encoding="utf-8").read()
    for m in att_pat.finditer(txt):
        url = m.group(0)
        rel = urllib.parse.unquote(m.group(1))
        if url in att_map:
            continue
        src = os.path.join(UP, rel)
        dst = os.path.join(OUT, rel)
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst):
                shutil.copy2(src, dst)
            att_map[url] = "/wp-uploads/" + urllib.parse.quote(rel, safe="/")
        else:
            att_missing.append(url)

# --- 重写: 附件 + 文章内链 ---
art_repl = 0
att_repl = 0
for p in POSTS:
    txt = open(p, encoding="utf-8").read()
    # A. 文章内链
    txt2, n = re.subn(r"https?://blog\.virtualvmw\.com(:\d+)?/(\d+)\.html", r"/\1.html", txt)
    art_repl += n; txt = txt2
    txt2, n = re.subn(r"https?://omom\.cc(:\d+)?/(\d+)\.html", r"/\1.html", txt)
    art_repl += n; txt = txt2
    txt2, n = re.subn(r"https?://(?:blog\.virtualvmw\.com|omom\.cc)(:\d+)?/\?p=(\d+)", r"/\2.html", txt)
    art_repl += n; txt = txt2
    # B. 附件
    for url, href in att_map.items():
        n = txt.count(url)
        txt = txt.replace(url, href)
        att_repl += n
    open(p, "w", encoding="utf-8").write(txt)

print(f"文章内链重写: {art_repl} 处")
print(f"附件本地化: {len(att_map)} 个 (重写 {att_repl} 处)")
print(f"附件缺失(源不存在): {len(att_missing)}")
for u in att_missing:
    print("  MISS:", u)