#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抓取 Credly 公开徽章数据，生成 data/credly.json 与本地徽章图片（static/images/badges）。

用法：python3 scripts/fetch_credly.py
依赖：cwebp（brew install webp）用于把徽章 PNG 压缩为 320px WebP。
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

USERNAME = "liufengyuan"
API_URL = f"https://www.credly.com/users/{USERNAME}/badges.json"
PROFILE_URL = f"https://www.credly.com/users/{USERNAME}/badges/credly"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "credly.json")
IMG_DIR = os.path.join(ROOT, "static", "images", "badges")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

# ---------------------------------------------------------------------------
# 分类：技术方向（按徽章名称显式归类；未匹配的新徽章落入 other）
# ---------------------------------------------------------------------------
DOMAINS = {
    "dataprotection": {
        "name": "数据保护与存储",
        "desc": "Veritas NetBackup、APTARE、Arctera Merge1 等备份、归档、灾备与数据保护方向。",
    },
    "virtualization": {
        "name": "数据中心虚拟化",
        "desc": "vSphere / ESXi / VCF 数据中心虚拟化与云基础架构方向。",
    },
    "network": {
        "name": "网络虚拟化",
        "desc": "NSX 与 VCF Networking 网络虚拟化、网络架构方向。",
    },
    "cloud": {
        "name": "云管理与自动化",
        "desc": "vRealize 与 VCF Automation 云管理、自动化与运维方向。",
    },
    "euc": {
        "name": "终端与数字工作空间",
        "desc": "Horizon 桌面与移动化、终端用户计算方向。",
    },
    "cloudnative": {
        "name": "云原生与容器",
        "desc": "Kubernetes 与云原生容器方向。",
    },
    "hci": {
        "name": "超融合与云基础架构",
        "desc": "Nutanix 超融合基础设施与多云方案方向。",
    },
    "presales": {
        "name": "售前与商业能力",
        "desc": "售前方案、解决方案销售、客户价值与商业能力方向。",
    },
    "doublevcp": {
        "name": "Double VCP 综合认证",
        "desc": "同时覆盖两个 VMware 技术方向的 Double VCP 组合认证。",
    },
    "other": {
        "name": "其他认证",
        "desc": "暂未归类的认证徽章。",
    },
}
DOMAIN_ORDER = [
    "dataprotection",
    "virtualization",
    "network",
    "cloud",
    "euc",
    "cloudnative",
    "hci",
    "presales",
    "doublevcp",
    "other",
]

DOMAIN_BY_BADGE = {
    # Veritas / Cohesity
    "VSE+ Veritas NetBackup 10.3": "dataprotection",
    "VSE+ Veritas NetBackup Flex Scale 3.1": "dataprotection",
    "VSE APTARE IT Analytics": "dataprotection",
    "VSE+ APTARE IT Analytics": "dataprotection",
    "VSE Veritas NetBackup 10.0": "dataprotection",
    "VSE Veritas NetBackup Appliances 5.0": "dataprotection",
    "VSE+ Veritas NetBackup Appliances 5.0": "dataprotection",
    "VSE Veritas NetBackup Flex Appliance 3.0": "dataprotection",
    "VSE+ Veritas NetBackup Flex Appliance 3.0": "dataprotection",
    "VSE Veritas NetBackup Flex Scale 2.x": "dataprotection",
    # Arctera
    "ASE Arctera Merge1": "dataprotection",
    "ASE+ Arctera Merge1": "dataprotection",
    # Splunk
    "Splunk Accredited Technical Selling Foundations (Partner)": "presales",
    "Splunk Accredited Sales Rep I": "presales",
    # Hitachi Vantara
    "Hitachi Qualified Professional - Presales Data Infrastructure": "presales",
    "Hitachi Qualified Professional - Solution Selling": "presales",
    # Broadcom VCF
    "Broadcom Partner Certification - Proven Professional - VCF Storage - Pre-Sales": "dataprotection",
    "Broadcom Partner Certification - Proven Professional - VMware Cloud Foundation - Pre-Sales": "virtualization",
    "Broadcom Partner Certification - Certified Expert - VCF Automation - Pre-Sales": "cloud",
    "Broadcom Partner Certification - Certified Expert - VCF Networking - Architecture": "network",
    "Broadcom Partner Certification - Certified Expert - VCF Networking - Pre-Sales": "network",
    "Broadcom Partner Certification - Proven Professional - VCF Automation - Architecture": "cloud",
    "Broadcom Partner Certification - Proven Professional - VCF Automation - Implementation": "cloud",
    "Broadcom Partner Certification - Proven Professional - VCF Automation - Support": "cloud",
    "Broadcom Partner Certification - Proven Professional - VCF Networking - Architecture": "network",
    "Broadcom Partner Certification - Proven Professional - VCF Networking - Implementation": "network",
    "Broadcom Partner Certification - Proven Professional - VCF Networking - Support": "network",
    # Linux Foundation
    "CKA: Certified Kubernetes Administrator": "cloudnative",
    # Double VCP
    "Double VCP - Cloud Management & Desktop Mobility": "doublevcp",
    "Double VCP - Data Center Virtualization & Cloud Management": "doublevcp",
    "Double VCP - Network Virtualization & Cloud Management": "doublevcp",
    "Double VCP - Data Center Virtualization & Network Virtualization": "doublevcp",
    "Double VCP - Network Virtualization & Desktop Mobility": "doublevcp",
    "Double VCP - Data Center Virtualization & Desktop Mobility": "doublevcp",
    # VMware 单项认证
    "VMware Certified Professional - Cloud Management and Automation 2021": "cloud",
    "VMware Certified Advanced Professional - Network Virtualization Design 2021": "network",
    "VMware Certified Professional - Network Virtualization 2020": "network",
    "VMware Certified Professional - Desktop and Mobility 2019": "euc",
    "VMware Certified Advanced Professional 6.5 – Data Center Virtualization Design": "virtualization",
    "VMware Certified Professional 6.5 – Data Center Virtualization": "virtualization",
    "VMware vSphere 6.5 Foundations": "virtualization",
    # Nutanix
    "Nutanix Certified Sales Representative: Level 1": "hci",
    "Nutanix Certified Sales Representative: Level 2": "hci",
    "Nutanix Certified Sales Representative: Level 3": "hci",
}

ISSUER_LABELS = {
    "Broadcom": "Broadcom · VMware",
    "Veritas now part of Cohesity": "Veritas · Cohesity",
    "Hitachi Vantara": "Hitachi Vantara",
    "Nutanix": "Nutanix",
    "Splunk": "Splunk",
    "Arctera": "Arctera",
    "The Linux Foundation": "Linux Foundation",
}
ISSUER_ORDER = [
    "Broadcom · VMware",
    "Veritas · Cohesity",
    "Hitachi Vantara",
    "Nutanix",
    "Splunk",
    "Arctera",
    "Linux Foundation",
]

LEVELS = {
    "Foundational": ("foundational", "基础"),
    "Intermediate": ("intermediate", "进阶"),
    "Advanced": ("advanced", "专家"),
    "": ("none", "未分级"),
}
LEVEL_ORDER = ["foundational", "intermediate", "advanced", "none"]

TYPE_LABELS = {
    "Certification": "认证",
    "Validation": "验证",
    "Learning": "学习",
    "Experience": "实践",
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def clean_text(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", s).strip()


def convert_image(badge_id, url, out_name):
    out_path = os.path.join(IMG_DIR, out_name)
    with tempfile.TemporaryDirectory() as td:
        raw = os.path.join(td, "badge.png")
        with open(raw, "wb") as f:
            f.write(fetch(url))
        subprocess.run(
            ["cwebp", "-q", "84", "-resize", "320", "0", "-mt", "-quiet", raw, "-o", out_path],
            check=True,
        )
    return out_path


def main():
    payload = json.loads(fetch(API_URL))
    raw_badges = payload["data"]
    os.makedirs(IMG_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

    badges = []
    for b in raw_badges:
        t = b["badge_template"]
        name = t["name"].strip()
        issuer = b["issuer"]["entities"][0]["entity"]["name"] if b.get("issuer", {}).get("entities") else "Unknown"
        issuer_label = ISSUER_LABELS.get(issuer, issuer)
        level_raw = (t.get("level") or "").strip()
        level_key, level_label = LEVELS.get(level_raw, ("none", "未分级"))
        domain_key = DOMAIN_BY_BADGE.get(name, "other")
        slug = re.sub(r"[^a-z0-9]+", "-", (t.get("vanity_slug") or t.get("id") or "").lower()).strip("-")
        img_name = f"{slug}-{b['id'][:6]}.webp"
        skills = sorted({s["name"].strip() for s in (t.get("skills") or []) if s.get("name")})
        badges.append(
            {
                "id": b["id"],
                "name": name,
                "issuer": issuer,
                "issuer_label": issuer_label,
                "date": b["issued_at_date"],
                "year": b["issued_at_date"][:4],
                "level": level_raw,
                "level_key": level_key,
                "level_label": level_label,
                "type": t.get("type_category") or "",
                "type_label": TYPE_LABELS.get(t.get("type_category") or "", t.get("type_category") or ""),
                "domain": domain_key,
                "domain_name": DOMAINS[domain_key]["name"],
                "image": f"images/badges/{img_name}",
                "url": f"https://www.credly.com/badges/{b['id']}",
                "description": clean_text(t.get("description") or ""),
                "skills": skills,
                "skills_count": len(skills),
                "_img_url": b.get("image_url") or t.get("image_url"),
                "_img_name": img_name,
            }
        )

    # 下载并压缩徽章图片
    def _job(bd):
        convert_image(bd["id"], bd["_img_url"], bd["_img_name"])

    with ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(_job, badges))

    # 技能聚合：出现徽章数、涉及方向
    by_id = {b["id"]: b for b in badges}
    order_index = {k: i for i, k in enumerate(DOMAIN_ORDER)}
    skill_badges = defaultdict(list)
    for bd in badges:
        for s in bd["skills"]:
            skill_badges[s].append(bd["id"])
    skills = []
    for s, ids in skill_badges.items():
        dom_counter = Counter(by_id[bid]["domain"] for bid in ids)
        skills.append(
            {
                "name": s,
                "count": len(ids),
                "domains": sorted(dom_counter.keys(), key=lambda k: (-dom_counter[k], order_index.get(k, 99))),
                "badges": ids,
            }
        )
    skills.sort(key=lambda x: (-x["count"], x["name"].lower()))

    # 各维度分组
    badges.sort(key=lambda b: (b["date"], b["name"]), reverse=True)
    year_counter = Counter(b["year"] for b in badges)
    year_order = sorted(year_counter.keys(), reverse=True)

    def group_for(field, order, meta=None):
        groups = []
        for key in order:
            items = [b for b in badges if b[field] == key]
            if not items:
                continue
            g = {"key": key, "name": (meta or {}).get(key, {}).get("name", key), "count": len(items)}
            desc = (meta or {}).get(key, {}).get("desc")
            if desc:
                g["desc"] = desc
            groups.append(g)
        return groups

    issuer_meta = {x: {"name": x} for x in ISSUER_ORDER}
    level_meta = {k: {"name": label} for k, (_lk, label) in [
        ("foundational", ("foundational", "基础")),
        ("intermediate", ("intermediate", "进阶")),
        ("advanced", ("advanced", "专家")),
        ("none", ("none", "未分级")),
    ]}
    year_meta = {y: {"name": f"{y} 年"} for y in year_order}

    for bd in badges:
        bd.pop("_img_url", None)
        bd.pop("_img_name", None)

    data = {
        "updated": __import__("datetime").date.today().isoformat(),
        "source": PROFILE_URL,
        "stats": {
            "badges": len(badges),
            "skills": len(skills),
            "skill_mentions": sum(s["count"] for s in skills),
            "issuers": len({b["issuer_label"] for b in badges}),
            "first_year": min(year_order),
            "latest_year": max(year_order),
        },
        "domain_order": [k for k in DOMAIN_ORDER if any(b["domain"] == k for b in badges)],
        "domains": {k: DOMAINS[k] for k in DOMAIN_ORDER if any(b["domain"] == k for b in badges)},
        "issuer_order": [x for x in ISSUER_ORDER if any(b["issuer_label"] == x for b in badges)],
        "level_order": LEVEL_ORDER,
        "levels": {k: {"name": v} for k, v in level_meta.items()},
        "year_order": year_order,
        "dimensions": {
            "domain": {"label": "技术方向", "field": "domain", "groups": group_for("domain", DOMAIN_ORDER, DOMAINS)},
            "issuer": {"label": "颁发机构", "field": "issuer_label", "groups": group_for("issuer_label", ISSUER_ORDER, issuer_meta)},
            "level": {"label": "认证等级", "field": "level_key", "groups": group_for("level_key", LEVEL_ORDER, level_meta)},
            "year": {"label": "获得年份", "field": "year", "groups": group_for("year", year_order, year_meta)},
        },
        "badges": badges,
        "skills": skills,
    }
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"badges: {len(badges)}, skills: {len(skills)}, images: {IMG_DIR}")


if __name__ == "__main__":
    main()
