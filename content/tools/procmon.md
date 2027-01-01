---
title: "Process Monitor"
layout: "tool"
slug: "procmon"
category: "windows"
group: "monitor"
platforms: ["Windows", "Linux"]
tool_tags: ["监控与调试", "微软官方", "常用工具"]
version: "v4.21"
official_updated: "2026-12-10"
featured: true
weight: 11
tool_summary: "实时监控文件系统、注册表、进程、线程和 DLL 活动，支持强大的过滤与堆栈查看。"
usage: "运行后先设置过滤条件（如进程名或路径）以减少噪音，再复现问题并分析事件；可保存 PML 日志用于后续排查。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/procmon"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 Process Monitor（6.9 MB）"
    url: "https://download.sysinternals.com/files/ProcessMonitor.zip"
    kind: "direct"
    primary: true
  - label: "下载 Procmon for Linux （GitHub）"
    url: "https://github.com/microsoft/ProcMon-for-Linux"
    kind: "github"
  - label: "Sysinternals Live 直接运行"
    url: "https://live.sysinternals.com/Procmon.exe"
    kind: "live"
---
## 工具简介

实时监控文件系统、注册表、进程、线程和 DLL 活动，支持强大的过滤与堆栈查看。

## 使用说明

运行后先设置过滤条件（如进程名或路径）以减少噪音，再复现问题并分析事件；可保存 PML 日志用于后续排查。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 Process Monitor 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
