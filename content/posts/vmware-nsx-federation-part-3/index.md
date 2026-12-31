---
title: "VMware NSX Federation —— 第 3 部分"
date: 2022-12-15T21:31:20
lastmod: 2023-01-08T12:59:48
categories:
  - "network"
tags: ["NSX", "Federation", "多站点", "网络"]
series: ["VMware NSX Federation"]
series_order: 3
params:
aliases:
  - "/posts/VMwareNSXFederation——第3部分/"
---
欢迎回来！

在前面的博客中，我们将 Site-1 提升为 Active，将 Site-2 提升为 Standby。同时还将 on-prem 位置（site-1/LM-1、Site-2/LM-2）添加到了 Active GM。

今天我们将讨论**——**

**1. 将本地对象导入 Global Manager**。

**2. Remote Tunnel End-Points**。

## 将 LOCAL 对象导入 GLOBAL MANAGER

**要点：**

- 这是一次性步骤，可将 LM 对象导入 GM；该导入选项会在我们向 location manager 添加任何 LM 后立即出现。
- 一旦我们决定不导入任何 LM 对象（点击了 **No, thanks**，参见下图），该选项就不会再次出现，因为它是一次性的，除非我们将 LM 从 location manager 中移除并重新添加。
- 要么从任意 LM 导入**全部**对象到 GM，要么**一个都不导入**。

=======================================================

一旦我们将 LM 添加到 location manager，就会获得一个选项，用于将 LM 现有的配置（如网关组件、Segment、安全策略）导入 GM。

![](img_001.webp)

要导入 LM 的任何配置，必须先对 Local Manager 进行备份——如果尚未备份，请先执行备份，然后点击继续导入。

![](img_002.webp)

有一个选项可以为所有导入的对象添加前缀，该选项有助于区分导入的对象。

![](img_003.webp)

此时我们可以看到所有现有的本地配置，例如将要导入 GM 的 Tier-0、Tier-1 和网络数量。

![](img_004.webp)

![](img_005.webp)

将 NSX 对象导入 Global Manager 大约需要 10 分钟才能完成。

![](img_006.webp)

对象导入完成后，我们只能在 GM UI 中看到这些对象，并且带有我们在导入过程中添加的前缀。

![](img_007.webp)

以类似方式，我们也可以对 Site-B 执行导入，完成后我们的 GM UI 应如下图所示。

![](img_008.webp)

![](img_009.webp)

=======================================================

## 2. Remote Tunnel End Points

RTEP 是用于跨位置通信的 Edge Node IP。

**要点：**

- RTEP 仅存在于 Edge Node 上，这消除了跨位置的 hypervisor 之间建立隧道的需要。
- RTEP 使用 Geneve 封装进行通信。
- 每个 Edge Node 只能配置一个 RTEP IP。
- RTEP 配置在 LM 上完成。
- GM 选择 VNI-RTEP，每个 LM 都会被更新。

**如何配置 RTEP——**

1. 在 Site-A-GM Global Manager 的 NSX UI 上，导航到

System > Configuration > Location Manager > Locations > Site-A-LM > NETWORKING

![](img_010.webp)

2. 对于我们用于 RTEP 的 Edge Cluster，点击 CONFIGURE。

该步骤会带你进入 Site-A Local Manager（Site-A-LM）的 System > Quick Start > Configure Edge Nodes for Stretch Networking。

![](img_011.webp)

3. 提供所有必需的详细信息，例如 Edge Cluster、Edge Node、Edge Switch 详情、RTEP VLAN 和 IP Pool。

![](img_012.webp)

![](img_013.webp)

以类似方式，我们也可以为 Site-B 准备 RTEP（为了保持文档简短，不附上 Site-B 的截图），完成两个站点的 RTEP 配置后，最终 UI 将如下图所示。

![](img_014.webp)

今天的博客就到这里。下一篇博客我们将讨论“**跨两个物理站点创建延伸 Segment**”，“**位于两个不同站点上的 VM 的 MAC 学习**”，以及“**位于两个不同站点上的 2 台 VM 之间的东西向数据包流量**”。

附：欢迎提出任何改进意见或建议。
