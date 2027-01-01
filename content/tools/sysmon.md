---
title: "Sysmon"
layout: "tool"
slug: "sysmon"
category: "windows"
group: "monitor"
platforms: ["Windows", "Linux"]
tool_tags: ["监控与调试", "微软官方", "常用工具"]
version: "v15.31"
official_updated: "2026-12-15"
featured: true
weight: 13
tool_summary: "系统监控服务，通过 Windows 事件日志记录进程创建、网络连接、文件变化等关键活动，常与 SIEM 配合做日志分析。"
usage: "安装服务时加载 XML 配置文件（如 `sysmon -accepteula -i sysmonconfig.xml`），更新配置使用 `sysmon -c <配置>`；推荐使用官方或社区维护的配置模板。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 Sysmon（3.5 MB）"
    url: "https://download.sysinternals.com/files/Sysmon.zip"
    kind: "direct"
    primary: true
  - label: "下载 Sysmon for Linux （GitHub）"
    url: "https://github.com/microsoft/SysmonForLinux"
    kind: "github"
---
## 工具简介

系统监控服务，通过 Windows 事件日志记录进程创建、网络连接、文件变化等关键活动，常与 SIEM 配合做日志分析。

## 使用说明

安装服务时加载 XML 配置文件（如 `sysmon -accepteula -i sysmonconfig.xml`），更新配置使用 `sysmon -c <配置>`；推荐使用官方或社区维护的配置模板。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 Sysmon 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
