#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入 blog.halfcoffee.com 上独立的 VMware / PowerCLI 文章为普通博客文章。

用法:
    python3 scripts/import_halfcoffee_standalone.py --render-only   # 仅生成 Markdown 到 /tmp/hc_standalone_md 预览
    python3 scripts/import_halfcoffee_standalone.py                 # 完整导入（下载并转换图片、写入 content/posts/<slug>/）
"""
import concurrent.futures
import hashlib
import json
import shutil
import sys
import time
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import import_halfcoffee_avi as base  # noqa: E402

PAGE_DIR = Path("/tmp/half_hc_standalone_pages")
RAW_DIR = Path("/tmp/half_hc_standalone_raw")
WEBP_DIR = Path("/tmp/half_hc_standalone_webp")
PREVIEW_DIR = Path("/tmp/hc_standalone_md")
POSTS_DIR = Path(__file__).resolve().parent.parent / "content" / "posts"

SOURCE_BASE = "https://blog.halfcoffee.com/docs/vmware"
CATEGORY = "network"
DATE = "2026-12-21T00:00:00+08:00"

# (source 相对路径, 目标 slug, 标题, tags)
DOCS = [
    (
        "nsxt/nsxvpc",
        "nsxvpc",
        "NSX VPC 管理逻辑",
        ["NSX", "NSX-T", "VPC", "多租户", "网络"],
    ),
    (
        "powercli",
        "powercli",
        "PowerCLI 脚本收藏",
        ["PowerCLI", "VMware", "PowerShell", "自动化"],
    ),
    ("powercli/install", "powercli-install", "PowerCLI 安装", ["PowerCLI", "VMware", "PowerShell"]),
    ("powercli/powercliperformance", "powercli-performance", "PowerCLI 性能优化", ["PowerCLI", "VMware", "PowerShell"]),
    ("powercli/nsxt", "powercli-nsxt", "PowerCLI NSX-T 相关", ["PowerCLI", "NSX-T", "VMware"]),
    ("powercli/ssh", "powercli-ssh", "PowerCLI 配置 SSH 服务", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/ntp", "powercli-ntp", "PowerCLI 配置 NTP 服务", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/dns", "powercli-dns", "PowerCLI 配置 DNS 服务", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/vswitchactivenic", "powercli-vswitch-active-nic", "PowerCLI 配置 vSwitch 活动网卡", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/addvswitchandportgroup", "powercli-add-vswitch-and-portgroup", "PowerCLI 添加 vSwitch 及端口组", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/vSwitchSecurity", "powercli-vswitch-security", "PowerCLI 设置 vSwitch 安全策略", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/getesxihardwareinfo", "powercli-get-esxi-hardware-info", "PowerCLI 获取硬件信息", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/getvmkip", "powercli-get-vmkernel-ip", "PowerCLI 获取 VMKernel IP 地址", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/batchsetupvmk", "powercli-batch-setup-vmkernel", "PowerCLI 批量创建 VMKernel", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/setupsyslog", "powercli-setup-syslog", "PowerCLI 配置 Syslog 服务", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/collectiodevices", "powercli-collect-io-devices", "PowerCLI 收集 IO 设备信息", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/installvib", "powercli-install-vib", "PowerCLI 安装 VIB", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/clearipmilogs", "powercli-clear-ipmi-logs", "PowerCLI 清除 IPMI 日志", ["PowerCLI", "VMware", "ESXi"]),
    ("powercli/gethostname", "powercli-get-hostname", "PowerCLI 检查 HOSTNAME 配置", ["PowerCLI", "VMware", "ESXi"]),
]


def fetch_page(source_path):
    path = PAGE_DIR / (source_path.replace("/", "__") + ".html")
    if not path.exists():
        url = f"{SOURCE_BASE}/{source_path}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(r.read())
    return path


def render_doc(source_path, title):
    path = fetch_page(source_path)
    main = base.parse_page(path)
    base.clean_tree(main, title)
    img_map, ordered = base.classify_doc_images(main, source_path)
    renderer = base.Renderer(img_map)
    md = renderer.render_document(main)
    # 源站内部文档链接改为导入后的站内文章链接
    url_map = {f"{SOURCE_BASE}/{src}": f"/posts/{slug}/" for src, slug, _, _ in DOCS}
    url_map[f"{SOURCE_BASE}/powercli/"] = "/posts/powercli/"
    for old in sorted(url_map, key=len, reverse=True):
        md = md.replace(old, url_map[old])
    if source_path == "powercli":
        md = md.replace("## Table of contents", "## 文章目录")
    return md, ordered


def write_markdown(out_root, slug, title, tags, md):
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    fm = [
        "---",
        f"title: {base.yaml_str(title)}",
        f"date: {DATE}",
        f"lastmod: {DATE}",
        "categories:",
        f'  - "{CATEGORY}"',
        "tags: [" + ", ".join(base.yaml_str(t) for t in tags) + "]",
        "---",
        "",
        md.strip() + "\n",
    ]
    (d / "index.md").write_text("\n".join(fm), encoding="utf-8")


def main():
    render_only = "--render-only" in sys.argv
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}
    for source_path, slug, title, tags in DOCS:
        md, images = render_doc(source_path, title)
        rendered.append((slug, title, tags, md, images))
        for url, _ in images:
            all_images[url] = base.raw_name_for(url)
        print(f"[render] {slug}: {len(md)} chars, {len(images)} imgs")

    if render_only:
        for slug, title, tags, md, images in rendered:
            write_markdown(out_root, slug, title, tags, md)
        print(f"预览已写入 {out_root}")
        return

    # 1) 下载图片
    base.RAW_DIR = RAW_DIR
    base.WEBP_DIR = WEBP_DIR
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(all_images)} unique images ...")
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(base.download_one, url, path): url for url, path in all_images.items()}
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
            futs[ex.submit(base.convert_one, url, raw, out)] = url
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
    for slug, title, tags, md, images in rendered:
        write_markdown(out_root, slug, title, tags, md)
        d = out_root / slug
        for url, fname in images:
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp")
            shutil.copyfile(src, d / fname)

    total = sum((out_root / slug / fname).stat().st_size
                for slug, title, tags, md, images in rendered
                for url, fname in images)
    print(f"完成：{len(rendered)} 篇文章，{len(all_images)} 张图片，图片总计 {total/1024/1024:.1f} MB")


if __name__ == "__main__":
    main()
