#!/usr/bin/env python3
"""收尾清理:
1. [video ... mp4="URL"][/video] 短代码 -> HTML5 <video>,MP4 本地化到 static/wp-uploads
2. 旧版 /index.php/YYYY/MM/DD/slug/ 内链 -> 新站 slug 相对路径
"""
import re, os, glob, urllib.parse, shutil

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"
UP = "/Volumes/web/WordPress/wp-content/uploads"
OUT = os.path.join(SITE, "static", "wp-uploads")

vidpat = re.compile(r'\[video([^\]]*?)mp4="(https?://[^"]+)"\s*\]\s*\[/video\]')
vidn = 0
missing = []

for p in glob.glob(os.path.join(SITE, "content/posts/*/index.md")):
    txt = open(p, encoding="utf-8").read()

    def vrepl(m):
        global vidn
        attrs, url = m.group(1), m.group(2)
        w = re.search(r'width="(\d+)"', attrs)
        h = re.search(r'height="(\d+)"', attrs)
        width = f'width="{w.group(1)}"' if w else ''
        height = f'height="{h.group(1)}"' if h else ''
        relm = re.search(r'/wp-content/uploads/(.+)$', url)
        if relm:
            decoded = urllib.parse.unquote(relm.group(1))
            src = os.path.join(UP, decoded)
            if os.path.isfile(src):
                dst = os.path.join(OUT, decoded)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if not os.path.exists(dst):
                    shutil.copy2(src, dst)
                url = "/wp-uploads/" + urllib.parse.quote(decoded, safe="/")
            else:
                missing.append(url)
        return f'<video controls {width} {height}><source src="{url}" type="video/mp4"></video>'

    txt, n = vidpat.subn(vrepl, txt)

    # index.php 内链
    txt2, m2 = re.subn(r'\]\(https?://blog\.virtualvmw\.com[^)]*index\.php[^)]*\)',
                       '](/vcenter-server-appliance-6-0-的-vmdk-列表-大小-挂载点和用途/)', txt)
    if n or m2:
        open(p, "w", encoding="utf-8").write(txt2)
        vidn += n

print(f"视频转换: {vidn} 处")
print(f"index.php 内链改写: {sum(1 for p in glob.glob(os.path.join(SITE,'content/posts/*/index.md')) if '/vcenter-server-appliance' in open(p,encoding='utf-8').read())} 处生效")
if missing:
    print("视频源缺失:", missing)