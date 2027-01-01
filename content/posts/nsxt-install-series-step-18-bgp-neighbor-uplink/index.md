---
title: "NSX-T 安装系列 Step 18：T0 网关——将 BGP 邻居映射到指定上行链路接口"
date: 2020-02-11T17:34:31+00:00
lastmod: 2020-03-02T17:39:35+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Tier-0", "BGP", "网关", "路由协议"]
series: ["NSX-T 安装系列"]
series_order: 23
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的第 1 至 12 步主要聚焦于 NSX-T Datacenter 组件的部署，即 NSX-T Management Cluster、主机与 Edge 传输节点。从第 13 步开始，重点转向了构建我在 [第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/) 中提到的逻辑网络拓扑。

<strong>第二阶段</strong>所有步骤的链接，方便快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建 Overlay 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 从 vDS 到 N-VDS 的批量虚拟机迁移](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- 第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的 Uplink 接口 <strong>–</strong> <em><strong>本篇博客</strong></em>
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/) 讨论了 T0（Tier-0）网关及其注意事项、SR（Service Router，服务路由器）、DR（Distributed Router，分布式路由器），随后给出了创建 active-active T0 网关的分步说明。本篇博客是<strong>第二阶段</strong>（即构建逻辑网络拓扑）的一部分，也是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 18 步”，在本文中我们将讨论“为什么”需要将 BGP 邻居映射到特定的 Uplink（外部）接口，并给出如何映射以及通过命令行进行验证的分步说明。

——————————————————————————————————————————————————
但在继续之前，我建议您快速浏览下面我的其他博客，它们可能对本步骤有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前置步骤（先决条件）：[第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP 邻居](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)

<em>假设您已部署 NSX-T Management Cluster，并已配置好主机与 Edge 传输节点，随时可用。如果没有，请参阅本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>中的第 1 至 12 步以获取指导。</em>

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速看一下我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
——————————————————————————————————————————————————–</em>

<strong>好了，问题是“为什么”需要这一步？</strong>

默认情况下，Tier-0 会尝试在所有可用的外部（Uplink）接口上建立 BGP 邻居。如果您有两台（2 台）ToR 物理交换机，并希望每个 Edge 节点有两个接口，则需要将 BGP 邻居映射到使用特定的 Uplink（外部）接口，这通过“Advanced UI”完成。

<strong>注意：</strong>NSX-T v2.4 引入了大量变更，其中之一是新的 UI，即引入了“Simplified UI（简化 UI）”（也称为 Policy UI）和“Advance UI（高级 UI）”（也称为 Manager UI）。如果您熟悉之前版本的 NSX-T（v2.3 及更早版本），那么“Tier-0 Router”在新的“Simplified UI”中现在称为“Tier-0 Gateway”，而在“Advance UI”中称为“Tier-0 logical router”。

<strong>那么让我们开始吧……</strong>

<strong>1.</strong> 点击“Advanced Networking & Security” -> Networking -> Routers -> 点击 T0 网关，即 T0-GW-A-11（创建于[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)）-> Routing -> BGP：

![图片](img_001.webp)

<strong>2.</strong> 点击 User -> 选择第一个邻居 IP，即 192.168.110.1 -> 点击“EDIT”：

![图片](img_002.webp)

<strong>3.</strong> 点击 Local Address -> 取消勾选“All Uplinks” -> 从下拉菜单中选择 Uplink：

![图片](img_003.webp)

<strong>4.</strong> 选择适当的 Uplink，即 <em>192.168.110.3 (Uplink-ToR-A-11)</em>，然后点击“SAVE”：

![图片](img_004.webp)

<strong>5.</strong> 按照相同的步骤将第二个邻居 <em>192.168.120.1</em> 映射到 <em>192.168.120.3 (Uplink-ToR-A-12)</em>：

![图片](img_005.webp)

让我们通过命令行验证 BGP 邻居的建立情况：

1. 以“admin”身份登录其中一台 Edge 节点
2. 运行以下命令以列出所有逻辑路由器：

<em>get logical-router</em>

确定 T0-GW-A-11 Service Router 的 VRF 编号，在我的环境中是“2”

1. 运行命令 vrf <number> ：

<em>vrf 2</em>

1. 接下来运行以下命令以显示所有 BGP 邻居的摘要：

<em>get bgp neighbor summary</em>

<strong>注意：</strong>BGP 邻居 192.168.110.1 的状态显示为 Established

1. 要列出所有学习到的路由，运行以下命令：

<em>get route bgp</em>

1. 输出现在将显示从 BGP 邻居 192.168.110.1 学习到的默认路由

在第二台 Edge 节点上按照相同的步骤操作，如下图所示：

![图片](img_006.webp)

以上就完成了本步骤：成功将 BGP 邻居映射到特定的 Uplink，并通过命令行验证了配置。

让我们继续本系列的下一篇博客 [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)。
