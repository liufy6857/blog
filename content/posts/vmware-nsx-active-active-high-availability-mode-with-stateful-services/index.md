---
title: "VMware NSX —— 启用有状态服务的 Active-Active 高可用模式"
date: 2024-02-29T09:14:58
lastmod: 2024-12-31T16:09:31
categories:
  - "network"
tags: ["NSX", "高可用", "Tier-0", "网络"]
params:
aliases:
  - "/posts/VMwareNSX——启用有状态服务的Active-Active高可用模式/"
---
欢迎回到新一期博客，今天我们将讨论 **启用 Stateful Services 的 Tier-0 A-A 高可用性** 选项。

这是从 NSX 4.x 版本开始引入的选项，用于满足既需要高吞吐量又需要各类服务的客户。

在 4.x 版本之前，Tier-0 HA 有两种部署选项，如下所述：

**Active-Active**：所有 Edge 都处理流量，从而提供高吞吐量，客户可以在 ECMP 模式下最多使用 8 个 Edge；但缺点是，如果选择 A-A 高可用性，客户就无法在这个 Tier-0 上使用有状态服务。

而必须依赖连接到 Edge Cluster 的 Tier-1 来提供这些服务。

**Active Standby**：只有一个 Edge 节点处理流量（入站和出站），另一个 Edge 节点作为备用；这适用于客户需要使用 NAT、Gateway Firewall、IDS/IPS 等 Stateful Services 的场景。

缺点是吞吐量受限，因为只使用了一个 Edge 节点。

借助这一新的高可用功能，客户可以同时享受上述两种早期选项的优势，我们将在本篇博客中详细讨论并实现它。

在深入了解实现部分之前，我们先谈谈 **<u>支持的拓扑和服务</u>**。

**<u>Greenfield 拓扑</u>**

- 运行 Stateful Services 的 Tier-1 有状态 Active-Active 网关必须连接到 Tier-0 有状态 Active-Active 网关，并且必须托管在同一个 NSX Edge 集群上。
- Tier-1 Active-Standby 网关可以连接到 Tier-0 有状态 Active-Active 网关，但 Tier-1 网关必须托管在不同的 NSX Edge 集群上。

**<u>Brownfield 拓扑</u>**

目前有 4 种受支持的 Brownfield 拓扑，为了保持本文简短精炼，我附上相关参考链接。

[https://docs.vmware.com/en/VMware-NSX/4.2/administration/GUID-2308F167-2B1C-4092-A503-63CA7CA86154.html#GUID-2308F167-2B1C-4092-A503-63CA7CA86154](https://docs.vmware.com/en/VMware-NSX/4.2/administration/GUID-2308F167-2B1C-4092-A503-63CA7CA86154.html#GUID-2308F167-2B1C-4092-A503-63CA7CA86154)

**支持的有状态网关服务** 包括：

- Gateway Firewall L3-L4
- APP-ID (L7)
- User-ID
- URL 过滤
- TLS 检测
- IDS/IPS
- 恶意软件检测与沙箱
- NAT
- DHCP 中继服务器
- DHCP 服务器

**不支持的服务** 包括：

- FQDN 分析
- L2VPN
- IPSecVPN
- 网关网络自省（Gateway Network Introspection）
- 本地 DHCP 服务器
- 服务接口

让我们在实验环境中实现并回顾一下。为了保持本篇博客简短，基础环境已经搭建完成，例如集群已为 NSX 做好准备、Edge 节点和 Edge 集群已部署、所需的分段也已配置……因此我们将直接从 **部署采用 Active-Active 无状态 HA 的 Tier-0** 开始，随后将其改为 **有状态（stateful）**，然后 **查看改动前后的变化。**

![](img_001.webp)

![](img_002.webp)

**让我们配置采用 A-A HA 的 Tier-0**，下面是我们将使用的拓扑。

![](img_003.webp)

![](img_004.webp)

![](img_005.webp)

![](img_006.webp)

![](img_007.webp)

![](img_008.webp)

![](img_009.webp)

接口已配置完成，我们继续配置 BGP。

![](img_010.webp)

![](img_011.webp)

![](img_012.webp)

![](img_013.webp)

BGP 配置已全部完成，现在 Tier-0 已经以 A-A 无状态 HA 运行起来了。让我们验证 NAT 这个有状态服务当前可用的选项，看看在开启有状态服务之前是什么样子。

![](img_014.webp)

可以看到，目前唯一可用的选项是无状态的 Reflexive NAT。

现在让我们继续在 Tier-0 上启用有状态服务，**注意：此操作不可逆。**

![](img_015.webp)

遇到一个错误：如果此 Tier-0 上仍连接着 Tier-1，则无法更改状态，因此我将其移除后继续。

![](img_016.webp)

![](img_017.webp)

确认并继续后，页面要求创建一个接口组，它实际上就是外部接口的集合，这是完成配置所必需的。

**要定义一个接口组，需满足以下条件：**

- 每个接口组必须从每个 Service Router 拥有相同数量的接口。
- NSX Edge 集群中每个 Service Router 只能有一个接口链路加入该接口组。
- 每个接口链路必须属于且仅属于一个接口组。

![](img_018.webp)

![](img_019.webp)

我将所有接口都放在同一个接口组中。

![](img_020.webp)

![](img_021.webp)

现在让我们重新验证可用的 NAT 选项。

![](img_022.webp)

可以看到，现在 SNAT 和 DNAT 选项已经可用了，而之前并没有显示。

关于接口组（Interface Group）、子集群（Sub-Cluster）概念以及故障域还有很多内容可以讨论，但我们留到后续博客中再聊。今天就到这里，敬请期待……谢谢！
