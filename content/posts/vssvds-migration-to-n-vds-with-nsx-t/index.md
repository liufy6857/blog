---
title: "使用 NSX-T 将 VSS/VDS 迁移到 N-VDS"
date: 2019-11-15T09:30:00.001-05:00
lastmod: 2019-11-20T16:32:59.131-05:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "N-VDS", "vDS", "vSS", "迁移"]
---

通常，客户对 VMware 虚拟交换机比较熟悉，例如 vSphere Standard Switch（VSS）或 vSphere Distributed Switch（VDS）。在 NSX Datacenter 中，我们引入了新版本的虚拟交换机，命名为 N-VDS。VMware 做出这一决定的原因是将 NSX 与 vCenter 解耦。对于已经在运行 NSX for vSphere（NSX-V）的用户，你应该知道 NSX-V Manager 与 vCenter 之间存在一对一的关系，NSX-V 利用 VDS 来提供网络和安全功能。而在 NSX-T 中情况不再如此。

## VSS/VDS/N-VDS 的差异

这里快速回顾一下相关定义和差异。

- VSS 在单个主机层面同时包含数据平面和管理平面。
- VDS 架构在逻辑上将数据平面和管理平面分离。VDS 由 vCenter 管理。
- N-VDS 兼取两者之长。N-VDS 与 vCenter 解耦，这意味着 NSX 支持跨平台（vSphere、KVM、容器、云），并且 N-VDS 支持 VLAN 和 Overlay 分段。N-VDS 由 NSX Manager 管理，可以按主机或按集群应用。

下图展示了 VSS、VDS 和 N-VDS 之间的差异。

![图片](img_001.webp)

在何种情况下需要从 VSS/VDS 迁移到 N-VDS？答案很简单：当主机最多只有两块（2）物理网卡（PNIC）时。由于硬件资源有限且需要满足高可用性要求，很遗憾你无法继续使用现有的 VSS/VDS，必须迁移到 N-VDS。

## N-VDS 术语

### 物理接口

https://www.blogger.com/blogger.g?blogID=194812290983044876https://www.blogger.com/blogger.g?blogID=194812290983044876

与传统的交换机一样，N-VDS 必须拥有一块或多块 PNIC，而这些 PNIC 不能与其他虚拟交换机共享。

### 传输区域（Transport Zone）

N-VDS 支持两（2）种类型的流量：VLAN 流量和 Overlay 流量。

- VLAN N-VDS 可以承载现有或新的 VLAN，并将虚拟机接入这些 VLAN。
- Overlay N-VDS 将虚拟机的流量封装到 UDP 数据包中。这种封装由 Geneve 协议管理。

所有共享同一个 N-VDS 的主机（或传输节点，Transport Node）构成一个称为传输区域（Transport Zone）的域。

关于传输区域、N-VDS 和传输节点（Transport Node），有如下一些规则（摘自 NSX-T 参考设计指南 - https://communities.vmware.com/docs/DOC-37591）：

- <em>一个 N-VDS 可以关联多个 VLAN 传输区域。但是，如果属于不同 VLAN 传输区域的 VLAN 分段存在 VLAN ID 冲突，则其中只有一个分段会在该 N-VDS 上被"实现"（即有效工作）。</em>
- <em>一个 N-VDS 可以同时关联单个 Overlay 传输区域和多个 VLAN 传输区域。</em>
- <em>主机上可以有多个 N-VDS，每个 N-VDS 关联不同的传输区域集合。</em>
- <em>多个虚拟交换机（N-VDS、VDS 或 VSS）可以在一个传输节点上共存；但是，一块 pNIC 只能与单个虚拟交换机关联。</em>
- <em>在给定的传输节点上，一个传输区域只能关联单个 N-VDS。</em>
- <em>每台主机上可以有多个 N-VDS，每个 N-VDS 关联不同的传输区域集合。</em>

### 上行链路配置文件（Uplink Profile）

NSX-T 为 N-VDS 引入了逻辑上行链路的概念，以便提供 LAG 等功能并定义组合策略（teaming policy）。N-VDS 逻辑上行链路的定义通过上行链路配置文件（uplink profile）完成。

一条 N-VDS 逻辑上行链路可以映射到一块专用 PNIC，也可以映射到处于 LAG 模式的两（2）块或多块 PNIC。

![图片](img_002.webp)

NSX-T 支持两（2）种不同的组合策略："Failover Order"（故障切换顺序）和 "Load Balance Source Port"（基于源端口的负载均衡，仅限 ESXi）。例如，一台配备两（2）块 PNIC 的主机可以同时为 Overlay 流量启用 active/active 组合策略（"Load Balance Source Port"），并为基于 VLAN 的流量启用 active/standby 组合策略（"Failover Order"）。

![图片](img_003.webp)

除了上行链路定义和组合策略之外，上行链路配置文件还指定了其他参数，例如：

- MTU 大小
- Overlay 传输 VLAN

下图展示了两（2）个不同的上行链路配置文件示例。一个用于 ESXi 传输节点，其中每一条上行链路映射到一块专用 PNIC，并支持 "Load Balance Source Port" 组合策略；另一个用于 KVM 传输节点，其中每一条上行链路映射到一块专用 PNIC，并支持 "Failover Order" 组合策略。你还可以看到，两个上行链路策略为 Overlay 流量使用了不同的 VLAN ID。

![图片](img_004.webp)

### 分段（Segment）

NSX-T 分段（Segment）是一个二层广播域。与 VSS/VDS 相比，一个分段代表一个端口组（Port Group 或 DvPG），虚拟机连接在其上。根据 N-VDS 类型的不同，分段可以是 VLAN 承载的分段或 Overlay 承载的分段。

 现在我们已经熟悉了所有 N-VDS 术语，让我们来看看如何从 VSS/VDS 迁移到 N-VDS。

##

## 现有环境

我们有两（2）台主机（实际上是我同时完成了 VSS 和 VDS 配置的同一台主机）

- 一台运行 VSS 的主机：vSwitch0，带有一（1）块 PNIC 和两（2）个端口组

- 一台运行 VDS 的主机：VDS-NSXT-Collapsed，带有两（2）块 PNIC 和两（2）个 DvPG

https://www.blogger.com/blogger.g?blogID=194812290983044876https://www.blogger.com/blogger.g?blogID=194812290983044876

##

## 配置

### 第 1 步 - 传输区域定义

我们在同一个名为 "HOST-NVDS" 的 N-VDS 上创建两（2）个传输区域。

- Compute-Overlay-TZ
- Compute-VLAN-TZ

![图片](img_005.webp)

### 第 2 步 - 上行链路配置文件

如上所述，需要一个上行链路配置文件。该配置文件 "Compute-2pNIC-Failover-Profile" 定义了：

- 用于 Overlay 流量的 VLAN ID 596
- MTU 大小为 1600 字节（默认值）
- 组合策略 - 本示例中使用 Failover Order
- 未配置 LAG

注意：[DEFAULT teaming] 用于 Overlay 流量。"NAMED" 组合策略用于 VLAN 承载的分段。

![图片](img_006.webp)

### 第 3 步 - 分段

为了完成迁移，我们需要将现有端口组或 DvPG "映射" 到 NSX-T 分段。在下图中，你可以看到已创建两（2）个 VLAN 承载的分段，其信息如下：

- Management Network 使用 VLAN 599
- vMotion Network 使用 VLAN 598

注意：两个分段都属于 "Compute-VLAN-TZ" 传输区域。

![图片](img_007.webp)

### 第 4 步 - 传输节点

让我们配置 ESXi 传输节点。首先选择主机（也可以按集群选择），然后点击 "Configure NSX"。

![图片](img_008.webp)

然后选择：

- 传输区域："Compute-Overlay-TZ" 和 "Compute-VLAN-TZ"

- N-VDS："HOST-NVDS"

- 上行链路配置文件："Compute-2pNIC-Failover-Profile"

- NIOC 配置文件：默认

- LLDP 配置文件：启用或禁用

- IP 池：我假设你已经创建了一个。在我的环境中，我创建了 "VTEP-IP-Pool"。

- 物理网卡：选择现有 PNIC，并将它们映射到 "Compute-2pNIC-Failover-Profile" 上行链路配置文件中定义的 NSX-T 逻辑上行链路

- 安装时网络映射：点击映射。在这里我们将现有 VMkernel 适配器映射到分段。这里 vmk0 用于管理，vmk1 用于 vmotion。这些 VMkernel 适配器将从端口组迁移到 NSX-T 分段。

![图片](img_009.webp)

## 结果

当你保存并将 NSX 配置应用到 ESXi 传输节点后，你应该会看到以下结果：

- 配置状态 = Success

- 节点状态 = Up

- 传输区域已应用

- N-VDS 已应用

![图片](img_010.webp)

现在我们来看看主机本身上的结果。

### VSS 迁移结果

如你所见，VSS vSwitch0 中原有的 vmnic0 现已迁移到 N-VDS "Host-NVDS"，并且 VMKernel 适配器现在已接入 NSX-T 分段。

![图片](img_011.webp)

###

### VDS 迁移结果

相同的结果也适用于 VDS "VDS-NSXT-Collapsed"。

现在 vmnic0 和 vmnic1 都关联到 N-VDS "HOST-NVDS"，并且 VMKernel 适配器现在已接入 NSX-T 分段。

![图片](img_012.webp)

希望你喜欢这篇文章。

下次我们将探讨 NSX-T 2.4 和 NSX-T 2.5 的 EdgeVM 设计。

同时，欢迎随时提问或发表评论。

## 参考资料

- NSX-T 参考设计指南：https://communities.vmware.com/docs/DOC-37591
