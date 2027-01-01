---
title: "NSX-T 安装系列 Step 17：创建 T0（Tier-0）网关（Active-Active）并配置 BGP"
date: 2020-02-11T17:00:44+00:00
lastmod: 2020-03-02T17:41:51+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Tier-0", "BGP", "网关", "路由", "ECMP"]
series: ["NSX-T 安装系列"]
series_order: 22
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的第 1 至 12 步主要聚焦于 NSX-T Datacenter 组件的部署，即 NSX-T Management Cluster、主机与 Edge 传输节点。从第 13 步开始，重点转向了构建我在 [第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/) 中提到的逻辑网络拓扑。

<strong>第二阶段</strong>所有步骤的链接，方便快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建 Overlay 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 从 vDS 到 N-VDS 的批量虚拟机迁移](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- 第 17 步 – 创建 T0（Tier-0）网关 [active-active] 并配置 BGP <em><strong>– 本篇博客</strong></em>
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的 Uplink 接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/) 讨论了 VLAN 网段以及如何配置网段的分步说明。本篇博客是<strong>第二阶段</strong>（即构建逻辑网络拓扑）的一部分，也是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 17 步”，在本文中我们将讨论 T0（Tier-0）网关及其注意事项、SR（Service Router，服务路由器）、DR（Distributed Router，分布式路由器），随后给出创建 active-active T0 网关的分步说明。

下图突出显示了本步骤所关注的“路由设计”逻辑实体：

![图片](img_001.webp)

——————————————————————————————————————————————————
但在继续之前，我建议您快速浏览下面我的其他博客，它们可能对本步骤有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前置步骤（先决条件）：[第 16 步 – 创建 VLAN 网段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)

<em>假设您已部署 NSX-T Management Cluster，并已配置好主机与 Edge 传输节点，随时可用。如果没有，请参阅本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>中的第 1 至 12 步以获取指导。</em>

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速看一下我的</em><em>博客</em><em>[家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)</em><em>。</em>——————————————————————————————————————————————————

<strong>Tier-0 网关</strong>执行 Tier-0 逻辑路由器的功能。它具有到 Tier-1 网关的下行连接（自动接入 auto-plumb）[创建于[第 13 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)]，以及到物理网络的上行连接。

NSX-T v2.4 引入了大量变更，其中之一是新的 UI，即引入了“Simplified UI（简化 UI）”（也称为 Policy UI）和“Advance UI（高级 UI）”（也称为 Manager UI）。如果您熟悉之前版本的 NSX-T（v2.3 及更早版本），那么“Tier-0 Router”在新的“Simplified UI”中现在称为“Tier-0 Gateway”，而在“Advance UI”中称为“Tier-0 logical router”。

<strong>背景：</strong>每个逻辑路由器都包含一个服务路由器（SR）和一个分布式路由器（DR）。DR 分布于属于同一传输区域的所有传输节点上，而 SR 则集中实例化在 Edge 设备上。对于无法分布的服务（即物理连接、NAT、DHCP、负载均衡器等），需要一个 SR 实例。

- 当 T1 网关连接到 Tier-0 网关时，Tier-0 网关的 DR 组件会在所有传输节点上实例化。
- 而当需要物理路由、DNAT、Edge 防火墙等服务时，Tier-0 网关的 SR 组件会在 Edge 节点上实例化。
- T1 SR 到 T0 DR 的自动接入由“Inter-Tier”LS/Segment（VNI 65549）使用 100.64 子网（保留）完成。
- DR 到 SR 的自动接入由“Transit Segment”LS/Segment（VNI 69639）使用 169.254 子网（保留）完成。

<strong>Tier-0 网关注意事项：</strong>

- 每个 Edge 节点仅支持一个（1 个）Tier-0 网关或逻辑路由器
- Tier-0 网关的高可用性（HA）可以是 active-active（ECMP）或 active-standby
- 有状态服务（即 NAT、防火墙、VPN 等）在 active-active（ECMP）模式下不受支持
- 创建网关后，HA 模式无法更改
- active-standby 上的 HA VIP 从 v2.5 起才可用
- 如果配置了路由重分发，则只能使用两组来源，即 Tier-0 子网和通告的 Tier-1 子网。

<strong>那么让我们开始吧……</strong>

<strong>1.</strong> 点击 Networking -> Tier-0 Gateways -> ADD TIER-0 GATEWAY

![图片](img_002.webp)

<strong>2.</strong>将名称指定为 <em>T0-GW-A-11</em>，将 Ha Mode 选择为“Active-Active”，Edge Cluster 选择为 <em>ESG-Cluster-A-11</em>（创建于[第 12 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-12-create-an-nsx-edge-cluster/)），然后点击 SAVE：

![图片](img_003.webp)

<strong>3.</strong> 当被询问是否继续配置 Tier-1 网关时，点击“Yes”：

![图片](img_004.webp)

<strong>4.</strong> 点击“Interfaces”，然后点击“Set”：

![图片](img_005.webp)

<strong>5.</strong> 点击“ADD INTERFACE”

![图片](img_006.webp)

<strong>6.</strong> 将名称指定为 <em>Uplink-ToR-A-11</em>，填写 IP，将 Connected to Segments 指定为 <em>ToR-A-11</em>（创建于[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)），Edge Node 指定为 <em>ESG-NSXt-A-11</em>（部署于[第 10 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)），点击“SAVE”。再次点击“ADD INTERFACE”：

![图片](img_007.webp)

<strong>7.</strong> 这次将名称指定为 <em>Uplink-ToR-A-12</em>，填写 IP，将 Connected to Segments 指定为 <em>ToR-A-12</em>（创建于[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)），Edge Node 指定为“<em>ESG-NSXt-A-12”</em>（部署于[第 10 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)），点击“SAVE”：

![图片](img_008.webp)

<strong>8.</strong> 此时两个接口都应列出并显示状态为“Up”：

![图片](img_009.webp)

<strong>9.</strong> 点击 BGP，将 Local AS 号指定为 <em>65111</em>，点击“SAVE”：

![图片](img_010.webp)

<strong>10.</strong> 点击 BGO Neighbors 旁边的“SET”：

![图片](img_011.webp)

<strong>11.</strong> 点击“Add BGP NEIGHBOURS”：

![图片](img_012.webp)

<strong>12.</strong> 指定 ToR（物理交换机）接口的 IP 地址、Remote AS 号，点击“SAVE”。再次点击“Add BGP NEIGHBOURS”：

![图片](img_013.webp)

<strong>13.</strong> 指定第二个邻居接口、Remote AS 号，点击“SAVE”：

![图片](img_014.webp)

<strong>14.</strong> 确认状态为“Up”，点击“CLOSE”：

![图片](img_015.webp)

<strong>15.</strong> 点击“CLOSE EDITNIG”：

![图片](img_016.webp)

确认状态显示为“Up”，如下图所示：

![图片](img_017.webp)

以上就完成了本步骤：成功创建 T1（Tier-0）网关、配置 BGP 及其邻居。

<strong>注意：</strong>本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的范围仅为这个“Active-Active”Tier-0 网关的每个 Edge 节点配置一个（1 个）接口。

默认情况下，Tier-0 会尝试在所有可用的外部（Uplink）接口上建立 BGP 邻居。但是，如果您有两台（2 台）ToR 物理交换机，并希望每个 Edge 节点有两个接口，则需要将 BGP 邻居映射到使用特定的 Uplink（外部）接口，这需要通过“Advanced UI”完成，将在本系列的下一篇博客 [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的 Uplink 接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/) 中讨论。
