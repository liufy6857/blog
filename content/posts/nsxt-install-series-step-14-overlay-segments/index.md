---
title: "NSX-T 安装系列 Step 14：创建覆盖网段（Overlay Segments）"
date: 2020-02-11T13:00:40+00:00
lastmod: 2020-03-02T17:45:49+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "分段", "覆盖网络", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 18
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的第 1 至 12 步侧重于设置 NSX-T Datacenter 组件，即 NSX-T 管理集群、主机和 Edge 传输节点。从第 13 步开始，重点转向构建我在[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)中提到的逻辑网络拓扑。

以下是<strong>第二阶段</strong>所有步骤的链接，便于快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- 第 14 步 – 创建覆盖段 <em><strong>– 本篇博客</strong></em>
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的上行接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)讨论了 T1（Tier-1）网关、其注意事项、SR（服务路由器）、DR（分布式路由器），随后介绍了如何创建它的分步说明。本篇博客是<strong>第二阶段</strong>即构建逻辑网络拓扑的一部分，也是本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的“第 14 步”，我们将讨论覆盖段（Overlay Segments）以及如何配置一个覆盖段的分步说明。

下图突出显示了本步骤关注的“路由设计”的逻辑实体：

![图片](img_001.webp)

——————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，您可能会发现它们对这一步有用：

1. [NSX-T 架构（已修订）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 之前的步骤（先决条件）：[第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)

<em>假定您已部署 NSX-T 管理集群，主机和 Edge 传输节点已配置并可供使用。如果尚未完成，请参考本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>的第 1 至 12 步以获取指导。</em>

<em>如果您要在家庭实验室中部署此环境，或在嵌套 vSphere 环境中执行 PoC，我还建议您快速浏览一下我的博客[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。
——————————————————————————————————————————————————–</em>

<strong>段（Segment）</strong>执行逻辑交换机的功能，并连接到网关和虚拟机。与 Tier-1 网关类似，段有不同的命名方式：在简化 UI（策略 UI）中称为“段”（Segment），在高级 UI（管理器 UI）中称为逻辑交换机。

根据（创建段时选择的）“传输区域”，会实例化一个 VLAN 段或覆盖段。

<strong>注意</strong>：在增强数据路径（Enhanced Datapath）模式下配置的 N-VDS 交换机支持 IP 发现、SpoofGuard 和 IPFIX 配置文件。

<strong>那么，让我们开始吧……</strong>

<strong>1.</strong>单击 网络 -> 段 -> 添加段：

![图片](img_002.webp)

<strong>2.</strong>指定名称为 <em>Web-A-11</em>，上行链路为 <em>T1-GW-A-11</em>（在上一​​步中创建），选择传输区域为 <em>TZ-STD-OVERLAY-11</em>（在[第 – 6 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)中创建），然后单击“设置子网”：

![图片](img_003.webp)

<strong>3.</strong>单击“添加子网”-> 指定网关为 <em>21.0.0.1/24</em>，然后单击“添加”：

![图片](img_004.webp)

<strong>4.</strong>单击“应用”：

![图片](img_005.webp)

<strong>5.</strong>单击“保存”：

![图片](img_006.webp)

<strong>6.</strong> 当提示是否继续配置段时，单击“否”：

![图片](img_007.webp)

<strong>7.</strong> 确认状态显示“Up”，如下图所示：

![图片](img_008.webp)

按照相同步骤创建 <em>APP-A-11</em> 和 <em>DB-A-11</em>，如下图所示：

![图片](img_009.webp)

您也可以登录 vCenter 查看刚刚创建的段：

![图片](img_010.webp)

至此，创建覆盖段的这一步骤已成功完成。

让我们继续本系列中的下一篇博客[第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)。
