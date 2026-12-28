---
title: "NSX 中的 DHCP 服务使用"
date: 2025-01-04T15:43:39
lastmod: 2025-01-08T16:53:30
categories:
  - "network"
tags: ["NSX", "DHCP", "网络", "VMware"]
params:
aliases:
  - "/posts/NSX中的DHCP服务使用/"
---
欢迎阅读，今天我们将讨论 VMware NSX 中的 DHCP 及其配置。

DHCP 是 NSX 中可用的重要功能之一，可用于为你的主机动态分配 IP 地址。NSX 支持在<u>下行链路接口和服务接口</u>上配置 Segment DHCP 服务器。你可以为网段配置 Segment DHCPv4 服务器、Segment DHCPv6 服务器，或两者同时配置。在我们在 NSX 中使用 DHCP 服务之前，先来谈谈需要处理的先决条件。

**先决条件：**

- 已配置好 NSX 基础环境，这显而易见。
- 已部署 Edge 节点和 Edge 集群。
- 已在网络配置文件中配置 DHCP 配置文件。**网络 > 网络配置文件 > DHCP > 添加 DHCP 配置文件**

![](img_001.webp)

NSX 有**两种类型的 DHCP 配置文件**可供选择。

- **DHCP 服务器配置文件（DHCP Server Profile）**——当 DHCP 服务器属于 NSX 内部时使用此配置文件，例如我们将 NSX 网关 <u>Tier-0 / Tier-1</u> 或 NSX 网段配置为 DHCP 服务器。
- **DHCP 中继配置文件（DHCP Relay Profile）**——用于将 DHCP 流量中继到远程 DHCP 服务器。远程或外部 DHCP 服务器可以位于任意子网、SDDC 之外，或位于物理网络中。

在为网段配置 DHCP 时，需要选择三种 **DHCP 配置类型**，参考所附截图。

![](img_002.webp)

- **Segment DHCP Server（网段 DHCP 服务器）**——网络中的该特定网段将仅作为专用 DHCP 服务器，确保 IP 地址的高效分配，并始终维持连接到该网段的所有设备的正确配置。
- **Gateway DHCP Server（网关 DHCP 服务器）**——该网段只需配置一个地址范围，而网关 Tier-0 / Tier-1 将充当 DHCP 服务器。
- **DHCP Relay（DHCP 中继）**——不需要配置网段范围，因为 DHCP 服务器位于远程或外部；只需提供 DHCP 配置文件即可。

在本文中，我们将逐一配置基于网段的 DHCP 服务器以及基于网关的 DHCP 服务器。让我们从创建 DHCP 配置文件开始。

![](img_003.webp)

![](img_004.webp)

**下一步**——既然 DHCP 配置文件已完成，接下来我们通过编辑一个预先配置的网段来配置 Segment DHCP 服务器，我这里选择了下面名为 App-Segment 的网段。

![](img_005.webp)

![](img_006.webp)

![](img_007.webp)

添加 DHCP 配置时，必须填写子网地址，地址范围则为可选项，且该范围必须始终属于所配置的子网。

这里，我仅作为示例配置了子网 172.16.20.0/24 以及范围 172.16.20.50-172.16.20.60。因此，理想情况下，如果我现在将一台 VM 连接到该网段，VM 应该会自动仅从此范围获取 IP 地址，让我们来验证这一点。

![](img_008.webp)

![](img_009.webp)

**注意**：配置 Segment DHCP 服务器时，Edge 集群是必需的，否则会出现下面的错误。

![](img_010.webp)

接下来配置 Gateway DHCP 服务器。

![](img_011.webp)

![](img_012.webp)

![](img_013.webp)

![](img_014.webp)

![](img_009.webp)

**需要注意的重要一点**：一旦启用 DHCP，建议不要更改 DHCP 服务器配置文件中 DHCP 服务器的 IP 地址，也不要更改提供 DHCP 服务的 Edge 集群，否则可能导致分配给 DHCP 客户端的现有 DHCP 租约丢失。

这就是今天的博客内容，我们将在后续博客中讨论一些新话题，敬请期待……！！
