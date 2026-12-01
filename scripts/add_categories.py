#!/usr/bin/env python3
"""给 304 篇文章按 tags 自动归类到 10 个一级分类,写入 front matter 的 categories 字段。

分类体系(优先从细粒度到粗粒度匹配,首个命中即归类):
  1. 虚拟桌面    horizon / vdi / 桌面池 …
  2. 容器与云原生  k8s / docker / tanzu …
  3. 网络        cisco / bgp / ospf / nsx / vlan …
  4. 安全        ssl / 证书 / 漏洞 / 密码 …
  5. 存储与备份   vsan / raid / 磁盘 / 备份 …
  6. NAS与家庭   群晖 / nas / ddns / 网盘 / bt / pt …
  7. 虚拟化      esxi / vcenter / vmware / vmotion …(主战场)
  8. 系统与Linux  linux / windows / mac / 命令行 …
  9. 建站与工具   建站 / wordpress / 图床 / 域名 …
 10. 其他        兜底(无 tag / 仅 其他、未分类、生活等)

另有 OVERRIDES 显式覆盖表,修正少数源标签本身错误(mis-tag)或标题能明确归类但标签太弱的文章。
"""
import glob, re, os
from collections import Counter, defaultdict

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"

# ---- 分类关键词(归一化小写后精确匹配;前缀规则见 prefix_match)----
RULES = [
    ("虚拟桌面", {
        "horizon", "horizon view", "horizon view 8", "horiozn", "vdi", "虚拟桌面",
        "云桌面", "桌面池", "桌面", "appvolume", "虚拟应用", "uag", "vdmadmin",
        "即时克隆", "即使克隆", "workspace one", "ws1", "vidm", "agent", "客户机",
    }),
    ("容器与云原生", {
        "k8s", "kubernetes", "tanzu", "tkg", "tkc", "容器", "docker", "pod",
        "portainer", "云原生", "容器化",
    }),
    ("网络", {
        "网络", "cisco", "cisoc", "路由", "路由协议", "交换", "交换机", "bgp", "ebgp", "ibgp",
        "ospf", "rip", "is-is", "vlan", "nsx", "nsx-t", "nsxt", "nsx intelligence",
        "防火墙", "网络安全", "网络攻防", "网络故障", "vpn", "负载均衡", "load balancer",
        "avi", "alb", "f5", "端口", "端口号", "端口镜像", "抓包", "流量", "数据包",
        "tcpdump", "pktcap-uw", "osi", "七层模型", "tcp/ip", "ipv4", "ipv6",
        "子网掩码", "nat", "地址转换", "ppp", "mpls", "802.x", "无线", "wlan",
        "协议", "接口", "网口", "网线", "接入", "公网", "映射", "反向代理", "代理",
    }),
    ("安全", {
        "安全", "漏洞", "证书", "ssl", "sha1", "sha2", "签名", "密码", "密码过期",
        "信任", "入侵检测", "ids", "ips", "账户锁定", "锁定", "kms", "激活",
        "授权", "许可", "密钥", "key", "加密", "隔离",
    }),
    ("存储与备份", {
        "存储", "vsan", "vvol", "iscsi", "hba", "san", "raid", "raid卡", "raid5", "raid6",
        "ssd", "nvme", "分区表", "lun", "rdm", "裸映射", "多路径", "厚置备", "精简制备",
        "存储迁移", "分布式存储", "对象存储", "磁盘", "磁盘模式", "vmfs", "分布式",
        "备份", "nbu", "还原", "恢复", "回滚", "快照", "容灾", "数据", "压缩", "脑裂",
    }),
    ("NAS与家庭", {
        "群晖", "nas", "ddns", "网盘", "webdav", "bt", "pt", "qb", "种子",
        "电影", "电视剧", "蓝光", "高清", "枪版", "4k", "家庭",
    }),
    ("虚拟化", {
        "虚拟化", "vmware", "esxi", "vsphere", "vcenter", "vcsa", "vm", "虚拟机",
        "vmtools", "vmotion", "vmfs", "vswitch", "vswitc", "vmkernel", "vcls", "vpxa",
        "vpxd", "drs", "ha", "集群", "主机", "vcp", "vcap", "vexpert", "vmware专家",
        "认证", "许可证", "dcui", "vcpu", "numa", "调度", "p2v", "v2v", "converter",
        "迁移", "升级", "补丁", "兼容性", "容量", "eam", "spbm", "sddc", "软件定义",
        "vcf", "vrn", "vrni", "vrealize", "vc", "vpx", "资源", "资源均衡", "维护模式",
        "置备", "模板",
    }),
    ("系统与Linux", {
        "系统", "linux", "liunx", "ubuntu", "centos", "rhel", "windows", "win10", "win7",
        "windows11", "windows 11", "mac", "macos", "命令行", "命令", "shell",
        "进程", "root", "开机", "关机", "重启", "关闭电源", "无响应", "死机",
        "ntp", "时间服务器", "注册表", "ipconfig", "引导", "ventoy", "u盘",
        "装系统", "arm", "brew", "homebrew", "telnet", "find", "文件", "文件夹",
        "递归", "复制", "粘贴", "读写", "虚拟内存", "文件系统",
    }),
    ("建站与工具", {
        "建站", "wordpress", "wordprss", "博客", "图床", "chevereto", "markdown",
        "网站", "网页", "域名", "dns", "cdn", "mediawiki", "阿里云", "开源",
        "github", "ansible", "python", "javascript", "浏览器", "chrome", "火狐",
        "visio", "灯箱", "放大图片", "居中", "图片", "exe", "工具", "外链", "链接",
        "下载", "免费", "皮肤", "代码",
    }),
]

# slug(目录名) → 强制分类:修正源标签错误或标签太弱的文章
OVERRIDES = {
    "cisco-naming-conventions": "网络",
    "wordpress-disable-text-copy": "建站与工具",
    "disable-windows-defender": "系统与Linux",
    "kms-activate-windows-office-dragonkms": "系统与Linux",
    "ubuntu-link-aggregation": "网络",
    "mac-app-recommendations": "系统与Linux",
    "vsphere-standard-switches-cdp-e-lldp": "网络",
    "tanzu-v1beta1-cluster-yaml": "容器与云原生",
}

def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower())

def prefix_match(tag):
    t = norm(tag)
    if any(t.startswith(x) for x in ("raid", "windows", "macos")):
        return True
    return False

def classify(slug, tags):
    if slug in OVERRIDES:
        return OVERRIDES[slug]
    tags = [norm(t) for t in tags if t and t.strip()]
    if not tags:
        return "其他"
    for cat, kws in RULES:
        for t in tags:
            if t in kws or (cat in ("存储与备份", "系统与Linux") and prefix_match(t)):
                return cat
    return "其他"

# ---- 解析 front matter 里的 tags ----
def parse_tags(fm):
    t = re.search(r"tags:\s*\n((?:\s*-\s*.+\n)+)", fm)
    if t:
        return [re.sub(r"^\s*-\s*", "", x).strip().strip('"\'') for x in t.group(1).splitlines() if x.strip()]
    t2 = re.search(r"tags:\s*\[(.*?)\]", fm)
    if t2:
        return [x.strip().strip('"\'') for x in t2.group(1).split(",") if x.strip()]
    return []

def insert_categories(fm, cat):
    lines = fm.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("tags:"):
            lines.insert(i, f'categories:\n  - "{cat}"')
            return "\n".join(lines)
    lines.insert(len(lines), f'categories:\n  - "{cat}"')
    return "\n".join(lines)

def set_categories(fm, cat):
    """先彻底删除已有的 categories 键(连同所有缩进项),再插入新的。"""
    lines = fm.split("\n")
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("categories:"):
            i += 1
            # 跳过后续缩进的行(列表项)
            while i < len(lines) and (lines[i].startswith(" ") or lines[i].startswith("\t")):
                i += 1
            continue
        out.append(ln)
        i += 1
    return insert_categories("\n".join(out), cat)

files = sorted(glob.glob(os.path.join(SITE, "content/posts/*/index.md")))
dist = Counter()
changed = 0

for p in files:
    txt = open(p, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    if not m:
        continue
    fm = m.group(1)
    slug = os.path.basename(os.path.dirname(p))
    tags = parse_tags(fm)
    cat = classify(slug, tags)
    dist[cat] += 1
    fm2 = set_categories(fm, cat)
    if fm2 != fm:
        txt = txt.replace("---\n" + fm + "\n---", "---\n" + fm2 + "\n---", 1)
        open(p, "w", encoding="utf-8").write(txt)
        changed += 1

print(f"文章总数: {len(files)},已写入 categories: {changed}")
print()
print("=== 分类分布 ===")
for cat, n in dist.most_common():
    print(f"{n:4d}  {cat}")
print()
print("=== 其他(兜底)清单 ===")
for p in files:
    txt = open(p, encoding="utf-8").read()
    cat = re.search(r'^categories:\s*\n\s*-\s*"?([^"]+)"?\s*$', txt, re.M)
    if cat and cat.group(1) == "其他":
        slug = os.path.basename(os.path.dirname(p))
        tags = parse_tags(re.match(r"^---\n(.*?)\n---", txt, re.S).group(1))
        print(f"  {slug}   tags={tags}")