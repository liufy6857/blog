#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导入博客园 JUNIOR_MU（https://www.cnblogs.com/juniormu）全部 91 篇文章。

用法:
    python3 scripts/import_cnblogs_juniormu.py --render-only   # 仅生成 Markdown 到 /tmp/cnb_md 预览
    python3 scripts/import_cnblogs_juniormu.py                 # 完整导入（下载图片、转 WebP、写入 content/posts/）
"""
import concurrent.futures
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

BASE_URL = "https://www.cnblogs.com/juniormu"
PAGE_DIR = Path("/tmp/cnb_pages")
RAW_DIR = Path("/tmp/cnb_raw")
WEBP_DIR = Path("/tmp/cnb_webp")
PREVIEW_DIR = Path("/tmp/cnb_md")
POSTS_DIR = SCRIPT_DIR.parent / "content" / "posts"

VCF_SERIES = "VMware Cloud Foundation 部署"
VSAN_SERIES = "vSAN Data Protection"

# pid, slug, category, series, series_order
DOCS = [
    ("18125471", "vmware-product-versions-build-numbers", "virtualization", None, 0),
    ("18996824", "vsphere-live-patch-upgrade", "virtualization", None, 0),
    ("18821448", "esxi-8-u3e-free", "virtualization", None, 0),
    ("18795745", "vsan-performance-stats-master-election", "storage", None, 0),
    ("18783550", "vcf-shutdown-startup-order", "virtualization", None, 0),
    ("18783038", "vcf-5-2-1-1", "virtualization", None, 0),
    ("18777951", "vcf-component-password-expired", "virtualization", None, 0),
    ("18760474", "vmware-deepseek-r1-cpu", "virtualization", None, 0),
    ("18747419", "vmware-product-suites-2025", "virtualization", None, 0),
    ("18401441", "vcenter-disk-resize", "virtualization", None, 0),
    ("18593184", "vcf-password-policy", "virtualization", None, 0),
    ("18592357", "vcf-component-user-password", "virtualization", None, 0),
    ("18592046", "vcf-diagnostic-tool-sddc-manager", "virtualization", None, 0),
    ("18579648", "vcf-async-patch", "virtualization", None, 0),
    ("18578194", "vcf-restore-sddc-manager-images-missing", "virtualization", None, 0),
    ("18572256", "vcf-rdu-update-vcenter", "virtualization", None, 0),
    ("18567405", "vsan-9-new-features", "storage", None, 0),
    ("18541767", "vcf-restore-sddc-manager-config-backup", "virtualization", None, 0),
    ("18541303", "vmware-workstation-fusion-free-all-users", "virtualization", None, 0),
    ("18519846", "broadcom-restore-vsphere-enterprise-plus", "virtualization", None, 0),
    ("18500246", "vcf-obtu-offline-depot", "virtualization", None, 0),
    ("18493065", "vcf-powershell-sddc-manager-packages", "virtualization", None, 0),
    ("18468546", "vcf-update-sddc-manager", "virtualization", None, 0),
    ("18460035", "vcf-5-1-upgrade-5-2", "virtualization", None, 0),
    ("18462161", "vcf-remove-network-pool-failed", "virtualization", None, 0),
    ("18456023", "vsphere-9-vlcm-improvements", "virtualization", None, 0),
    ("18448924", "vcf-sftp-config-backup", "virtualization", None, 0),
    ("18448388", "vcf-delete-cluster-image", "virtualization", None, 0),
    ("18447646", "powervcf-manage-vcf", "virtualization", None, 0),
    ("18446492", "vcf-sos-health-check-logs", "virtualization", None, 0),
    ("18445112", "vcf-update-vsan-hcl", "virtualization", None, 0),
    ("18431414", "vcf-import-tool-vi-workload-domain", "virtualization", None, 0),
    ("18435174", "esxtop-kill-stuck-vm", "virtualization", None, 0),
    ("18433226", "vcenter-8-u3b-client-stuck", "virtualization", None, 0),
    ("18429036", "esxi-memory-tiering-nvme-usage", "virtualization", None, 0),
    ("18418172", "vcf-import-tool-management-domain", "virtualization", None, 0),
    ("18401400", "vcenter-certificate-expiration", "virtualization", None, 0),
    ("18404584", "vmware-fusion-downloads", "virtualization", None, 0),
    ("18398559", "vcf-delete-failed-task", "virtualization", None, 0),
    ("18364854", "vcf-5-2-stretched-vsan-cluster", "virtualization", None, 0),
    ("18364208", "vcf-5-2-mount-remote-vsan-datastore", "virtualization", None, 0),
    ("18369356", "vcf-5-2-consolidated-sddc-deploy", "virtualization", None, 0),
    ("18363258", "vcf-part-07-workload-domain-hosts-clusters", "virtualization", VCF_SERIES, 7),
    ("18343174", "vcenter-cli-deployment", "virtualization", None, 0),
    ("18346057", "vmware-memory-tiering", "virtualization", None, 0),
    ("18328651", "vcf-part-06-deploy-vi-workload-domain", "virtualization", VCF_SERIES, 6),
    ("18305135", "vcf-part-05-deploy-sddc-management-domain", "virtualization", VCF_SERIES, 5),
    ("18305122", "vcf-part-04-prepare-esxi-hosts", "virtualization", VCF_SERIES, 4),
    ("18305092", "vcf-part-03-excel-parameter-sheet", "virtualization", VCF_SERIES, 3),
    ("18305089", "vcf-part-02-deploy-cloud-builder", "virtualization", VCF_SERIES, 2),
    ("18305086", "vcf-part-01-overview", "virtualization", VCF_SERIES, 1),
    ("18299139", "powercli-backup-esxi-config", "virtualization", None, 0),
    ("18293697", "vcsa-5-5-certificate-expired", "virtualization", None, 0),
    ("18292130", "esxi-share-local-iso-no-shared-storage", "virtualization", None, 0),
    ("18284264", "vsan-data-protection-part-04-script-deploy", "storage", VSAN_SERIES, 4),
    ("18283769", "vsan-data-protection-part-03-fault-simulation", "storage", VSAN_SERIES, 3),
    ("18281118", "vsan-data-protection-part-02-configuration", "storage", VSAN_SERIES, 2),
    ("18280527", "vsan-data-protection-part-01-install-deploy", "storage", VSAN_SERIES, 1),
    ("18271787", "vsphere-8-u3-release-info", "virtualization", None, 0),
    ("18260908", "rvtools-powershell-export-inventory", "virtualization", None, 0),
    ("18243354", "vsan-rename-vm-datastore-object", "storage", None, 0),
    ("18234724", "vsphere-umds-vlcm-download-repo", "virtualization", None, 0),
    ("18225919", "vsphere-vlcm-manage-lifecycle", "virtualization", None, 0),
    ("18215157", "esxi-smbiosdump-hardware-info", "virtualization", None, 0),
    ("18208150", "vcenter-reset-root-password-no-reboot", "virtualization", None, 0),
    ("18188954", "ovf-ova-deployed-vm-password", "virtualization", None, 0),
    ("18183143", "hcibench-2-8-2-upgrade-2-8-3", "storage", None, 0),
    ("18185228", "vmware-workstation-downloads", "virtualization", None, 0),
    ("18178027", "vsphere-storage-provider-io-filter-offline-cert", "virtualization", None, 0),
    ("18170396", "vsan-delete-default-storage-policy", "storage", None, 0),
    ("18169680", "vcenter-embedded-vpostgres", "virtualization", None, 0),
    ("18160532", "vcls-fsvm-default-credentials", "virtualization", None, 0),
    ("18152541", "vmware-flings-downloads", "virtualization", None, 0),
    ("18147616", "vsphere-managed-object-browser-mob", "virtualization", None, 0),
    ("18144206", "vmware-host-client-beta", "virtualization", None, 0),
    ("18127219", "vcenter-rdu-upgrade", "virtualization", None, 0),
    ("18115579", "vsan-max-cluster-remote-datastore", "storage", None, 0),
    ("18114089", "vcenter-vami-root-password-policy", "virtualization", None, 0),
    ("18106632", "vsan-esa-cluster-deploy-delete", "storage", None, 0),
    ("18106170", "simulate-esxi-certificate-expired", "virtualization", None, 0),
    ("18096305", "hp-z4g4-esxi-shutdown-firmware-services", "virtualization", None, 0),
    ("18083676", "vsphere-diagnostic-tool-vdt", "virtualization", None, 0),
    ("18070437", "vsan-8-esa-file-services", "storage", None, 0),
    ("18058552", "esxi-vtpm-windows-11", "virtualization", None, 0),
    ("18047221", "vcenter-remove-eap-download-link", "virtualization", None, 0),
    ("18036757", "vcsa-8-u2-update-stuck-93-cleanup", "virtualization", None, 0),
    ("17985012", "vsan-remove-host-join-new-cluster", "storage", None, 0),
    ("17883504", "vsan-network-performance-test-error", "storage", None, 0),
    ("17852087", "vcenter-cmsso-util-sso-domain", "virtualization", None, 0),
    ("17585727", "vcenter-vami-backup-ftp-unavailable", "virtualization", None, 0),
    ("17000364", "nsx-t-manager-delete-n-vds-leftover", "network", None, 0),
]
PID_TO_SLUG = {pid: slug for pid, slug, *_ in DOCS}

# 源站用 <details>/<summary> 折叠脚本；按块级元素渲染，避免代码块被压成普通文本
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
        # 保留代码原有缩进，仅去掉末尾空行；开头多余空行一般由源编辑器产生
        if code.startswith("\n"):
            code = code[1:]
        lang = "bash" if lang in ("shell", "sh", "zsh") else lang
        longest = max([len(m) for m in re.findall(r"`+", code)] + [0])
        fence = "`" * max(3, longest + 1)
        return f"{fence}{lang}\n{code}\n{fence}"

    def inline_node(self, node):
        if isinstance(node, base.Node) and node.tag == "a":
            href = node.attrs.get("href", "").strip()
            m = re.match(r"https?://www\.cnblogs\.com/juniormu/p/(\d+)(?:\.html)?/?(?:#(.*))?$", href)
            if m and m.group(1) in PID_TO_SLUG:
                href = f"/posts/{PID_TO_SLUG[m.group(1)]}/"
                if m.group(2):
                    href += "#" + m.group(2)
                inner = self.inline_children(node).strip() or href
                return f"[{inner}]({href})"
        return super().inline_node(node)

    def render_block(self, node, heading_delta=0):
        if node.tag == "summary":
            txt = self.inline_children(node).strip()
            return f"**{txt}**" if txt else ""
        return super().render_block(node, heading_delta)

    def cell_text(self, cell):
        txt = self.render_blocks(cell.children, heading_delta=2)
        txt = re.sub(r"(?m)^#{1,6}\s+", "", txt)
        txt = re.sub(r"\n{2,}", "\n", txt)
        txt = txt.replace("\n", "<br>")
        txt = re.sub(r"(<br>\s*){2,}", "<br>", txt)
        txt = txt.replace("|", "\\|")
        return re.sub(r"\s+", " ", txt).strip()

    def render_table(self, table):
        raw_rows = []
        for n in walk(table):
            if isinstance(n, base.Node) and n.tag == "tr":
                if n.parent is not None and n.parent.tag == "table" and n.parent is not table:
                    continue
                cells = [c for c in n.children if isinstance(c, base.Node) and c.tag in ("td", "th")]
                if cells:
                    raw_rows.append(cells)
        if not raw_rows:
            return ""
        grid = []
        for r, cells in enumerate(raw_rows):
            while len(grid) <= r:
                grid.append([])
            c = 0
            for cell in cells:
                row = grid[r]
                while c < len(row) and row[c] is not None:
                    c += 1
                try:
                    rs = max(1, min(200, int(cell.attrs.get("rowspan", 1) or 1)))
                except ValueError:
                    rs = 1
                try:
                    cs = max(1, min(50, int(cell.attrs.get("colspan", 1) or 1)))
                except ValueError:
                    cs = 1
                txt = self.cell_text(cell)
                for dr in range(rs):
                    while len(grid) <= r + dr:
                        grid.append([])
                    target = grid[r + dr]
                    while len(target) < c + cs:
                        target.append(None)
                    for dc in range(cs):
                        target[c + dc] = txt if (dr == 0 and dc == 0) else ""
                c += cs
        width = max(len(r) for r in grid)
        rows = [[(cell or "") for cell in r] + [""] * (width - len(r)) for r in grid]
        header = rows[0]
        body = rows[1:]
        md = ["| " + " | ".join(header) + " |",
              "| " + " | ".join(["---"] * width) + " |"]
        for r in body:
            md.append("| " + " | ".join(r) + " |")
        return "\n".join(md)

    def render_document(self, main):
        headings = [n for n in walk(main) if isinstance(n, base.Node) and n.tag in ("h1", "h2", "h3", "h4", "h5", "h6")]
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
                raise RuntimeError("post body not found")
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
    if title.endswith(" - JUNIOR_MU - 博客园"):
        title = title[:-len(" - JUNIOR_MU - 博客园")].strip()
    dm = re.search(r'<span[^>]*id="post-date"[^>]*>(.*?)</span>', s, re.S)
    pub = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", dm.group(1)))).strip()
    dm2 = re.search(r'<span[^>]*id="post-date"[^>]*data-date-updated="([^"]+)"', s)
    upd = dm2.group(1).strip() if dm2 else ""
    return title, pub, upd


def tags_for(title, category):
    if title.startswith("【VMware vSAN】"):
        tags = ["VMware", "vSAN", "存储"]
    elif title.startswith("【VMware NSX-T】"):
        tags = ["VMware", "NSX-T", "NSX", "网络"]
    elif "VCF" in title or "Cloud Foundation" in title or "SDDC Manager" in title:
        tags = ["VMware", "VCF", "SDDC Manager", "虚拟化"]
    elif re.search(r"vCenter|VCSA", title):
        tags = ["VMware", "vCenter", "虚拟化"]
    elif "ESXi" in title:
        tags = ["VMware", "ESXi", "虚拟化"]
    elif "Broadcom" in title:
        tags = ["VMware", "Broadcom", "虚拟化"]
    else:
        tags = ["VMware", "vSphere", "虚拟化"]
    additions = [
        (r"产品版本|内部版本", ["版本"]),
        (r"Live Patch", ["Live Patch", "升级"]),
        (r"免费|许可证", ["许可"]),
        (r"DeepSeek", ["DeepSeek", "AI", "大模型"]),
        (r"产品套件", ["产品套件"]),
        (r"磁盘|扩容|缩减", ["磁盘"]),
        (r"诊断|检查|运行状态", ["诊断"]),
        (r"补丁", ["补丁", "升级"]),
        (r"备份", ["备份"]),
        (r"还原|恢复", ["恢复"]),
        (r"升级|更新|Upgrade", ["升级"]),
        (r"下载", ["下载"]),
        (r"证书", ["证书"]),
        (r"Import Tool|导入|转换", ["迁移"]),
        (r"esxtop", ["ESXTOP"]),
        (r"CLI|命令行", ["CLI"]),
        (r"内存分层|Memory Tiering|NVMe", ["内存分层", "NVMe"]),
        (r"延伸集群", ["延伸集群"]),
        (r"远程 vSAN|挂载远程", ["远程数据存储"]),
        (r"密码", ["密码"]),
        (r"部署|安装", ["部署"]),
        (r"PowerCLI", ["PowerCLI"]),
        (r"PowerShell", ["PowerShell"]),
        (r"Cloud Builder", ["Cloud Builder"]),
        (r"Excel", ["Excel"]),
        (r"共享本地存储|ISO", ["ISO"]),
        (r"Data Protection", ["Data Protection"]),
        (r"UMDS|vLCM|Lifecycle Manager", ["vLCM"]),
        (r"smbiosDump", ["smbiosDump"]),
        (r"root|ROOT", ["root"]),
        (r"OVF|OVA", ["OVF"]),
        (r"HCIBench", ["HCIBench"]),
        (r"I/O 筛选器|存储提供程序", ["存储"]),
        (r"vPostgres", ["vPostgres", "PostgreSQL"]),
        (r"vCLS|FSVM", ["vCLS"]),
        (r"Flings", ["Flings"]),
        (r"MOB", ["MOB"]),
        (r"Host Client", ["Host Client"]),
        (r"RDU|Reduced Downtime", ["RDU"]),
        (r"vSAN Max", ["vSAN Max"]),
        (r"VAMI", ["VAMI"]),
        (r"ESA", ["vSAN ESA"]),
        (r"vTPM|Windows 11", ["vTPM", "Windows 11"]),
        (r"EAP", ["EAP"]),
        (r"cmsso-util|SSO", ["SSO"]),
        (r"N-VDS", ["N-VDS"]),
        (r"主机|集群", ["集群"]),
        (r"vSAN HCL", ["HCL"]),
        (r"性能", ["性能"]),
        (r"证书|时间", ["排错"]),
    ]
    for pat, extra in additions:
        if re.search(pat, title, re.I):
            for t in extra:
                if t not in tags:
                    tags.append(t)
    return tags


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
    return main, title, pub, upd


def is_gif(url):
    return urllib.parse.urlparse(url).path.lower().endswith(".gif")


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
                ext = "gif" if is_gif(src) else "webp"
                fname = f"img_{len(mapping) + 1:03d}.{ext}"
                mapping[src] = fname
                ordered.append((src, fname))
    renderer = Renderer(mapping)
    md = renderer.render_document(main)
    return md, ordered, title, pub, upd


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_markdown(out_root, pid, slug, category, series, order, md, title, pub, upd):
    d = out_root / slug
    d.mkdir(parents=True, exist_ok=True)
    date = pub.replace(" ", "T") + ":00+08:00"
    fm = [
        "---",
        f"title: {yaml_str(title)}",
        f"date: {date}",
    ]
    if upd:
        fm.append(f"lastmod: {upd.replace(' ', 'T')}:00+08:00")
    fm += [
        "categories:",
        f'  - "{category}"',
        "tags: [" + ", ".join(yaml_str(t) for t in tags_for(title, category)) + "]",
    ]
    if series:
        fm.append(f"series: [{yaml_str(series)}]")
        fm.append(f"series_order: {order}")
    fm += [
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
                "Referer": "https://www.cnblogs.com/juniormu",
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


def main():
    render_only = "--render-only" in sys.argv
    only = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--only=")]
    out_root = PREVIEW_DIR if render_only else POSTS_DIR
    if render_only and out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    rendered = []
    all_images = {}
    selected = [d for d in DOCS if not only or d[0] in only]
    for pid, slug, category, series, order in selected:
        md, images, title, pub, upd = prepare_doc(pid)
        if not pub:
            raise RuntimeError(f"missing published date for {pid}")
        rendered.append((pid, slug, category, series, order, md, title, pub, upd, images))
        for url, _ in images:
            all_images[url] = raw_name_for(url)
        print(f"[render] {pid} {slug}: {len(md)} chars, {len(images)} imgs, {len(title)} title")
    if only:
        render_only = True

    if render_only:
        for pid, slug, category, series, order, md, title, pub, upd, images in rendered:
            write_markdown(out_root, pid, slug, category, series, order, md, title, pub, upd)
        print(f"预览已写入 {out_root}（{len(rendered)} 篇）")
        return

    # 1) 下载图片
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[download] {len(all_images)} unique images ...", flush=True)
    failed = []
    dead = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(download_one, url, path): url for url, path in all_images.items()}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            url, err = fut.result()
            if err == "DEAD":
                dead.append(url)
            elif err:
                failed.append((url, err))
            if i % 100 == 0 or i == len(all_images):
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

    # 2) 转换 WebP（GIF 保留原格式）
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
            if i % 100 == 0 or i == len(live_images):
                print(f"  converted {i}/{len(live_images)} ({time.time()-t0:.0f}s), failed={len(failed)}", flush=True)
    if failed:
        print("转换失败:")
        for u, e in failed[:30]:
            print(" ", u, e)
        sys.exit(1)

    # 3) 写入 Markdown + 拷贝图片
    total = 0
    for pid, slug, category, series, order, md, title, pub, upd, images in rendered:
        for url, fname in images:
            if url in dead_set:
                md = re.sub(r"!\[[^\]]*\]\(" + re.escape(fname) + r"\)", "*（原文此处配图已在源站失效）*", md)
        write_markdown(out_root, pid, slug, category, series, order, md, title, pub, upd)
        d = out_root / slug
        for url, fname in images:
            if url in dead_set:
                continue
            ext = "gif" if is_gif(url) else "webp"
            src = WEBP_DIR / (hashlib.sha1(url.encode()).hexdigest()[:16] + "." + ext)
            shutil.copyfile(src, d / fname)
            total += (d / fname).stat().st_size

    print(f"完成：{len(rendered)} 篇文章，{len(live_images)} 张图片，图片总计 {total/1024/1024:.1f} MB，失效 {len(dead)} 张")


if __name__ == "__main__":
    main()
