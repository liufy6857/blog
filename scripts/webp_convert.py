#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量 PNG/JPEG → WebP(仅当 WebP 更小时才转换),并改写正文图片引用。
- 只处理 .png/.jpg/.jpeg;动画 GIF 不动(转 WebP 会丢动画);SVG 不动。
- 用法: python3 scripts/webp_convert.py --dry-run   统计预览
        python3 scripts/webp_convert.py              实际执行
"""
import os, re, glob, subprocess, sys

QUALITY = 82
DRY = "--dry-run" in sys.argv or "-n" in sys.argv


def webp_size(in_path):
    """返回 cwebp 输出字节数;失败/更大返回 None(应保留原图)。"""
    tmp = "/tmp/omom_cwebp.webp"
    r = subprocess.run(
        ["cwebp", "-q", str(QUALITY), "-mt", "-quiet", in_path, "-o", tmp],
        capture_output=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        return None
    out = os.path.getsize(tmp)
    if out <= 0 or out >= os.path.getsize(in_path):
        return None
    return (tmp, out)


def main():
    stills = []
    for pat in ("content/posts/*/*.png", "content/posts/*/*.jpg",
                "content/posts/*/*.jpeg", "static/images/**/*.png",
                "static/images/**/*.jpg", "static/images/**/*.jpeg"):
        stills += glob.glob(pat, recursive=True)
    stills = sorted(set(stills))

    static_map = {}    # "/blog/images/x.png" -> "/blog/images/x.webp"
    bundle_map = {}    # post_dir -> {old_basename -> new_basename}
    kept, failed = [], []
    tot_in = tot_out = 0

    for f in stills:
        in_size = os.path.getsize(f)
        got = webp_size(f)
        if got is None:
            # 无法转换或 WebP 更大 → 保留原图
            kept.append(f)
            tot_in += in_size
            continue
        tmp, out_size = got
        tot_in += in_size
        tot_out += out_size
        new_abs = os.path.splitext(f)[0] + ".webp"

        if os.path.abspath(f).startswith(os.path.abspath("static") + os.sep):
            rel = os.path.relpath(f, "static")
            old_ref = "/blog/" + rel
            new_ref = "/blog/" + os.path.splitext(rel)[0] + ".webp"
            static_map[old_ref] = new_ref
            if not DRY:
                os.replace(tmp, new_abs)
                os.remove(f)
        else:
            post_dir = os.path.dirname(f)
            base_old, base_new = os.path.basename(f), os.path.basename(new_abs)
            bundle_map.setdefault(post_dir, {})[base_old] = base_new
            if not DRY:
                os.replace(tmp, new_abs)
                os.remove(f)

    # 改写引用
    md_files = glob.glob("content/**/*.md", recursive=True)
    rewritten = 0
    if not DRY:
        for md in md_files:
            txt = open(md, encoding="utf-8").read()
            orig = txt
            # 静态引用(全局即可,路径唯一)
            for old_ref, new_ref in sorted(static_map.items(), key=lambda x: -len(x[0])):
                txt = txt.replace(old_ref, new_ref)
            # bundle 引用(仅当前 post 目录,避免跨篇同名 img_001.png 误改)
            post_dir = os.path.dirname(md)
            if post_dir in bundle_map:
                for old_b, new_b in bundle_map[post_dir].items():
                    txt = txt.replace(old_b, new_b)
            if txt != orig:
                open(md, "w", encoding="utf-8").write(txt)
                rewritten += 1

    conv = tot_out  # 仅用于输出
    print(f"模式: {'DRY-RUN(未改动文件)' if DRY else '实际执行'}")
    print(f"候选图片: {len(stills)} 张")
    n_conv = len(static_map) + sum(len(v) for v in bundle_map.values())
    print(f"将转换(WebP 更小): {n_conv} 张")
    print(f"保留原图(无法转/WebP 更大): {len(kept)} 张")
    if failed:
        print(f"失败: {len(failed)} 张 -> {failed[:10]}")
    print(f"存量 {tot_in/1024/1024:.1f} MB -> WebP 后 {tot_out/1024/1024:.1f} MB"
          f"(整体约 {100*tot_out//max(tot_in,1)}%)")
    if not DRY:
        print(f"改写 .md 文件数: {rewritten}")


if __name__ == "__main__":
    main()