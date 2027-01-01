---
title: "NSX-T 安装系列 Step 16：创建 VLAN 网段"
date: 2020-02-11T16:09:58+00:00
lastmod: 2020-03-02T17:42:45+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "VLAN", "分段"]
series: ["NSX-T 安装系列"]
series_order: 21
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的第 1 至 12 步侧重于设置 NSX-T Datacenter 组件，即 NSX-T 管理集群、主机和 Edge 传输节点。从第 13 步开始，重点转向构建我在[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)中提到的逻辑网络拓扑。

以下是<strong>第二阶段</strong>所有步骤的链接，便于快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建覆盖段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- 第 16 步 – 创建 VLAN 段 <em><strong>– 本篇博客</strong></em>
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的上行接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)讨论了如何将虚拟机从 vDS 迁移到 N-VDS 的分步说明。本篇博客是“第二阶段”即构建逻辑网络拓扑的一部分，也是本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的“第 16 步”，其中我们将讨论 VLAN 段以及如何配置一个 VLAN 段的分步说明。

下图突出显示了本步骤关注的“路由设计”的逻辑实体：

![图片](img_001.webp)

——————————————————————————————————————————————————
在我们继续之前，我建议您简要浏览一下我下面的其他博客，您可能会发现它们对这一步有用：

1. [NSX-T 架构（已修订）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)

<em>假定您已部署 NSX-T 管理集群，主机和 Edge 传输节点已配置并可供使用。如果尚未完成，请参考本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>的第 1 至 12 步以获取指导。</em>

<em>如果您要在家庭实验室中部署此环境，或在嵌套 vSphere 环境中执行 PoC，我还建议您快速浏览一下我的</em><em>博客</em><em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)</em><em>。</em>——————————————————————————————————————————————————

我们在[第 14 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)中创建了覆盖段，为了帮您回顾一下，我复制/粘贴了该步骤的片段，以快速概述段：

**************************************************
<em><strong>段（Segment）</strong>执行逻辑交换机的功能，并连接到网关和虚拟机。与 Tier-1 网关类似，段有不同的命名方式：在简化 UI（策略 UI）中称为“段”（Segment），在高级 UI（管理器 UI）中称为逻辑交换机。</em>

<em>根据（创建段时选择的）“传输区域”，会实例化一个 VLAN 段或覆盖段。</em>

<em><strong>注意</strong>：在增强数据路径（Enhanced Datapath）模式下配置的 N-VDS 交换机支持 IP 发现、SpoofGuard 和 IPFIX 配置文件。</em>
**************************************************

<strong>那么，让我们开始吧……</strong>

<strong>1.</strong> 单击 网络 -> 段 -> 添加段：

![图片](img_002.webp)

<strong>2.</strong> 指定名称为 <em>ToR-A-11</em>，选择传输区域为 <em>TZ-STD-VLAN-TOR-A-11</em>（在[第 – 6 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)中创建），指定 VLAN（如有），然后单击“保存”：

![图片](img_003.webp)

<strong>3.</strong> 当提示是否继续配置段时，单击“否”：

![图片](img_004.webp)

再次按照相同步骤创建 <em>ToR-A-12</em> 段，使用传输区域 <em>TZ-STD-VLAN-TOR-A-12</em>（在[第 – 6 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)中创建），如下图所示：

![图片](img_005.webp)

与在[第 14 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)中创建的覆盖段不同，vCenter N-VDS 上的可视化不会有任何变化，因为本步骤中使用的 VLAN 传输区域仅由 Edge 传输节点使用。

至此，创建 VLAN 段的这一步骤已成功完成。

让我们继续本系列中的下一篇博客[第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)。
