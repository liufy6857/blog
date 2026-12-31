#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 blog.halfcoffee.com 的 Avi 专题 18 篇文档导入为博客知识库（Avi 书籍）。

用法:
    python3 scripts/import_halfcoffee_avi.py --render-only   # 仅生成 Markdown 到 /tmp/avi_md 预览
    python3 scripts/import_halfcoffee_avi.py                 # 完整导入（下载并转换图片、写入 content/wiki/avi）
"""
import concurrent.futures
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time
import urllib.parse
import urllib.request

BASE_URL = "https://blog.halfcoffee.com"
PAGE_DIR = Path("/tmp/half_avi_pages")
RAW_DIR = Path("/tmp/avi_pics_raw")
WEBP_DIR = Path("/tmp/avi_pics_webp")
PREVIEW_DIR = Path("/tmp/avi_md")
CONTENT_DIR = Path("content/wiki/avi")
DATA_FILE = Path("data/wiki.json")

BOOK_SLUG = "avi"
BOOK_NAME = "Avi"
BOOK_DESC = "Avi 负载均衡与 NSX Advanced Load Balancer 部署配置手册"
BOOK_SOURCE = "https://blog.halfcoffee.com/docs/vmware/avi"
DATE = "2026-12-28T00:00:00+08:00"

# 按源站侧栏顺序
DOCS = [
    ("aviinstall", "Avi 部署使用指南(1)：快速部署"),
    ("aviarch", "Avi 部署使用指南(2)：Avi 架构概述"),
    ("avilogical", "Avi 部署使用指南(3)：Avi 逻辑组件"),
    ("avinetwork", "Avi 部署使用指南(4)：深入理解 Avi 网络"),
    ("avivs", "Avi 部署使用指南(5)：Avi VS 常见配置"),
    ("avipool", "Avi 部署使用指南(6)：Avi Pool 常见配置"),
    ("aviclientip", "Avi 下如何做到源 IP 保留"),
    ("avidsr", "Avi DSR 三角传输配置"),
    ("grafna", "Avi 对接 Grafana"),
    ("redis-lb", "通过 Avi 为 Redis 配置负载均衡"),
    ("aviwaf", "Avi WAF 相关配置"),
    ("avierrorpage", "Avi 自定义错误页面"),
    ("avibgprhi", "Avi BGP RHI 配置"),
    ("avildap", "Avi 与 Windows AD 进行对接"),
    ("aviwildcard", "Avi Wildcard 配置"),
    ("gslbdb", "通过 Avi GSLB 根据运营商 IP 进行请求回应"),
    ("install", "Avi 快速部署-18.2.7"),
    ("service_engine", "Avi Service Engine 概述"),
]

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr", "use",
}
BLOCK_TAGS = {
    "address", "article", "aside", "blockquote", "div", "dl", "dd", "dt",
    "fieldset", "figcaption", "figure", "footer", "form", "h1", "h2", "h3",
    "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre",
    "section", "table", "tbody", "td", "tfoot", "th", "thead", "tr", "ul",
}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []
        self.parent = parent

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def text(self):
        out = []
        for c in self.children:
            out.append(c if isinstance(c, str) else c.text())
        return "".join(out)

    def append(self, child):
        if isinstance(child, str):
            if not child:
                return
            if self.children and isinstance(self.children[-1], str):
                self.children[-1] += child
                return
            self.children.append(child)
        else:
            child.parent = self
            self.children.append(child)


class DOMBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]

    def _close_open(self, targets, boundaries):
        """从栈顶向下寻找 targets，找到则连同其内部节点一起关闭。"""
        for i in range(len(self.stack) - 1, 0, -1):
            t = self.stack[i].tag
            if t in targets:
                del self.stack[i:]
                return
            if t in boundaries:
                return

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attrs = {k.lower(): (v if v is not None else "") for k, v in attrs}

        if tag == "li":
            self._close_open({"li"}, {"ul", "ol"})
        if tag in {"td", "th"}:
            self._close_open({"td", "th"}, {"tr", "table"})
        if tag == "tr":
            self._close_open({"tr", "td", "th"}, {"table", "thead", "tbody", "tfoot"})
        if tag in {"thead", "tbody", "tfoot"}:
            self._close_open({"thead", "tbody", "tfoot", "tr", "td", "th"}, {"table"})
        if tag in BLOCK_TAGS and tag != "p":
            self._close_open({"p"}, {
                "div", "li", "td", "th", "blockquote", "table", "root",
            })
        if tag == "p":
            if self.stack[-1].tag == "p":
                self.stack.pop()

        node = Node(tag, attrs)
        self.stack[-1].append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        attrs = {k.lower(): (v if v is not None else "") for k, v in attrs}
        node = Node(tag, attrs)
        self.stack[-1].append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in VOID_TAGS:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].append(data)


def parse_page(path):
    builder = DOMBuilder()
    builder.feed(path.read_text(encoding="utf-8"))
    builder.close()
    main = find_node(builder.root, lambda n: n.attrs.get("id") == "main-content")
    if main is None:
        raise RuntimeError(f"main-content not found in {path}")
    return main


def find_node(node, pred):
    if not isinstance(node, str):
        if pred(node):
            return node
        for c in node.children:
            got = find_node(c, pred)
            if got is not None:
                return got
    return None


def walk(node):
    if isinstance(node, str):
        return
    yield node
    for c in node.children:
        yield from walk(c)


def remove_node(node):
    if node.parent is not None:
        node.parent.children = [c for c in node.parent.children if c is not node]
        node.parent = None


def clean_tree(main, title):
    # 去掉标题锚点、脚本、svg
    for n in list(walk(main)):
        if n is main:
            continue
        if n.tag in {"script", "style", "svg"} or "anchor-heading" in n.classes():
            remove_node(n)
    # 去掉页面标题 h1（第一个 h1）
    first_h1 = find_node(main, lambda n: n.tag == "h1")
    if first_h1 is not None:
        remove_node(first_h1)
    # 去掉自动生成的目录标题与 markdown-toc
    for n in list(walk(main)):
        if n is main:
            continue
        if n.attrs.get("id") == "markdown-toc":
            remove_node(n)
        elif n.tag == "h2" and ("no_toc" in n.classes() or n.attrs.get("id") == "目录") and n.text().strip() == "目录":
            remove_node(n)
    # 清理空文本与注释残留
    for n in list(walk(main)):
        if isinstance(n, Node):
            n.children = [c for c in n.children if not isinstance(c, str) or c != ""]


def image_url(src):
    src = src.strip()
    if src.startswith("http://") or src.startswith("https://"):
        return src
    name = src.split("pics/")[-1]
    return f"{BASE_URL}/pics/{urllib.parse.quote(name)}"


def classify_doc_images(main, book_dir_name):
    mapping = {}
    ordered = []
    for n in walk(main):
        if isinstance(n, Node) and n.tag == "img":
            src = n.attrs.get("src", "")
            url = image_url(src)
            if url not in mapping:
                fname = f"img_{len(mapping) + 1:03d}.webp"
                mapping[url] = fname
                ordered.append((url, fname))
    return mapping, ordered


class Renderer:
    def __init__(self, img_map):
        self.img_map = img_map

    def img_md(self, node):
        src = node.attrs.get("src", "")
        url = image_url(src)
        local = self.img_map.get(url, url)
        alt = re.sub(r"\s+", " ", node.attrs.get("alt", "")).strip()
        if not alt or len(alt) > 45 or alt.lower().startswith("graphical user interface"):
            alt = "图片"
        alt = alt.replace("]", "\\]")
        return f"![{alt}]({local})"

    def inline_code(self, text):
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            return ""
        ticks = "`"
        while ticks in text:
            ticks += "`"
        pad = " " if text.startswith("`") or text.endswith("`") else ""
        return f"{ticks}{pad}{text}{pad}{ticks}"

    def inline_children(self, node):
        parts = []
        for c in node.children:
            parts.append(self.inline_node(c))
        out = "".join(parts)
        # 折叠文本空格（不处理链接地址）
        out = re.sub(r"[ \t]+", " ", out)
        out = re.sub(r" *\n *", "\n", out)
        return out.strip()

    def inline_node(self, node):
        if isinstance(node, str):
            # HTML 空白折叠
            return re.sub(r"\s+", " ", node)
        tag = node.tag
        if tag == "br":
            return "  \n"
        if tag == "img":
            return self.img_md(node)
        if tag == "code":
            return self.inline_code(node.text())
        if tag in ("strong", "b"):
            inner = self.inline_children(node).strip()
            return f"<strong>{inner}</strong>" if inner else ""
        if tag in ("em", "i"):
            inner = self.inline_children(node).strip()
            return f"<em>{inner}</em>" if inner else ""
        if tag == "a":
            href = node.attrs.get("href", "").strip()
            inner = self.inline_children(node).strip()
            if not href:
                return inner
            if not inner:
                inner = href
            if href == inner:
                return href
            # 源站存在被截断的畸形链接（如 http://www.host[1），退回纯文本避免破坏 Markdown
            if "[" in href or "]" in href:
                return inner
            safe_inner = inner.replace("[", "\\[").replace("]", "\\]")
            href = href.replace(" ", "%20")
            return f"[{safe_inner}]({href})"
        if tag in {"span", "sup", "sub", "u", "small", "mark"}:
            return self.inline_children(node)
        if tag in BLOCK_TAGS or tag == "pre":
            # 非预期嵌套块级元素：退回文本/块级渲染
            block = self.render_block(node)
            return re.sub(r"\s+", " ", block).strip()
        return self.inline_children(node)

    def code_block(self, node, lang=""):
        # node 是 pre（或包含 pre 的包装 div）
        pre = node if node.tag == "pre" else find_node(node, lambda n: n.tag == "pre")
        if pre is None:
            pre = node
        code = pre.text()
        code = code.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
        # 去掉代码块中由 HTML 首行引入的纯空白行（一般不存在）
        if code.startswith("\n"):
            code = code[1:]
        lang_map = {
            "shell": "bash", "sh": "bash", "zsh": "bash", "console": "bash",
            "plaintext": "text", "plain": "text", "text": "text",
            "yml": "yaml", "py": "python", "js": "javascript",
        }
        lang = lang_map.get(lang, lang)
        longest = max([len(m) for m in re.findall(r"`+", code)] + [0])
        fence = "`" * max(3, longest + 1)
        return f"{fence}{lang}\n{code}\n{fence}"

    def list_block(self, node, depth=0):
        ordered = node.tag == "ol"
        base = "  " * depth
        items = [c for c in node.children if isinstance(c, Node) and c.tag == "li"]
        out = []
        for idx, li in enumerate(items, 1):
            marker = f"{idx}. " if ordered else "- "
            out.append(self.list_item(li, marker, depth))
        return "\n".join(out)

    def list_item(self, li, marker, depth):
        base = "  " * depth
        segments = []
        buf = []

        def flush():
            if buf:
                txt = "".join(self.inline_node(c) for c in buf)
                txt = re.sub(r"[ \t]+", " ", txt).strip()
                buf.clear()
                if txt:
                    segments.append(("inline", txt))

        for c in li.children:
            if isinstance(c, str):
                buf.append(c)
                continue
            tag = c.tag
            if tag in ("ul", "ol"):
                flush()
                segments.append(("list", self.list_block(c, depth + 1)))
            elif tag == "p":
                flush()
                txt = self.inline_children(c)
                if txt:
                    segments.append(("p", txt))
            elif tag == "pre" or (tag == "div" and ("highlighter-rouge" in c.classes() or "highlight" in c.classes())):
                flush()
                segments.append(("block", self.render_code_wrapper(c)))
            elif tag == "table":
                flush()
                segments.append(("block", self.render_table(c)))
            elif tag in ("blockquote", "div"):
                flush()
                rendered = self.render_blocks(c.children)
                if rendered:
                    segments.append(("block", rendered))
            elif tag in BLOCK_TAGS:
                flush()
                rendered = self.render_block(c)
                if rendered:
                    segments.append(("block", rendered))
            else:
                buf.append(c)
        flush()

        lines = []
        first = True
        cont = base + " " * len(marker)
        for kind, txt in segments:
            if first:
                if kind == "list":
                    lines.append(base + marker.rstrip() + "\n" + txt)
                else:
                    first_line, *rest = txt.split("\n")
                    lines.append(base + marker + first_line)
                    for r in rest:
                        lines.append(cont + r)
                first = False
            else:
                if kind == "list":
                    lines.append(txt)
                elif kind == "p":
                    parts = [cont + l if l else "" for l in txt.split("\n")]
                    lines.append("\n".join(parts))
                elif kind == "inline":
                    lines.append(cont + txt)
                else:
                    indented = "\n".join((cont + l) if l else "" for l in txt.split("\n"))
                    lines.append(indented)
        return "\n".join(lines)

    def render_table(self, table):
        rows = []
        for n in walk(table):
            if isinstance(n, Node) and n.tag == "tr":
                # 避免嵌套 table 的 tr
                if n.parent is not None and n.parent.tag == "table" and n.parent is not table:
                    continue
                cells = [c for c in n.children if isinstance(c, Node) and c.tag in ("td", "th")]
                if cells:
                    rows.append([self.cell_text(c) for c in cells])
        if not rows:
            return ""
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        header = rows[0]
        body = rows[1:]
        md = ["| " + " | ".join(header) + " |",
              "| " + " | ".join(["---"] * width) + " |"]
        for r in body:
            md.append("| " + " | ".join(r) + " |")
        return "\n".join(md)

    def cell_text(self, cell):
        txt = self.inline_children(cell)
        txt = txt.replace("\n", "<br>").replace("|", "\\|")
        txt = re.sub(r"\s+", " ", txt).strip()
        return txt

    def render_code_wrapper(self, div):
        lang = ""
        for cls in div.classes():
            if cls.startswith("language-"):
                lang = cls[len("language-"):]
                break
        return self.code_block(div, lang)

    def render_block(self, node, heading_delta=0):
        tag = node.tag
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            level = max(2, min(6, level + heading_delta))
            text = self.inline_children(node)
            return ("#" * level + " " + text).strip()
        if tag == "p":
            txt = self.inline_children(node)
            # 段落中的多个图片（多个 img 在同一段且无文字）拆成多行
            if re.fullmatch(r"(!\[[^\]]*\]\([^)]*\)\s*)+", txt):
                return "\n\n".join(re.findall(r"!\[[^\]]*\]\([^)]*\)", txt))
            return txt
        if tag == "pre":
            return self.code_block(node)
        if tag == "ul" or tag == "ol":
            return self.list_block(node)
        if tag == "table":
            return self.render_table(node)
        if tag == "blockquote":
            inner = self.render_blocks(node.children, heading_delta)
            return "\n".join(("> " + l if l else ">") for l in inner.split("\n"))
        if tag == "hr":
            return "---"
        if tag == "img":
            return self.img_md(node)
        if tag == "br":
            return ""
        if tag == "div":
            if "highlighter-rouge" in node.classes() or "highlight" in node.classes():
                return self.render_code_wrapper(node)
            return self.render_blocks(node.children, heading_delta)
        return self.render_blocks(node.children, heading_delta)

    def render_blocks(self, children, heading_delta=0):
        blocks = []
        buf = []

        def flush():
            if buf:
                txt = "".join(self.inline_node(c) for c in buf)
                txt = re.sub(r"[ \t]+", " ", txt).strip()
                buf.clear()
                if txt:
                    blocks.append(txt)

        for c in children:
            if isinstance(c, str):
                if c.strip():
                    buf.append(c)
                continue
            if c.tag in BLOCK_TAGS or c.tag in ("pre", "table"):
                flush()
                rendered = self.render_block(c, heading_delta)
                if rendered and rendered.strip():
                    blocks.append(rendered.strip("\n"))
            elif c.tag == "img":
                flush()
                blocks.append(self.img_md(c))
            else:
                buf.append(c)
        flush()
        return "\n\n".join(blocks)

    def render_document(self, main):
        headings = [n for n in walk(main) if isinstance(n, Node) and n.tag in ("h1", "h2", "h3", "h4", "h5", "h6")]
        min_level = min([int(h.tag[1]) for h in headings] + [2])
        delta = 2 - min_level
        md = self.render_blocks(main.children, delta)
        # 源文档用 \1. 阻止 Markdown 自动编号，导入后去掉反斜杠恢复可读序号
        lines = md.split("\n")
        in_fence = False
        for i, line in enumerate(lines):
            if line.startswith("```"):
                in_fence = not in_fence
            elif not in_fence:
                lines[i] = re.sub(r"^\\([1-9]\. )", r"\1", line)
        return "\n".join(lines)


def prepare_doc(slug, title):
    path = PAGE_DIR / f"{slug}.html"
    if not path.exists():
        url = f"{BOOK_SOURCE}/{slug}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(r.read())
    main = parse_page(path)
    clean_tree(main, title)
    img_map, ordered = classify_doc_images(main, slug)
    renderer = Renderer(img_map)
    md = renderer.render_document(main)
    return md, ordered


def download_one(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return url, None
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
                "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8",
            })
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
                ctype = r.headers.get("Content-Type", "")
            if not data or (b"<html" in data[:200].lower() and not data.startswith(b"\x89PNG")):
                raise RuntimeError(f"bad response {ctype}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_suffix(dest.suffix + ".tmp")
            tmp.write_bytes(data)
            tmp.replace(dest)
            return url, None
        except Exception as e:
            last = e
            time.sleep(0.8 * (attempt + 1))
    return url, str(last)


def raw_name_for(url):
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    h = hashlib.sha1(url.encode()).hexdigest()[:10]
    return RAW_DIR / f"{h}_{safe}"


def image_size(path):
    data = path.read_bytes()[:32]
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    if data.startswith(b"\xff\xd8"):
        try:
            with open(path, "rb") as f:
                f.seek(2)
                while True:
                    b = f.read(1)
                    if not b:
                        break
                    if b != b"\xff":
                        continue
                    marker = f.read(1)
                    while marker == b"\xff":
                        marker = f.read(1)
                    if marker in (b"\xc0", b"\xc1", b"\xc2", b"\xc3", b"\xc5", b"\xc6", b"\xc7", b"\xc9", b"\xca", b"\xcb", b"\xcd", b"\xce", b"\xcf"):
                        f.read(1)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    if marker in (b"\xd8", b"\xd9"):
                        continue
                    ln = struct.unpack(">H", f.read(2))[0]
                    f.seek(ln - 2, 1)
        except Exception:
            pass
    return 0, 0


def convert_one(url, raw, out):
    if out.exists() and out.stat().st_size > 0:
        return url, None
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = image_size(raw)
    tmp = out.with_suffix(".tmp.webp")
    cmd = ["/opt/homebrew/bin/cwebp", "-q", "82", "-mt", "-quiet"]
    if w > 1600:
        cmd += ["-resize", "1600", "0"]
    cmd += [str(raw), "-o", str(tmp)]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 or not tmp.exists() or tmp.stat().st_size == 0:
        return url, r.stderr.decode(errors="replace")[:200]
    tmp.replace(out)
    return url, None


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_markdown(out_root, slug, title, weight, md):
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    fm = [
        "---",
        f"title: {yaml_str(title)}",
        f"date: {DATE}",
        f"lastmod: {DATE}",
        'layout: "wiki-doc"',
        f'book: "{BOOK_SLUG}"',
        f'source_url: "{BOOK_SOURCE}/{slug}"',
        f"weight: {weight}",
        "---",
        "",
        md.strip() + "\n",
    ]
    (d / "index.md").write_text("\n".join(fm), encoding="utf-8")


def write_book_files(out_root, full_import):
    out_root.mkdir(parents=True, exist_ok=True)
    (out_root / "_index.md").write_text(
        "---\n"
        f'title: "{BOOK_NAME}"\n'
        'layout: "wiki-book"\n'
        f'book: "{BOOK_SLUG}"\n'
        f'description: "{BOOK_DESC}"\n'
        "weight: 5\n"
        "---\n",
        encoding="utf-8",
    )
    if not full_import:
        return

    # 更新 content/wiki/_index.md description
    wiki_index = Path("content/wiki/_index.md")
    if wiki_index.exists():
        txt = wiki_index.read_text(encoding="utf-8")
        if "Avi" not in txt.split("---", 2)[1]:
            txt = re.sub(
                r'^(description:\s*")([^"]*)(")',
                lambda m: m.group(1) + m.group(2).rstrip("、") + "、Avi" + m.group(3),
                txt, count=1, flags=re.M,
            )
            wiki_index.write_text(txt, encoding="utf-8")

    # 更新 data/wiki.json
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    docs_list = [
        {"title": title, "slug": slug, "level": 0, "weight": i}
        for i, (slug, title) in enumerate(DOCS, 1)
    ]
    entry = {
        "slug": BOOK_SLUG,
        "name": BOOK_NAME,
        "description": BOOK_DESC,
        "source": BOOK_SOURCE,
        "from": "#0891b2",
        "to": "#155e75",
        "order": 5,
        "docs_count": len(DOCS),
        "chapter_count": 0,
        "toc": docs_list,
        "docs": docs_list,
        "sections": [{
            "title": "",
            "level": 0,
            "items": [{"type": "doc", **d} for d in docs_list],
        }],
    }
    data = [b for b in data if b.get("slug") != BOOK_SLUG]
    data.append(entry)
    data.sort(key=lambda b: b.get("order", 99))
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    render_only = "--render-only" in sys.argv
    out_root = PREVIEW_DIR if render_only else CONTENT_DIR
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}  # url -> raw path
    for weight, (slug, title) in enumerate(DOCS, 1):
        md, images = prepare_doc(slug, title)
        rendered.append((slug, title, weight, md, images))
        for url, _ in images:
            all_images[url] = raw_name_for(url)
        print(f"[render] {slug}: {len(md)} chars, {len(images)} imgs")

    if render_only:
        for slug, title, weight, md, images in rendered:
            write_markdown(out_root, slug, title, weight, md)
        write_book_files(out_root, full_import=False)
        print(f"预览已写入 {out_root}")
        return

    # 1) 下载图片
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(all_images)} unique images ...")
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(download_one, url, path): url for url, path in all_images.items()}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err:
                failed.append((url, err))
            if i % 50 == 0 or i == len(all_images):
                print(f"  downloaded {i}/{len(all_images)} ({time.time()-t0:.0f}s), failed={len(failed)}")
    if failed:
        print("下载失败:")
        for u, e in failed[:20]:
            print(" ", u, e)
        sys.exit(1)

    # 2) 转换 WebP
    WEBP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[convert] {len(all_images)} images -> webp ...")
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {}
        for url, raw in all_images.items():
            out = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
            futs[ex.submit(convert_one, url, raw, out)] = url
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err:
                failed.append((url, err))
            if i % 50 == 0 or i == len(all_images):
                print(f"  converted {i}/{len(all_images)} ({time.time()-t0:.0f}s), failed={len(failed)}")
    if failed:
        print("转换失败:")
        for u, e in failed[:20]:
            print(" ", u, e)
        sys.exit(1)

    # 3) 写入 Markdown + 拷贝图片
    for slug, title, weight, md, images in rendered:
        write_markdown(out_root, slug, title, weight, md)
        d = out_root / slug
        for url, fname in images:
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
            shutil.copyfile(src, d / fname)

    write_book_files(out_root, full_import=True)
    total = sum(p.stat().st_size for p in out_root.rglob("*.webp"))
    print(f"完成：{len(rendered)} 篇文档，{len(all_images)} 张图片，图片总计 {total/1024/1024:.1f} MB")


if __name__ == "__main__":
    main()
