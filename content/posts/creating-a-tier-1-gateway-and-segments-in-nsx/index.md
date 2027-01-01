---
title: "在 NSX+ 中创建 Tier-1 网关和网段"
date: 2023-10-12T13:06:10Z
lastmod: 2023-10-12T13:06:10Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全", "网关"]
---

在之前的文章中，站点 B (nsxmanager-01b.corp.vmw) 是在站点 A (nsxmanager-01a.corp.vmw) 之后接入的。在此安装环境中，已经部署了一个 Edge 集群，并且所有 ESXi 主机均已准备就绪。

如果您以前在 NSX 中配置过 Tier-1 网关和分段（segments），就会发现 NSX+ 中的流程与其几乎完全相同。

我在本系列文章中的目标是配置 T0、T1、分段、DFW（分布式防火墙）和 NAT 规则，以支持一个三层 Web 应用程序。此外还会进行一些 BGP 配置，以便在本地 NSX 环境之外共享路由。

站点 B 有一个正在使用 NSX 联网的三层应用程序。该应用由三个 Web 虚拟机、一个 App 虚拟机、一个 DB 虚拟机和一个负载均衡器 (LB) 虚拟机组成。所有虚拟机都位于不同的网络上（三个 Web 虚拟机位于同一网络上）。

该应用程序被随手命名为 cda。站点 A 有一个类似的应用程序名为 dist，但在 NSX+ 中的大部分工作都将围绕站点 B 中的 cda 应用程序虚拟机展开。

| app network | 172.32.1.0/24 |
| --- | --- |
| db network | 172.32.2.0/24 |
| lb network | 172.32.0.0/24 |
| web network | 172.32.3.0/24 |

| App VMs | cda-app-01 |
| --- | --- |
| DB VMS | cda-db-01 |
| LB VMs | cda-lb-01 |
| Web VMS | cda-web-01<br>cda-web-02<br>cda-web-03 |
| DNS Server | 192.168.110.10 |
| NTP Server | 192.168.100.1 |

流量走向（Traffic Flow）：

- HTTP/HTTPS (80/443)，从任意来源到 lb 网络上的虚拟机
- HTTP (80)，从 lb 网络上的虚拟机到 web 网络上的虚拟机
- 8443/TCP，从 web 网络上的虚拟机到 app 网络上的虚拟机
- 8080/TCP，从 app 网络上的虚拟机到 db 网络上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

核心 NSX 基础设施已在站点 B 部署完毕。最初，所有必要组件均在站点 B 的 LM 上配置，但现在这些已被全部拆除，以便在 NSX+ 中重新创建。

在站点 B 创建好 T0 后，即可继续创建 T1。

确保您处于 NSX+ 中的特定实例视图（而非全局视图/Global view）

在 NSX+ 界面中，导航至 <strong>Networking</strong> > <strong>Connectivity</strong> > <strong>Tier-1 Gateways</strong>

![图片](img_001.webp)

点击 <strong>Add Tier-1 Gateway</strong> 按钮。根据需要填写表单。

![图片](img_002.webp)

请务必在 <strong>Linked Tier-0 Gateway</strong> 下拉菜单中选择站点 B 的 T0。

![图片](img_003.webp)

请注意每个选项旁边的不同图标。紫色地球图标表示站点 B 的 T0 由 NSX+ 管理，而站点 A 的 T0 旁边的橙色数据中心图标则表示它由站点 B 的本地 NSX Manager 管理。

点击 <strong>Save</strong> 按钮。

![图片](img_004.webp)

点击 <strong>Yes</strong>。

展开“路由通告（Route Advertisement）”并启用相应的来源。

![图片](img_005.webp)

点击 <strong>Save</strong> 按钮。

单击 <strong>Close Editing</strong> 按钮。

在继续进行其余 T1 配置之前，我需要先创建站点 B（Site B）的三层应用所需的分段。

导航至 <strong>Networking</strong>> <strong>Connectivity</strong>> <strong>Segments</strong>。

![图片](img_006.webp)

单击 <strong>Add Segment</strong> 按钮。根据实际情况填写表单。

![图片](img_007.webp)

.

在此示例中，我首先配置 app 分段。请务必选择正确的网关（对于该分段，选择站点 B 的 T1-Dist-App）。

<strong>注意：</strong>您需要注意的是，一旦选择了网关，流量类型（Traffic Type）将只能是 Overlay，且无法选择使用哪个传输区（在此示例中，它将使用默认的 Overlay 传输区）。如果不选择网关，默认流量类型为 VLAN，并将使用默认的 VLAN 传输区。此外，将流量类型设置为 Overlay 时，必须指定子网。在本地 NSX Manager 上完成相同的分段配置时，则没有此要求。

单击 <strong>Save</strong> 按钮。

![图片](img_008.webp)

单击 <strong>No</strong>。

![图片](img_009.webp)

对所需的其他分段重复此操作。对于站点 B 的三层应用，需要针对 db、lb 和 web 分段执行此操作。

创建所需的分段后，展开 T1 的 <strong>Service Interfaces</strong> 部分，然后单击 <strong>Set</strong>。

![图片](img_010.webp)

![图片](img_011.webp)

单击 <strong>Add Interface</strong> 按钮。根据实际情况填写表单

![图片](img_012.webp)

单击 <strong>Save</strong> 按钮。单击 <strong>Close</strong> 按钮。

对所需的任何其他接口重复上述步骤。对于站点 B 的三层应用，需要为 lb、db 和 web 网络创建接口。
