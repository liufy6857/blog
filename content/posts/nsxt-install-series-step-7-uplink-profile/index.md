---
title: "NSX-T 安装系列 Step 7：创建上行链路配置文件"
date: 2019-12-31T00:14:44+00:00
lastmod: 2020-07-14T11:39:56+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "配置文件", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 10
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)讨论了"传输区域"（其类型和限制）、N-VDS，以及创建 vLan 和 Overlay 传输区域的逐步说明。本文是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的"第 7 步"，我们将讨论"什么是上行链路配置文件"（Uplink Profile）、计算主机的网络设计、针对 Edge VM 的上行链路配置文件考量，并最终给出创建一个上行链路配置文件的逐步说明。

—————————————————————————————————————————————————————
但在继续之前，我建议您快速浏览我下方的其他博客，它们可能对本步骤有用：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前一步骤：[第 6 步 – 创建传输区域](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中执行 PoC，我还建议您快速浏览我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

<strong>让我们从这个问题开始 – 什么是上行链路配置文件？</strong>

上行链路配置文件定义了从虚拟机监控程序主机到逻辑交换机（分段）的链路策略，或从 NSX Edge 节点到机架顶部交换机的链路策略，即组合策略（teaming policies）、活动/备用链路、VLAN ID 和 MTU 设置。

<strong>针对 Edge VM 的上行链路配置文件考量：</strong>

- 使用 NSX Edge VM 时不支持备用上行链路。为基于 VM 的 NSX Edge 创建的每个上行链路配置文件，必须仅指定一个活动上行链路，且不指定备用上行链路。
- NSX Edge VM 现在允许在同一 N-VDS 上为 TEP（隧道端点）使用多个上行链路。每个上行链路可以有一个具有独特名称和 IP 地址的 NIC，必须使用"Load Balanced Source"组合策略来实现负载均衡。

对于负载均衡——虚拟机监控程序主机必须具有两个未使用的物理链路，供 N-VDS 使用。不过，对于 NSX Edge 的隧道端点和 VLAN 上行链路，fp-ethX 链路可以使用单个物理链路。

有四个预定义的上行链路配置文件，可满足大多数使用场景。本文重点介绍如何创建一个定制的上行链路配置文件，例如多 TEP 上行链路配置文件，它将在本系列后续部分用于计算 ESXi 主机。

计算主机"未来"网络的设计如下图所示：

![图片](img_001.webp)

<strong>让我们开始吧……</strong>

1. 点击 -> System -> Fabric -> Profiles -> Uplink Profiles -> Add：
<strong><em>注意：</em></strong><em>如下图所示为四个预定义的上行链路配置文件：</em>

![图片](img_002.webp)

2. 指定名称，将组合策略（Teaming Policy）选择为 <em>Load balance source</em>，并将 <em>uplink-1,uplink-2</em> 都设为"Active Uplinks"：

![图片](img_003.webp)

<strong>注意：</strong>在上面的截图中我没有指定任何"Transport vLAN"，因为为了简单起见，我在本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)中不使用 VLAN；但在生产环境中，您可以在此处指定该 vLAN，用于在[第 9 步 – 配置主机传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-9-configure-host-transport-node/)中创建的所有主机 TEP。

下面的截图显示了新上行链路策略已成功创建：

![图片](img_004.webp)

至此，创建新的"上行链路配置文件"的这一步骤顺利完成。

让我们继续本系列的下一篇博客[第 8 步 – 创建传输节点配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)。
