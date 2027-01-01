---
title: "NSX-T 安装系列 Step 13：创建 T1（Tier-1）网关"
date: 2020-02-11T12:36:22+00:00
lastmod: 2020-03-02T17:46:30+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Tier-1", "网关", "路由", "分段"]
series: ["NSX-T 安装系列"]
series_order: 17
---

如果您已成功完成本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的第 1 – 12 步 – <strong>恭喜！</strong>您现在已完成所有组件的设置，即 NSX-T 管理集群、主机和 Edge 传输节点。您投入宝贵时间来亲自动手实践 NSX-T Datacenter，值得称赞！从这里开始，我们将深入<strong>第二阶段</strong>，专注于构建我在[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)中提到的逻辑网络拓扑。

以下是<strong>第二阶段</strong>所有步骤的链接，便于快速跳转：

- 第 13 步 – 创建 T1（Tier-1）网关 <em><strong>– 本篇博客</strong></em>
- [第 14 步 – 创建覆盖段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的上行接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-12-create-an-nsx-edge-cluster/)讨论了 Edge 集群、其扩展限制以及如何配置一个 Edge 集群的分步说明。本篇博客开始<strong>第二阶段</strong>，即构建逻辑网络拓扑，也是本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的“第 13 步”，我们将讨论 T1（Tier-1）网关、其注意事项、SR（服务路由器）、DR（分布式路由器），随后介绍如何创建它的分步说明。

下图突出显示了本步骤关注的“路由设计”的逻辑实体：

![图片](img_001.webp)

——————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，您可能会发现它们对这一步有用：

1. [NSX-T 架构（已修订）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)

<em>假定您已部署 NSX-T 管理集群，主机和 Edge 传输节点已配置并可供使用。如果尚未完成，请参考本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>的第 1 至 12 步以获取指导。</em>

<em>如果您要在家庭实验室中部署此环境，或在嵌套 vSphere 环境中执行 PoC，我还建议您快速浏览一下我的博客[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。</em>——————————————————————————————————————————————————

<strong>Tier-1 网关</strong>执行 tier-1 逻辑路由器的功能。它拥有连接段的下行链路连接，以及自动连接到 tier-0 网关的上行链路连接。Tier-1 网关的自动连接支持<em>路由通告、静态路由和递归静态路由</em>。

NSX-T v2.4 引入了许多变更，其中之一是新的 UI，即引入“简化 UI”（也称为策略 UI）和“高级 UI”（也称为管理器 UI）。如果您熟悉 NSX-T 的先前版本（v2.3 及更早版本），在新的“简化 UI”中，“Tier-1 路由器”现在被称为“Tier-1 网关”，但在“高级 UI”中仍被称为 Tier-1 逻辑路由器。

<strong>背景：</strong>每个逻辑路由器都包含一个服务路由器（SR）和一个分布式路由器（DR）。DR 分布在属于同一传输区域的所有传输节点上，而 SR 则集中实例化在 Edge 设备上。对于无法分布的服务，即物理连接、NAT、DHCP、负载均衡器等，需要 SR 实例。

- 当某个段连接到 Tier-1 网关时，Tier-1 网关的 DR 组件会在传输节点上实例化，从而提供东西向路由。
- 而 Tier-1 网关的 SR 组件在配置了 DNAT、Edge 防火墙或负载均衡器时，会在 Edge 节点上实例化。
- T1 SR 到 T0 DR 的自动连接由“Inter-Tier” LS/段（VNI 65549）使用 100.64 子网（保留）完成
- DR 到 SR 的自动连接由“中转段”（Transit Segment）LS/段（VNI 69639）使用 169.254 子网（保留）完成

<strong>Tier-1 网关注意事项：</strong>

- 发往和来自另一个 tier-1 逻辑路由器的流量按以下顺序处理：先 DNAT，然后 Edge 防火墙，最后负载均衡器。
- Tier-1 逻辑路由器内部的流量先经过 DNAT，然后经过负载均衡器处理；跳过 Edge 防火墙处理。
- 如果 Tier-1 网关仅用于东西向路由，则不应将其连接到 Tier-0 路由器，否则流量会经由 Edge 节点绕行（trombones）。
- Tier-1 网关不具备提供物理连接的功能，该功能由 Tier-0 路由器完成（将在[第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/) 中讨论）
- 负载均衡器仅在 Tier-1 路由器上受支持

如果您想进一步深入了解 NSX-T 路由，请参阅 Amit Aneja 撰写的[这篇](https://blogs.vmware.com/networkvirtualization/2017/09/nsx-t-routing-where-you-need-it.html/)博客。

<strong>那么，让我们开始吧……</strong>

<strong>1.</strong>单击 网络 -> Tier-1 网关 -> 添加 TIER-1 网关

![图片](img_002.webp)

<strong>2.</strong>指定名称为“T1-GW-A-11”，其他所有设置保持默认，单击“保存”：

<strong>注意：</strong>此时我们尚未将 Tier-1 网关链接到 Tier-0 网关。它将在[第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)中进行链接。

![图片](img_003.webp)

<strong>3.</strong>当询问是否继续配置 Tier-1 网关时，单击“否”：

![图片](img_004.webp)

确认状态，当 Tier-1 网关可供使用时，它应显示“Up”：

![图片](img_005.webp)

至此，创建 NSX-T Tier-1 网关这一简短步骤已成功完成。

让我们继续本系列中的下一篇博客[第 14 步 – 创建覆盖段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)。
