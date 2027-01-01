---
title: "在 VMware Cloud on AWS 上为 Horizon 部署 AVI 负载均衡器"
date: 2019-12-01T15:15:33
lastmod: 2020-01-09T07:15:11
categories:
  - "virtual-desktop"
tags: ["Horizon", "Avi", "AWS", "负载均衡", "网络"]
---

## 概述

在上一篇文章中，我介绍了可为 VMware Horizon 部署实现的 [AVI Load Balancer 架构](https://www.sharingforbetter.net/avi-networks-and-vmware-horizon/)。在本文中，我将逐步指导您如何为 AWS 上 VMware Cloud (VMC) 中的 Horizon 部署 AVI 负载均衡器。

基本上，我将在本文中涵盖“单一 L4 虚拟服务”和“(n+1) VIP”两种架构部署。

## 规划

- AVI Controller：172.16.103.10（独立部署）
- Service Engine：172.16.103.11，172.16.103.12
- Unified Access Gateway (UAG) 前方的虚拟服务 (VIP)
  - 单一 L4 VIP 部署：172.16.104.11
  - (n+1) VIP 部署：172.16.104.12
- Connection Server (CS) 前方的虚拟服务 (VIP)：172.16.104.10
- UAG IP：172.16.102.21，172.16.102.22（DMZ 网络）
- Connection Server IP：172.16.101.9，172.16.101.10
- 用于外部访问的公网 IP

## A. “单一 L4 VIP”的部署布局

![图片](img_001.webp)

## 部署 AVI Networks Controller 和 Service Engine

有关 AVI Networks Controller 和 Service Engine 的部署，请遵循 AVI Networks 提供的官方[指南](https://avinetworks.com/docs/18.2/installing-avi-vantage-for-vmware-vcenter/)。在继续以下步骤之前，必须完成 AVI Controller 和 Service Engine 的部署。

## 创建 Cloud

在本节中，我们将为 VMC 上的 Horizon 部署创建一个“Cloud”。AVI Networks 中的“Cloud”是指您将要配置负载均衡器的基础设施类型，即本地部署的 VMware vCenter/vSphere、AWS、Azure 等。对于 VMware Cloud on AWS 部署，我们需要选择 [No Orchestrator] 云选项。

1. 登录 AVI Networks 管理控制台。

![图片](img_002.webp)

2. 从左上角菜单中，选择 [Infrastructure] > [Cloud] > [Create]

![图片](img_003.webp)

3. 任意命名，并为 VMware Cloud (VMC) on AWS 部署选择 [No Orchestrator]。

![图片](img_004.webp)

4. 保持默认设置并选择 [Save]。

![图片](img_005.webp)

5. 现在，您已创建了名为“VMC”的 Cloud，如下所示。

![图片](img_006.webp)

## 创建 IP Group

6. 从左上角菜单中，选择 [Templates] > [Groups] > [Create IP Group]。

![图片](img_007.webp)

![图片](img_008.webp)

7. 这是用于 UAG 的 IP 组，因此请输入环境中存在的所有 UAG 的 IP 地址 > [Save]。

![图片](img_009.webp)

8. 同时也为 Horizon Connection Server 创建一个 IP 组。创建组后，您将看到如下 IP 组列表。

![图片](img_010.webp)

## 创建 Pool

在本节中，我们将创建两个池。一个用于 Connection Server 负载均衡器，另一个用于 UAG 负载均衡器。

9. 从左上角菜单中，选择 [Applications] > [Pools] > [Create Pool]。

![图片](img_011.webp)

![图片](img_012.webp)

10. 选择您在第 5 步中创建的 Cloud。

![图片](img_013.webp)

- 用于 Connection Server 负载均衡器的池。

11. 输入池的参数。

![图片](img_014.webp)

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

![图片](img_018.webp)

11. 如下所示，确认第一个池已出现在列表中。

![图片](img_019.webp)

- 用于 UAG 负载均衡器的池。

12. 接下来，我们将为 UAG 前方的 VS 创建一个池。输入如下所示参数并 [Save]。

![图片](img_020.webp)

创建运行状况监控器（可选）

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

![图片](img_026.webp)

14. 确认第二个池已创建并存在于 [Pools] 列表中。

![图片](img_027.webp)

## 创建虚拟服务

在本节中，我们将创建两个虚拟服务。一个用于对 Connection Server 流量进行负载均衡，另一个用于对 Unified Access Gateway 流量进行负载均衡。

15. 从左上角菜单中，选择 [Applications] > [Virtual Services] > [Create Virtual Service]。

![图片](img_028.webp)

- 用于对 Connection Server 流量进行负载均衡的虚拟服务

16. 输入虚拟服务的参数并 [Save]。

![图片](img_029.webp)

![图片](img_030.webp)

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

- 用于对 UAG 流量进行负载均衡的虚拟服务

17. 输入虚拟服务的参数并 [Save]。

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

![图片](img_037.webp)

18. 如下所示，确认虚拟服务已成功创建并存在于列表中。

![图片](img_038.webp)

19. 转到仪表板并单击 [Expand] 超链接以确认各组件的运行状况。如果有任何组件处于错误状态，可能配置存在问题。

![图片](img_039.webp)

20. 在此阶段，如果您的配置正确，您应该能够使用负载均衡器 VIP 地址访问 Horizon 环境，如下所示。

- 通过 CS 前方的负载均衡器 (VS) IP 访问 Horizon

![图片](img_040.webp)

- 通过 UAG 前方的负载均衡器 (VS) IP 访问 Horizon

![图片](img_041.webp)

## 在 VMware Cloud 中配置 NAT 规则

21. 登录 VMware Cloud (VMC) on AWS 控制台 > [Networking & Security] > [NAT] > [Add RULES]。

在这里，您将为用于外部访问的公网 IP 配置 NAT，将其映射到位于 UAG 前方的负载均衡器 IP。出于测试目的，我允许所有流向 UAG 的流量，但在生产环境中，您可以只允许 Horizon 所需的[端口](https://techzone.vmware.com/resource/network-ports-vmware-horizon-7#section3)。

![图片](img_042.webp)

## 配置 Unified Access Gateway

22. 登录 Unified Access Gateway 管理控制台并按如下方式配置。

- Connection Server URL = 位于 CS 前方的负载均衡器 IP
- PCoIP External URL = 用于外部访问的公网 IP
- Blast External URL = 使用公网 IP 注册的公有 DNS 记录
- Tunnel Proxy URL = 使用公网 IP 注册的公有 DNS 记录

![图片](img_043.webp)

必须在 Horizon 环境中存在的所有 UAG 上执行此配置。

## 验证

23. 通过 Horizon Client 应用或 Web 浏览器访问外部 URL，确认您能够启动 Horizon 桌面或应用。

![图片](img_044.webp)

![图片](img_045.webp)

24. 您可以从 AVI Networks 管理控制台确认用户访问详情。转到 [Virtual Services] > 选择您要查看详情的相应 [Virtual Service] > [Logs]。

![图片](img_046.webp)

25. 要查看虚拟服务分析，请转到 [Virtual Services] > 选择您要查看详情的相应 [Virtual Service] > [Analytics]。

![图片](img_047.webp)

26. 要查看虚拟服务运行状况，请转到 [Virtual Services] > 选择您要查看详情的相应 [Virtual Service] > [Healths]。

![图片](img_048.webp)

## B. “(n+1) VIP”的部署布局

![图片](img_049.webp)

## 创建 Pool

27. 为 (n+1) VIP 创建一个池。

- Load Balance= Least Connections
- Persistence=System-Persistence-Http-Cookie

![图片](img_050.webp)

![图片](img_051.webp)

## 创建虚拟服务

28. 创建一个 L7 虚拟服务。

- Application Profile = System-Secure-HTTP
- TCP/UDP Profile = System-TCP- Proxy
- Service Port = 443

![图片](img_052.webp)

![图片](img_053.webp)

![图片](img_054.webp)

29. 在 AVI Controller 上禁用“response_with_100_continue”。

通过 SSH 登录 Avi Controller > 进入 shell 并按以下步骤操作：

![图片](img_055.webp)

![图片](img_056.webp)

![图片](img_057.webp)

## 在 VMware Cloud 中配置 NAT 规则

29. 在 (n+1) VIP 部署中，由于 VS 以及每个 UAG 都持有公网 IP，因此我们需要配置三条 NAT 规则。

![图片](img_058.webp)

## 配置 Unified Access Gateway

30. 每个 UAG 需要单独配置。将 Connection Server URL 指向位于 Connection Server 前方的 VS（所有 UAG 相同）。对于外部访问（PCoIP 和 Blast），输入在第 29 步中 NAT 到 UAG 私有 IP 的公网 IP。外部访问 IP/URL 对每个 UAG 都是唯一的。

- UAG-1

![图片](img_059.webp)

- UAG2

![图片](img_060.webp)

## 验证

31. 通过 Horizon Client 应用或 Web 浏览器访问 Horizon 外部 URL，确认您能够启动 Horizon 桌面或应用。

![图片](img_061.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/?page_id=825)
