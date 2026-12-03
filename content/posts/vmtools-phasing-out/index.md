---
title: "VMTools将淡出江湖"
date: 2020-04-18T04:30:34
lastmod: 2021-03-17T23:29:05
categories:
  - "virtualization"
tags: ["虚拟化", "vm", "vmtools", "虚拟机"]
params:
aliases:
  - "/posts/vmtools将淡出江湖/"
---
## 简介

使用 VMware 产品的同学，或将告别熟悉的 VMtools 了，因为 VMware 已经在较新的 Linux 版本中，推出了 open-vm-tools，以 Linux 的标准服务和模块的形式，对 Linux 系统进行驱动、图像、操作等方面的增强，并将替代 VMtools。

官方说法是：

VMware 会继续在商业版本中，提供 VMtools tools 及相关的支持，但是

建议用户转向 Open-vm-tools,

建议用户转向 Open-vm-tools,

建议用户转向 Open-vm-tools... ...

## 支持的 Guest OS

目前支持 Open-vm-tools 的 Guest OS 有：

Fedora 19 and later releases
Debian 7.x and later releases
openSUSE 11.x and later releases
Recent Ubuntu releases (12.04 LTS, 13.10 and later)
Red Hat Enterprise Linux 7.0 and later releases
SUSE Linux Enterprise 12 and later releases
CentOS 7 and later releases
Oracle Linux 7 and later
## 开源模块

为了实现这个集成，VMware 开源了 VMtools 的下列模块：

Linux，Solaris，FreeBSD 下多种设备和文件系统驱动
内存气球
电源管理插件
VIX 插件，虚拟架构的接口，可以在 Guest OS 中运行程序、命令及文件系统操作
GuestOS 的周期统计数据收集插件
时间同步插件
dndcp，drag and drop 插件，文本、文件拷贝粘贴
分辨率设置插件
Guest OS 认证服务
命令工具箱，磁盘擦写缩减，电源脚本，时间同步等。
Guest OS SDK 库，给 Guest OS 提供虚机的信息
客户端文件夹共享支持
多显示器支持
GTK 图形界面工具箱
## 功能特性

Open-vm-tools 的功能包括：

电源管理
配置脚本
自动执行应用、命令行及文件系统操作
操作授权
周期收集 Guest OS 网络、磁盘、内存使用信息
提供 Guest 到主机的心跳，供 HA 判断 Guest 可用
在 Guest 与 Host/client 间保持时钟同步
文件系统静默，供 Host 捕获文件一致的 Guest 快照
在静默文件系统时，执行预冻结与解冻后脚本。
执行预先冻结
快速自定义 Guest OS
Workstation 和 Fution 中，在 Guest OS 和 Host 之间共享文件夹
在 Host/桌面客户端和 GuestOS 之间的文本、图像和文件的拷贝粘贴
用户可以在 Linux 发型版本中选择使用 VMtools 或者 Open-vm-tools，VMware 不提供 open-vm-tools 的 OSPs*
>  *Operating System Specific Packages (OSPs): 提供操作系统升级所需的机制，如 `apt`，`yum` 等，以下载、安装和管理组件。

Open-vm-tools 项目的 Github 网址：[参考地址](https://github.com/vmware/open-vm-tools "参考地址")
