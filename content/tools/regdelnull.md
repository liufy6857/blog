---
title: "RegDelNull"
layout: "tool"
slug: "regdelnull"
category: "windows"
group: "security"
platforms: ["Windows"]
tool_tags: ["安全与审计", "微软官方"]
version: "v1.12"
official_updated: "2026-12-09"
featured: false
weight: 191
tool_summary: "扫描并删除包含嵌入空字符的注册表键，这类键通常无法用常规注册表编辑器删除。"
usage: "以管理员身份运行 `regdelnull -s` 扫描，确认目标后使用删除选项处理；操作前建议备份注册表。"
docs_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/regdelnull"
official_url: "https://learn.microsoft.com/en-us/sysinternals/downloads/"
license: "免费 · 微软官方"
checked_at: "2026-12-21"
downloads:
  - label: "下载 RegDelNull（324 KB）"
    url: "https://download.sysinternals.com/files/Regdelnull.zip"
    kind: "direct"
    primary: true
---
## 工具简介

扫描并删除包含嵌入空字符的注册表键，这类键通常无法用常规注册表编辑器删除。

## 使用说明

以管理员身份运行 `regdelnull -s` 扫描，确认目标后使用删除选项处理；操作前建议备份注册表。

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 RegDelNull 官方文档](https://learn.microsoft.com/en-us/sysinternals/downloads/regdelnull)
- [Sysinternals 官方工具目录](https://learn.microsoft.com/en-us/sysinternals/downloads/)

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
