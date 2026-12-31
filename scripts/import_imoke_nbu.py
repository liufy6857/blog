#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入 iMoke's Wiki 的《RHEL9.4 搭建NetBackup10.5(单节点)》为独立博客文章。

用法:
    python3 scripts/import_imoke_nbu.py --render-only   # 仅生成 Markdown 到 /tmp/imoke_nbu_md 预览
    python3 scripts/import_imoke_nbu.py                 # 完整导入（下载并转换图片、写入 content/posts/）
"""
import concurrent.futures
import hashlib
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import import_halfcoffee_avi as base  # noqa: E402

SOURCE_URL = (
    "https://wiki.imoke.org/NetBackup/"
    "RHEL9.4%20%E6%90%AD%E5%BB%BANetBackup10.5(%E5%8D%95%E8%8A%82%E7%82%B9).html"
)
PAGE_FILE = Path("/tmp/imoke_nbu.html")
RAW_DIR = Path("/tmp/imoke_nbu_raw")
WEBP_DIR = Path("/tmp/imoke_nbu_webp")
PREVIEW_DIR = Path("/tmp/imoke_nbu_md")
POSTS_DIR = Path(__file__).resolve().parent.parent / "content" / "posts"

SLUG = "rhel94-netbackup105-single-node"
TITLE = "RHEL9.4 搭建 NetBackup 10.5（单节点）"
DATE = "2024-11-13T11:11:39+08:00"
LASTMOD = "2024-11-15T12:08:44+08:00"
CATEGORY = "storage"
TAGS = ["备份", "NBU", "RHEL 9"]

# figure 也需要作为块级元素交给自定义 Renderer 处理
if "figure" not in base.BLOCK_TAGS:
    base.BLOCK_TAGS.add("figure")


class ImokeRenderer(base.Renderer):
    def code_block(self, node, lang=""):
        figure = node
        if figure.tag != "figure":
            figure = base.find_node(node, lambda n: n.tag == "figure" and "highlight" in n.classes()) or node
        if not lang:
            for cls in figure.classes():
                if cls != "highlight":
                    lang = cls
                    break
        td = base.find_node(figure, lambda n: n.tag == "td" and "code" in n.classes())
        pre = base.find_node(td, lambda n: n.tag == "pre") if td is not None else base.find_node(figure, lambda n: n.tag == "pre")
        if pre is None:
            code = figure.text()
        else:
            line_nodes = [c for c in pre.children if isinstance(c, base.Node) and c.tag == "span" and "line" in c.classes()]
            if line_nodes:
                code = "\n".join(n.text() for n in line_nodes)
            else:
                code = pre.text().replace("\n\n", "\n")
        code = code.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
        lang_map = {
            "shell": "bash", "sh": "bash", "zsh": "bash", "console": "bash",
            "plaintext": "text", "plain": "text", "text": "text",
            "yml": "yaml", "py": "python", "js": "javascript",
        }
        lang = lang_map.get(lang, lang)
        longest = max([len(m) for m in re.findall(r"`+", code)] + [0])
        fence = "`" * max(3, longest + 1)
        return f"{fence}{lang}\n{code}\n{fence}"

    def render_block(self, node, heading_delta=0):
        if node.tag == "figure" and "highlight" in node.classes():
            return self.code_block(node)
        if node.tag == "figure":
            return self.render_blocks(node.children, heading_delta)
        return super().render_block(node, heading_delta)


def clean_tree(main):
    # 移除提示条、标题锚点、脚本、样式、图标
    for n in list(base.walk(main)):
        if n is main:
            continue
        if n.tag in {"script", "style", "svg"}:
            base.remove_node(n)
        elif "post-aging-tips" in n.classes() or "headerlink" in n.classes():
            base.remove_node(n)
        elif n.tag == "i" and any(c.startswith("fa") for c in n.classes()):
            base.remove_node(n)
    for n in list(base.walk(main)):
        if isinstance(n, base.Node):
            n.children = [c for c in n.children if not isinstance(c, str) or c != ""]


def fetch_page():
    if not PAGE_FILE.exists():
        req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=40) as r:
            PAGE_FILE.write_bytes(r.read())
    return PAGE_FILE


def parse_article(path):
    builder = base.DOMBuilder()
    builder.feed(path.read_text(encoding="utf-8"))
    builder.close()
    main = base.find_node(builder.root, lambda n: "keep-markdown-body" in n.classes())
    if main is None:
        raise RuntimeError(f"article content not found in {path}")
    return main


def render_doc():
    path = fetch_page()
    main = parse_article(path)
    clean_tree(main)
    img_map, ordered = base.classify_doc_images(main, SLUG)
    renderer = ImokeRenderer(img_map)
    md = renderer.render_document(main)
    # 恢复标题层级：原文 h1 作为文章内二级标题，其余顺延
    return md.strip() + "\n", ordered


def write_markdown(out_root, md):
    d = out_root / SLUG
    d.mkdir(parents=True, exist_ok=True)
    fm = [
        "---",
        f"title: {base.yaml_str(TITLE)}",
        f"date: {DATE}",
        f"lastmod: {LASTMOD}",
        "categories:",
        f'  - "{CATEGORY}"',
        "tags: [" + ", ".join(base.yaml_str(t) for t in TAGS) + "]",
        "---",
        "",
        md,
    ]
    (d / "index.md").write_text("\n".join(fm), encoding="utf-8")


def main():
    render_only = "--render-only" in sys.argv
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    md, images = render_doc()
    print(f"[render] {SLUG}: {len(md)} chars, {len(images)} imgs, {md.count('```') // 2} code blocks")
    if render_only:
        write_markdown(out_root, md)
        print(f"预览已写入 {out_root}")
        return

    base.RAW_DIR = RAW_DIR
    base.WEBP_DIR = WEBP_DIR
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(images)} images ...")
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {}
        for url, _ in images:
            raw = RAW_DIR / f"{hashlib.sha1(url.encode()).hexdigest()[:16]}_{urllib.parse.unquote(url.rsplit('/', 1)[-1])}"
            futs[ex.submit(base.download_one, url, raw)] = (url, raw)
        for fut in concurrent.futures.as_completed(futs):
            url, err = fut.result()
            if err:
                failed.append((url, err))
    if failed:
        print("下载失败:", failed)
        sys.exit(1)

    WEBP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[convert] {len(images)} images -> webp ...")
    failed = []
    for url, _ in images:
        raw = RAW_DIR / f"{hashlib.sha1(url.encode()).hexdigest()[:16]}_{urllib.parse.unquote(url.rsplit('/', 1)[-1])}"
        out = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
        _, err = base.convert_one(url, raw, out)
        if err:
            failed.append((url, err))
    if failed:
        print("转换失败:", failed)
        sys.exit(1)

    write_markdown(out_root, md)
    d = out_root / SLUG
    for url, fname in images:
        src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
        shutil.copyfile(src, d / fname)
    total = sum((d / fname).stat().st_size for _, fname in images)
    print(f"完成：1 篇文章，{len(images)} 张图片，图片 {total / 1024:.0f} KB，耗时 {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
