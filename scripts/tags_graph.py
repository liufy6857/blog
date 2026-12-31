#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""根据当前文章 front matter 生成标签共现关系图 data/tags-graph.json。
供 themes/omom 标签页的关系图谱使用。标签增删后需重新运行本脚本(再 commit/push)。
"""
import re, glob, json, os
from collections import Counter, defaultdict

MIN_WEIGHT = 2  # 仅保留在同一篇文章中至少共现 2 次的边,降低图谱噪声


def parse_tags(fm):
    t = re.search(r"^tags:\s*(.*)$", fm, re.M)
    if not t:
        return []
    rest = t.group(1).strip()
    # 行内数组: tags: ["a", "b"]
    if rest.startswith("["):
        return re.findall(r'"([^"]*)"', rest.strip("[]"))
    # 块列表: tags:\n  - a\n  - "b"
    tags = []
    for line in fm[t.end():].splitlines():
        if re.match(r"^\s+-\s+", line):
            tags.append(re.sub(r"^\s+-\s+", "", line).strip().strip('"\''))
        elif tags or rest:
            break
    return tags


def main():
    counts = Counter()
    tag_sets = []
    for f in glob.glob("content/posts/*/index.md"):
        m = re.match(r"^---\n(.*?)\n---", open(f, encoding="utf-8").read(), re.S)
        # Hugo 会把 taxonomy 键规范为小写(如 VMware→vmware),这里保持一致,
        # 否则图谱中的边会因为大小写不匹配而丢失。
        tags = list(dict.fromkeys(t.lower() for t in parse_tags(m.group(1) if m else "")))
        counts.update(tags)
        if len(tags) > 1:
            tag_sets.append(tags)

    # 共现:每对标签在每篇文章中 +1
    links = defaultdict(int)
    for ts in tag_sets:
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                a, b = ts[i], ts[j]
                if a > b:
                    a, b = b, a
                links[(a, b)] += 1

    nodes = [{"id": k, "count": v} for k, v in counts.items()]
    nodes.sort(key=lambda n: (-n["count"], n["id"]))

    link_list = [{"source": a, "target": b, "weight": w}
                 for (a, b), w in links.items() if w >= MIN_WEIGHT]
    link_list.sort(key=lambda l: (-l["weight"], l["source"], l["target"]))

    os.makedirs("data", exist_ok=True)
    with open("data/tags-graph.json", "w", encoding="utf-8") as fh:
        json.dump({"nodes": nodes, "links": link_list}, fh,
                  ensure_ascii=False, separators=(",", ":"))

    deg = Counter()
    for l in link_list:
        deg[l["source"]] += 1
        deg[l["target"]] += 1
    isolated = [n["id"] for n in nodes if deg[n["id"]] == 0]
    print(f"nodes: {len(nodes)}")
    print(f"links(weight>={MIN_WEIGHT}): {len(link_list)}")
    print(f"有连接节点: {len(deg)}, 孤立节点: {len(isolated)}")
    print(f"孤立标签: {isolated}")


if __name__ == "__main__":
    main()