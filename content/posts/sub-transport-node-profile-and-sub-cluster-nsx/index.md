---
title: "NSX 中的子传输节点配置文件与子群集"
date: 2024-12-23T19:06:21
lastmod: 2024-12-26T18:08:11
categories:
  - "network"
tags: ["NSX", "传输节点", "网络", "VMware"]
params:
aliases:
  - "/posts/NSX中的子传输节点配置文件与子群集/"
---
在本文中，我们将讨论 VMware NSX 中的子传输节点配置文件（Sub Transport Node Profile）与子集群（Sub cluster）概念。

在开始讨论之前，让我们回顾一下传输节点配置文件（Transport Node Profile，TNP），它究竟是什么，以及我们为什么使用 TNP？

TNP 用于为 NSX 准备 ESXi 集群，它作为一个模板，用于在多个集群之间准备相似的配置，从而使 NSX 配置可扩展且不易出错。因为我们无需为每个集群分别提供所有输入，例如 <u>uplink 配置文件、IP 池、传输区域和 uplink 映射</u>，只需准备一个 TNP 并将其映射到所有集群即可。

准备 TNP 时需要指定主机 TEP 池。在更大的环境中，我们可能有多个集群分布在底层不同的机架上，每个机架拥有自己的 L2 网络；也可能有跨越两个不同数据中心的延伸集群，其中只有管理 VLAN 被延伸，而 TEP 则没有。

在这些场景下，如果我们想使用 TNP，有两种选择：

1. 为 TEP VLAN 在机架之间或物理数据中心之间创建 L2 延伸，但并非所有情况都可行。
2. 使用最新 NSX 4.x 中提供的 Sub TNP 配置文件和子集群功能。这样，单个集群可以拥有来自不同 VLAN/池的 TEP IP，唯一条件是这些 VLAN 之间需要具备 L3 可达性。

因此，在这种方式下，每个机架的 ESXi 可以使用其自身的 L2 VLAN 作为主机 TEP。

让我们在 LAB 中探索这个选项。这里我将使用一个较大的 IP 池，并将其拆分为另外两个子集群 IP 池，然后我们将用第一个子集群 IP 池准备 1 个节点，用另一个子集群 IP 池准备 1 个节点，其余 2 个节点使用父 TEP IP 池。因此，我们将使用 3 个不同的 TEP 池来准备一个 4 节点集群。

让我们先创建全部 3 个 TEP 池：

**TEP 池 172.16.254.11 – 172.16.254.20
TEP 池 Subcluster-1 172.16.254.21 – 172.16.254.30
TEP 池 Subcluster-2 172.16.254.31 – 172.16.254.40**

![](img_001.webp)

![](img_002.webp)

![](img_003.webp)

![](img_004.webp)

![](img_005.webp)

![](img_006.webp)

下面是今天我们将为 NSX 准备的 4 节点集群。

![](img_007.webp)

由于我们要使用 2 个子集群配置文件，因此需要在父集群上使用子集群配置，如下图所示。在实际场景中，1 个子集群将位于同一机架中，使用其自己的 L2 VLAN 进行 TEP 配置。

![](img_008.webp)

现在让我们看一下传输节点配置文件及子 TNP 配置。

![](img_009.webp)

![](img_010.webp)

![](img_011.webp)

使用不同 IP 池完成子 TNP 配置后，接下来就是将配置文件映射到集群以在其上安装 NSX。

在安装过程中，我们可以选择将 Sub-TNP 映射到子集群。

![](img_012.webp)

![](img_013.webp)

这里，我将具有单个节点的 Subcluster-1 映射到 TNP-Subcluster-1，将同样具有单个节点的 Subcluster-2 映射到 TNP-Subcluster-2，也就是说这些节点将从各自的 IP 池获取 TEP IP。

集群中剩余的 2 个节点将从主 / 父 TEP 池获取 TEP IP。

![](img_014.webp)

![](img_015.webp)

![](img_016.webp)

从上面的截图中可以看到，ESXi-1 和 ESXi-2 已从父 TEP 池获取了 TEP IP，该池的范围为 **172.16.254.11 – 172.16.254.20**

现在让我们验证一下 SB-1 和 SB-2。

![](img_017.webp)

![](img_018.webp)

属于 Sub-Cluster-1 的 ESXi-3 已从其各自的 IP 池获取了 IP，范围为 **172.16.254.21 – 172.16.254.30**

同样，属于 Sub-Cluster-2 的 ESXi-4 已从其各自的 IP 池获取了 IP，范围为 **172.16.254.31 – 172.16.254.40**

现在让我们再测试一个场景：让 ESXi-1 加入 Sub-Cluster-1，预期它应将其 TEP IP 从父 TEP 池更改为 Sub-cluster-1 的 TEP 池。

![](img_019.webp)

![](img_020.webp)

![](img_021.webp)

![](img_022.webp)

ESXi-1 的 TEP IP 现在已更改为 Sub-cluster-1 的 TEP 池。

这就是今天的博客内容，我们将在后续博客中讨论一些新话题，敬请期待……！！
