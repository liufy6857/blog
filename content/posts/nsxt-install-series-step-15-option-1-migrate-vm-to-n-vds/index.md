---
title: "NSX-T 安装系列 Step 15（方案一）：将虚拟机从 vDS 迁移到 N-VDS"
date: 2020-02-11T15:00:57+00:00
lastmod: 2020-03-02T17:44:53+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "迁移", "虚拟机", "vDS", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 19
---

本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的第 1 至 12 步侧重于设置 NSX-T Datacenter 组件，即 NSX-T 管理集群、主机和 Edge 传输节点。从第 13 步开始，重点转向构建我在[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)中提到的逻辑网络拓扑。

以下是<strong>第二阶段</strong>所有步骤的链接，便于快速跳转：

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建覆盖段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- 第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS <em><strong>– 本篇博客</strong></em>
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定的上行接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)讨论了覆盖段以及如何配置一个覆盖段的分步说明。本篇博客是<strong>第二阶段</strong>即构建逻辑网络拓扑的一部分，也是本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的“第 15 步（选项 1）”，其中我们将讨论如何将虚拟机从 vDS 迁移到 N-VDS 的分步说明。

下图突出显示了本步骤关注的“路由设计”的逻辑实体：

![图片](img_001.webp)

本步骤更像是一篇“快速提示”短博客，您可能已经熟悉，但嘿，我们不是在逐步讲解 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)吗？😊

——————————————————————————————————————————————————
在我们继续之前，我建议您简要浏览一下我下面的其他博客，您可能会发现它们对这一步有用：

1. [NSX-T 架构（已修订）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 之前的步骤（先决条件）：[第 14 步 – 创建覆盖段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)

<em>假定您已部署 NSX-T 管理集群，主机和 Edge 传输节点已配置并可供使用。如果尚未完成，请参考本</em>[<em>NSX-T 安装系列</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)<em>的第 1 至 12 步以获取指导。</em>

<em>如果您要在家庭实验室中部署此环境，或在嵌套 vSphere 环境中执行 PoC，我还建议您快速浏览一下我的博客[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。</em><em>——————————————————————————————————————————————————–</em>

将虚拟机从 vDS 迁移到 N-VDS 有多种方法，我将讨论以下两种选项：

- 第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS – <strong><em>本篇博客</em></strong>
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)

<strong>那么，让我们开始吧……</strong>

<strong>1.</strong> 登录 vCenter，编辑您想要迁移的虚拟机的设置，在我的情况下是“<em>DB-11”</em>：

![图片](img_002.webp)

<strong>2.</strong> 单击 网络适配器 -> “浏览…”：

![图片](img_003.webp)

<strong>3.</strong> 单击 <em>“DB-A-11”</em>（在上一​​步中创建），然后单击“确定”：

![图片](img_004.webp)

<strong>4.</strong> 再次单击“确定”：

![图片](img_005.webp)

对您环境中可能存在的其余虚拟机遵循相同步骤<em>，例如 Web-11、Web-12、App-11</em>，或者如果您想进行批量虚拟机迁移，请参阅[第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)。

<strong>（可选）</strong>您也可以启动持续 ping，以验证迁移前后虚拟机之间的连通性。在我的情况下，<em>App-11</em> 虚拟机已在 N-VDS 上，而 <em>Web-11</em> 和 <em>Web-12</em> 在 vDS 上，因此我从以下对象启动 ping：

- Web-11 到 Web-12
- Web-12 到 App-11
- App-11 到 Web-11

![图片](img_006.webp)

<strong>注意：</strong>上述并非用于证明虚拟机在迁移期间是否失去连通性的“可用性”测试。它是用于验证运行中的三层虚拟机之间的东西向通信，确认路由在 T1-GW-A-11（在[第 -13 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)中配置）上正常工作。

- Web-11 到 Web-12：无 ping 丢包
- Web-12 到 App-11：迁移成功后 ping 开始正常工作
- App-11 到 Web-11：迁移成功后 ping 开始正常工作

如前所述，到目前为止我们仅设置了东西向通信。对于南北向通信，我们需要 Tier-0 网关，这将在[第 17 步 – 创建 T0（Tier-0）网关 \[active-active\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)中讨论和创建。

至此，将虚拟机从 vDS 移动到 N-VDS 的这一步骤已成功完成。

让我们继续本系列中的下一篇博客[第 16 步 – 创建 VLAN 段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)。
