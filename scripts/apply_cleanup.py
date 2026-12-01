#!/usr/bin/env python3
"""博客结构清理(一次性):
  1. 本地化 9 张 jaywcjlove 热链图标(756 处引用 -> /icons/*.svg)
  2. 修复被 fix_internal_links.py 改坏的 9 处内链 + 1 处中文 slug 内链
  3. 修复 2 类已死链(editor-plugin-zh.html / index.html)-> 指向源站
  4. 重命名 static/tu -> static/images, static/wp-uploads -> static/attachments
  5. 规范化 259 个中文 slug -> 英文 slug,并 alias 保旧链接
  6. 移除 304 篇无效的 /N.html 别名
"""
import re, os, sys, glob, shutil, json

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(SITE, "content", "posts")
sys.path.insert(0, os.path.join(SITE, "scripts"))
from slug_map import SLUG_MAP

DRY = "--dry-run" in sys.argv

log = []
def w(path, text):
    if DRY:
        log.append(f"[dry] write {path}")
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def rp(path):
    return os.path.relpath(path, SITE)

# ---------- 1. 图标本地化 ----------
icon_re = re.compile(r'https://jaywcjlove\.github\.io/sb/(?:ico|lang)/([a-z0-9-]+\.svg)')
icon_cnt = 0
for p in glob.glob(os.path.join(POSTS, "*", "index.md")):
    txt = open(p, encoding="utf-8").read()
    txt, n = icon_re.subn(r'/icons/\1', txt)
    if n:
        icon_cnt += n
        w(p, txt)
print(f"[1] 图标外链改写: {icon_cnt} 处 -> /icons/*.svg")

# ---------- 2+3. 内链修复 ----------
# (源文章 old-slug) -> [(旧片段, 新路径)]
LINK_FIX = {
    "mac软件打开提示-已损坏-打不开-您应该将它移到废纸娄-怎么解决": [("/:9043.html", "/posts/mac-unidentified-developer-fix/")],
    "将虚拟机移除网卡后重新添加网卡-horizon控制台显示无法访问代理": [("/:4433.html", "/posts/esxi-disable-hot-add-remove/")],
    "负载均衡器-硬件优于软件的9个理由": [("/:9043.html", "/posts/nsx-advanced-load-balancer/")],
    "kms在线激活win11-10-8-7和office-visio-project-2021-2010之dragonkms神龙版": [("/:4433.html", "/posts/disable-windows-defender/")],
    "windows7签名问题无法安装vmware-tools解决方案": [("/:9043.html", "/posts/horizon-agent-7-12-13-install-fix/")],
    "vcsa-6-7-storage-archive空间使用100": [("/:9043.html", "/posts/vcsa-6-vmdk-partition-list/")],
    "vmware-兼容性查询使用说明": [("/:4433.html", "/posts/vid-did-sid-ssid-svid-explained/")],
    "虚拟机磁盘的3种模式-从属-独立永久-独立非永久": [("/:4433.html", "/posts/vmware-3-snapshot-modes/")],
    "苹果mac电脑显示-打不开-xxx-因为它来着身份不明的开发者-怎么办": [("/:9043.html", "/posts/mac-app-damaged-move-to-trash-fix/")],
    "增加-vsphere-6-0-中-vmware-vcenter-server-appliance-的磁盘空间": [
        ("/vcenter-server-appliance-6-0-的-vmdk-列表-大小-挂载点和用途/", "/posts/vcsa-6-vmdk-partition-list/"),
    ],
}
link_cnt = 0
for slug, fixes in LINK_FIX.items():
    p = os.path.join(POSTS, slug, "index.md")
    if not os.path.isfile(p):
        print(f"  !! 源文章不存在: {slug}")
        continue
    txt = open(p, encoding="utf-8").read()
    for old, new in fixes:
        n = txt.count(old)
        if n:
            txt = txt.replace(old, new)
            link_cnt += n
    w(p, txt)
print(f"[2] 修复内链: {link_cnt} 处")

# 死链 -> 源站
dead_fix = {
    "editor-plugin-zh.html": "https://wangchujiang.com/sb/editor-plugin-zh.html",
}
dead_cnt = 0
p = os.path.join(POSTS, "精品mac应用分享推荐", "index.md")
txt = open(p, encoding="utf-8").read()
for old, new in dead_fix.items():
    n = txt.count("("+old+")")
    txt = txt.replace("("+old+")", "("+new+")")
    dead_cnt += n
# index.html 死链(仅 ](index.html) 这一处)
n2 = txt.count("](index.html)")
txt = txt.replace("](index.html)", "](https://wangchujiang.com/sb/index.html)")
dead_cnt += n2
w(p, txt)
print(f"[3] 死链改写: {dead_cnt} 处")

# ---------- 4. 静态目录重命名 ----------
rename_pairs = [("tu", "images"), ("wp-uploads", "attachments")]
for old, new in rename_pairs:
    src = os.path.join(SITE, "static", old)
    dst = os.path.join(SITE, "static", new)
    if os.path.isdir(src):
        if not DRY:
            os.rename(src, dst)
        print(f"[4] 目录改名: static/{old} -> static/{new}")
    else:
        print(f"[4] (跳过,不存在) static/{old}")

# 正文引用改写
ref_cnt = 0
for p in glob.glob(os.path.join(POSTS, "*", "index.md")):
    txt = open(p, encoding="utf-8").read()
    t2 = re.sub(r'(?<=[("])/tu/', "/images/", txt)
    t2 = re.sub(r'(?<=[("])/wp-uploads/', "/attachments/", t2)
    n = txt.count("/tu/") + txt.count("/wp-uploads/")
    if t2 != txt:
        ref_cnt += n
        w(p, t2)
print(f"[4] 正文 /tu/、/wp-uploads/ 引用改写: {ref_cnt} 处")

# ---------- 5+6. slug 规范化 + 别名整理 ----------
alias_re = re.compile(
    r'^aliases:\s*(?:\[[^\]]*\]|[ \t]*\r?\n(?:[ \t]+-[^\n]*\r?\n?)*)', re.M)

renamed = 0
kept = 0
for d in sorted(glob.glob(os.path.join(POSTS, "*"))):
    slug = os.path.basename(d)
    idx = os.path.join(d, "index.md")
    if not os.path.isfile(idx):
        continue
    txt = open(idx, encoding="utf-8").read()
    # 拆分 front matter
    if txt.startswith("---"):
        parts = txt.split("---", 2)
        fm, body = parts[1], ("---" + parts[2]) if len(parts) == 3 else ""
    else:
        fm, body = "", txt
    # 移除旧 aliases
    fm2, removed = alias_re.subn("", fm)
    new_slug = SLUG_MAP.get(slug)
    if new_slug:
        # 添加旧链接别名
        fm2 += f'aliases:\n  - "/posts/{slug}/"\n'
        renamed += 1
        if not DRY:
            newdir = os.path.join(POSTS, new_slug)
            shutil.move(d, newdir)
            idx = os.path.join(newdir, "index.md")
        print(f"[5] 改名: {slug} -> {new_slug}")
    else:
        kept += 1
    if removed:
        w(idx, "---" + fm2 + body)

print(f"[5] slug 改名: {renamed} 篇, 保持: {kept} 篇")
print("\n" + ("DRY-RUN 完成(未写盘)" if DRY else "全部完成"))

# ---------- 最终校验 ----------
if not DRY:
    # 确认无残留
    total = len(glob.glob(os.path.join(POSTS, "*")))
    print(f"\n校验: content/posts 目录总数 = {total} (应为 304)")
    bad_slug = [s for s in glob.glob(os.path.join(POSTS, "*"))
                if re.search(r'[\u4e00-\u9fff]', os.path.basename(s))]
    print(f"校验: 仍含中文的目录 = {len(bad_slug)} (应为 0)")
    if bad_slug:
        for b in bad_slug:
            print("   ", os.path.basename(b))