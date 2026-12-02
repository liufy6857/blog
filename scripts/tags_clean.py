#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一次性清理标签:
1. 合并大小写变体(仅检出 kubernetes/Kubernetes 一组,规范为小写 kubernetes);
2. 删除仅出现 1 次的长尾标签(271 个)。
只重写每篇 front matter 的 tags 行,不改 categories 与正文。可 git 回退。
"""
import re, glob, json
from collections import Counter, defaultdict

ROOT = "content/posts"


def read_fm(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    return txt, (m.group(1) if m else None)


def parse_tags(fm):
    t = re.search(r"^tags:\s*(.*)$", fm, re.M)
    return [x for x in re.findall(r'"([^"]*)"', t.group(1))] if t else []


def main():
    files = sorted(glob.glob(f"{ROOT}/*/index.md"))

    # 1) 精确统计
    counts = Counter()
    for f in files:
        for t in parse_tags(read_fm(f)[1]):
            counts[t] += 1

    # 2) 大小写变体簇 -> 取频次最高者为规范形式
    fold = defaultdict(list)
    for k in counts:
        fold[k.lower()].append(k)
    rename = {}
    for low, variants in fold.items():
        if len(variants) <= 1:
            continue
        canonical = max(variants, key=lambda v: (counts[v], -len(v)))
        for v in variants:
            if v != canonical:
                rename[v] = canonical

    # 3) 应用 rename 后重新统计
    merged = Counter()
    for f in files:
        for t in parse_tags(read_fm(f)[1]):
            merged[rename.get(t, t)] += 1

    keep = {k for k, v in merged.items() if v >= 2}
    removed = sorted(k for k, v in merged.items() if v < 2)

    # 4) 重写文件
    changed = 0
    for f in files:
        txt, fm = read_fm(f)
        tags = parse_tags(fm)
        newtags, seen = [], set()
        for t in tags:
            t2 = rename.get(t, t)
            if t2 in keep and t2 not in seen:
                seen.add(t2)
                newtags.append(t2)
        newline = 'tags: ["' + '", "'.join(newtags) + '"]' if newtags else "tags: []"
        newtxt = re.sub(r"(?m)^tags:.*$", lambda _: newline, txt, count=1)
        if newtxt != txt:
            changed += 1
            open(f, "w", encoding="utf-8").write(newtxt)

    print(f"文章: {len(files)}")
    print(f"清理前标签数: {len(counts)}")
    print(f"大小写合并: {rename}")
    print(f"合并后标签数: {len(merged)}")
    print(f"保留(≥2 次): {len(keep)}")
    print(f"删除(<2 次): {len(removed)}")
    print(f"改写文件数: {changed}")

    json.dump({"removed": removed, "kept": sorted(keep)},
              open("/tmp/tags_removed.json", "w"), ensure_ascii=False, indent=1)
    print("删除/保留清单已写入 /tmp/tags_removed.json")


if __name__ == "__main__":
    main()