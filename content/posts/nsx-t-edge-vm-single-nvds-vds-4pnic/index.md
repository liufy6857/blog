---
title: "NSX-T Edge VM 设计：在带 4 个 pNIC 的 VDS 上部署单台 N-VDS Edge VM"
date: 2019-12-09T07:02:00.000-05:00
lastmod: 2020-01-16T14:51:51.807-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "vDS", "网卡", "网络"]
series: ["NSX-T Edge VM 设计"]
series_order: 4
---

在小型数据中心中，经常会发现集群中部署了 vCenter、NSX Manager、vRealize Automation、vRealize Network Insight、vRealize Log Insight 等管理组件。这就是我们所说的"共享"管理计算集群（Shared Management and Compute cluster）。Edge VM 可以部署在共享集群中。

 在下图中，主机基于 ESXi，并且每台主机有 4 块或更多 pNIC 可用。
 在此场景中，我们将把两（2）块 pNIC 专用于管理组件和 Edge VM。另外两（2）块 pNIC 将用于工作负载流量（或计算节点）。

![图片](img_001.webp)

我在环境中的 Edge VM 配置使用了以下 VLAN 信息。

- 管理 VLAN：599
- vMotion VLAN：598
- 计算 TEP VLAN：596
- Edge VM Uplink1 Trunk：0-4094
- Edge VM Uplink2 Trunk：0-4094

## N-VDS Edge VM 架构图

我们将配置"基于带四块（4）pNIC 的 VDS 的单 N-VDS Edge VM 设计"。
 此设计自 NSX-T 2.5 版本起可用。单个 N-VDS 提供多 TEP（multi-TEP）能力。

### 计算节点配置

- 主机有四（4）块 pNIC 可用
- 主机的 VDS "<em>Shared-VDS</em>" 已部署，用于管理组件和 Edge VM
- 需要为计算节点部署 N-VDS "<em>HOST-NVDS</em>"
- 两（2）块 pNIC 用于 "<em>Shared-VDS</em>" 上的冗余和负载均衡
- 两（2）块 pNIC 用于 "<em>HOST-NVDS</em>" 上的冗余和负载均衡
- 为计算节点和 Edge VM 定义了 TEP IP 池和 VLAN
- 计算节点的上行链路配置文件包含组合策略（这只是一个示例，你可以自行调整）

### Edge VM 配置

- Edge VM 有四（4）个可用的接口
- 将为 Edge VM 定义单个 N-VDS
- Edge VM 的上行链路配置文件

下图展示了上述细节。

![图片](img_002.webp)

##

## 配置

### 第 1 步 - 传输区域和 N-VDS

为此设计创建了一（1）个 N-VDS "<em>HOST-NVDS</em>"。需要三（3）个传输区域："Shared-Overlay-TZ" 和 "Edge-Uplink1-SingleTZ" 属于 "Edge-Uplink2-SingleTZ"。

![图片](img_003.webp)

### <strong>第 2 步 - 上行链路配置文件</strong>

创建了两（2）个上行链路配置文件：

- <em>Shared-Compute-2pNICs-2.4-Overlay</em> 用于计算节点（或传输节点）
- <em>Shared-Edge-2pNICs-2.4</em> 用于 Edge VM 的 Overlay 和上行链路流量

请查看红色矩形中的 Transport VLAN ID。计算节点和 Edge VM 使用相同的传输 ID 596。

![图片](img_004.webp)

### 第 3 步 - 创建分段

以下是此环境所需的分段列表。

![图片](img_005.webp)

###

### 第 4 步和第 5 步 - 计算节点和 Edge VM 的 N-VDS 部署

我们现在可以部署计算节点和 Edge VM 的 N-VDS 了

![图片](img_006.webp)

## 结果

下图展示了两（2）个成功部署的 Edge VM。如上所述，每个 Edge VM 都有一（1）个 N-VDS。

![图片](img_007.webp)

你可以从传输节点使用 "<em>vmkping ++netstack=vxlan</em>" 命令 ping 这些 Edge VM。
注意：由于支持 Multi-TEP，每个 Edge VM 都有两（2）个用于 Overlay 流量的 IP 地址。

![图片](img_008.webp)

尽情享受你全新的 NSX 配置吧！

##
