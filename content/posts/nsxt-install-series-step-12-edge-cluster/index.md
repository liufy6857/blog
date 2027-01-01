---
title: "NSX-T 安装系列 Step 12：创建 NSX Edge 集群"
date: 2020-02-04T16:57:59+00:00
lastmod: 2020-03-02T17:47:19+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Edge", "集群", "高可用"]
series: ["NSX-T 安装系列"]
series_order: 16
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)讨论了 Edge 传输节点（Edge Transport Nodes）、其网络设计以及如何配置一个 Edge 传输节点的分步说明。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的“第 12 步”，我们将讨论 Edge 集群（Edge Clusters）、其扩展限制以及如何配置一个 Edge 集群的分步说明。

—————————————————————————————————————————————————–
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，您可能会发现它们对这一步有用：

1. [NSX-T 架构（已修订）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)
4. 之前的步骤（先决条件）：

两个步骤：

-
  -
    - [第 10 步（选项 1）– 使用 vSphere UI 在 ESXi 上安装 NSX Edge 虚拟机](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)
    - [第 11 步 – 配置 Edge 传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)

或

-
  -
    - [第 10 步（选项 2）– 使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge 虚拟机](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)

<em>如果您要在家庭实验室中部署此环境，或在嵌套 vSphere 环境中执行 PoC，我还建议您快速浏览一下我的博客</em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
——————————————————————————————————————————————————-</em>

为了使用 NSX-T Edge 设备（NSX-T Edge Appliance），即使用 NAT、DHCP、负载均衡器等集中式服务，该 Edge 设备需要成为 NSX-T Edge 集群的成员。

<strong>Edge 设备和 Edge 集群的扩展限制：</strong>

|  | NSX-T v2.4 | NSX-T v2.5 |
| --- | --- | --- |
| Edge 集群 | 16 | 160 |
| 每个集群的 Edge 节点 | 10 | 10 |
| 系统范围的 Edge 节点 | 160 | 320 |
| 每个裸机 Edge 节点的快速路径物理网卡端口 | 8 | 8 |

<strong>那么，让我们开始吧……</strong>

1. 系统 ->  Fabric -> 节点 -> Edge 集群 -> 添加：

![图片](img_001.webp)

2. 指定名称“nsx-default-edge-high-availability-profile”、成员类型，并选择您想要添加的 Edge 设备，然后单击向右箭头：
<em><strong>注意：</strong>从“成员类型”下拉菜单中选择“Edge 节点”，或者如果虚拟机部署在公有云环境中，则选择公有云网关（Public Cloud Gateway）。</em>

![图片](img_002.webp)

3. 单击“添加”按钮

![图片](img_003.webp)

完成后，您将看到如下创建的 Edge 集群：

![图片](img_004.webp)

至此，创建 NSX-T Edge 集群这一简单流程已成功完成。

如果您已成功完成本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的第 1 – 12 步 – <strong>热烈祝贺！</strong>您现在已完成所有组件的设置，即 NSX-T 管理集群、主机和 Edge 传输节点。

我赞赏您投入宝贵时间来亲自动手实践 NSX-T Datacenter 😊。现在让我们继续本系列中的下一篇博客 [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)，从那里开始，我们将专注于构建我在[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)中提到的逻辑网络拓扑。
