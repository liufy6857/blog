#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入博客园 SkyBiuBiu（https://www.cnblogs.com/Skybiubiu）精选 29 篇技术文章。

用法:
    python3 scripts/import_cnblogs_skybiubiu.py --render-only   # 仅生成 Markdown 到 /tmp/sky_md 预览
    python3 scripts/import_cnblogs_skybiubiu.py                 # 完整导入（下载图片、转 WebP、写入 content/posts/）
    python3 scripts/import_cnblogs_skybiubiu.py --only=15751028 # 仅处理指定 pid
"""
import concurrent.futures
import hashlib
import html
import json
import re
import shutil
import ssl
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import import_halfcoffee_avi as base  # noqa: E402
import format_cjk  # noqa: E402

BASE_URL = "https://www.cnblogs.com/Skybiubiu"
AUTHOR = "SkyBiuBiu"
SOURCE_NAME = "博客园 · SkyBiuBiu"
PAGE_DIR = Path("/tmp/sky_pages")
RAW_DIR = Path("/tmp/sky_raw")
WEBP_DIR = Path("/tmp/sky_webp")
PREVIEW_DIR = Path("/tmp/sky_md")
POSTS_DIR = SCRIPT_DIR.parent / "content" / "posts"

K8S_SERIES = "Kubernetes 入门系列"
DOCKER_SERIES = "Docker 入门系列"
OPENSTACK_SERIES = "OpenStack 核心组件"
ANSIBLE_SERIES = "Ansible 自动化运维"
HCIE_VIRT_SERIES = "HCIE-Cloud 虚拟化"
DR_SERIES = "云计算灾备"

# pid, slug, title, category, series, series_order, tags
DOCS = [
    # Kubernetes 入门系列（源站第 3 章未发布）
    ("15751028", "kubernetes-introduction", "Kubernetes - 介绍（第1章）", "cloud-native", K8S_SERIES, 1,
     ["Kubernetes", "K8S", "云原生", "容器", "架构"]),
    ("15754208", "kubernetes-cluster-setup", "Kubernetes - 集群搭建（第2章）", "cloud-native", K8S_SERIES, 2,
     ["Kubernetes", "K8S", "云原生", "kubeadm", "集群", "部署"]),
    ("15986378", "kubernetes-quickstart", "Kubernetes - 实战入门（第4章）", "cloud-native", K8S_SERIES, 4,
     ["Kubernetes", "K8S", "云原生", "Namespace", "Pod", "Deployment", "Service"]),
    ("16055556", "kubernetes-pod", "Kubernetes - Pod详解（第5章）", "cloud-native", K8S_SERIES, 5,
     ["Kubernetes", "K8S", "云原生", "Pod", "容器"]),
    ("16198786", "kubernetes-pod-controllers", "Kubernetes - Pod控制器详解（第6章）", "cloud-native", K8S_SERIES, 6,
     ["Kubernetes", "K8S", "云原生", "Pod", "控制器", "Deployment"]),
    ("16392582", "kubernetes-service", "Kubernetes - Service详解（第7章）", "cloud-native", K8S_SERIES, 7,
     ["Kubernetes", "K8S", "云原生", "Service", "网络", "负载均衡"]),
    ("16405483", "kubernetes-storage", "Kubernetes - 数据存储（第8章）", "cloud-native", K8S_SERIES, 8,
     ["Kubernetes", "K8S", "云原生", "存储", "Volume", "PVC"]),

    # Docker 入门系列
    ("15659478", "docker-introduction", "Docker - 简介", "cloud-native", DOCKER_SERIES, 1,
     ["Docker", "容器", "云原生", "虚拟化"]),
    ("15673175", "docker-image-principles", "Docker - 镜像原理", "cloud-native", DOCKER_SERIES, 2,
     ["Docker", "容器", "云原生", "镜像", "OverlayFS"]),
    ("15665314", "docker-image", "Docker - 镜像", "cloud-native", DOCKER_SERIES, 3,
     ["Docker", "容器", "云原生", "镜像", "Dockerfile"]),

    # OpenStack
    ("16561169", "openstack-guide", "OpenStack 这一篇就够了！", "virtualization", None, 0,
     ["OpenStack", "云计算", "Keystone", "Glance", "Nova", "Neutron", "Cinder", "Swift"]),
    ("14701775", "openstack-keystone", "OpenStack - Keystone", "virtualization", OPENSTACK_SERIES, 1,
     ["OpenStack", "Keystone", "认证", "云计算"]),
    ("14705950", "openstack-rabbitmq", "OpenStack - RabbitMQ", "virtualization", OPENSTACK_SERIES, 2,
     ["OpenStack", "RabbitMQ", "消息队列", "云计算"]),
    ("14719271", "openstack-neutron", "OpenStack - Neutron", "network", OPENSTACK_SERIES, 3,
     ["OpenStack", "Neutron", "网络虚拟化", "SDN"]),
    ("14614288", "openstack-swift", "OpenStack - Swift", "storage", OPENSTACK_SERIES, 4,
     ["OpenStack", "Swift", "对象存储", "分布式存储"]),
    ("14482011", "openstack-packstack-all-in-one", "OpenStack All in one 单节点部署（Packstack 安装）", "virtualization", None, 0,
     ["OpenStack", "Packstack", "部署", "云计算"]),

    # Linux / 存储
    ("14979190", "ansible-basics", "Ansible 自动化运维① - 入门知识", "linux", ANSIBLE_SERIES, 1,
     ["Ansible", "自动化运维", "Linux", "Playbook"]),
    ("15387809", "ansible-tools-modules", "Ansible 自动化运维② - 工具与模块", "linux", ANSIBLE_SERIES, 2,
     ["Ansible", "自动化运维", "Linux", "模块"]),
    ("14616684", "lvm-guide", "逻辑卷管理 LVM", "storage", None, 0,
     ["Linux", "LVM", "逻辑卷", "存储"]),
    ("16120609", "iptables-firewall", "iptables 防火墙", "linux", None, 0,
     ["Linux", "iptables", "防火墙", "netfilter"]),
    ("16141200", "rhel-stratis-vdo", "红帽高级存储功能：Stratis 与 VDO", "storage", None, 0,
     ["Linux", "Stratis", "VDO", "RHEL", "存储"]),
    ("15233709", "linux-disk-partitioning", "使用三种分区工具进行分区", "linux", None, 0,
     ["Linux", "分区", "fdisk", "parted", "存储"]),

    # HCIE-Cloud / 云计算基础
    ("14527171", "hcie-cloud-compute-virtualization", "HCIE-Cloud 计算虚拟化", "virtualization", HCIE_VIRT_SERIES, 1,
     ["华为", "HCIE", "云计算", "虚拟化", "CPU虚拟化"]),
    ("14589328", "hcie-cloud-network-virtualization", "HCIE-Cloud 网络虚拟化", "network", HCIE_VIRT_SERIES, 2,
     ["华为", "HCIE", "云计算", "网络虚拟化", "SDN"]),
    ("14532841", "hcie-cloud-storage-virtualization", "HCIE-Cloud 存储虚拟化", "storage", HCIE_VIRT_SERIES, 3,
     ["华为", "HCIE", "云计算", "存储虚拟化", "存储"]),
    ("14668606", "hcie-cloud-kvm-virtualization", "HCIE-Cloud 云计算运营 - KVM 虚拟化技术", "virtualization", None, 0,
     ["华为", "HCIE", "KVM", "虚拟化", "QEMU", "Libvirt"]),
    ("14992848", "disaster-recovery-basics", "HCIE-Cloud 云计算灾备 - 灾备通识", "storage", DR_SERIES, 1,
     ["华为", "HCIE", "灾备", "备份", "容灾", "RPO", "RTO"]),
    ("15000268", "huawei-disaster-recovery", "HCIE-Cloud 云计算灾备 - 华为灾备技术", "storage", DR_SERIES, 2,
     ["华为", "HCIE", "eBackup", "BCManager", "eReplication", "灾备"]),
    ("14632299", "file-block-object-storage", "浅谈文件存储、块存储与对象存储", "storage", None, 0,
     ["存储", "文件存储", "块存储", "对象存储", "分布式存储"]),
]

PID_TO_SLUG = {pid: slug for pid, slug, *_ in DOCS}
PID_TO_URL = {pid: f"{BASE_URL}/p/{pid}.html" for pid in PID_TO_SLUG}

# 源站折叠块按块级元素渲染
base.BLOCK_TAGS.update({"details", "summary"})


def walk(node):
    yield node
    for c in node.children:
        if isinstance(c, base.Node):
            yield from walk(c)


class Renderer(base.Renderer):
    def img_md(self, node):
        src = (node.attrs.get("src") or "").strip()
        if src.startswith("//"):
            src = "https:" + src
        local = self.img_map.get(src, src)
        alt = re.sub(r"\s+", " ", node.attrs.get("alt", "")).strip()
        if not alt or len(alt) > 45:
            alt = "图片"
        alt = alt.replace("]", "\\]")
        return f"![{alt}]({local})"

    def code_block(self, node, lang=""):
        pre = node if node.tag == "pre" else base.find_node(node, lambda n: n.tag == "pre")
        if pre is None:
            pre = node
        if not lang:
            classes = pre.classes()
            code = base.find_node(pre, lambda n: n.tag == "code")
            if code is not None:
                classes = classes + code.classes()
            for cls in classes:
                if cls.startswith("language-"):
                    lang = cls[len("language-"):]
                    break
        code = pre.text().replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
        if code.startswith("\n"):
            code = code[1:]
        lang = {"shell": "bash", "sh": "bash", "zsh": "bash"}.get(lang, lang)
        longest = max([len(m) for m in re.findall(r"`+", code)] + [0])
        fence = "`" * max(3, longest + 1)
        return f"{fence}{lang}\n{code}\n{fence}"

    def inline_node(self, node):
        if isinstance(node, base.Node) and node.tag == "a":
            href = node.attrs.get("href", "").strip()
            m = re.match(r"https?://www\.cnblogs\.com/Skybiubiu/p/(\d+)(?:\.html)?/?(?:#(.*))?$", href, re.I)
            if m and m.group(1) in PID_TO_SLUG:
                href = f"/posts/{PID_TO_SLUG[m.group(1)]}/"
                if m.group(2):
                    href += "#" + m.group(2)
                inner = self.inline_children(node).strip() or href
                return f"[{inner}]({href})"
        return super().inline_node(node)

    def render_block(self, node, heading_delta=0):
        if node.tag in ("h1", "h2", "h3", "h4", "h5", "h6") and not node.text().strip():
            return ""
        if node.tag == "summary":
            txt = self.inline_children(node).strip()
            return f"**{txt}**" if txt else ""
        return super().render_block(node, heading_delta)

    def render_document(self, main):
        headings = [n for n in walk(main) if isinstance(n, base.Node) and n.tag in ("h1", "h2", "h3", "h4", "h5", "h6") and n.text().strip()]
        min_level = min([int(h.tag[1]) for h in headings] + [2])
        delta = 2 - min_level
        md = self.render_blocks(main.children, delta)
        out = []
        for line in md.split("\n"):
            line = re.sub(r"^(#{2,6})\s*<strong>(.*?)</strong>\s*$", r"\1 \2", line)
            parts = re.split(r"(!\[[^\]]*\]\([^)]*\))", line)
            if len(parts) > 1 and any(p.strip() for p in parts[::2]):
                out.append("\n\n".join(p.strip() for p in parts if p.strip()))
            else:
                out.append(line)
        return "\n".join(out)


def fetch_page(pid):
    path = PAGE_DIR / f"{pid}.html"
    if path.exists() and path.stat().st_size > 5000:
        return path
    url = f"{BASE_URL}/p/{pid}.html"
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read().decode("utf-8", "ignore")
            if 'id="cnblogs_post_body"' not in data:
                raise RuntimeError("post body not found (可能需要访问密码)")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data, encoding="utf-8")
            return path
        except Exception as e:
            last = e
            time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"cannot fetch {pid}: {last}")


def parse_meta(s):
    tm = re.search(r'<a[^>]*id="cb_post_title_url"[^>]*>(.*?)</a>', s, re.S)
    if not tm:
        tm = re.search(r"<title>(.*?)</title>", s, re.S)
    title = html.unescape(re.sub(r"<[^>]+>", " ", tm.group(1)))
    title = re.sub(r"\s+", " ", title).strip()
    suffix = f" - {AUTHOR} - 博客园"
    if title.endswith(suffix):
        title = title[:-len(suffix)].strip()
    dm = re.search(r'<span[^>]*id="post-date"[^>]*>(.*?)</span>', s, re.S)
    pub = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", dm.group(1)))).strip()
    dm2 = re.search(r'<span[^>]*id="post-date"[^>]*data-date-updated="([^"]+)"', s)
    upd = dm2.group(1).strip() if dm2 else ""
    return title, pub, upd


def parse_article(pid):
    path = fetch_page(pid)
    s = path.read_text(encoding="utf-8", errors="ignore")
    title, pub, upd = parse_meta(s)
    bd = base.DOMBuilder()
    bd.feed(s)
    bd.close()
    main = base.find_node(bd.root, lambda n: n.attrs.get("id") == "cnblogs_post_body")
    if main is None:
        raise RuntimeError(f"cnblogs_post_body not found in {path}")
    for n in list(walk(main)):
        if n is main:
            continue
        if n.tag in {"script", "style", "svg", "iframe", "noscript"}:
            base.remove_node(n)
        elif n.tag == "div" and any(c in ("toc", "clear") for c in n.classes()):
            base.remove_node(n)
    return main, title, pub, upd


def image_ext(url):
    path = urllib.parse.urlparse(url).path.lower()
    if path.endswith(".gif"):
        return "gif"
    if path.endswith(".svg"):
        return "svg"
    return "webp"


def prepare_doc(pid):
    main, title, pub, upd = parse_article(pid)
    mapping = {}
    ordered = []
    for n in walk(main):
        if isinstance(n, base.Node) and n.tag == "img":
            src = (n.attrs.get("src") or "").strip()
            if not src:
                continue
            if src.startswith("//"):
                src = "https:" + src
            if src not in mapping:
                ext = image_ext(src)
                fname = f"img_{len(mapping) + 1:03d}.{ext}"
                mapping[src] = fname
                ordered.append((src, fname))
    renderer = Renderer(mapping)
    md = renderer.render_document(main)
    return md, ordered, title, pub, upd


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_markdown(out_root, doc, pid, md, pub, upd):
    _, slug, title, category, series, order, tags = doc
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    date = pub.replace(" ", "T") + ":00+08:00"
    fm = [
        "---",
        f"title: {yaml_str(title)}",
        f"date: {date}",
    ]
    if upd and upd != pub:
        fm.append(f"lastmod: {upd.replace(' ', 'T')}:00+08:00")
    fm += [
        "categories:",
        f'  - "{category}"',
        "tags: [" + ", ".join(yaml_str(t) for t in tags) + "]",
    ]
    if series:
        fm.append(f"series: [{yaml_str(series)}]")
        fm.append(f"series_order: {order}")
    fm += [
        f"source_name: {yaml_str(SOURCE_NAME)}",
        f"source_url: {yaml_str(PID_TO_URL[pid])}",
        "---",
        "",
    ]
    raw = "\n".join(fm) + md.strip() + "\n"
    # 统一中文与英文/数字之间的空格排版（跳过 front matter 与代码块）
    raw = format_cjk.process(raw)
    (d / "index.md").write_text(raw, encoding="utf-8")


def raw_name_for(url):
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1].split("?")[0])
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    h = hashlib.sha1(url.encode()).hexdigest()[:10]
    return RAW_DIR / f"{h}_{safe}"


def download_one(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return url, None
    last = None
    referers = [BASE_URL + "/", "https://www.cnblogs.com/", None]
    for attempt in range(6):
        ref = referers[min(attempt, len(referers) - 1)]
        try:
            headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
                       "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8"}
            if ref:
                headers["Referer"] = ref
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=45) as r:
                    data = r.read()
                    ctype = r.headers.get("Content-Type", "")
            except (ssl.SSLError, urllib.error.URLError) as e:
                # 个别外部图床证书过期，仅对图片下载跳过证书校验
                reason = getattr(e, "reason", e)
                if isinstance(reason, ssl.SSLError) or "CERTIFICATE_VERIFY_FAILED" in str(e):
                    with urllib.request.urlopen(req, timeout=45, context=ssl._create_unverified_context()) as r:
                        data = r.read()
                        ctype = r.headers.get("Content-Type", "")
                else:
                    raise
            if not data:
                raise RuntimeError("empty response")
            head = data[:400].lstrip().lower()
            is_svg = b"<svg" in head
            is_img = data.startswith((b"\x89PNG", b"\xff\xd8\xff", b"GIF8")) or data[:4] == b"RIFF"
            if not (is_img or is_svg) and ("<html" in head or "text/html" in ctype):
                raise RuntimeError(f"bad response {ctype}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_suffix(dest.suffix + ".tmp")
            tmp.write_bytes(data)
            tmp.replace(dest)
            return url, None
        except Exception as e:
            if getattr(e, "code", None) == 404:
                return url, "DEAD"
            last = e
            time.sleep(0.7 * (attempt + 1))
    return url, str(last)


def convert_one(url, raw, out):
    if image_ext(url) in ("gif", "svg"):
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(raw, out)
        return url, None
    if out.exists() and out.stat().st_size > 0:
        return url, None
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        w, _ = base.image_size(raw)
    except Exception:
        w = 0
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


def main():
    render_only = "--render-only" in sys.argv
    only = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--only=")]
    selected = [d for d in DOCS if not only or d[0] in only]
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}
    for doc in selected:
        pid = doc[0]
        md, images, src_title, pub, upd = prepare_doc(pid)
        if not pub:
            raise RuntimeError(f"missing published date for {pid}")
        rendered.append((doc, pid, md, pub, upd, images))
        for url, _ in images:
            all_images[url] = raw_name_for(url)
        print(f"[render] {pid} {doc[1]}: {len(md)} chars, {len(images)} imgs, pub={pub}, src={src_title[:36]}")
    if only:
        render_only = True

    if render_only:
        for doc, pid, md, pub, upd, images in rendered:
            write_markdown(out_root, doc, pid, md, pub, upd)
        print(f"预览已写入 {out_root}（{len(rendered)} 篇）")
        return

    # 1) 下载图片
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

    # 2) 转换 WebP（GIF / SVG 保留原格式）
    WEBP_DIR.mkdir(parents=True, exist_ok=True)
    live_images = {u: p for u, p in all_images.items() if u not in dead_set}
    print(f"[convert] {len(live_images)} images ...", flush=True)
    failed = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {}
        for url, raw in live_images.items():
            ext = image_ext(url)
            out = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + "." + ext)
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

    # 3) 写入 Markdown + 拷贝图片
    total = 0
    for doc, pid, md, pub, upd, images in rendered:
        for url, fname in images:
            if url in dead_set:
                md = re.sub(r"!\[[^\]]*\]\(" + re.escape(fname) + r"\)", "*（原文此处配图已在源站失效）*", md)
        write_markdown(out_root, doc, pid, md, pub, upd)
        d = out_root / doc[1]
        for url, fname in images:
            if url in dead_set:
                continue
            ext = image_ext(url)
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + "." + ext)
            shutil.copyfile(src, d / fname)
            total += (d / fname).stat().st_size

    print(f"完成：{len(rendered)} 篇文章，{len(live_images)} 张图片，图片总计 {total/1024/1024:.1f} MB，失效 {len(dead)} 张")


if __name__ == "__main__":
    main()
