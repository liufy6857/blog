---
title: "在 NSX+ 中创建 Tier-0 网关"
date: 2023-10-12T13:04:48Z
lastmod: 2023-10-12T13:04:48Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全", "网关"]
---

在之前的文章中，Site B (nsxmanager-01b.corp.vmw) 是在 Site A (nsxmanager-01a.corp.vmw) 之后接入的。在该安装环境中，已经部署了一个 Edge 集群，并且所有 ESXi 主机均已就绪（prepped）。

如果你以前在 NSX 中配置过 Tier-0 网关，你会发现 NSX+ 中的操作过程几乎完全相同。

在本系列文章中，我的目标是配置 T0、T1、分段（Segment）、DFW 和 NAT 规则，以支持一个三层 Web 应用程序。此外还会进行一些 BGP 配置，以便在本地 NSX 环境之外共享路由。

Site B 上有一个使用 NSX 联网的三层应用程序。该应用程序由三个 Web 虚拟机、一个 App 虚拟机、一个 DB 虚拟机和一个负载均衡器（LB）虚拟机组成。所有虚拟机均位于不同的网络中（三个 Web 虚拟机位于同一网络中）。

该应用程序被随意命名为 cda。Site A 上有一个名为 dist 的类似应用程序，但在 NSX+ 中的大多数操作都是针对 Site B 中的 cda 应用程序虚拟机进行的。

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

流量走向：

- HTTP/HTTPS (80/443)，从任意源到 lb network 上的虚拟机
- HTTP (80)，从 lb network 上的虚拟机到 web network 上的虚拟机
- 8443/TCP，从 web network 上的虚拟机到 app network 上的虚拟机
- 8080/TCP，从 app network 上的虚拟机到 db network 上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

核心 NSX 基础架构已在 Site B 上部署。最初，所有必要的组件都在 Site B 的 LM 上进行了配置，但现在这些组件已被完全拆除，以便可以在 NSX+ 中重新创建。

在 NSX+ UI 的 Global 页面上，可以看到存在一个包含两个站点的实例。

![图片](img_001.webp)

从 Global 视图切换到 Instance 视图。

![图片](img_002.webp)

![图片](img_003.webp)

点击 <strong>Networking</strong> 选项卡。导航至 <strong>Connectivity</strong> > <strong>Tier-0 Gateways</strong>。

![图片](img_004.webp)

点击 <strong>Add Tier-0 Gateway</strong> 按钮，并根据需要开始填写表单。

![图片](img_005.webp)

请务必正确设置 <strong>Location</strong>，因为这将决定 T0 在哪个本地 NSX Manager 上实现。如果您接入了多个本地 NSX Manager，肯定不希望将 T0 部署在错误的 Manager 上。

点击 <strong>Save</strong> 按钮。

![图片](img_006.webp)

点击 <strong>Yes</strong>。

在继续于 NSX+ 中进行配置之前，您可以检查本地 NSX Manager 的 UI，以确保 T0 已成功创建。

![图片](img_007.webp)

请注意名称旁边的小 <strong>NSX+</strong> 气泡标识。这是快速判断此 T0 是否由 NSX+ 管理的绝佳方法。它还会提醒您，无法在 NSX+ 之外修改此 T0。

回到 NSX+ 中，在 T0 页面的 <strong>Interfaces</strong> 下，点击 <strong>Set</strong>。

![图片](img_008.webp)

![图片](img_009.webp)

单击 <strong>Add Interface</strong> 按钮。根据需要填写表单。

![图片](img_010.webp)

在此示例中，Location 和 Edge Node 的值将筛选为 EPSG Site B，因为 T0 是在该站点创建的。

单击 <strong>Save</strong> 按钮。

![图片](img_011.webp)

单击 <strong>Close</strong> 按钮。

同样，返回本地 NSX Manager UI，您可以验证该接口是否已配置完成：

![图片](img_012.webp)

这里值得注意的一点是，MTU 为 8940。NSX+ 中（在 T0 上或全局）并未配置 MTU。该值取自 LM 上的全局 MTU 设置。

返回 NSX+，展开 BGP 部分并根据需要填写表单。

![图片](img_013.webp)

在 <strong>Route Aggregation</strong> 下，单击 <strong>Set</strong>。

![图片](img_014.webp)

单击 <strong>Add Prefix</strong> 按钮。根据需要填写表单。

![图片](img_015.webp)

单击 <strong>Add</strong> 按钮。

![图片](img_016.webp)

单击 <strong>Apply</strong> 按钮。

在 <strong>BGP Neighbors</strong> 下，单击 <strong>Set</strong>。

![图片](img_017.webp)

![图片](img_018.webp)

单击 <strong>Add BGP Neighbor</strong> 按钮。根据需要填写表单。

![图片](img_019.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_020.webp)

单击 <strong>Close</strong> 按钮。

![图片](img_021.webp)

在 <strong>Route Re-Distribution</strong> 下，单击 <strong>Set</strong>。

![图片](img_022.webp)

![图片](img_023.webp)

单击 <strong>Add Route Re-Distribution</strong> 按钮。输入合适的名称。

![图片](img_024.webp)

单击 <strong>Route Re-Distribution</strong> 下方的 <strong>Set</strong>。为相应的源启用路由重分发。

![图片](img_025.webp)

单击 <strong>Apply</strong> 按钮。

![图片](img_026.webp)

单击 <strong>Add</strong> 按钮。

![图片](img_027.webp)

单击<strong>Apply</strong>按钮。

![图片](img_028.webp)

单击<strong>Close Editing</strong>按钮。

![图片](img_029.webp)
