---
title: "VMware NSX Federation —— 第 5 部分"
date: 2023-01-27T13:35:03
lastmod: 2023-02-23T12:55:38
categories:
  - "network"
tags: ["NSX", "Federation", "路由", "多站点"]
series: ["VMware NSX Federation"]
series_order: 5
params:
aliases:
  - "/posts/VMwareNSXFederation——第5部分/"
---
欢迎回来！

在上一篇博客中，我们讨论了在使用 NSX Federation 将网络 Stretched 到两个不同物理位置时，MAC 学习以及东西向（E-W）流量的报文转发路径。

今天我们将讨论**北向-南向（N-S）流量的报文转发路径**，以及**影响路由选择的决策因素。**

在 NSX Federation 中，南北向流量的转发取决于多种设计因素，可以归纳为两大设计选项。

- 路由选项（Routing Option）
- 可用性选项（Availability Option）

| **路由选项（Routing Option）** | 该选项**指的是位置偏好（Location Preference）**。 |
| --- | --- |
| All Primary | 该选项适用于**未启用服务**的 T0，N-S 流量由本地 Edge 节点处理。 |
| Primary/Secondary | 该选项适用于**启用了服务/SR 与 DR** 的 T0 与 T1，N-S 流量由 Primary 站点的活动 Edge 节点处理。 |

| **可用性选项（Availability Option）** | 该选项指的是 T0/T1 内的 HA 选项，**这就是我们熟知的单站点 T0 与 T1 的常规 HA 选项。** |
| --- | --- |
| Active-Active | 该选项适用于未启用服务的 T0，N-S 流量会发送到同一位置内属于该 T0 的所有 Edge 节点。每个 Edge 节点都会将报文在本地转发到 fabric。 |
| Active-Standby | 该选项适用于启用了服务的 T0 与 T1，N-S 流量会发送到承载 T0 与 T1 的活动（Active）Edge 节点。每个 Edge 节点都会将报文在本地转发到 fabric。 |

结合上述路由选项与可用性选项，我们得到以下使用场景。

| **序号** | **T0** | **位置** | **备注** |
| --- | --- | --- | --- |
| 1 | Active-Standby | Primary-Secondary | A-S \| Pri-Sec |
| 2 | Active-Active | Primary-Secondary | A-A \| Pri-Sec |
| 3 | Active-Active | All Primary | A-A \| Pri-Pri |
| 4 | Active-Standby | All Primary | **<u>不支持</u>** |

接下来我们逐一讨论上述使用场景。

1. **T0 Active-Standby | 位置 – Primary-Secondary** —— 这是能在 Tier-0 上提供最多服务的模式。在此模式下，Tier-0 可以承载集中式服务，例如网关防火墙（Gateway Firewalling）、NAT、DHCP。

![](img_001.webp)

接下来我们从 Global Manager 界面配置上述拓扑。

**HA 模式 – Active-Standby，Site-A-LM – Primary，Site-B-LM – Secondary。**

![](img_002.webp)

![](img_003.webp)

![](img_004.webp)

按需配置 BGP 邻居，关于 IP 地址分配的细节请参考上面的拓扑图以便更好地理解。

![](img_005.webp)

将 Stretched T1 连接到 Stretched T0。

![](img_006.webp)

将所需的网段连接到 Stretched T1。

![](img_007.webp)

接下来我们从 NSX Edge 节点的 CLI 查看 Site-A（sa-nsxedge-03）与 Site-B（sb-nsxedge-02）的 BGP 路由学习情况。

- 可以看到，对于 Site-A / sa-nsxedge-03 —— **默认路由是通过 192.168.100.1 学习到的**，这个地址正是其 BGP 对等体 / TOR 侧接口。
- 另一方面，对于 Site-B / sb-nsxedge-02 —— **默认路由不是通过其 BGP 对等体 / TOR 侧接口学习到的**（BGP 对等关系仅处于 up 状态），**而是通过 Site-A 与 Site-B Edge 节点之间的 iSR 路由学习到的**。

![](img_008.webp)

接下来我们通过 Site-A LM 的 trace-flow 工具，验证连接到 Stretched 网段的 **Site-A VM（172.16.10.11）** 访问位于 DC 外部、且通过 Site-A TOR BGP 对等体学习到的 **VM（172.20.10.10）** 时的报文转发路径。

**输出 —— 可以看到报文是通过 Site-A Edge 节点 / sa-edge-03 发出的。**

![](img_009.webp)

**Site-B 验证**

![](img_010.webp)

接下来我们通过 Site-B LM 的 trace-flow 工具，验证连接到 Stretched 网段的 **Site-B VM（172.16.10.15）** 访问位于 DC 外部的目的 **VM（172.20.10.10）** 时的报文转发路径。

**输出 —— 可以看到报文通过 RTEP 从 Site-B Edge 节点 / sb-nsxedge-02 转发到 Site-A Edge 节点 / sa-nsxedge-03。**

![](img_011.webp)

==============================================================================================================

2. **T0 Active-Active | 位置 – Primary-Secondary** —— 这是能够提供最佳性能且不存在非对称路由问题的模式。

![](img_012.webp)

- 在 GM 界面中更改，**HA 模式 – Active-Active，位置 – Primary-Secondary**
- 接口、BGP 对等体、T1 和网段的其余所有配置都保持不变。

![](img_013.webp)

该使用场景的路由与 **A-S | Pri-Sec** 使用场景类似，但有一个主要区别。

- 由于 T0 是 Active-Active，所有本地 Edge 节点都会在本地收到报文（如上图所示标记 2），但出向流量将通过 Primary 站点的两个 Edge 节点发出。

==============================================================================================================

3. **T0 Active-Active | 位置 – All Primary** —— 这是能够提供最佳性能、但可能出现非对称路由的模式。

![](img_014.webp)

- 在 GM 界面中更改，**HA 模式 – Active-Active，位置 – Primary-Primary**
- 接口、BGP 对等体、T1 和网段的其余所有配置都保持不变。

![](img_015.webp)

接下来我们从 NSX Edge 节点的 CLI 查看 Site-A（sa-nsxedge-03）与 Site-B（sb-nsxedge-02）的 BGP 路由学习情况。

- 可以看到，对于 Site-A / sa-nsxedge-03 —— **默认路由是通过 192.168.100.1 学习到的，这个地址正是 Site-A 的 BGP 对等体 / TOR 侧接口。**
- 同样地，对于 Site-B / sb-nsxedge-02 —— **默认路由是通过 192.168.120.1 学习到的，这个地址正是 Site-B 的 BGP 对等体 / TOR 侧接口。**

**Site-A 验证**

![](img_016.webp)

接下来我们通过 Site-A LM 的 trace-flow 工具，验证连接到 Stretched 网段的 **Site-A VM（172.16.10.11）** 访问位于 DC 外部、且通过 Site-A TOR BGP 对等体学习到的 **VM（172.20.10.10）** 时的报文转发路径。

**输出 —— 可以看到报文是通过 Site-A Edge 节点 / sa-edge-03 发出的。**

![](img_017.webp)

**Site-B 验证**

![](img_018.webp)

接下来我们通过 Site-B LM 的 trace-flow 工具，验证连接到 Stretched 网段的 **Site-B VM（172.16.10.15）** 访问位于 DC 外部、且通过 Site-B TOR BGP 对等体学习到的 **VM（172.20.10.10）** 时的报文转发路径。

**输出 —— 可以看到报文是通过 Site-B Edge 节点 / sb-edge-02 发出的**

![](img_019.webp)

以上就是今天博客的全部内容。下一篇博客我们将讨论并配置 “**Global policies**”，敬请关注……

PS：欢迎提出任何改进意见或建议。
