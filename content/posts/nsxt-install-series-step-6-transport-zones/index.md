---
title: "NSX-T 安装系列 Step 6：创建传输区域"
date: 2019-12-30T05:49:18+00:00
lastmod: 2020-03-02T17:53:21+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "传输区域", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 9
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)逐步介绍了如何创建"IP 池"，它们将在本系列后续部分用于"隧道端点"。本文是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的"第 6 步"，我们将讨论"传输区域"（Transport Zones，其类型和限制）、N-VDS，以及创建 vLan 和 Overlay 传输区域的逐步说明。

—————————————————————————————————————————————————————
但在继续之前，我建议您快速浏览我下方的其他博客，它们可能对本步骤有用：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中执行 PoC，我还建议您快速浏览我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

<strong>让我们从这个问题开始 – 什么是传输区域？</strong>

传输区域限制了主机可以看到哪些分段（segment，即逻辑交换机），进而限制了哪些虚拟机可以连接到这些分段。一个传输区域可以跨越一个或多个主机集群，而一台主机可以属于多个传输区域。

<strong>限制：</strong>

- 一个分段（逻辑交换机）只能属于一个传输区域。
- 位于不同传输区域中的虚拟机在二层网络中无法进行任何通信。
- 一个分段（逻辑交换机）的跨度仅限于一个传输区域，因此位于不同传输区域中的虚拟机不能处于同一个二层网络。

<strong>传输区域的类型</strong>

- <strong>Overlay（覆盖）：</strong>Overlay 传输区域由主机（VMware ESXi 及受支持的第三方虚拟机监控程序）和 NSX Edge 传输节点共同使用。当主机或 NSX Edge 传输节点被添加到 Overlay 传输区域时，会在该主机或 NSX Edge 上安装一个 N-VDS。
- <strong>VLAN：</strong>VLAN 传输区域同样由主机（VMware ESXi 及受支持的第三方虚拟机监控程序）和 NSX Edge 传输节点共同使用，但用于其 VLAN 上行链路。

<strong>什么是 N-VDS？</strong>

N-VDS 代表 NSX 虚拟分布式交换机（NSX virtual distributed switch），它通过将逻辑路由器的上行链路和下行链路绑定到物理 NIC，实现虚拟到物理的数据包流动。对于上面讨论的两种传输区域——当添加主机或 NSX Edge 传输节点时，都会安装一个相应的 N-VDS。

<strong>技术背景介绍完毕，让我们开始吧……</strong>

1. 点击 System -> Fabric -> Transport Zones -> Add：

![图片](img_001.webp)

2. 指定传输区域和 N-VDS 的名称、主机成员资格条件，流量类型决定了您所创建的"传输区域"类型。暂时选择 <em>Overlay</em>，然后点击 ADD：

![图片](img_002.webp)

3. 创建成功后，将显示如下截图所示的消息：

![图片](img_003.webp)

让我们按照相同的步骤创建 VLAN 传输区域，但在"传输区域"流量类型中选择 vLAN，如下图所示：

![图片](img_004.webp)

以下是本安装系列中"将要"使用的传输区域：

| 传输区域名称 | 传输区域类型 | 详情/相关性 |
| --- | --- | --- |
| TZ-STD-OVERLAY-11 | Overlay | Geneve 封装流量 |
| TZ-STD-VLAN-11 | vLAN | 将 vmkernel 网络从 vDS 迁移到 N-VDS（可选） |
| TZ-STD-VLAN-ToR-A-11 | vLAN | Site A 机架顶部交换机网络 |
| TZ-STD-VLAN-ToR-A-12 | vLAN | Site A 机架顶部交换机网络 |
| TZ-STD-VLAN-ToR-B-11 | vLAN | Site B 机架顶部交换机网络 |
| TZ-STD-VLAN-ToR-B-12 | vLAN | Site B 机架顶部交换机网络 |

到目前为止，我们已经创建了上表中的前两个传输区域，请按照以下截图创建其余基于 vLAN 的传输区域：

![图片](img_005.webp)

至此，创建传输区域的这一步骤顺利完成。

让我们继续本系列的下一篇博客[第 7 步 – 创建上行链路配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)。
