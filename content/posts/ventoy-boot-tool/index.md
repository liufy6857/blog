---
title: "超级好用的装机神器——Ventoy"
date: 2021-08-31T16:37:35
lastmod: 2021-08-31T17:08:48
categories:
  - "storage"
tags: ["系统", "Windows", "开源"]
params:
aliases:
  - "/posts/超级好用的装机神器-ventoy/"
---
![Ventoy](/blog/images/2021/08/31/screen_uefi.webp)
## 简介

简单来说，Ventoy 是一个制作可启动 U 盘的开源工具。
有了 Ventoy 你就无需反复地格式化 U 盘，你只需要把 ISO/WIM/IMG/VHD(x)/EFI 等类型的文件拷贝到 U 盘里面就可以启动了，无需其他操作。
你可以一次性拷贝很多个不同类型的镜像文件，Ventoy 会在启动时显示一个菜单来供你进行选择 (参见 截图)。
Ventoy 安装之后，同一个 U 盘可以同时支持 x86 Legacy BIOS、IA32 UEFI、x86_64 UEFI、ARM64 UEFI 和 MIPS64EL UEFI 模式。
Ventoy 支持大部分常见类型的操作系统 （Windows/WinPE/Linux/Unix/VMware/Xen ...）
目前已经测试了各类超过 730+ 个镜像文件。 支持 distrowatch.com 网站上收录的 90%+ 的操作系统。

## 功能特性

- 100% 开源 (许可证)
- 使用简单 (使用说明)
- 快速 (拷贝文件有多快就有多快)
- 可以安装在 U 盘/本地硬盘/SSD/NVMe/SD 卡等设备上
- 直接从 ISO/WIM/IMG/VHD(x)/EFI 文件启动，无需解开
- ISO/WIM/IMG/VHD(x)/EFI 文件在磁盘上无需连续
- 支持 MBR 和 GPT 分区格式
- 同时支持 x86 Legacy BIOS 以及 IA32/x86_64/ARM64/MIPS64 UEFI
- UEFI 模式支持安全启动 (Secure Boot) 说明
- 支持数据持久化 说明
- 支持 Windows 系统的自动安装部署 说明
- 支持 RHEL7/8/CentOS7/8/SUSE/Ubuntu Server/Debian 等 Linux 系统的自动安装部署 说明
- 镜像分区支持 FAT32/exFAT/NTFS/UDF/XFS/Ext2(3)(4) 文件系统
- 支持超过 4GB 的 ISO 文件
- 保留 ISO 原始的启动菜单风格(Legacy & UEFI)
- 支持大部分常见操作系统, 已测试 730+ 个 ISO 文件
- 不仅仅是启动，而是完整的安装过程
- 菜单可以在列表模式和目录树模式之间实时、动态切换 说明
- 提出 "Ventoy Compatible" 概念
- 支持插件扩展
- Linux vDisk(vhd/vdi/raw...) 启动解决方案
- 支持向运行环境中插入文件
- 动态替换 ISO 文件中的原始启动配置文件
- 高度可定制化的主题风格和菜单
- 启动过程中支持 U 盘设置写保护
- 不影响 U 盘日常普通使用
- 版本升级时数据不会丢失
- 无需跟随操作系统升级而升级 Ventoy
