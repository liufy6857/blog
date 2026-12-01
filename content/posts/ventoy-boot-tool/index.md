---
title: "超级好用的装机神器——Ventoy"
date: 2021-08-31T16:37:35
lastmod: 2021-08-31T17:08:48
categories:
  - "storage"
tags: ["系统", "U盘", "ventoy", "Windows", "开源", "引导", "装系统"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2070"
aliases:
  - "/posts/超级好用的装机神器-ventoy/"
---
![Ventoy](/blog/images/2021/08/31/screen_uefi.png)
简单来说，Ventoy是一个制作可启动U盘的开源工具。
有了Ventoy你就无需反复地格式化U盘，你只需要把 ISO/WIM/IMG/VHD(x)/EFI 等类型的文件拷贝到U盘里面就可以启动了，无需其他操作。
你可以一次性拷贝很多个不同类型的镜像文件，Ventoy 会在启动时显示一个菜单来供你进行选择 (参见 截图)。
Ventoy 安装之后，同一个U盘可以同时支持 x86 Legacy BIOS、IA32 UEFI、x86_64 UEFI、ARM64 UEFI 和 MIPS64EL UEFI 模式。
Ventoy 支持大部分常见类型的操作系统 （Windows/WinPE/Linux/Unix/VMware/Xen ...）
目前已经测试了各类超过 730+ 个镜像文件。 支持 distrowatch.com 网站上收录的 90%+ 的操作系统。

- 100% 开源 (许可证)
- 使用简单 (使用说明)
- 快速 (拷贝文件有多快就有多快)
- 可以安装在 U盘/本地硬盘/SSD/NVMe/SD卡等设备上
- 直接从 ISO/WIM/IMG/VHD(x)/EFI 文件启动，无需解开
- ISO/WIM/IMG/VHD(x)/EFI 文件在磁盘上无需连续
- 支持MBR和GPT分区格式
- 同时支持 x86 Legacy BIOS 以及 IA32/x86_64/ARM64/MIPS64 UEFI
- UEFI 模式支持安全启动 (Secure Boot) 说明
- 支持数据持久化 说明
- 支持Windows系统的自动安装部署 说明
- 支持 RHEL7/8/CentOS7/8/SUSE/Ubuntu Server/Debian 等Linux系统的自动安装部署 说明
- 镜像分区支持 FAT32/exFAT/NTFS/UDF/XFS/Ext2(3)(4) 文件系统
- 支持超过4GB的ISO文件
- 保留ISO原始的启动菜单风格(Legacy & UEFI)
- 支持大部分常见操作系统, 已测试730+ 个ISO文件
- 不仅仅是启动，而是完整的安装过程
- 菜单可以在列表模式和目录树模式之间实时、动态切换 说明
- 提出 "Ventoy Compatible" 概念
- 支持插件扩展
- Linux vDisk(vhd/vdi/raw...) 启动解决方案
- 支持向运行环境中插入文件
- 动态替换ISO文件中的原始启动配置文件
- 高度可定制化的主题风格和菜单
- 启动过程中支持U盘设置写保护
- 不影响U盘日常普通使用
- 版本升级时数据不会丢失
- 无需跟随操作系统升级而升级Ventoy
