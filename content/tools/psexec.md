---
title: "PsExec"
layout: "tool"
slug: "psexec"
category: "windows"
group: "remote"
platforms: ["Windows"]
tool_tags: ["远程管理", "微软官方", "常用工具"]
version: "v2.44"
official_updated: "2026-11-05"
featured: true
weight: 16
tool_summary: "在本地或远程 Windows 系统上执行进程和命令，无需预先安装客户端。"
usage: "例如 `psexec \\\\<远程主机> -u <用户> cmd` 打开远程命令行；需要目标主机开启管理共享并具备管理员凭据。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/psexec"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 PsTools（5 MB）"
    url: "https://download.sysinternals.com/files/PSTools.zip"
    kind: "direct"
    primary: true
---
## 工具简介

在本地或远程 Windows 系统上执行进程和命令，无需预先安装客户端。

## 使用说明

例如 `psexec \\<远程主机> -u <用户> cmd` 打开远程命令行；需要目标主机开启管理共享并具备管理员凭据。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 PsExec 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/psexec)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
