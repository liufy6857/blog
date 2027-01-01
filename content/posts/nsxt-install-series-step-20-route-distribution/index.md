---
title: "NSX-T 安装系列 Step 20：在 T0 网关上配置路由分发"
date: 2020-02-11T18:43:38+00:00
lastmod: 2020-03-02T17:36:45+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Tier-0", "BGP", "网关", "路由"]
series: ["NSX-T 安装系列"]
series_order: 25
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的第 1 至 12 步主要聚焦于 NSX-T Datacenter 组件的部署，即 NSX-T Management Cluster、主机与 Edge 传输节点。从第 13 步开始，重点转向了构建我在 [第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/) 中提到的逻辑网络拓扑。

<strong>第二阶段</strong>所有步骤的链接，方便快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建 Overlay 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 从 vDS 到 N-VDS 的批量虚拟机迁移](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的 Uplink 接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- 第 20 步 – 在 T0（Tier-0）网关上配置路由分发 <em><strong>– 本篇博客</strong></em>

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/) 中，我们按照分步说明将 T1（Tier-1）网关连接到 T0（Tier-0）网关，并通过命令行验证了学习到的路由。本篇博客是<strong>第二阶段</strong>（即构建逻辑网络拓扑）的一部分，也是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 20 步”，在本文中我们将按照分步说明在 T0（Tier-0）网关上配置路由分发，并通过命令行验证通告的路由和外部连接性。

下图突出显示了本步骤所关注的“路由设计”逻辑实体：

![图片](img_001.webp)

——————————————————————————————————————————————————

但在继续之前，我建议您快速浏览下面我的其他博客，它们可能对本步骤有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前置步骤（先决条件）：
  - [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
  - [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
  - [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)

<em>假设您已部署 NSX-T Management Cluster，并已配置好主机与 Edge 传输节点，随时可用。如果没有，请参阅本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>中的第 1 至 12 步以获取指导。</em>

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速看一下我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
——————————————————————————————————————————————————</em>

<strong>那么让我们开始吧……</strong>

<strong>1.</strong> 使用“admin”凭据登录两台 Edge 节点，运行下图中以黄色突出显示的命令：

![图片](img_002.webp)

<strong>注意：</strong> <em>get bgp neighbor 192.168.110.1 advertised-routes</em>只显示默认路由，不显示任何 overlay 网段的子网。

<strong>2.</strong> 转到 NSX-T Manager UI，点击 Networking -> Tier-0 Gateways -> 点击三个点（以及 Edit），展开“ROUTE RE-DISTRIBUTION”，点击“Set”：

![图片](img_003.webp)

<strong>3.</strong> 勾选 Tier-0 Subnets 下的“Static Routes”、“Connected Interfaces & Segments”旁边的复选框；勾选 Advertised Tier-1 Subnets 下的“Connected Subnets”，点击 Apply：

![图片](img_004.webp)

<strong>4.</strong> 点击 SAVE 和 CLOSE EDITING：

![图片](img_005.webp)

<strong>好的，现在让我们验证配置：</strong>

<strong>1.</strong> 返回 Edge 节点，运行与之前相同的命令（在下图中以黄色突出显示）：

![图片](img_006.webp)

<strong>注意：</strong> <em>get bgp neighbor 192.168.110.1 advertised-routes</em>显示了所有 overlay 网段的子网。

<strong>2.</strong> 如下图所示，从位于物理网络上（连接到 ToR 交换机）的“External Client”向 Overlay 虚拟机执行 Ping：

![图片](img_007.webp)

<strong>3.</strong> 如果收到响应，就确认了<strong>入向连接性</strong>，即从 External Client 到 Overlay 虚拟机的连通性：

![图片](img_008.webp)

<strong>4.</strong> 您还可以确认<strong>出向连接性</strong>，即从 Overlay 虚拟机到 External Client 的连通性：

![图片](img_009.webp)

以上就是<strong>第二阶段</strong>的最后一步。

<strong>恭喜！</strong>您现在已经成功完成了 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)。我赞赏您投入宝贵时间亲自动手实践 NSX-T Datacenter 的努力。
