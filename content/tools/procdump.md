---
title: "ProcDump"
layout: "tool"
slug: "procdump"
category: "windows"
group: "monitor"
platforms: ["Windows", "Linux", "macOS"]
tool_tags: ["监控与调试", "微软官方", "常用工具"]
version: "v12.02"
official_updated: "2026-10-15"
featured: true
weight: 15
tool_summary: "捕获进程转储文件，可根据 CPU 峰值、窗口挂起或未处理异常自动触发，常用于分析卡顿与崩溃。"
usage: "例如 `procdump -ma <PID>` 生成完整转储，`procdump -e -ma <进程名> <输出目录>` 在异常时自动捕获；完整选项见官方文档。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/procdump"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 ProcDump（1.2 MB）"
    url: "https://download.sysinternals.com/files/Procdump.zip"
    kind: "direct"
    primary: true
  - label: "下载 ProcDump for Linux （GitHub）"
    url: "https://github.com/microsoft/ProcDump-for-Linux"
    kind: "github"
  - label: "下载 ProcDump for Mac （GitHub）"
    url: "https://github.com/microsoft/ProcDump-for-Mac"
    kind: "github"
---
## 工具简介

捕获进程转储文件，可根据 CPU 峰值、窗口挂起或未处理异常自动触发，常用于分析卡顿与崩溃。

## 使用说明

例如 `procdump -ma <PID>` 生成完整转储，`procdump -e -ma <进程名> <输出目录>` 在异常时自动捕获；完整选项见官方文档。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 ProcDump 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
