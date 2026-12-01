#!/usr/bin/env python3
"""修复子路径部署 bug:站点挂在 /blog/ 子路径下,而正文里站内根相对路径
(/images/ /icons/ /attachments/ /posts/) 在 Hugo 渲染时不会被加上 /blog/ 前缀,
导致这些资源在线上请求到 page.omom.cc/images/... 等根路径而 404(实测确认)。

这里给正文里的这 4 类站内路径补上 /blog/ 前缀。
只处理正文:front matter 里的 aliases(/posts/<旧slug>/) 由 Hugo 自己按 baseURL
放置到 /blog/posts/,不可加前缀,否则会变 /blog/blog/posts/。

前置字符只限定 ( 或 " :匹配 Markdown 的 ]( 、!( 和 HTML 的 src=" ,
自然避开 /blog/xxx/ 里的第二段(其前面是字母,不会重复加前缀)。
"""
import re, glob, os

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"
PAT = re.compile(r'(?<=[("])/(images|icons|attachments|posts)/')

total = 0
per = {}
files_changed = 0
for p in glob.glob(os.path.join(SITE, "content/posts/*/index.md")):
    txt = open(p, encoding="utf-8").read()
    parts = txt.split("---", 2)
    if len(parts) != 3:
        print("跳过(无标准 front matter):", os.path.basename(os.path.dirname(p)))
        continue
    head, fm, body = parts
    n = len(list(PAT.finditer(body)))
    if not n:
        continue
    body_new = PAT.sub(r"/blog/\1/", body)
    open(p, "w", encoding="utf-8").write(head + "---" + fm + "---" + body_new)
    total += n
    files_changed += 1
    for k in re.findall(r'/(images|icons|attachments|posts)/', body):
        per[k] = per.get(k, 0) + 1

print(f"总替换: {total} 处,涉及 {files_changed} 篇")
for k in sorted(per):
    print(f"  /{k}/ -> /blog/{k}/ : {per[k]} 处")