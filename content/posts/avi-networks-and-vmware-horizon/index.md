---
title: "用于 VMware Horizon 的 AVI Networks 负载均衡器"
date: 2019-11-15T06:19:27
lastmod: 2020-01-09T07:14:23
categories:
  - "virtual-desktop"
tags: ["Horizon", "Avi", "负载均衡", "网络"]
---

## 简介

AVI Networks 是一个基于控制器的软件定义负载均衡和应用服务平台，也被称为下一代负载均衡器。它为任意环境（多云、公有云、私有云，甚至容器化环境）中的所有应用服务提供统一的集中控制点。

![图片](img_001.webp)

AVI Networks 具备多种能力，例如本地和全局负载均衡以及 Web 应用防火墙 (WAF)。AVI 负载均衡器是其中的一项功能，可部署在 VMware Unified Access Gateway (UAG)、Horizon Connection Server (CS) 以及 App Volumes Manager (AVM) 等 EUC 组件之前。根据 Horizon 7.11 [发行说明](https://docs.vmware.com/en/VMware-Horizon-7/7.11/rn/horizon-711-view-release-notes.html)，AVI 负载均衡器现已正式支持 Horizon 部署。版本要求为 [AVI Vantage 18.2.7](https://avinetworks.com/docs/18.2/release-notes/) 或更高版本。

本文将指导您如何将 AVI 负载均衡器与 VMware Horizon 部署集成。

## 用于 Unified Access Gateway (UAG) 负载均衡的 AVI

Horizon UAG 负载均衡可以实现三种不同的部署架构。

1. 单个 VIP 配两个虚拟服务

在该部署架构中，将有一个 VIP 配两个虚拟服务（L7 和 L4）面向多台 UAG，用于处理主协议和备用协议。这两种协议将通过源 IP 亲和性路由到同一台 UAG，而 SSL 协议则在 AVI 负载均衡器处终止。

![图片](img_002.webp)

2. 单个 L4 虚拟服务

在该架构中，将有一个 VIP 仅包含 L4 虚拟服务器，面向多台 UAG。负载均衡在 L4 协议层进行。两种 Horizon 协议通过同一台 UAG 路由，同时 SSL 协议也在 UAG 中终止。

![图片](img_003.webp)

3. (n+1) 个 VIP

在该架构中，每台 UAG 和 AVI 负载均衡器都将拥有独立的 VIP。主 Horizon 协议在 AVI 负载均衡器上进行负载均衡。AVI 负载均衡器随后将主协议引导到特定的 UAG。而来自外部用户的备用协议将直接到达 UAG，绕过 AVI 负载均衡器。UAG 随后将备用协议转发到相应的 Horizon 桌面或 RDS 主机。

![图片](img_004.webp)

## 用于 Horizon Connection Server 负载均衡的 AVI

1. 通过 UAG 的外部访问

来自外部用户经互联网传入的 Horizon 流量首先通过负载均衡器到达 UAG。主协议流量随后被发送到 Connection Server。身份验证通过后，备用协议流量将直接发送到虚拟桌面或 RDS 主机。

![图片](img_005.webp)

2. 无 UAG 的内部访问

如下图所示，AVI 负载均衡器可部署在 Connection Server 之前，以便内部用户访问。对于内部用户访问，主协议将在 Connection Server 之间进行负载均衡，而备用协议则直接路由到虚拟桌面或 RDS 主机。面向 Connection Server 的同一负载均衡器可同时用于外部和内部用户访问。此外，也可以根据需求为内部用户访问部署专用的负载均衡器。

![图片](img_006.webp)

[返回顶部](https://www.sharingforbetter.net/?page_id=784)
