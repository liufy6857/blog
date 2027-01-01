---
title: "NSX-T 系列：第 05 部分 - 创建传输区域"
date: 2021-08-14T13:32:08+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "传输区域"]
series: ["NSX-T 系列"]
series_order: 5
---

## 1、介绍

NSX-T 上的传输区域被定义为一组节点，这些节点可以通过一个或多个接口 (TEP) 跨物理基础设施相互通信。在传输节点中，分为主机传输节点(ESXi/KVM)和边缘传输节点(Edge)参与传输区域：

<strong>>> Overlay</strong>：用作传输节点之间的内部隧道，它是 VXLAN 封装。

<strong>>> VLAN：</strong>它用于 NSX-T Edge 之间的南北连接和到物理路由器的上行链路连接。会将带有 802.1Q 标记的流量从 NSXT-Edge 传送到上行链路路由器。

![图片](img_001.webp)

## 2、传输区域属性

1. 单个传输区域可以包含所有类型的传输节点（ESXi、KVM、裸机服务器和 NSX Edge）。
2. 传输区域标识流量类型（ VLAN 或 Overlay ）。
3. 可以选择根据要求配置一个或多个传输区域。
4. 传输区域不代表安全边界，但为了将流量与 ESXi 的 vmnic 级别隔离，可以设计。（在本博客的进一步内容中，将通过一个用例进行解释）。
5. 传输区域中的每个传输节点都可以配置为 N-VDS 或 VDS。（ESXi 和 KVM 支持 N-VDS，但仅 ESXi VDS 7.0 支持 ）。
6. 可以将多个 VLAN 添加到传输区域。
7. N-DVS 最多只能连接一个传输区。

## 3、添加传输区域

1、可以通过<strong>系统>>Fabric>>传输区域>>添加区域，</strong>安装完NSX Manager 默认会有2个传输区域

![图片](img_002.webp)

2、输入传输区域名称 TZ-Overlay，流量类型选择覆盖网络，点击添加。

![图片](img_003.webp)

3、输入传输区域名称 TZ-VLAN，流量类型选择VLAN网络，点击添加。

![图片](img_004.webp)

6、传输区域创建完成，如下图所示

![图片](img_005.webp)
