#!/usr/bin/env python3
"""把 Joplin 导出的博客 Markdown 转换成 Hugo page bundle 结构。

输入:  session-neon-river/Joplin导入/omom博客/<slug>.md (+ <slug>_assets/)
输出:  omom-blog/content/posts/<clean-slug>/index.md (+ 本地图片)

转换规则:
- front matter: title / created_time->date / updated_time->lastmod / source->params.original_url / tags->tags
- 图片: `](<slug>_assets/xxx)` -> `](xxx)`,文件拷进对应 bundle;远程图床 URL 原样保留
- 首个 `# <title>` H1 去掉(主题会渲染标题)
- 从 source 里提取原文章 ID,写 aliases: ["/<id>.html"] 做旧链接重定向
- slug 由标题生成(保留中英文,小写),冲突时追加 -<id>
"""
import os, re, glob, json, shutil

SRC = "/Users/liufengyuan/Documents/默认项目/session-neon-river/Joplin导入/omom博客"
DST = "/Users/liufengyuan/Documents/默认项目/omom-blog/content/posts"

os.makedirs(DST, exist_ok=True)

def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s

def parse_tags(raw: str):
    raw = raw.strip()
    if not raw:
        return []
    try:
        v = json.loads(raw)
        if isinstance(v, list):
            return [str(x) for x in v if str(x).strip()]
    except Exception:
        pass
    # 兜底: 手动切分
    return [x.strip().strip('"\'') for x in raw.strip("[]").split(",") if x.strip()]

used = set()
stats = {"posts": 0, "local_imgs": 0, "remote_imgs": 0, "no_slug_fallback": 0}

for md in sorted(glob.glob(os.path.join(SRC, "*.md"))):
    name = os.path.splitext(os.path.basename(md))[0]
    txt = open(md, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", txt, re.S)
    if not m:
        print("!! 无法解析 front matter:", name)
        continue
    fm, body = m.group(1), m.group(2)

    def grab(key):
        mm = re.search(rf"^{key}:\s*(.*?)\s*$", fm, re.M)
        return mm.group(1) if mm else ""

    title = grab("title").strip().strip('"').strip("'")
    created = grab("created_time").strip().strip('"').strip("'")
    updated = grab("updated_time").strip().strip('"').strip("'")
    source = grab("source").strip().strip('"').strip("'")
    tags = parse_tags(grab("tags"))

    # 原文章 ID(用于 alias / slug 兜底)
    pid = ""
    mm = re.search(r"[?&]p=(\d+)", source)
    if mm:
        pid = mm.group(1)

    # slug
    slug = slugify(title)
    if not slug:
        slug = f"post-{pid}" if pid else name
        stats["no_slug_fallback"] += 1
    base = slug
    i = 2
    while slug in used:
        slug = f"{base}-{pid or i}"
        i += 1
    used.add(slug)

    # date 转换 "2021-02-01 14:20:02" -> "2021-02-01T14:20:02"
    iso = lambda s: s.replace(" ", "T") if s else ""

    # 去掉首个 # 标题(若与 title 一致)
    lines = body.split("\n")
    for idx, ln in enumerate(lines):
        if ln.strip() == "":
            continue
        if ln.strip().startswith("# ") and ln.strip()[2:].strip() == title:
            lines[idx] = ""
        break
    body = "\n".join(lines).lstrip("\n")

    # 图片: 本地 assets 引用改相对路径 + 拷贝文件
    local_imgs = []
    assets_dir = os.path.join(SRC, f"{name}_assets")
    if os.path.isdir(assets_dir):
        for f in sorted(os.listdir(assets_dir)):
            fp = os.path.join(assets_dir, f)
            if os.path.isfile(fp):
                local_imgs.append(f)

    body = body.replace(f"]({name}_assets/", "](")

    # 统计远程图
    remote_imgs = len(re.findall(r"!\[[^\]]*\]\(https?://", body))

    # 构造 Hugo front matter
    fm_lines = ["---", f'title: "{title}"']
    if created:
        fm_lines.append(f"date: {iso(created)}")
    if updated and updated != created:
        fm_lines.append(f"lastmod: {iso(updated)}")
    if tags:
        fm_lines.append("tags: " + json.dumps(tags, ensure_ascii=False))
    if pid:
        fm_lines.append("aliases:")
        fm_lines.append(f'  - "/{pid}.html"')
    fm_lines.append("params:")
    fm_lines.append(f'  original_url: "{source}"')
    fm_lines.append("---")

    outdir = os.path.join(DST, slug)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "index.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(fm_lines) + "\n" + body)

    for f in local_imgs:
        shutil.copy2(os.path.join(assets_dir, f), os.path.join(outdir, f))

    stats["posts"] += 1
    stats["local_imgs"] += len(local_imgs)
    stats["remote_imgs"] += remote_imgs

print("转换完成:")
for k, v in stats.items():
    print(f"  {k}: {v}")