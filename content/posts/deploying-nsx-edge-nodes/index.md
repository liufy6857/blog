---
title: "部署 NSX Edge 节点"
date: 2025-01-05T15:52:16Z
lastmod: 2025-01-05T15:52:16Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络"]
---

## 概述

NSX Edge 节点一直让我感到困惑，摸清它的门道对我来说是个不小的挑战。不得不承认，其组件数量之多，以及如何配置正确的 VLAN、Segment 并将它们全部放置在合适的位置，不知为何学起来颇为费劲。我想，在研读了最新版本的官方文档并与同事交流之后，我终于把这些理清楚了！

本文假设 NSX 已在 vSphere 上完成配置。
<strong>vSphere 版本</strong>：8.0.3
<strong>NSX 版本</strong>：4.2.1.1

![图片](img_001.webp)

---

## 物理网络

### ESXi 主机

谈论<em>虚拟网络</em>如果不先介绍物理网络，那是讲不通的。

在我的实验环境中，我有两台配置完全一致的 Dell PowerEdge 服务器，均统一配置了两个 10 Gbit/s 光纤网卡。

![图片](img_002.webp)

两台主机都通过这两个网卡连接到一个 <em>Distributed Switch</em>（分布式交换机）。vmnic0 和 vmnic1 为 10 Gbit/s，未使用的网卡为 1 Gbit/s 且未启用。

![图片](img_003.webp)

### 机顶交换机（ToR）

我有一台配置了 VLAN 和 BGP 的 10G 数据中心交换机。

本文涉及的 VLAN 为 1610 到 1613。

![图片](img_004.webp)

以下是 BGP 配置。请注意，我通过使用两个独立的 VLAN 接口来<em>模拟</em>拥有两台机顶交换机（ToR）的场景。

![图片](img_005.webp)

---

## Edge 传输节点这块“拼图”

若要成功配置 Edge Transport Node（Edge 传输节点），需要配置以下组件（排名不分先后）。

- Distributed Switch 上的 Distributed Port Group（分布式端口组）
- Transport Node Profile（传输节点配置文件）
- 已准备就绪的主机（Host Prepared）
- Segment（分段）
- IP Address Pool（IP 地址池）
- Uplink Profile（上行链路配置文件）
- Named Teaming Policy（指定整备策略）
- Transport Zone（传输区域）
- Edge Transport Node（Edge 传输节点）
- Edge Cluster（Edge 集群）
- Tier-0 Gateway（Tier-0 网关）
- Gateway Interface（网关接口）
- BGP ASN
- BGP Neighbor（BGP 邻居）

---

## 操作顺序

1. Transport Zone（传输区域）
2. Compute Manager（计算管理器）
3. Uplink Profile（上行链路配置文件）
4. IP Address Pool（IP 地址池）
5. 准备上行链路（在 <strong>vSphere Client</strong> 中将 <em>Distributed Port Group</em> 设为 VLAN Trunk，或在 <strong>NSX</strong> 中配置 <em>NSX Segment</em>）
6. 创建 NSX Edge 传输节点

如果您打算使用 Uniform Passthrough (UPT) 模式，请参阅 [Installation Guide](https://techdocs.broadcom.com/us/en/vmware-cis/nsx/vmware-nsx/4-2/installation-guide/installing-nsx-edge/create-an-edge-transport-node.html) 获取有关要求的更多详细信息。我的实验室中没有 SmartNIC（智能网卡）功能来利用该特性。

---

## 传输区域（Transport Zones）

System > Configuration > Fabric: Transport Zones > Transport Zones

<em>传输区域（Transport Zones）</em>控制 NSX 中二层网络的覆盖范围。N-VDS 是在传输节点上创建的软件交换机。对于 NSX Edge 所属的每个传输区域，NSX Edge 上都会安装一个单独的 N-VDS。

创建两个<em>传输区域</em>：一个是用于传输节点之间内部 NSX 隧道的 <strong>Overlay 传输区域</strong>，另一个是用于 NSX 外部上行链路的 <strong>VLAN 传输区域</strong>。

![图片](img_006.webp)

对于<strong>主机传输节点</strong>，在传输节点配置文件（Transport Node Profile）中挂载这两个<em>传输区域</em>。如果没有 VLAN 传输区域，主机上<em>将无法</em>访问 NSX VLAN 网段。

![图片](img_007.webp)

对于<strong>Edge 传输节点</strong>，在 N-VDS 配置中为每个已配置的 Edge 节点挂载这两个<em>传输区域</em>。

![图片](img_008.webp)

---

## 计算管理器（Compute Managers）

系统 (System) > 配置 (Configuration) > Fabric: 计算管理器 (Compute Managers)

向 vCenter 添加角色和服务账户，然后在 NSX 中配置计算管理器（Compute Manager）。这样可以查看 vSphere 资源（如 Distributed Switch 和 ESXi 主机）。这也是部署 Edge 传输节点的方式。

![图片](img_009.webp)

---

## 上行链路配置文件（Uplink Profiles）

系统 (System) > 配置 (Configuration) > Fabric: 配置文件 (Profiles) > 上行链路配置文件 (Uplink Profiles)

上行链路是从 NSX Edge 节点或 Hypervisor 节点到机架顶式（ToR）交换机或 NSX 逻辑交换机的链路。链路是指从 NSX Edge 节点或 Hypervisor 节点上的物理网络接口到交换机的连接。

关于上行链路配置文件需要注意的<strong>重要</strong>信息：在上行链路配置文件中设置的<em>传输 VLAN（Transport VLAN）</em>仅标记 <strong>Overlay</strong> 流量，并供<strong>隧道端点池</strong>（TEP IP 池）使用。

### 主机上行链路配置文件

对于<strong>主机</strong>上行链路配置文件，不要在上行链路配置文件中配置 MTU。它是在 vSphere Client 中的 Distributed Switch 上配置的。由于主机 TEP VLAN 配置为使用 VLAN 1610，因此将上行链路配置文件中的传输 VLAN 设置为 1610。

![图片](img_010.webp)

### Edge 传输节点上行链路配置文件

对于<strong>Edge</strong> <strong>传输节点</strong>上行链路配置文件，将隧道端点（TEP）的传输 VLAN 设置为 1611，并相应地设置 MTU。

![图片](img_011.webp)

### 绑定（Teamings）

对于这两个上行链路配置文件，我都使用了 <strong>[Default Teaming]</strong> 策略。可以配置命名绑定策略（Named Teaming Policy）来覆盖 VLAN 支持网段的默认成组策略。命名绑定策略用于将 VLAN 流量引导至特定的上行链路。

---

## IP 地址池（IP Address Pools）

网络 (Networking) > IP 管理 (IP Management) > IP 地址池 (IP Address Pools)

我创建了两个 IP 地址池，一个用于<strong>主机</strong>隧道端点（TEP），另一个用于<strong>Edge 传输节点</strong> TEP。

![图片](img_012.webp)

对于 <em><strong>主机（Hosts）</strong></em>，这些用于 <em>主机交换机（Host Switch）</em> 配置中的 <em>传输节点配置文件（Transport Node Profiles）</em>。

![图片](img_013.webp)

对于 <em><strong>Edge 传输节点（Edge Transport Nodes）</strong></em>，这些在为节点配置 <em>NSX 虚拟分布式交换机（N-VDS）</em> 信息时使用。

![图片](img_014.webp)

---

## 准备上行链路

曾几何时，对于是将 <em>分布式端口组（Distributed Port Group）</em> 的 VLAN 类型配置为 <em>VLAN</em>（即 access 端口）还是 <em>VLAN 中继（VLAN trunking）</em>（即 trunk 端口）这一设计决策，我并不知道该如何选择。后来，当我在 <em>《NSX 安装指南》</em> 的 <em>“安装 NSX Edge：NSX Edge 网络设置”</em> 章节中读到以下声明时，感到非常欣慰。正是这一句话让我的工作 <em>轻松了许多</em>；又少了一个需要纠结的设计决策！

> 请注意，VLAN 和隧道端口组配置为中继端口。这是必需的。

![图片](img_015.webp)

然而，在阅读文档的<em>先决条件</em>时，有一处表述却 <em>不合常理</em>，非常容易引起混淆。

> 准备上行链路。例如，vCenter Server 中作为中继的分布式端口组或 NSX 中的 NSX 分段。
>
> - <em>如果您计划将 NSX Edge 网络接口连接到 VMware vCenter 中的 VDS，请在 VMware vCenter 中为<strong>管理</strong></em>、TEP 和覆盖网络创建分布式中继端口组。

首先，<strong>切勿</strong>为管理网络创建 VLAN 中继分布式端口组。<strong>管理（Management）</strong>分布式端口组用于配置 Edge 传输节点的管理接口，但该处并没有指定 VLAN 的位置，这会导致 Edge 传输节点注册失败。

![图片](img_016.webp)

相反，应创建一个新的 VLAN 分布式端口组，或使用已为虚拟机管理配置的分布式端口组。例如，我配置了一个 VLAN 165 用于 vCenter 和 NSX Manager 等虚拟机的管理。

![图片](img_017.webp)

其次，读到“TEP 和覆盖网络”时，看起来似乎需要创建两个独立的分布式端口组。确实<em>需要</em>创建两个独立的分布式端口组，但为 Overlay <em>只需要</em>创建一个分布式端口组。另一个需要配置的分布式端口组是用于 Edge 传输节点上行链路的。没错，这 <em>确实</em>非常令人困惑（也很让人头疼），而且<em>是的</em>，这也曾让我狠狠踩过坑！

---

对于 <strong>Overlay（覆盖网络）</strong>，单个 VLAN 中继分布式端口组是适用的。

![图片](img_018.webp)

---

对于 <strong>Edge 传输节点上行链路</strong>，可以配置一个或两个 <em>分布式端口组</em>。如果仅使用<em>一个</em> VLAN 传输区域，则需要一个分布式端口组；如果使用<em>两个</em> VLAN 传输区域来实现冗余上行链路，则需要两个分布式端口组。对于本示例，仅配置了一个分布式端口组。

![图片](img_019.webp)

---

## 这些网络在何处使用

过去我也对此感到困惑，所以想花点时间梳理提炼一下，并通过示例进行说明。

<strong>管理（Management）</strong> 网络在配置 Edge 传输节点时使用。它位于创建 Edge 传输节点时的 <strong>配置节点设置（Configure Node Settings）</strong> 步骤中。

![图片](img_020.webp)

<strong>Overlay（覆盖网络）</strong>，也就是说用于隧道端点（TEP）的网络，是在 Edge 传输节点的“上行链路配置文件（Uplink Profile）”中配置的。

![图片](img_021.webp)

然后在创建 Edge 传输节点时的 <strong>配置 NSX（Configure NSX）</strong> 步骤中选择此上行链路配置文件。这正是为 N-VDS 交换机设置 <strong>绑定策略上行链路映射（Teaming Policy Uplink Mapping）</strong> 的地方。

![图片](img_022.webp)

最后是 <strong>Edge 传输节点上行链路</strong>。这些同样可以在创建 Edge 传输节点时的 <strong>配置 NSX（Configure NSX）</strong> 步骤中找到。这些上行链路的数量和名称均在选定的上行链路配置文件中配置。

![图片](img_023.webp)

---

## 添加 Edge 节点

好了，现在到了动真格的时候了。假设上述所有内容均已配置完毕，Edge 传输节点的创建和部署应该就能够顺利完成。

提供 <strong>名称 (Name)</strong>、<strong>主机名/FQDN (Host name/FQDN)</strong>、可选的 <strong>描述 (Description)</strong>，并选择合适的 <strong>规格大小 (Form Factor)</strong>。

![图片](img_024.webp)

根据需要提供 <strong>密码 (Passwords)</strong>，并选择是否 <strong>允许 SSH 登录 (Allow SSH Login)</strong>。对于生产环境安装，我建议保持禁用“允许 SSH 登录”。管理员随时可以在虚拟机控制台登录。

![图片](img_025.webp)

选择 <strong>计算管理器 (Compute Manager)</strong>、<strong>集群 (Cluster)</strong>、可选的 <strong>资源池 (Resource Pool)</strong>、可选的 <strong>主机 (Host)</strong> 以及 <strong>数据存储 (Datastore)</strong>。

![图片](img_026.webp)

选择合适的 <strong>管理 IP 分配方式 (Management IP Assignment)</strong> 和 <strong>类型 (Type)</strong>。提供采用 CIDR 格式表示的 <strong>管理 IP (Management IP)</strong>、<strong>默认网关 (Default Gateway)</strong>，以及与该管理 IP 地址相对应的 <strong>管理接口 (Management Interface)</strong>。

提供 <strong>搜索域名 (Search Domain Names)</strong>、<strong>DNS 服务器 (DNS Servers)</strong> 和 <strong>NTP 服务器 (NTP Servers)</strong> 列表。

![图片](img_027.webp)

选择一个 <strong>Edge 交换机名称 (Edge Switch Name)</strong> 或保留默认值。为 Overlay 流量选择一个 <strong>传输区域 (Transport Zone)</strong>，并为一个或多个 VLAN 传输区域进行选择。选择合适的 <strong>上行链路配置文件 (Uplink Profile)</strong>。选择 <strong>IP 地址类型 (TEP) (IP Address Type (TEP))</strong>、<strong>IPv4 分配方式 (TEP) (IPv4 Assignment (TEP))</strong> 和 <strong>IPv4 地址池 (IPv4 Pool)</strong>（如果使用 IP 地址池）。最后，在 <strong>组合策略上行链路映射 (Teaming Policy Uplink Mapping)</strong> 中，如果结合 vSphere 使用 Distributed Switch，请选择相应的分布式端口组 (Distributed Port Group)；或者选择相应的 NSX VLAN 网段 (Segment)。显示的上行链路数量与所选的上行链路配置文件直接对应。

一个 Edge 传输节点可以属于一个 Overlay 区域和多个 VLAN 传输区域。VLAN 传输区域提供上行链路访问权限。

N-VDS 交换机

- 一个 vNIC 专用于管理流量
- 一个 vNIC 专用于 Overlay 流量 (fp-eth0)
- 两个 vNIC 专用于外部流量 (fp-eth1, fp-eth2)

![图片](img_028.webp)

---
