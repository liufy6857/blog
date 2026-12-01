---
title: "VMTools将淡出江湖"
date: 2020-04-18T04:30:34
lastmod: 2021-03-17T23:29:05
categories:
  - "virtualization"
tags: ["虚拟化", "vm", "vmtools", "虚拟机"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=295"
aliases:
  - "/posts/vmtools将淡出江湖/"
---
使用VMware产品的同学，或将告别熟悉的VMtools了，因为VMware已经在较新的Linux版本中，推出了open-vm-tools，以Linux的标准服务和模块的形式，对Linux系统进行驱动、图像、操作等方面的增强，并将替代VMtools。

官方说法是：

VMware会继续在商业版本中，提供VMtools tools 及相关的支持，但是

建议用户转向Open-vm-tools, 

建议用户转向Open-vm-tools,

建议用户转向Open-vm-tools... ...

目前支持Open-vm-tools的Guest OS有：

Fedora 19 and later releases
Debian 7.x and later releases
openSUSE 11.x and later releases
Recent Ubuntu releases (12.04 LTS, 13.10 and later)
Red Hat Enterprise Linux 7.0 and later releases
SUSE Linux Enterprise 12 and later releases
CentOS 7 and later releases
Oracle Linux 7 and later 
为了实现这个集成，VMware开源了VMtools的下列模块：

Linux，Solaris，FreeBSD下多种设备和文件系统驱动
内存气球
电源管理插件
VIX插件，虚拟架构的接口，可以在Guest OS中运行程序、命令及文件系统操作
GuestOS的周期统计数据收集插件
时间同步插件
dndcp，drag and drop插件，文本、文件拷贝粘贴
分辨率设置插件
Guest OS认证服务
命令工具箱，磁盘擦写缩减，电源脚本，时间同步等。
Guest OS SDK库，给Guest OS提供虚机的信息
客户端文件夹共享支持
多显示器支持
GTK 图形界面工具箱
Open-vm-tools的功能包括：

电源管理
配置脚本
自动执行应用、命令行及文件系统操作
操作授权
周期收集Guest OS网络、磁盘、内存使用信息
提供Guest 到主机的心跳，供HA判断Guest可用
在Guest与Host/client间保持时钟同步
文件系统静默，供Host捕获文件一致的Guest快照
在静默文件系统时，执行预冻结与解冻后脚本。
执行预先冻结
快速自定义Guest OS
Workstation和Fution中，在Guest OS和Host之间共享文件夹
在Host/桌面客户端和GuestOS之间的文本、图像和文件的拷贝粘贴
用户可以在Linux发型版本中选择使用VMtools或者Open-vm-tools，VMware不提供open-vm-tools的 OSPs*
>  *Operating System Specific Packages (OSPs): 提供操作系统升级所需的机制，如apt，yum等，以下载、安装和管理组件。
 
Open-vm-tools项目的Github网址：[参考地址](https://github.com/vmware/open-vm-tools "参考地址")
