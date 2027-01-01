---
title: "NSX-T 安装系列 Step 11：配置 Edge 传输节点"
date: 2020-02-04T15:23:08+00:00
lastmod: 2020-03-02T17:48:09+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Edge", "传输节点", "N-VDS"]
series: ["NSX-T 安装系列"]
series_order: 15
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)讨论了 NSX-T Edge 节点，以及如何使用 vSphere UI 在 ESXi 上安装 NSX Edge VM 的分步说明。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 11 步”，我们将在此讨论 Edge 传输节点、其网络设计以及如何配置的分步说明。

<strong>重要提示：</strong>仅当您遵循了[第 10 步（选项 1）– 使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/) 时，本步骤才适用。如果您遵循了[第 10 步（选项 2）– 使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)，则可以跳过此第 11 步，因为选项 2 将 Edge 传输节点的安装和配置合并在一起。

—————————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，它们可能对这一步很有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)
4. 前一步骤（前提条件）：[第 10 步（选项 1）– 使用 vSphere UI 在 ESXi 上安装 NSX Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)

<em>如果您是在家庭实验室中部署此环境，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速浏览我的博客</em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
——————————————————————————————————————————————————————</em>

如果您的 ESXi 主机（位于管理/Edge vSphere 集群中，具有 4 个 pnic）以及物理计算 ESXi 主机（如以下拓扑），NSX-T Edge 上行链路设计可能如下所示：

![图片](img_001.webp)

但是，如果您是在家庭实验室中部署此环境或进行 PoC，并遵循我的博客 [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)，则 NSX-T Edge 设计将如下所示，因为我在管理/Edge ESXi 主机上只使用了<strong>一个</strong> pnic，且所有计算 ESXi 主机都是嵌套的：

![图片](img_002.webp)

<strong>那么，我们开始吧…</strong>

1. 编辑上一步中通过 vSphere UI 部署的 Edge VM，按如下方式配置 4 个 vNIC：

![图片](img_003.webp)

2. 依次点击 System -> Fabric -> Nodes -> Edge Transport Nodes -> 点击 Configure NSX：

![图片](img_004.webp)

3. 选择 Overlay 和两个 ToR 传输区域，点击 N-VDS：

![图片](img_005.webp)

4. 从下拉菜单中选择 Overlay N-VDS：

![图片](img_006.webp)

5. 选择上行链路配置文件、IP 池，将虚拟 NIC 设为“Uplink 1”和“fp-eth0”。点击“ADD N-VDS”，如下图所示：

![图片](img_007.webp)

6. 从下拉菜单中选择第一个 ToR N-VDS：

![图片](img_008.webp)

7. 选择上行链路配置文件，将虚拟 NIC 设为“Uplink 1”和“fp-eth1”。点击“ADD N-VDS”，如下图所示：

![图片](img_009.webp)

8. 从下拉菜单中选择第二个 ToR N-VDS：

![图片](img_010.webp)

9. 选择上行链路配置文件，将虚拟 NIC 设为“Uplink 1”和“fp-eth2”。点击“SAVE”，如下图所示：

![图片](img_011.webp)

对第二个 ESG 执行相同的步骤，只需更改“name”和“FQDN”，如下图所示：

![图片](img_012.webp)

至此，已成功完成配置 Edge 传输节点的这一步骤。

让我们继续本系列中的下一篇博客[第 12 步 – 创建 NSX Edge 集群](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-12-create-an-nsx-edge-cluster/)。
