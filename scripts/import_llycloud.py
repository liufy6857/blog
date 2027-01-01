#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入 https://new.llycloud.com/ 归档中的 15 篇 LLYCloud VCTSC 文章。

用法:
    python3 scripts/import_llycloud.py --render-only   # 仅生成 Markdown 到 /tmp/lly_md 预览
    python3 scripts/import_llycloud.py                 # 完整导入（下载图片、转 WebP、写入 content/posts/）
"""
import concurrent.futures
import datetime as dt
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import import_halfcoffee_avi as base  # noqa: E402
import import_cnblogs_juniormu as cnb  # noqa: E402

PAGE_DIR = Path("/tmp/lly_pages")
RAW_DIR = Path("/tmp/lly_raw")
WEBP_DIR = Path("/tmp/lly_webp")
PREVIEW_DIR = Path("/tmp/lly_md")
POSTS_DIR = SCRIPT_DIR.parent / "content" / "posts"
TAG_NAMES = SCRIPT_DIR.parent / "data" / "tag_names.json"

base.BLOCK_TAGS.add("iframe")
base.BLOCK_TAGS.add("figcaption")

# src_slug, blog_slug, title_override, category, tags
DOCS = [
    ("Kubernetes-Storage-Performance-Comparison", "kubernetes-pv-pvc-storage-performance-comparison",
     None, "cloud-native",
     ["VMware", "Kubernetes", "存储", "PV", "PVC", "StorageClass", "性能"]),
    ("Load-Balancing-and-Reverse-Proxying-for-Kubernetes-Services", "kubernetes-services-load-balancing",
     None, "cloud-native",
     ["Kubernetes", "Service", "Ingress", "负载均衡", "反向代理", "网络"]),
    ("Upgrading-NSX-T-3-0-to-3-0-2-Step-by-Step", "upgrade-nsx-t-3-0-2",
     None, "network",
     ["VMware", "NSX-T", "升级", "部署"]),
    ("Nested-ESXi-Lab-Build-Networking-and-Hardware", "nested-esxi-homelab",
     None, "virtualization",
     ["VMware", "ESXi", "嵌套虚拟化", "Homelab", "实验环境", "网络"]),
    ("VMware-vSphere-7-Update-1-GA-Released-for-Download", "vsphere-7-update-1-ga-download",
     None, "virtualization",
     ["VMware", "vSphere", "vSphere 7", "下载", "许可"]),
    ("VMware-Horizon-8-Upgrade-Connection-Servers", "vmware-horizon-8-upgrade-connection-servers",
     None, "virtual-desktop",
     ["VMware", "Horizon", "Horizon 8", "Connection Server", "升级", "虚拟桌面"]),
    ("vCenter-Server-7-0-Tips-and-Tricks", "vcenter-server-7-tips-tricks",
     None, "virtualization",
     ["VMware", "vCenter", "vCenter Server 7", "优化", "排错"]),
    ("VMware-vRealize-Network-Insight-5-2-install", "vmware-vrealize-network-insight-5-2-deploy",
     None, "network",
     ["VMware", "vRealize Network Insight", "网络", "监控", "部署"]),
    ("NSX-v-vs-NSX-T-Comprehensive-Comparison", "nsx-v-vs-nsx-t-comparison",
     None, "network",
     ["VMware", "NSX", "NSX-V", "NSX-T", "对比"]),
    ("VMware-NSX-Layer-7-Firewall-Features", "vmware-nsx-t-layer-7-firewall",
     None, "network",
     ["VMware", "NSX-T", "防火墙", "L7", "安全"]),
    ("Cloud-Native-Storage-with-vSphere-CSI-for-Persistent-Volumes", "vsphere-7-tanzu-default-storage-class",
     "Default Storage Class 管理 vSphere 7 with k8s", "cloud-native",
     ["VMware", "vSphere", "Kubernetes", "StorageClass", "持久化存储", "Tanzu"]),
    ("Tanzu-vSphere-7-with-Kubernetes-on-NSX-T-3-0", "tanzu-vsphere-7-k8s-nsx-t-vds",
     None, "cloud-native",
     ["VMware", "vSphere", "vSphere 7", "Kubernetes", "NSX-T", "Tanzu", "VDS", "部署"]),
    ("Tanzu-Kubernetes-Grid-TKG-Demo-Appliance-for-VMC-and-vSphere", "tanzu-kubernetes-grid-automation",
     None, "cloud-native",
     ["VMware", "vSphere", "Tanzu", "TKG", "Kubernetes", "自动化"]),
    ("vSphere-7-%E2%80%93-A-Closer-Look-at-the-VM-DRS-Score", "vsphere-7-vm-drs-score",
     "vSphere 7 – VM DRS 新均衡算法", "virtualization",
     ["VMware", "vSphere", "vSphere 7", "DRS", "资源调度"]),
    ("Upgrade-to-ESXi-7-with-vSphere-Lifecycle-Manager", "esxi-7-vsphere-lifecycle-manager-upgrade",
     None, "virtualization",
     ["VMware", "ESXi", "vSphere", "vSphere 7", "Lifecycle Manager", "升级"]),
]

# 源站内链 → 站内文章 URL
URL_TO_SLUG = {}
for src_slug, blog_slug, *_ in DOCS:
    decoded = urllib.parse.unquote(src_slug)
    URL_TO_SLUG[decoded] = blog_slug


def walk(node):
    yield node
    for c in node.children:
        if isinstance(c, base.Node):
            yield from walk(c)


def decode_cfemail(hexstr):
    try:
        key = int(hexstr[:2], 16)
        return "".join(chr(int(hexstr[i:i + 2], 16) ^ key) for i in range(2, len(hexstr), 2))
    except Exception:
        return ""


def highlight_text(node):
    """Hexo 代码块：br 是换行，span.line 是一行，不能直接 text()。"""
    if isinstance(node, str):
        return node
    if node.tag == "br":
        return "\n"
    return "".join(highlight_text(c) for c in node.children)


class Renderer(cnb.Renderer):
    def img_md(self, node):
        src = (node.attrs.get("data-lazy-src") or node.attrs.get("data-src")
               or node.attrs.get("data-original") or node.attrs.get("src") or "").strip()
        if src.startswith("//"):
            src = "https:" + src
        local = self.img_map.get(src, src)
        alt = re.sub(r"\s+", " ", node.attrs.get("alt", "")).strip()
        if not alt or len(alt) > 45 or alt.lower() in ("image", "img"):
            alt = "图片"
        alt = alt.replace("]", "\\]")
        return f"![{alt}]({local})"

    def inline_node(self, node):
        if isinstance(node, base.Node):
            classes = node.classes()
            if node.tag == "a" and "headerlink" in classes:
                return ""
            if node.tag == "a" and "__cf_email__" in classes:
                email = decode_cfemail(node.attrs.get("data-cfemail", ""))
                if email:
                    return email
            if node.tag == "a":
                href = node.attrs.get("href", "").strip()
                m = re.match(r"^(?:https?://new\.llycloud\.com)?/(\d{4}/\d{2}/\d{2}/[^/#?]+)", href)
                if m:
                    tail = urllib.parse.unquote(m.group(1).split("/")[-1])
                    if tail in URL_TO_SLUG:
                        rest = href[len(m.group(0)):]
                        href = f"/posts/{URL_TO_SLUG[tail]}/" + rest
                        inner = self.inline_children(node).strip() or href
                        safe_inner = inner.replace("[", "\\[").replace("]", "\\]")
                        return f"[{safe_inner}]({href})"
                if not self.inline_children(node).strip():
                    return ""
        return super().inline_node(node)

    def code_block(self, node, lang=""):
        pre = node if node.tag == "pre" else base.find_node(node, lambda n: n.tag == "pre")
        if pre is None:
            pre = node
        code = highlight_text(pre).replace("\r\n", "\n").replace("\r", "\n")
        code = code.strip("\n")
        lang_map = {"shell": "bash", "sh": "bash", "zsh": "bash", "console": "bash",
                    "plain": "text", "plaintext": "text", "text": "text",
                    "yml": "yaml", "py": "python", "ps1": "powershell"}
        lang = lang_map.get(lang.lower(), lang.lower())
        longest = max([len(m) for m in re.findall(r"`+", code)] + [0])
        fence = "`" * max(3, longest + 1)
        return f"{fence}{lang}\n{code}\n{fence}"

    def render_block(self, node, heading_delta=0):
        tag = node.tag
        classes = node.classes()
        if tag == "figure":
            if "highlight" in classes:
                lang = next((c for c in classes if c != "highlight"), "")
                return self.code_block(node, lang)
            return self.render_blocks(node.children, heading_delta)
        if tag == "iframe":
            src = node.attrs.get("src", "").strip()
            if src.startswith("//"):
                src = "https:" + src
            return f"[▶ 点击观看视频]({src})" if src else ""
        if tag == "figcaption":
            txt = self.inline_children(node).strip()
            return f"*{txt}*" if txt else ""
        if tag == "div" and "note" in classes:
            inner = self.render_blocks(node.children, heading_delta)
            if inner:
                return "\n".join(("> " + l if l else ">") for l in inner.split("\n"))
            return ""
        if tag == "div" and ("highlight" in classes or "highlighter-rouge" in classes):
            return self.code_block(node)
        return super().render_block(node, heading_delta)


def parse_meta(s, override_title=None):
    tm = re.search(r"<title>(.*?)</title>", s, re.S)
    title = html.unescape(tm.group(1)).strip() if tm else ""
    title = re.sub(r"\s*\|\s*LLYCloud.*$", "", title).strip()
    if override_title:
        title = override_title
    cr = re.search(r'title="Created\s+([0-9-]+ [0-9:]+)"', s)
    up = re.search(r'title="Updated\s+([0-9-]+ [0-9:]+)"', s)
    pub = cr.group(1) if cr else ""
    upd = up.group(1) if up else ""
    if not pub:
        pm = re.search(r'article:published_time"\s+content="([^"]+)"', s)
        if pm:
            # 源站本地时区为 UTC+10:30，换算成源站展示日期
            t = dt.datetime.fromisoformat(pm.group(1).replace("Z", "+00:00")) + dt.timedelta(hours=10, minutes=30)
            pub = t.strftime("%Y-%m-%d %H:%M:%S")
    return title, pub, upd


def parse_article(src_slug, override_title=None):
    path = PAGE_DIR / f"{src_slug}.html"
    s = path.read_text(encoding="utf-8", errors="ignore")
    title, pub, upd = parse_meta(s, override_title)
    bd = base.DOMBuilder()
    bd.feed(s)
    bd.close()
    main = base.find_node(bd.root, lambda n: n.attrs.get("id") == "article-container")
    if main is None:
        raise RuntimeError(f"article-container not found in {path}")
    for n in list(walk(main)):
        if n is main:
            continue
        if n.tag in {"script", "style", "svg", "noscript"}:
            base.remove_node(n)
    # 正文第一个 h1 与文章标题重复，删除；其余 h1 作为章节标题保留
    first_h1 = next((n for n in walk(main) if n.tag == "h1"), None)
    if first_h1 is not None:
        base.remove_node(first_h1)
    return main, title, pub, upd


def prepare_doc(src_slug, override_title=None):
    main, title, pub, upd = parse_article(src_slug, override_title)
    mapping = {}
    ordered = []
    for n in walk(main):
        if isinstance(n, base.Node) and n.tag == "img":
            src = (n.attrs.get("data-lazy-src") or n.attrs.get("data-src")
                   or n.attrs.get("data-original") or n.attrs.get("src") or "").strip()
            if not src or src.startswith("data:"):
                continue
            if src.startswith("//"):
                src = "https:" + src
            if src not in mapping:
                ext = "gif" if src.lower().split("?")[0].endswith(".gif") else "webp"
                fname = f"img_{len(mapping) + 1:03d}.{ext}"
                mapping[src] = fname
                ordered.append((src, fname))
    renderer = Renderer(mapping)
    md = renderer.render_document(main)
    return md, ordered, title, pub, upd


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_markdown(out_root, slug, category, tags, md, title, pub, upd):
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    pub_dt = dt.datetime.strptime(pub, "%Y-%m-%d %H:%M:%S")
    upd_dt = dt.datetime.strptime(upd, "%Y-%m-%d %H:%M:%S") if upd else None
    fm = [
        "---",
        f"title: {yaml_str(title)}",
        f"date: {pub_dt.strftime('%Y-%m-%dT%H:%M:%S')}+08:00",
    ]
    if upd_dt and upd_dt > pub_dt:
        fm.append(f"lastmod: {upd_dt.strftime('%Y-%m-%dT%H:%M:%S')}+08:00")
    fm += [
        "categories:",
        f'  - "{category}"',
        "tags: [" + ", ".join(yaml_str(t) for t in tags) + "]",
        "---",
        "",
        md.strip() + "\n",
    ]
    (d / "index.md").write_text("\n".join(fm), encoding="utf-8")


def raw_name_for(url):
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1].split("?")[0])
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    h = hashlib.sha1(url.encode()).hexdigest()[:10]
    return RAW_DIR / f"{h}_{safe}"


def is_gif(url):
    return urllib.parse.urlparse(url).path.lower().endswith(".gif")


def download_one(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return url, None
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
                "Referer": "https://new.llycloud.com/",
                "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8",
            })
            with urllib.request.urlopen(req, timeout=45) as r:
                data = r.read()
                ctype = r.headers.get("Content-Type", "")
            if not data or (b"<html" in data[:200].lower() and not data.startswith((b"\x89PNG", b"GIF8"))):
                raise RuntimeError(f"bad response {ctype}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_suffix(dest.suffix + ".tmp")
            tmp.write_bytes(data)
            tmp.replace(dest)
            return url, None
        except Exception as e:
            if getattr(e, "code", None) in (403, 404):
                return url, "DEAD"
            last = e
            time.sleep(0.8 * (attempt + 1))
    return url, str(last)


def convert_one(url, raw, out):
    if is_gif(url):
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(raw, out)
        return url, None
    if out.exists() and out.stat().st_size > 0:
        return url, None
    out.parent.mkdir(parents=True, exist_ok=True)
    w, _ = base.image_size(raw)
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


def update_tag_names():
    data = json.loads(TAG_NAMES.read_text(encoding="utf-8"))
    for _, _, _, _, tags in DOCS:
        for t in tags:
            data[t.lower()] = t
    TAG_NAMES.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"data/tag_names.json 已更新，共 {len(data)} 个标签")


def main():
    render_only = "--render-only" in sys.argv
    only = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--only=")]
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}
    selected = [d for d in DOCS if not only or d[0] in only or d[1] in only]
    for src_slug, slug, title_override, category, tags in selected:
        md, images, title, pub, upd = prepare_doc(src_slug, title_override)
        if not pub:
            raise RuntimeError(f"missing published date for {src_slug}")
        rendered.append((slug, category, tags, md, title, pub, upd, images, src_slug))
        for url, _ in images:
            all_images[url] = raw_name_for(url)
        print(f"[render] {slug}: {len(md)} chars, {len(images)} imgs, title={title!r}, date={pub}, upd={upd}")
    if only:
        render_only = True

    if render_only:
        for slug, category, tags, md, title, pub, upd, images, src_slug in rendered:
            write_markdown(out_root, slug, category, tags, md, title, pub, upd)
        print(f"预览已写入 {out_root}（{len(rendered)} 篇）")
        return

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(all_images)} unique images ...", flush=True)
    failed = []
    dead = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(download_one, url, path): url for url, path in all_images.items()}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err == "DEAD":
                dead.append(url)
            elif err:
                failed.append((url, err))
            if i % 50 == 0 or i == len(all_images):
                print(f"  downloaded {i}/{len(all_images)} ({time.time()-t0:.0f}s), failed={len(failed)}, dead={len(dead)}", flush=True)
    if dead:
        print("源站图片已失效（将在正文中标注）:")
        for u in dead:
            print(" ", u)
    if failed:
        print("下载失败:")
        for u, e in failed[:30]:
            print(" ", u, e)
        sys.exit(1)
    dead_set = set(dead)

    WEBP_DIR.mkdir(parents=True, exist_ok=True)
    live_images = {u: p for u, p in all_images.items() if u not in dead_set}
    print(f"[convert] {len(live_images)} images ...", flush=True)
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {}
        for url, raw in live_images.items():
            out = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + (".gif" if is_gif(url) else ".webp"))
            futs[ex.submit(convert_one, url, raw, out)] = url
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err:
                failed.append((url, err))
            if i % 50 == 0 or i == len(live_images):
                print(f"  converted {i}/{len(live_images)} ({time.time()-t0:.0f}s), failed={len(failed)}", flush=True)
    if failed:
        print("转换失败:")
        for u, e in failed[:30]:
            print(" ", u, e)
        sys.exit(1)

    total = 0
    for slug, category, tags, md, title, pub, upd, images, src_slug in rendered:
        for url, fname in images:
            if url in dead_set:
                md = re.sub(r"!\[[^\]]*\]\(" + re.escape(fname) + r"\)", "*（原文此处配图已在源站失效）*", md)
        write_markdown(out_root, slug, category, tags, md, title, pub, upd)
        d = out_root / slug
        for url, fname in images:
            if url in dead_set:
                continue
            ext = "gif" if is_gif(url) else "webp"
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + "." + ext)
            shutil.copyfile(src, d / fname)
            total += (d / fname).stat().st_size

    update_tag_names()
    print(f"完成：{len(rendered)} 篇文章，{len(live_images)} 张图片，图片总计 {total/1024/1024:.1f} MB，失效 {len(dead)} 张")


if __name__ == "__main__":
    main()
