---
title: "NSX-T 安装系列 Step 8：创建传输节点配置文件"
date: 2020-01-05T19:11:54+00:00
lastmod: 2020-07-14T10:56:53+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "配置文件", "传输节点", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 11
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)讨论了"什么是上行链路配置文件"、计算主机的网络设计、针对 Edge VM 的上行链路配置文件考量，并最终给出了创建一个上行链路配置文件的逐步说明。本文是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的"第 8 步"，我们将讨论传输节点配置文件（Transport Node Profiles）、其注意事项，以及如何创建一个传输节点配置文件的逐步说明。

—————————————————————————————————————————————————————
但在继续之前，我建议您快速浏览我下方的其他博客，它们可能对本步骤有用：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前置步骤（先决条件）：
  1. [第 5 步 – 创建 IP 池](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)
  2. [第 6 步 – 创建传输区域](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)
  3. [第 7 步 – 创建上行链路配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中执行 PoC，我还建议您快速浏览我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

<strong>让我们从这个问题开始 – 什么是传输节点配置文件？</strong>

传输节点配置文件将 IP 池、传输区域和上行链路配置文件（在前面步骤中讨论并创建的）组合成一个单一的配置配置文件，应用于传输节点，例如虚拟机监控程序。它定义了传输节点的网络配置，包括 N-VDS 配置、IP 分配以及上行链路到物理 NIC 的映射。

传输节点配置文件应用于 vSphere 集群，以便传播到多个 ESXi 主机，不能直接应用于虚拟机监控程序。必须按照[第 2 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)所述，将 vCenter Server 作为 Compute Manager 添加到 NSX Manager。

<strong>注意：</strong>要删除传输节点配置文件，必须将其从关联的 vSphere 集群中分离。vSphere 集群中现有的传输节点不受影响，但添加到该集群的任何新主机将不再自动转换为传输节点。

<strong>传输节点配置文件注意事项：</strong>

- 每个配置最多可以添加四个 N-VDS 交换机：为 VLAN 传输区域创建的增强型 N-VDS、为 Overlay 传输区域创建的标准 N-VDS、为 Overlay 传输区域创建的增强型 N-VDS。
- 可以为 VLAN 传输区域创建任意数量的标准 N-VDS 交换机。
- 在同一主机上运行多个标准 Overlay N-VDS 交换机和 Edge VM（单主机集群拓扑）时，NSX-T Data Center 提供流量隔离，即通过第一个 N-VDS 的流量与通过第二个 N-VDS 的流量相互隔离，依此类推。每个 N-VDS 上的物理 NIC 必须映射到主机上的 Edge VM，以允许与外部世界进行南北向流量连接。从第一个传输区域中的 VM 发出的数据包必须通过外部路由器或外部 VM 路由到第二个传输区域中的 VM。
- N-VDS 交换机名称必须唯一，不允许重复名称。
- 传输区域 ID 必须唯一，不允许重复 ID。
- 传输节点配置文件中最多可以添加 1000 个传输区域。
- 添加到传输节点配置文件的传输区域必须由某个 N-VDS 实现。

<strong>让我们开始吧……</strong>

1. 点击 -> System -> Fabric -> Profiles -> Transport Node Profiles：

![图片](img_001.webp)

2. 指定名称，选择在[第 6 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)中创建的"Overlay"传输区域，点击 N-VDS，如下图所示：

![图片](img_002.webp)

3. 选择 N-VDS、默认的 NIOC 配置文件、在[第 7 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)中创建的上行链路配置文件、LLDP 配置文件、IP 分配、在[第 5 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)中创建的 IP 池，选择 vmnic2（未使用的物理 NIC），点击 Add PNIC，如下图所示：

![图片](img_003.webp)

4. 选择 vmnic3 和 uplink-2，点击 ADD，如下图所示：

![图片](img_004.webp)

按照上述相同步骤，为 Site B 主机创建另一个传输节点配置文件，即 <em>TNP-Compute-B-11</em>。唯一的区别是在[第 5 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)中创建的 <em>TEP-IP-Pool-B-11</em>。

至此，创建新的传输节点配置文件的这一步骤顺利完成。

让我们继续本系列的下一篇博客[第 9 步 – 配置主机传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-9-configure-host-transport-node/)。
