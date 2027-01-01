#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入 CSDN 分类 category_11285842（weixin_33669839）的 NSX-T 系列 24 篇。

用法:
    python3 scripts/import_csdn_nsxt.py --render-only   # 仅生成 Markdown 到 /tmp/nsxt_md 预览
    python3 scripts/import_csdn_nsxt.py                 # 完整导入（下载图片、转 WebP、写入 content/posts/）
"""
import concurrent.futures
import hashlib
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

PAGE_DIR = Path("/tmp/csdn_posts")
RAW_DIR = Path("/tmp/csdn_nsxt_raw")
WEBP_DIR = Path("/tmp/csdn_nsxt_webp")
PREVIEW_DIR = Path("/tmp/nsxt_md")
POSTS_DIR = SCRIPT_DIR.parent / "content" / "posts"

SERIES_NAME = "NSX-T 系列"
CATEGORY = "network"
BASE_TAGS = ["VMware", "NSX-T", "NSX", "网络"]

# pid, 源站日期, 归档标题, slug, 额外标签
DOCS = [
    ("119698408", "2021-08-14 12:09:05", "架构和部署", "nsx-t-series-01-architecture-deployment", ["架构", "部署"]),
    ("119699429", "2021-08-14 12:45:54", "初始化配置", "nsx-t-series-02-initial-configuration", ["部署"]),
    ("119699238", "2021-08-14 12:31:47", "添加计算管理器", "nsx-t-series-03-add-compute-manager", ["计算管理器"]),
    ("119699556", "2021-08-14 13:09:59", "配置 NSX Manager 集群", "nsx-t-series-04-manager-cluster", ["集群"]),
    ("119699785", "2021-08-14 13:32:08", "创建传输区域", "nsx-t-series-05-transport-zones", ["传输区域"]),
    ("119700004", "2021-08-14 14:05:23", "准备配置文件", "nsx-t-series-06-transport-node-profiles", ["配置文件"]),
    ("119700365", "2021-08-14 14:13:11", "为主机传输节点配置 NSX", "nsx-t-series-07-host-transport-nodes", ["传输节点"]),
    ("119700496", "2021-08-14 14:34:43", "添加 Edge 节点和配置 Edge 集群", "nsx-t-series-08-edge-nodes-cluster", ["Edge"]),
    ("119700839", "2021-08-14 15:04:39", "创建分段", "nsx-t-series-09-segments", ["分段"]),
    ("119701434", "2021-08-14 15:35:13", "添加和配置 T0 网关", "nsx-t-series-10-tier0-gateway", ["Tier-0", "网关"]),
    ("119701788", "2021-08-16 09:11:05", "添加和配置 T1 网关", "nsx-t-series-11-tier1-gateway", ["Tier-1", "网关"]),
    ("120047269", "2021-09-01 19:51:06", "分段 L2 桥接到物理网络", "nsx-t-series-12-l2-bridge", ["L2 桥接"]),
    ("120047631", "2021-09-01 20:20:47", "配置东西向分布式防火墙", "nsx-t-series-13-distributed-firewall-east-west", ["分布式防火墙"]),
    ("120056543", "2021-09-02 11:12:00", "配置南北向网关防火墙", "nsx-t-series-14-gateway-firewall-north-south", ["网关防火墙"]),
    ("120058207", "2021-09-02 12:52:57", "配置 URL 分析服务", "nsx-t-series-15-url-analysis", ["URL 分析"]),
    ("120048579", "2021-09-01 21:49:09", "配置 NAT 服务", "nsx-t-series-16-nat", ["NAT"]),
    ("120049946", "2021-09-01 22:57:35", "配置网关 DHCP 服务", "nsx-t-series-17-gateway-dhcp", ["DHCP"]),
    ("120059406", "2021-09-02 15:26:59", "配置内联负载均衡服务（LB）", "nsx-t-series-18-inline-load-balancer", ["负载均衡"]),
    ("120066020", "2021-09-03 10:24:52", "配置单臂负载均衡服务（LB）", "nsx-t-series-19-one-arm-load-balancer", ["负载均衡"]),
    ("120772029", "2021-10-14 21:33:52", "配置分布式 IPS/IDS 服务", "nsx-t-series-20-distributed-ips-ids", ["IPS", "IDS"]),
    ("120077376", "2021-09-03 13:06:20", "安装配置 Intelligence 设备", "nsx-t-series-21-intelligence-appliance", ["Intelligence"]),
    ("120081579", "2021-09-03 15:21:04", "配置 Syslog 服务", "nsx-t-series-22-syslog", ["Syslog"]),
    ("120533304", "2021-09-28 17:29:52", "备份与恢复", "nsx-t-series-23-backup-restore", ["备份", "恢复"]),
    ("120566286", "2021-10-01 10:21:27", "升级 NSX-T 软件版本", "nsx-t-series-24-upgrade", ["升级"]),
]


def walk(node):
    yield node
    for c in node.children:
        if isinstance(c, base.Node):
            yield from walk(c)


class Renderer(base.Renderer):
    def img_md(self, node):
        src = node.attrs.get("src", "").strip()
        if src.startswith("//"):
            src = "https:" + src
        local = self.img_map.get(src, src)
        alt = re.sub(r"\s+", " ", node.attrs.get("alt", "")).strip()
        if not alt or len(alt) > 45:
            alt = "图片"
        return f"![{alt}]({local})"

    def render_document(self, main):
        # 正文标题均为 h4，统一提升为 h2
        md = self.render_blocks(main.children, -2)
        out = []
        for line in md.split("\n"):
            line = re.sub(r"^(#{2,6})\s*<strong>(.*?)</strong>\s*$", r"\1 \2", line)
            parts = re.split(r"(!\[[^\]]*\]\([^)]*\))", line)
            if len(parts) > 1 and any(p.strip() for p in parts[::2]):
                out.append("\n\n".join(p.strip() for p in parts if p.strip()))
            else:
                out.append(line)
        return "\n".join(out)


def parse_article(pid):
    path = PAGE_DIR / f"{pid}.html"
    if not path.exists():
        raise RuntimeError(f"missing cached page {path}")
    bd = base.DOMBuilder()
    bd.feed(path.read_text(encoding="utf-8", errors="ignore"))
    bd.close()
    main = base.find_node(bd.root, lambda n: n.attrs.get("id") == "content_views")
    if main is None:
        raise RuntimeError(f"content_views not found in {path}")
    for n in list(walk(main)):
        if n is main:
            continue
        if n.tag in {"script", "style", "svg"}:
            base.remove_node(n)
        elif n.tag == "div" and any("recommend" in c or "hide-preCode" in c for c in n.classes()):
            base.remove_node(n)
    return main


def prepare_doc(pid):
    main = parse_article(pid)
    mapping = {}
    ordered = []
    for n in walk(main):
        if n.tag == "img":
            src = n.attrs.get("src", "").strip()
            if src.startswith("//"):
                src = "https:" + src
            if src and src not in mapping:
                fname = f"img_{len(mapping) + 1:03d}.webp"
                mapping[src] = fname
                ordered.append((src, fname))
    renderer = Renderer(mapping)
    md = renderer.render_document(main)
    return md, ordered


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def post_title(order, short):
    return f"{SERIES_NAME}：第 {order:02d} 部分 - {short}"


def write_markdown(out_root, order, slug, short, date_str, tags, md):
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    date = date_str.replace(" ", "T") + "+08:00"
    fm = [
        "---",
        f"title: {yaml_str(post_title(order, short))}",
        f"date: {date}",
        "categories:",
        f'  - "{CATEGORY}"',
        "tags: [" + ", ".join(yaml_str(t) for t in tags) + "]",
        f"series: [{yaml_str(SERIES_NAME)}]",
        f"series_order: {order}",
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


def download_one(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return url, None
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
                "Referer": "https://blog.csdn.net/",
                "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8",
            })
            with urllib.request.urlopen(req, timeout=45) as r:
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
            time.sleep(1.0 * (attempt + 1))
    return url, str(last)


def convert_one(url, raw, out):
    if out.exists() and out.stat().st_size > 0:
        return url, None
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp.webp")
    cmd = ["/opt/homebrew/bin/cwebp", "-q", "82", "-mt", "-quiet", str(raw), "-o", str(tmp)]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 or not tmp.exists() or tmp.stat().st_size == 0:
        return url, r.stderr.decode(errors="replace")[:200]
    tmp.replace(out)
    return url, None


def main():
    render_only = "--render-only" in sys.argv
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}
    for order, (pid, date_str, short, slug, extra_tags) in enumerate(DOCS, 1):
        md, images = prepare_doc(pid)
        tags = BASE_TAGS + [t for t in extra_tags if t not in BASE_TAGS]
        rendered.append((order, slug, short, date_str, tags, md, images))
        for url, _ in images:
            all_images[url] = raw_name_for(url)
        print(f"[render] {order:02d} {slug}: {len(md)} chars, {len(images)} imgs")

    if render_only:
        for order, slug, short, date_str, tags, md, images in rendered:
            write_markdown(out_root, order, slug, short, date_str, tags, md)
        print(f"预览已写入 {out_root}，共 {len(rendered)} 篇，{len(all_images)} 张唯一图片")
        return

    # 1) 下载图片
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(all_images)} unique images ...")
    failed = []
    t0 = time.time()
    # CSDN 图片 CDN 并发不宜过高，顺序 4 线程
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(download_one, url, path): url for url, path in all_images.items()}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err:
                failed.append((url, err))
            if i % 30 == 0 or i == len(all_images):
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
    for order, slug, short, date_str, tags, md, images in rendered:
        write_markdown(out_root, order, slug, short, date_str, tags, md)
        d = out_root / slug
        for url, fname in images:
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
            shutil.copyfile(src, d / fname)

    total = sum((out_root / slug / fname).stat().st_size
                for order, slug, short, date_str, tags, md, images in rendered
                for url, fname in images)
    print(f"完成：{len(rendered)} 篇文章，{len(all_images)} 张图片，图片总计 {total/1024/1024:.1f} MB")


if __name__ == "__main__":
    main()
