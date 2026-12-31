---
title: "VMware NSX Federation —— 第 4 部分"
date: 2023-01-08T12:56:06
lastmod: 2023-01-08T13:00:21
categories:
  - "network"
tags: ["NSX", "Federation", "故障切换", "多站点"]
series: ["VMware NSX Federation"]
series_order: 4
params:
aliases:
  - "/posts/VMwareNSXFederation——第4部分/"
---
欢迎回来！

在上一篇博客中，我们讨论到了 RTEP 的创建，这是跨站点通信所必需的。

今天我们将**跨两个物理站点创建一个延伸 Segment**，并考察**位于两个不同站点上的 VM 的 MAC 学习**，以及**位于两个不同站点上的 2 台 VM 之间的东西向数据包流量**。

今天我们将讨论下面的拓扑。

![](img_001.webp)

| **清单** | **Site-A** | **Site-B** |
| --- | --- | --- |
| 运行 VM1 的 ESXi | sa-esxi-04 | sb-esxi-03 |
| VM 名称 | sa-web-01 | sb-web-01 |
| VM IP | 172.16.10.11 | 172.16.10.15 |
| VM MAC | 00:50:56:9d:fd:28 | 00:50:56:b0:26:b0 |
| 涉及的 Edge Node | SA-EN-03 | SB-EN-02 |
| NSX Manager | sa-nsxmgr-01 | sb-nsxmgr-01 |
| RTEP | 192.168.101.101 192.168.101.102 | 192.168.201.101 192.168.201.102 |

正如我们在前面的博客中讨论过的，在 NSX 中我们并不真正创建延伸 Segment，而是创建延伸网关，Segment 则直接继承其关联网关（T1/T0）的 Span。

因此，让我们创建一个延伸 Tier-1，并提供所需的详细信息，例如：

| 名称 | Stretched-T1 |
| --- | --- |
| 故障切换状态 | Non-Pre-emptive |
| 主位置 | Site-A |
| 备用位置 | Site-B |

![](img_002.webp)

![](img_003.webp)

创建 Segment 并将其连接到这个延伸 T1 后，我们会看到该 Segment 自动延伸到 2 个位置，这是它从其连接的网关继承而来的。

![](img_004.webp)

Segment 创建完成后，我们将 VM1（位于 Site-A）和 VM2（位于 Site-B）连接到它，如下图所示。

![](img_005.webp)

现在重点是要理解跨站点的 MAC 学习，这涉及以下步骤：

**MAC 学习步骤：**

1. 配置了 RTEP 的 NSX Edge Node 学习连接到延伸 Segment 的远程 VM 的 MAC 地址。

![](img_006.webp)

2. NSX Edge Node 将 MAC 地址信息发送给 Local Manager（LM）。

![](img_007.webp)

3. LM 将此 MAC 地址信息推送到本地 transport node（ESXi）。

![](img_008.webp)

现在我们已经了解了东西向数据包流量所需的实际 MAC 学习过程，接下来可以使用内置的 NSX traceflow 工具查看数据包流转。

在这里我们会注意到，数据包将从**配置了 RTEP 的 Site-A ESXi 发往 Site-A Edge Node**，再发往 **Site-B Edge Node，最后到达 Site-B ESXi**。

sa-web-01 > sa-esxi-04 > **(经 TEP)** SA-EN-03 > **(经 RTEP)** SB-EN-02 > **(经 TEP)** sb-esxi-03 > sb-web-01

![](img_009.webp)

让我们通过 Trace-flow 来检查同样的过程：

![](img_010.webp)

![](img_011.webp)

![](img_012.webp)

说明：由于 trace-flow 仅负责单个站点，我们会看到两个站点上直到 Edge Node 到 Remote TEP 的数据包流转；但现在既然我们已经检查了来自远程站点的 MAC 学习，就完全可以将其与数据包流转对应起来。

**从 Site-B 到 Site-A 的反向 trace flow。**

![](img_013.webp)

![](img_014.webp)

![](img_015.webp)

今天的博客就到这里。下一篇博客我们将讨论“**南北向数据包流转**”，敬请期待……

附：欢迎提出任何改进意见或建议。
