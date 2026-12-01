---
title: "群晖套件 Virtual Machine Manager 中的虚拟机安装 QEMU Guest Agent"
date: 2021-04-13T14:54:58
categories:
  - "NAS与家庭"
tags: ["群晖", "虚拟机"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1957"
aliases:
  - "/posts/群晖套件-virtual-machine-manager-中的虚拟机安装-qemu-guest-agent/"
---
## 问题
在使用群晖套件中的 Virtual Machine Manager 应用时，创建虚拟机后，想给虚拟机拍摄快照，却发现快照的一致性状态是：崩溃一致性，且在拍快照界面提示需要安装"QEMU Guest Agent"。

## 崩溃一致性与文件系统一致性
## 崩溃一致性（默认）
快照只记录此次虚拟硬盘从上次虚拟硬盘后，已变更的硬盘数据。不能拍摄内存及正在处理的 I/O 操作中的数据。

## 文件系统一致性（安装 QEMU Guest Agent 后）
拍摄快照时，虚拟机会进入冻结状态。内存和待处理的 I/O 操作中的所有文件系统缓存数据都会被写入到硬盘，之后再对硬盘做快照。

## Debian/Ubuntu 虚拟机
虚拟机中执行：

`sudo apt install qemu-guest-agent -y`

## CentOS/RedHat/Fedora 虚拟机
虚拟机中执行：

`sudo yum install qemu-guest-agent -y`

## Windows 虚拟机
首先，打开 Virtual Machine Manager，点击左侧导航条中的"映像"，点击右侧头部的"下载 Guest Tool"。
稍等片刻，当前页面会新增出现 Synology_VMM_Guest_Tool 文件，且状态为良好。
然后，选择侧导航条中的"虚拟机"，选中并编辑 Windows 虚拟机，选择存储，将"其他 ISO 文件"下拉选择"Synology_VMM_Guest_Tool"文件，确认。
接着，连接到 Windows 虚拟机中，查看是否有 CD 盘出现，若无，则重启 Windows 虚拟机即可看见。
最后，打开 CD 盘，双击 Synology_VMM_Guest_Tool.msi，根据提示安装即可。
