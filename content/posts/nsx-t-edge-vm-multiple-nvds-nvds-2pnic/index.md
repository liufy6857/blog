---
title: "NSX-T Edge VM 设计：在带 2 个 pNIC 的 N-VDS 上部署多台 N-VDS Edge VM"
date: 2019-11-20T16:29:00.003-05:00
lastmod: 2020-01-16T14:52:34.244-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "网卡", "网络"]
series: ["NSX-T Edge VM 设计"]
series_order: 5
---

在小型数据中心中，经常会发现集群中部署了 vCenter、NSX Manager、vRealize Automation、vRealize Network Insight、vRealize Log Insight 等管理组件。这就是我们所说的"共享"管理计算集群（Shared Management and Compute cluster）。Edge VM 可以部署在共享集群中。

 在下图中，主机基于 ESXi，并且每台主机只有 2 块 pNIC 可用。

![图片](img_001.webp)

我在环境中的 Edge VM 配置使用了以下 VLAN 信息。

- 管理 VLAN：599
- vMotion VLAN：598
- 计算 TEP VLAN：596
- Edge VM TEP VLAN：595
- Edge VM Uplink1 VLAN：10
- Edge VM Uplink2 VLAN：20

## N-VDS Edge VM 架构图

我们将配置"基于带两块（2）pNIC 的 N-VDS 的多 N-VDS Edge VM 设计"。
 此设计适用于 NSX-T 2.4 及更低版本。

### 计算节点配置

- 主机只有两（2）块 pNIC 可用
- 主机的 N-VDS 已部署 "<em>HOST-NVDS</em>"
- 两块 pNIC 均用于冗余和负载均衡，具体取决于流量类型
- 为计算节点定义了专用的 TEP IP 池和 VLAN
- 计算节点的上行链路配置文件包含组合策略（这只是一个示例，你可以自行调整）
- 已定义 Management、Edge TEP、Uplink 和 Uplink2 分段，用于 Edge VM 连接

### Edge VM 配置

- Edge VM 有四（4）个可用的接口
- 将为 Edge VM 定义三（3）个 N-VDS
- 为 Edge VM 定义了专用的 TEP IP 池和 VLAN
- 由于我们使用专用的 Edge VM 接口，所有流量使用相同的组合策略：

下图展示了上述细节。

![图片](img_002.webp)

##

## 配置

### 第 1 步 - 传输区域和 N-VDS

为此设计创建了三（3）个 N-VDS：

![图片](img_003.webp)

### <strong>第 2 步 - 上行链路配置文件</strong>

创建了三（3）个上行链路配置文件：

- <em>Shared-Compute-2pNICs-2.4</em> 用于计算节点（或传输节点）
- <em>Cluster-Edge-1pNIC-TEP</em> 用于 Edge VM 的 Overlay 接口
- <em>Cluster-Edge-1pNIC-Uplink</em> 用于 Edge VM 的两个上行链路接口

注意：我在 <em>Shared-Overlay-TZ</em> 传输区域中添加了组合策略名称。这是第 4 步执行某些"流量工程"所必需的。

![图片](img_004.webp)

### 第 3 步 - 创建分段

以下是此环境所需的分段列表。

![图片](img_005.webp)

### 第 4 步 - 在 Advanced UI 中用命名组合策略覆盖默认组合策略

在此步骤中，你需要在 NSX Manager 上进入 <strong>Advanced UI</strong>，并定位到 <strong>Switching</strong> 部分。

![图片](img_006.webp)

### 第 5 步 - Edge VM 部署

你必须通过 vCenter 部署 Edge VM，因为 Management 分段不会在通过 NSX Manager 进行的 Edge VM 安装向导中显示（该功能将在后续的 NSX-T 版本中添加）。请选择第 3 步中创建的 NSX-T 分段。

 要将 Edge VM 添加到 NSX Manager，请按照此链接中描述的流程操作：https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/migration/GUID-8CC9049F-F2D3-4558-8636-1211A251DB4E.html

![图片](img_007.webp)

### 第 6 步和第 7 步 - 计算节点和 Edge VM 的 N-VDS 部署

当 Edge VM 在 NSX Manager 简化 UI 中可用后，你现在可以配置 N-VDS 来完成 Edge VM 的配置。必须先配置计算节点的 N-VDS。

![图片](img_008.webp)

## 结果

下图展示了两（2）个成功部署的 Edge VM。如上所述，每个 Edge VM 都有三（3）个 N-VDS。

![图片](img_009.webp)

你可以从传输节点使用 "<em>vmkping ++netstack=vxlan</em>" 命令 ping 这些 Edge VM。

![图片](img_010.webp)

尽情享受你全新的 NSX 配置吧！

##
