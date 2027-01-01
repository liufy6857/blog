---
title: "NSX-T Edge VM 设计：在带 4 个 pNIC 的 VDS 上部署多台 N-VDS Edge VM"
date: 2019-12-02T21:31:00.000-05:00
lastmod: 2020-01-16T14:52:11.415-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "vDS", "网卡", "网络"]
series: ["NSX-T Edge VM 设计"]
series_order: 6
---

在小型数据中心中，常见到集群中同时运行 vCenter、NSX Manager、vRealize Automation、vRealize Network Insight、vRealize Log Insight 等管理组件。这就是我们所说的"共享"管理及计算集群。Edge VM 可以部署在共享集群中。

 在下图中，主机基于 ESXi，且每台主机有 4 个或更多可用的 pNIC。
 在本场景中，我们将为管理组件和 Edge VM 专用两（2）个 pNIC。另外两（2）个 pNIC 将用于工作负载流量（或计算节点）。

![图片](img_001.webp)

在我的环境中，我使用以下 VLAN 信息来进行 Edge VM 配置。

- 管理 VLAN：599
- vMotion VLAN：598
- 计算节点和 Edge VM 的 TEP VLAN：596
- Edge VM 的 Uplink1 VLAN：10
- Edge VM 的 Uplink2 VLAN：20

## N-VDS Edge VM 拓扑图

我们将配置"在具有四（4）个 pNIC 的 VDS 上采用多个 N-VDS 的 Edge VM 设计"。
 该设计是 NSX-T 2.4 及更低版本所必需的。

### 计算节点配置

- 主机有四（4）个可用的 pNIC
- 为管理和 Edge VM 部署了主机的 VDS "<em>Shared-VDS</em>"
- 需要为计算节点部署 N-VDS "<em>HOST N-VDS</em>"
- 两（2）个 pNIC 在 "<em>Shared-VDS</em>" 上用于冗余和负载均衡
- 两（2）个 pNIC 在 "<em>HOST-NVDS</em>" 上用于冗余和负载均衡
- 为计算节点和 Edge VM 定义了 TEP IP 池和 VLAN
- 计算节点的 Uplink Profile 配置了组队策略（这只是一个示例，你可以自行调整）

### Edge VM 配置

- 一台 Edge VM 有四（4）个可用接口
- 将为 Edge VM 定义三（3）个 N-VDS
- 由于我们使用专用的 Edge VM 接口，所有流量的组队策略都相同：

下图展示了上述细节。

![图片](img_002.webp)

##

## 配置

### 第 1 步 - 传输区域与 N-VDS

本设计创建了三（3）个 N-VDS：

![图片](img_003.webp)

### <strong>第 2 步 - Uplink Profile</strong>

创建了四（4）个 uplink profile：

- <em>Shared-Compute-2pNICs-2.4-Overlay</em> 用于计算节点（或传输节点）
- <em>Shared-Edge-2pNICs-2.4-Overlay</em> 用于 Edge VM 的 Overlay 接口
- <em>Shared-Edge-2pNICs-2.4-Uplink1 and</em><em>Shared-Edge-2pNICs-2.4-Uplink2</em> 用于两个 Edge VM 上行链路接口

![图片](img_004.webp)

### 第 3 步 - 创建网段

以下是此设置所需的网段列表。

![图片](img_005.webp)

### 第 4 步和第 5 步 - 部署计算节点和 Edge VM 的 N-VDS

现在我们可以为 Edge VM 配置 N-VDS，以及配置计算节点的 N-VDS。

![图片](img_006.webp)

## 结果

下图展示了两（2）台成功部署的 Edge VM。如上所述，每台 Edge VM 都有三（3）个 N-VDS。

![图片](img_007.webp)

你可以从传输节点使用 "<em>vmkping ++netstack=vxlan</em>" 命令 ping 这些 Edge VM。

![图片](img_008.webp)

尽情享用你全新的 NSX 环境吧！

##
