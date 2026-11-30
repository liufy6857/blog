#!/usr/bin/env python3
"""把文章里失效的 tu.virtualvmw.com 图床图片本地化。

旧 URL:  https://tu.virtualvmw.com:9054/images/YYYY/MM/DD/<file>
映射到:  /Volumes/web/Chevereto/images/YYYY/MM/DD/<file>  (NAS 图床图片)
输出:    static/tu/YYYY/MM/DD/<file>
重写为:  /tu/YYYY/MM/DD/<file>  (相对站点根)

第三方外链(blogs.vmware.com / github / stack.imgur 等)原样保留。
"""
import re, os, glob, urllib.parse, shutil

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"
POSTS = sorted(glob.glob(f"{SITE}/content/posts/*/index.md"))
NAS = "/Volumes/web/Chevereto/images"
OUT = os.path.join(SITE, "static", "tu")

pat = re.compile(r"https?://[^\s()]+?/images/(\d{4})/(\d{2})/(\d{2})/([^\s()]+)")

mapping = {}   # url -> new href
missing = []
copied = []

for p in POSTS:
    txt = open(p, encoding="utf-8").read()
    for m in pat.finditer(txt):
        url = m.group(0)
        if url in mapping:
            continue
        y, mo, d, rest = m.group(1), m.group(2), m.group(3), m.group(4)
        decoded = urllib.parse.unquote(rest)
        src = os.path.join(NAS, y, mo, d, decoded)
        rel = os.path.join(y, mo, d, decoded)
        dst = os.path.join(OUT, rel)
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst):
                shutil.copy2(src, dst)
            href = "/tu/" + urllib.parse.quote(rel, safe="/")
            mapping[url] = href
            copied.append(dst)
        else:
            missing.append(url)

# 重写
for p in POSTS:
    txt = open(p, encoding="utf-8").read()
    for url, href in mapping.items():
        txt = txt.replace(url, href)
    open(p, "w", encoding="utf-8").write(txt)

total_bytes = sum(os.path.getsize(f) for f in copied)
print(f"图床图已本地化: {len(mapping)} 个 URL ({len(set(copied))} 个文件, {total_bytes/1024/1024:.1f} MB)")
print(f"缺失(源文件找不到): {len(missing)}")
for u in missing:
    print("  MISS:", u)