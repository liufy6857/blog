---
title: "独立桥接 —— NSX-v 到 NSX-T 并行迁移用例"
date: 2023-05-25T13:39:22
lastmod: 2023-06-01T13:39:53
categories:
  - "network"
tags: ["NSX", "迁移", "桥接", "网络"]
params:
aliases:
  - "/posts/独立桥接——NSX-v到NSX-T并行迁移用例/"
---
# 议程

使用 NSX 独立桥接（Independent Bridging）方案，将工作负载从 NSX-v 迁移到 NSX-T。

•         可用的不同迁移方式 —— 概览

•         独立桥接方式 —— 详解

•         客户用例讨论 —— 为什么选择独立桥接？

•         L2Bridge 就绪条件

•         验证与测试

**为什么要迁移到 NSX-T？**

NSX for vSphere（NSX-V）自 2022 年 1 月起已结束常规支持（General Support），自 2023 年 1 月起不再提供技术指导（Technical Guidance）。对于已经采用 NSX-V 的客户来说，最关心的问题就是：如何将基于 NSX-V 的数据中心迁移到 NSX-T？

**本文范围：** 在本文中，我们将讨论从 NSX-v 迁移到 NSX-T 的可用方式，以及我近期亲身经历并使用过的一个用例。

从高层来看，迁移到 NSX-T 有两种主要方式。

**1. 原地迁移（In Place）**

•      NSX-T 内置了名为 Migration Coordinator 的迁移工具。

•     Migration Coordinator 工具自 NSX-T 2.4 版本起提供，可用于在现有硬件上将 NSX-V 替换为 NSX-T。

•      在本文中，我们不会重点讨论这种方式。

**2. 并行迁移（In Parallel）**

•      NSX-T 基础设施与现有的基于 NSX-V 的基础设施并行部署。

•      NSX-V 与 NSX-T 的管理集群可以共用，但运行工作负载的计算集群将分别运行在不同的硬件上。

•      这种方式具有一些**优势，即灵活性**。工作负载迁移主要可以采用以下两种方式。

![](img_001.webp)

- 新工作负载部署在 NSX-T 上，旧工作负载可随着时间推移逐步淘汰。
- 将工作负载整体迁移（Lift and Shift）到新的 NSX-T 基础设施上。

**不同的并行桥接方式：** 当 NSX-V 与 NSX-T 并行运行时，有两种方式可用于桥接这两个域：

**1. 仅 NSX-T 桥接（NSX-T Only Bridging）** —— 在这种方式中，负责 L2bridge 的 NSX-T Edge 节点部署在已为 NSX-V 准备的主机上。

这样，桥接可以直接利用 ESX 主机上完成的 VXLAN 帧解封装，只需执行 Geneve 封装即可。

不过，采用这种方式时，**每台 Edge VM 只能桥接 1 个网络（支持冗余）**。

**2. 独立桥接（Independent Bridging）** —— 在这种方式中，NSX-V 和 NSX-T 各自独立启用桥接，但两者都连接到同一个基于 VLAN 的网络。**只要此类网络的数量不超过 NSX-V 与 NSX-T 的桥接规模限制，该模型就允许每台 Edge VM 同时桥接多个网络。**

**桥接规模上限参考：**

[https://configmax.esp.vmware.com/guest?vmwareproduct=NSX%20Data%20Center%20for%20vSphere&release=NSX%20for%20vSphere%206.4.0&categories=16-0](https://configmax.esp.vmware.com/guest?vmwareproduct=NSX%20Data%20Center%20for%20vSphere&release=NSX%20for%20vSphere%206.4.0&categories=16-0)

> *（注：原文此处配图因外链图片源不可访问，未能转存。）*

![](img_003.webp)

**缺点考量 —— 并行迁移**

并行迁移方式具有诸如可根据工作负载需求按需规划和迁移的优点。

但它也存在一些需要考虑的缺点。

1. 需要独立的硬件
2. 需要按照现有 NSX-v 在 NSX-T 中重建拓扑
3. 管理安全策略（若当前环境使用了 DFW / 微分段）

==================================================================  ============================================================

#### **用例：现有 NSX-V 拓扑以及具有多个 IP 的 VM 示例**

![](img_004.webp)

## 为什么我们决定采用独立桥接？

- 客户环境中的大多数 VM 都有多个 IP，用于不同的服务；这些 IP 属于不同的子网，因而属于不同的逻辑交换机。要将一个工作负载从 NSX-v 迁移到 NSX-T 环境，所有相关的逻辑交换机（有时多达 8-10 个）都必须延伸到 NSX-T 环境。
- 为了实现上述需求，需要同时延伸多个 VXLAN。
- 仅 NSX-T 桥接方式每次只能为每个 Edge 节点延伸一个网络。
- 采用独立桥接方式，我们无需部署多个 Edge 节点即可满足上述需求，仅使用 2 个 EN（Edge Node）分别用于主用和备用。

> 注：该用例也可以通过 VMware HCX 工具实现；上述方案适用于无法使用 HCX 的场景，原因可能是许可成本或其他限制。

## 基础构建 —— vCenter 与 NSX-T

我们在同一物理数据中心内，为 NSX-T 搭配新的 vCenter 创建了一套新的逻辑环境（新建 vCenter 是可选的，也可以使用现有的 vCenter）。

**<u>高层步骤：vSphere 侧</u>**

1. 找出利用率较低的集群，从现有 NSX-v 集群中抽出 3 个 ESX 节点，调整到虚拟数据中心（virtual DC）层级。
2. 将这些节点从现有 vCenter 中断开。
3. 在其中一个 ESX 主机上部署新的 vCenter。
4. 在 vCenter 中创建虚拟数据中心。
5. 将全部 3 台 ESX 主机加入虚拟数据中心。
6. 创建名为“NSX-T Cluster”的集群，并将全部 3 个节点移入该集群。
7. 创建分布式交换机（distributed switch），并将所有 ESX 主机加入该分布式交换机。

**<u>高层步骤：NSX 侧</u>**

1. 在其中一个节点上安装 NSX-T 3.2 OVA。
2. 将新的 vCenter 配置为 Compute Manager。
3. 配置 3 节点的管理集群。
4. 为 NSX 准备 3 节点的 ESX 集群。
5. 按照 NSX-V 在 NSX-T 中配置新的拓扑。

![](img_005.webp)

#### **<u>L2Bridge 就绪条件 —— 物理层前提条件与建议</u>**

1. 用于 L2Bridge 的物理 VLAN 必须在 NSX-T 以及 NSX-v 的硬件 / ESX 接口上都配置为 Trunk，这些接口连接着你的服务器 / VM 以及（用于 L2Bridge 的）DLR 所在的网络。
2. 映射关系应为一对一，即 1 个 VLAN 对应 1 个逻辑交换机 / Segment。
3. 桥接实例创建在 DLR 所在的特定 ESX 上。不过，如果承载桥接实例的 ESX 发生故障，NSX 控制器会将桥接实例迁移到另一台 ESX，并将 MAC 表的副本推送到新的桥上。
4. 由于桥接是在单台 ESX 服务器 / 硬件上完成的，建议始终将不同的启用桥接的 DLR 放在不同硬件上，以提升吞吐量。

#### <u>NSX-v 侧就绪 —— 前提是基础构建已完成</u>

1. 逻辑交换机与 DPG（用于 L2Bridge 的物理 VLAN）应属于同一个虚拟分布式交换机（vDS）。
2. 创建逻辑交换机。
3. 通过 LIF 将其连接到 DLR。
4. 转到 DLR > Manage > Bridging（管理 > 桥接）。
5. 在此填写逻辑交换机与分布式端口组（Distributed Port Group）的名称（注意：如果 DPG 与 LS 不在同一个 vDS 中，这里将不会显示）

![](img_006.webp)

发布更改并启用桥接后，逻辑交换机将显示“Routing Enabled”（路由已启用）选项，如图所示。

![](img_007.webp)

#### <u>NSX-T 侧就绪 —— 前提是基础构建已完成</u>

- 创建一个 Edge 桥接配置文件（Edge Bridge Profile）。
- 将其映射到 Edge 集群。
- 选择用于桥接的主用和备用 Edge Node。

![](img_008.webp)

- 创建一个 Overlay Segment 并保存，本例中为“Bridge-Segment”。
- 无需配置网关和子网，因为我们将把它与基于 VLAN 的 Segment 进行映射。

> *（注：原文此处配图因外链图片源不可访问，未能转存。）*

- 编辑并展开额外设置，为此 Segment 添加 Edge 桥接配置文件，如图所示。

> *（注：原文此处配图因外链图片源不可访问，未能转存。）*

- 添加我们创建的 Edge 桥接配置文件，同时选择 TZ 为基于 VLAN，并填写 VLAN ID。这是我们将 Overlay Segment 与 Underlay 映射起来、使 L2bridge 正常工作的关键步骤。

![](img_011.webp)

- 最后，我们需要登录 NSX-T 的 vCenter 环境。
- 为我们在基础构建配置中用于 Edge 节点上行链路的 ALL-Trunk-port-group 开启混杂模式端口（Promiscuous Port）与伪传输（Forge Transmit）。

![](img_012.webp)

- 如果没有此设置，vSwitch / 端口组只会将流量转发给直接连接在该端口组上的 VM（MAC 地址），而不会学习那些——在本例中——位于桥另一端的 MAC 地址。

**<u>NSX 桥接验证：独立桥接 —— 逻辑视图</u>**

![](img_013.webp)

此图仅展示了单个逻辑交换机（10.89.208.0/27），它通过物理 L2 VLAN1608 从 DLR 延伸到 Edge Node。

- 在 NSX-V 侧，于 Bridge-logical-switch 与 DPG-V1608 之间创建 L2bridge
- 在 NSX-T 侧，于 Bridge-segment 与 DPGV1608 之间创建 L2bridge
- 通过上述方式，我们经由物理网络（VLAN1608）将 NSX-V（10.89.208.0/27）的广播域延伸到了 NSX-T。

![](img_014.webp)

<u>**从 NSX-V 到 NSX-T 的工作负载迁移**</u>

- 在源端 / NSX-V 侧关闭 VM。
- 将 VM 从旧 vCenter 取消注册，并注册到新 vCenter。（相同的 datastore 应映射到 ESX 主机）
- 将现有逻辑交换机（NSX-V）替换为新的桥接 Segment（NSX-T）。
- 在 NSX-T 侧打开 VM 电源。

> > *注：**上述方式需要 VM 停机；如果无法接受停机且 vMotion 前提条件已满足，也可以使用 vMotion。***
> >
> > ***此时网关仍然位于 DLR 上。***

==============================================================================================================

**<u>MAC 学习验证 </u>**—— 登录 DLR 所在的 ESX，检查 MAC 地址学习情况。

**net-vdr -b –mac edge-57**             //（请根据你的环境更改 edge id）

- 连接在 NSX-v Overlay 上的 VM 的 MAC 通过 Overlay Segment 学习。
- 连接在 NSX-T Overlay 上的 VM 的 MAC 通过 VLAN Segment 学习。

![](img_015.webp)

![](img_016.webp)

**<u>验证</u>** —— VM 已迁移到 NSX-T，并已连接到 NSX-T 的 Overlay Segment。

VM IP —— 10.89.208.5，网关 —— 10.89.208.30

![](img_017.webp)

结果 —— 能够 ping 通 10.89.208.1，该地址所在网络连接在 NSX-v 的 Overlay Segment 上。

- 请记住，我们没有为 NSX-T Overlay 分配任何子网，但仍然可以使用 NSX-v Overlay 子网中的 IP 地址，并在同一广播域内 ping 通，这一切都归功于 L2Bridge。

==============================================================================================================

**<u>网关切换 / 迁移</u>**

![](img_018.webp)

**<u>网络取消延伸 / 网关从 NSX-V 迁移到 NSX-T：</u>**

1. 一旦所有 VM 都迁移到新环境，我们就可以准备将网关从 NSX-V 迁移到 NSX-T。
2. 将 Bridge Segment 连接到 Tier-1 网关并分配网关地址，暂时不要发布。
3. 在 DLR（NSX-V）上禁用 LIF，然后在 NSX-T 侧发布网关配置。
4. NSX-T 侧直连网关的路由分发应该已经就绪，这在基础构建阶段就已经处理好了。

> ***注：此网关迁移属于中断性操作，我们应相应规划好 DLR 上 LS 的断开以及 Tier-1 上 Segment 的连接，以尽量减少停机时间。***

今天的博客就到这里，我们将在后续博客中讨论一些新话题，敬请关注……！！

PS：欢迎提出任何改进点或建议。
