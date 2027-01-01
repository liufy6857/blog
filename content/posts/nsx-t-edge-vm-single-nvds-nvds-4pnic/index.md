---
title: "NSX-T Edge VM 设计：在带 4 个 pNIC 的 N-VDS 上部署单台 N-VDS Edge VM"
date: 2020-01-16T14:51:00.001-05:00
lastmod: 2020-01-16T14:51:36.934-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "网卡", "网络"]
series: ["NSX-T Edge VM 设计"]
series_order: 3
---

在小型数据中心中，常见到集群中同时运行 vCenter、NSX Manager、vRealize Automation、vRealize Network Insight、vRealize Log Insight 等管理组件。这就是我们所说的"共享"管理及计算集群。Edge VM 可以部署在共享集群中。

 在下图中，主机基于 ESXi，且每台主机有 4 个或更多可用的 pNIC。
 在本场景中，我们将为管理组件专用两（2）个 pNIC，另外两（2）个 pNIC 用于工作负载流量（或计算节点）以及 Edge VM。

![图片](img_001.webp)

在我的环境中，我使用以下 VLAN 信息来进行 Edge VM 配置。

- 管理 VLAN：599
- vMotion VLAN：598
- 计算节点的 TEP VLAN：596
- Edge VM 的 TEP VLAN：595
- Edge VM 的 Uplink1 Trunk：0-4094
- Edge VM 的 Uplink2 Trunk：0-4094

## N-VDS Edge VM 拓扑图

我们将配置"在具有四（4）个 pNIC 的 N-VDS 上采用单一 N-VDS 的 Edge VM 设计"。
 该设计自 NSX-T 2.5 版本起可用。单一 N-VDS 提供 Multi-TEP 能力。

### 计算节点配置

- 主机有四（4）个可用的 pNIC
- 为管理部署了主机的 VDS "<em>Management-VDS</em>"
- 将为计算节点部署 N-VDS "<em>HOST-NVDS</em>"
- 两（2）个 pNIC 在 "<em>Management-VDS</em>" 上用于冗余和负载均衡
- 两（2）个 pNIC 在 "<em>HOST-NVDS</em>" 上用于冗余和负载均衡
- 为计算节点定义了 TEP IP 池和 VLAN
- 计算节点的 Uplink Profile 配置了组队策略（这只是一个示例，你可以自行调整）

### Edge VM 配置

- 一台 Edge VM 有四（4）个可用接口
- 将为 Edge VM 定义一个单一 N-VDS
- Edge VM 的 Uplink Profile

下图展示了上述细节。

![图片](img_002.webp)

##

## 配置

### 第 1 步 - 传输区域与 N-VDS

本设计创建了一个（1）N-VDS "<em>HOST-NVDS</em>"。需要两个（2）传输区域："Shared-Overlay-TZ" 和 "Share-VLAN-TZ"。

![图片](img_003.webp)

### <strong>第 2 步 - Uplink Profile</strong>

创建了两个（2）uplink profile：

- <em>Shared-Compute-2pNICs</em> 用于计算节点（或传输节点）
- <em>Shared-Edge-2pNICs</em> 用于 Edge VM 的 Overlay 和 Uplink 流量

看一下红色矩形中的 Transport VLAN ID。计算节点和 Edge VM 使用不同的 Transport ID，分别为 596 和 595。

![图片](img_004.webp)

### 第 3 步 - 创建网段

以下是此设置所需的网段列表。

![图片](img_005.webp)

![图片](img_006.webp)

###

### 第 4 步和第 5 步 - 部署计算节点和 Edge VM 的 N-VDS

现在我们可以为计算节点和 Edge VM 部署 N-VDS 了

![图片](img_007.webp)

## 结果

下图展示了两（2）台成功部署的 Edge VM。如上所述，每台 Edge VM 都有一个（1）N-VDS。

![图片](img_008.webp)

你可以从传输节点使用 "<em>vmkping ++netstack=vxlan</em>" 命令 ping 这些 Edge VM。
注意：由于支持 Multi-TEP，每台 Edge VM 都有两个（2）用于 overlay 流量的 IP 地址。

![图片](img_009.webp)

尽情享用你全新的 NSX 环境吧！

##
