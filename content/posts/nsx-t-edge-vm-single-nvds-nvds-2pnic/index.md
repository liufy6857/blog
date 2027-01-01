---
title: "NSX-T Edge VM 设计：在带 2 个 pNIC 的 N-VDS 上部署单台 N-VDS Edge VM"
date: 2019-11-21T16:47:00.001-05:00
lastmod: 2020-03-05T15:18:58.944-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "网卡", "网络"]
series: ["NSX-T Edge VM 设计"]
series_order: 2
---

在小型数据中心中，常见到集群中同时运行 vCenter、NSX Manager、vRealize Automation、vRealize Network Insight、vRealize Log Insight 等管理组件。这就是我们所说的"共享"管理及计算集群。Edge VM 可以部署在共享集群中。

 在下图中，主机基于 ESXi，且每台主机只有 2 个可用的 pNIC。

![图片](img_001.webp)

在我的环境中，我使用以下 VLAN 信息来进行 Edge VM 配置。

- 管理 VLAN：599
- vMotion VLAN：598
- 计算节点的 TEP VLAN：596
- Edge VM 的 TEP VLAN：595
- Edge VM 的 Uplink1 Trunk：0-4094
- Edge VM 的 Uplink2 Trunk：0-4094

## N-VDS Edge VM 拓扑图

我们将配置"在具有两（2）个 pNIC 的 N-VDS 上采用单一 N-VDS 的 Edge VM 设计"。
 该设计自 NSX-T 2.5 版本起可用。单一 N-VDS 提供 Multi-TEP 能力。

### 计算节点配置

- 主机只有两（2）个可用的 pNIC
- 主机的 N-VDS 已部署为 "<em>HOST-NVDS</em>"
- 两个 pNIC 都用于冗余和负载均衡，具体取决于流量类型
- 为计算节点定义了专用的 TEP IP 池和 VLAN
- 计算节点的 Uplink Profile 配置了组队策略（这只是一个示例，你可以自行调整）
- 为 Edge VM 连接定义了 Management、Uplink1 Trunk 和 Uplink2 Trunk 网段

### Edge VM 配置

- 一台 Edge VM 有四（4）个可用接口
- 将为 Edge VM 定义一个单一 N-VDS
- 为 Edge VM 定义了专用的 TEP IP 池和 VLAN
- Edge VM 的 Uplink Profile

下图展示了上述细节。

![图片](img_002.webp)

##

## 配置

### 第 1 步 - 传输区域与 N-VDS

本设计创建了一个（1）N-VDS "<em>HOST-NVDS</em>"。两个（2）传输区域 "Shared-Overlay-TZ" 和 "Shared-VLAN-TZ" 属于 "<em>HOST-NVDS</em>"。

![图片](img_003.webp)

### <strong>第 2 步 - Uplink Profile</strong>

创建了两个（2）uplink profile：

- <em>Shared-Compute-2pNICs</em> 用于计算节点（或传输节点）
- <em>Shared-Edge-2pNICs</em> 用于 Edge VM 的 Overlay 和 Uplink 流量

注意：我在 <em>Shared-VLAN-TZ</em> 传输区域中添加了组队策略名称。这是第 4 步进行一些"流量工程"所必需的。

 看一下红色矩形中的 Transport VLAN ID。VLAN ID 596 用于计算节点 TEP，VLAN ID 595 用于 Edge VM TEP。

![图片](img_004.webp)

### 第 3 步 - 创建网段

以下是此设置所需的网段列表。

注意：我创建了一个 VLAN ID 为 1 的 "<em>Shared-Edge-Not-Used</em>" 网段。该网段将连接到 Edge VM 的接口 <strong>fp-eth2</strong>。即使我们不使用该接口，在 Edge VM 部署期间也需要一个网段。

![图片](img_005.webp)

### 第 4 步 - 在 Advanced UI 中用命名组队策略覆盖默认组队策略

对于此步骤，你需要在 NSX Manager 中进入 <strong>Advanced UI</strong>，并在 <strong>Switching</strong> 部分下操作。

![图片](img_006.webp)

### 第 5 步 - 部署 Edge VM

你必须通过 vCenter 部署 Edge VM，因为通过 NSX Manager 的 Edge VM 安装向导中不会显示 Management 网段（此功能将在后续 NSX-T 版本中添加）。选择第 3 步中创建的 NSX-T 网段。

 要将 Edge VM 添加到 NSX Manager，请按照以下链接所述流程操作：https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/migration/GUID-8CC9049F-F2D3-4558-8636-1211A251DB4E.html

![图片](img_007.webp)

### 第 6 步和第 7 步 - 部署计算节点和 Edge VM 的 N-VDS

当 Edge VM 在 NSX Manager 简化的 UI 中可用时，你现在可以配置 N-VDS 以完成 Edge VM 配置。计算节点的 N-VDS 必须先配置好。

![图片](img_008.webp)

## 结果

下图展示了两（2）台成功部署的 Edge VM。如上所述，每台 Edge VM 都有一个（1）N-VDS。

![图片](img_009.webp)

你可以从传输节点使用 "<em>vmkping ++netstack=vxlan</em>" 命令 ping 这些 Edge VM。
注意：由于支持 Multi-TEP，每台 Edge VM 都有两个（2）用于 overlay 流量的 IP 地址。

![图片](img_010.webp)

尽情享用你全新的 NSX 环境吧！

##
