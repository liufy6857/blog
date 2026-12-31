---
title: "NSX VRF-Lite —— 简介与配置"
date: 2023-03-31T11:51:44
categories:
  - "network"
tags: ["NSX", "VRF-Lite", "多租户", "网络"]
series: ["NSX VRF-Lite"]
series_order: 1
params:
aliases:
  - "/posts/NSXVRF-Lite——简介与配置/"
---
最近我完成了一个包含 10 个租户的 VRF-Lite 部署，VRF-Lite 是在 NSX-T Data Center 中实现多租户的一个非常有用的功能。

为了本文档和拓扑的简洁，我只保留了 2 个租户，但其概念对任意数量的租户都是相同的。

我决定把这些概念分别记录在两篇博客中 ——

**第 1 部分** —— 将重点讨论 VRF-Lite 的概念与配置。

**第 2 部分** —— 我们将在这两个不同的 VRF-Lite 之间执行 Route Leak。

**<u>VRF-Lite —— 简介</u>**

- VRF-Lite 功能从 NSX-T 3.0 起引入，用于支持多租户环境。
- 它允许我们在不同租户之间实现隔离，而无需多个 Tier-0 和 Edge 节点。
- 节省资源，因为它允许我们进行超分（oversubscription）。
- 在 NSX 内部以及面向外部对等体提供逻辑路由隔离。

**<u>前提条件</u>**

- Tier-0 必须已部署并配置上联接口（uplink interface）。
- 通过支持 VLAN 标记的 L3 对等体实现外部连接。

## **<u>使用与不使用 VRF-Lite 的多租户</u>**

![](img_001.webp)

上图取自设计文档，便于参考。

**<u>需要注意的要点</u>**

- 参与 VRF-Lite 配置的 Edge 节点的总吞吐量保持不变，但每个 Edge 节点可以配置 **100 个 VRF-Lite** 实例，参考 –（[https://configmax.esp.vmware.com](https://configmax.esp.vmware.com)）
- VRF-Lite 最适合的场景是 —— 有**逻辑隔离**需求，并且可以接受**网络超分**的情况。

**<u>使用场景</u>**

- 允许相同的网络地址共存于不同的 RD 中。
- 在同一个网关上运行多个路由实例，以优化现有资源。

## **<u>多租户场景下 Tier-0 与物理网络的对接</u>**

**<u>不使用 VRF-Lite</u>**

- 每个租户都需要单独的 Tier-0。
- 每个租户都需要单独的 Edge 节点 / Edge 集群，一旦租户数量增加，这将消耗大量资源。

![](img_002.webp)

**<u>使用 VRF-Lite</u>**

- 我们只需要 1 个 Parent Tier-0，其下可以有多个 VRF 网关。（根据最大配置数据，NSX 3.2 版本中每个 Edge 节点为 100 个 VRF）
- 我们不再需要单独的 Edge 节点，所有 VRF 将共用同一批 EN。
- 这里两个 VRF 都使用相同的 Edge 节点来处理各自的 VRF。
- Parent Tier-0 仍然可用，并作为一个独立的路由器工作。

![](img_003.webp)

==============================================================================================================

接下来我们讨论配置 VRF-Lite 的步骤。以下是本文要讨论的拓扑。

![](img_004.webp)

1. 创建上联 Trunk 网段 —— VRF-RED 使用 VLAN 10，VRF-BLUE 使用 VLAN 20

**网络 (Networking)** > **连接 (Connectivity)** > **网段 (Segments)** > **NSX > 添加网段 (Add Segment)**

![](img_005.webp)

2. 部署并配置 VRF 网关

- 创建第一个 VRF，命名为 —— T0-GW-**VRF-RED**

![](img_006.webp)

![](img_007.webp)

![](img_008.webp)

![](img_009.webp)

![](img_010.webp)

- 创建第二个 VRF，命名为 —— T0-GW-**VRF-BLUE**

![](img_011.webp)

![](img_012.webp)

![](img_013.webp)

![](img_014.webp)

![](img_015.webp)

3. 部署 Tier-1 网关并将其连接到 VRF 网关

**网络 (Networking)** > **连接 (Connectivity)** > **Tier-1 网关 (Tier-1 Gateways)** > **添加 Tier-1 网关 (ADD TIER-1 GATEWAY)**

![](img_016.webp)

![](img_017.webp)

![](img_018.webp)

4. 创建网段并将其连接到 Tier-1 网关。

![](img_019.webp)

![](img_020.webp)

![](img_021.webp)

5. 将 VM 连接到各 VRF 上的网段，并测试 VRF 的端到端连通性。

![](img_022.webp)

![](img_023.webp)

6. 让我们查看各个 VRF 中的路由表。

![](img_024.webp)

![](img_025.webp)

以上就是今天博客的全部内容。下一篇博客我们将讨论并配置“**两个 VRF 之间的 Route Leak**”，敬请关注……

PS：欢迎提出任何改进意见或建议。
