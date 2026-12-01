#!/usr/bin/env python3
"""把文章 front matter 的 categories 值从中文改成英文 slug。

- 站内分类 URL 因 baseURL 带子路径 + 中文经 urlize 后变成百分号编码,
  既「看起来奇怪」也易 404;改成英文 slug 后 URL 干净(/categories/network/ 等)。
- 中文显示名统一由 themes/omom/data/categories.yaml 提供(slug -> name)。
- 本脚本只改 front matter 里 categories 块的值,不动 tags 与正文。
"""
import glob
import os
import re
import sys

SITE = "/Users/liufengyuan/Documents/默认项目/omom-blog"

SLUGS = {
    "网络": "network",
    "虚拟化": "virtualization",
    "存储与备份": "storage",
    "容器与云原生": "cloud-native",
    "虚拟桌面": "virtual-desktop",
    "系统与Linux": "linux",
    "安全": "security",
    "建站与工具": "tools",
    "NAS与家庭": "nas",
    "其他": "other",
}

# 匹配 categories 块里的取值行,只作用于 `categories:` 紧跟的 `- "xxx"` 一行。
CAT_LINE = re.compile(r'(^categories:\n[ \t]*-\s*)"([^"\n]+)"', re.M)


def main() -> int:
    posts = sorted(glob.glob(os.path.join(SITE, "content", "posts", "*", "index.md")))
    changed = 0
    unknown = {}
    for path in posts:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        # 只处理 front matter 区
        m = re.match(r'^---\n(.*?)^---\n', text, re.S | re.M)
        if not m:
            print(f"[skip] 无 front matter: {path}", file=sys.stderr)
            continue
        fm = m.group(0)

        def repl(mm: re.Match) -> str:
            nonlocal changed
            pre, val = mm.group(1), mm.group(2)
            slug = SLUGS.get(val)
            if slug is None:
                unknown[val] = unknown.get(val, 0) + 1
                return mm.group(0)
            changed += 1
            return f'{pre}"{slug}"'

        new_fm, n = CAT_LINE.subn(repl, fm)
        if n == 0:
            print(f"[warn] 未匹配到 categories 块: {path}", file=sys.stderr)
            continue
        new_text = text.replace(fm, new_fm, 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_text)

    print(f"共处理 {len(posts)} 篇,改写 categories {changed} 处。")
    if unknown:
        print("未映射的分类值:", unknown, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())