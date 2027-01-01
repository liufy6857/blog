---
title: "VMMap"
layout: "tool"
slug: "vmmap"
category: "windows"
group: "memory"
platforms: ["Windows"]
tool_tags: ["内存分析", "微软官方", "常用工具"]
version: "v3.4"
official_updated: "2023-10-18"
featured: true
weight: 31
tool_summary: "分析进程的虚拟地址空间与物理内存使用，展示堆、栈、映像和共享内存等分布。"
usage: "启动后选择目标进程查看内存映射；先记录基线，再在操作前后对比内存类型变化以定位泄漏。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/vmmap"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 VMMap（7.6 MB）"
    url: "https://download.sysinternals.com/files/VMMap.zip"
    kind: "direct"
    primary: true
  - label: "Sysinternals Live 直接运行"
    url: "https://live.sysinternals.com/vmmap.exe"
    kind: "live"
---
## 工具简介

分析进程的虚拟地址空间与物理内存使用，展示堆、栈、映像和共享内存等分布。

## 使用说明

启动后选择目标进程查看内存映射；先记录基线，再在操作前后对比内存类型变化以定位泄漏。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 VMMap 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/vmmap)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
