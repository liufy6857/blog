---
title: "NSX-T 系列：第 03 部分 - 添加计算管理器"
date: 2021-08-14T12:31:47+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "计算管理器"]
series: ["NSX-T 系列"]
series_order: 3
---

## 1、计算管理器介绍

计算管理器是指我们可以管理多个主机的媒介，在 VMware 中相当于 vCenter。NSX-T Data Center 会轮询计算管理器，以从 vCenter Server 中收集集群信息。
在 NSX-V 中，独立 VC 与独立 NSX Manager 配对使用，并且通过 vCenter 插件网络和安全来使用 NSX 的功能。但是在 NSX-T 中，我们通过 NSX-Manager 管理所有功能，没有通过 vCenter 的依赖。

在 NSX-T 中，我们可以将多个 vCenter 连接到同一个NSX Manager(联邦)，可以为每个 DC 安装一个 NSX-Manager (分角色)并可以将其连接到多个 vCenter。这种架构使网络管理员可以从 NSX Manager 使用NSX的功能，无需在 vCenter 级别执行任何任务。

## 2、添加计算管理器

1、要添加 计算管理器，您需要导航到<strong>系统 > Fabric > 计算管理器</strong>，点击添加计算管理器

![图片](img_001.webp)

2、在界面中输入vCenter 的 IP地址或者FQDN 信息，用户名/密码来添加 vCenter。

![图片](img_002.webp)

3、添加指纹

![图片](img_003.webp)

4、添加完成

![图片](img_004.webp)
