---
title: "NSX-T 安装系列 Step 5：创建 IP 池"
date: 2019-12-22T21:38:58+00:00
lastmod: 2020-03-02T17:54:38+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "IP 池"]
series: ["NSX-T 安装系列"]
series_order: 8
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-4-configure-nsx-t-management-cluster-virtual-ip/)展示了配置"NSX-T Management Cluster Virtual IP"（VIP）的逐步说明、其工作原理以及故障处理方式。本文是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的"第 5 步"，逐步介绍如何创建"IP 池"（IP Pools），它们将在本系列后续部分用于"隧道端点"（Tunnel Endpoints）。

—————————————————————————————————————————————————————
但在继续之前，我建议您快速浏览我下方的其他博客，它们可能对本步骤有用：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中执行 PoC，我还建议您快速浏览我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

隧道端点是虚拟机监控程序（ESXi 主机上的 VMkernel 网络）上的源 IP 地址和目的 IP 地址，用于封装和解封装网络帧。也可以使用 DHCP 或手动配置的 IP 池来分配隧道端点 IP 地址，但在大多数情况下，更倾向于使用"IP 池"，因为配置更简单，特别是在大型 vSphere 集群的情况下。

<strong>让我们开始吧……</strong>

1. 点击 Networking -> IP Address Management -> IP Address Pools，点击 IP Address Pools -> Add IP Address Pool – 指定名称并点击"Set"

![图片](img_001.webp)

2. 点击 Add Subnet -> IP Range：

![图片](img_002.webp)

3. 根据需要指定 IP 范围、CIDR，然后点击"Add"：

![图片](img_003.webp)

4. 点击 Apply：

![图片](img_004.webp)

5. 点击"Save"创建 IP 池。

![图片](img_005.webp)

IP 池成功创建后，状态将显示为 <em>Up</em>，如下图所示：

![图片](img_006.webp)

按照相同步骤为 Site B 主机创建另一个 IP 池。
<strong><em>注意：</em></strong><em>本系列聚焦于多站点 NSX-T 部署，有关系列概览请参阅[第 0 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)。</em>

![图片](img_007.webp)

至此，创建 IP 池的这一步骤顺利完成。

让我们继续本系列的下一篇博客[第 6 步 – 创建传输区域](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)。
