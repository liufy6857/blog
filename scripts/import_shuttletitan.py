#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入 shuttletitan.com 的 NSX-T Installation Series (25 篇) 与 vSphere 文章 (8 篇)。

缓存与译文位于 /tmp/shuttle：
  en/<stem>.md, zh/<stem>.md, en/<stem>.images.json, raw/<stem>/img_###.png, meta.json
用法:
  python3 scripts/import_shuttletitan.py --render-only   # 只生成 Markdown 到 /tmp/shuttle_render
  python3 scripts/import_shuttletitan.py                 # 转 WebP、写入 content/posts/
"""
import concurrent.futures, json, os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
SH = Path("/tmp/shuttle")
CWEBP = "/opt/homebrew/bin/cwebp"


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def clean_md(s):
    # 源站图片包裹在指向原图的链接中：[!\[图片\](img_001.webp)](https://...)
    s = re.sub(r"\[!\\\[([^\]]*)\\\]\((img_\d+\.webp)\)\]\([^)]+\)", r"![\1](\2)", s)
    # 个别被翻译/转义污染的图片语法
    s = re.sub(r"!\\\[([^\]]*)\\\]\((img_\d+\.webp)\)", r"![\1](\2)", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip() + "\n"


def convert(src, dst):
    if dst.exists() and dst.stat().st_size > 0:
        return None
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(".tmp.webp")
    r = subprocess.run([CWEBP, "-q", "82", "-mt", "-quiet", str(src), "-o", str(tmp)], capture_output=True)
    if r.returncode != 0 or not tmp.exists() or tmp.stat().st_size == 0:
        return f"{src}: {r.stderr.decode(errors='replace')[:200]}"
    tmp.replace(dst)
    return None


def main():
    render_only = "--render-only" in sys.argv
    out_root = Path("/tmp/shuttle_render") if render_only else POSTS
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    meta = json.loads((SH / "meta.json").read_text(encoding="utf-8"))
    jobs = []
    for m in meta:
        stem, slug = m["stem"], m["slug"]
        md = clean_md((SH / "zh" / f"{stem}.md").read_text(encoding="utf-8"))
        # 确保所有图片引用均指向本地 img_xxx.webp
        refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md)
        bad = [r for r in refs if not re.fullmatch(r"img_\d{3}\.webp", r)]
        if bad:
            raise RuntimeError(f"non-local image refs in {stem}: {bad[:3]}")
        expected = [name for _, name in json.loads((SH / "en" / f"{stem}.images.json").read_text())["url"]]
        missing = [n for n in expected if n not in refs]
        extra = [n for n in refs if n not in expected]
        if missing or extra:
            raise RuntimeError(f"image refs mismatch {stem}: missing={missing} extra={extra}")

        fm = [
            "---",
            f"title: {yaml_str(m['title'])}",
            f"date: {m['date']}",
            f"lastmod: {m['lastmod']}",
            "categories:",
            f'  - "{m["category"]}"',
            "tags: [" + ", ".join(yaml_str(t) for t in m["tags"]) + "]",
        ]
        if m.get("series"):
            fm += [f"series: [{yaml_str(m['series'])}]", f"series_order: {m['series_order']}"]
        fm += ["---", "", md]
        d = out_root / slug
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.md").write_text("\n".join(fm), encoding="utf-8")
        if not render_only:
            for name in expected:
                src = SH / "raw" / stem / name.replace(".webp", ".png")
                if not src.exists():
                    raise RuntimeError(f"missing raw image {src}")
                jobs.append((src, d / name))
        print(f"{m['category']:15s} {'S%02d' % m['series_order'] if m.get('series_order') else '   '} {slug} ({len(refs)} imgs)")
    if not render_only:
        errs = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for e in ex.map(lambda p: convert(*p), jobs):
                if e:
                    errs.append(e)
        if errs:
            print("CONVERT ERRORS:", errs[:10])
            raise SystemExit(1)
        print(f"done: {len(meta)} posts, {len(jobs)} images")


if __name__ == "__main__":
    main()
