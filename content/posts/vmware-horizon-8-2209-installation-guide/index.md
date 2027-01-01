---
title: "VMware Horizon 8 (2209) 安装指南"
date: 2022-11-13T12:15:14Z
lastmod: 2022-11-13T12:15:14Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

由于我正在为新的虚拟桌面体验做准备，而且另一方面，我在工作中已有两年没有接触过该产品，因此我认为记录并发布基于 Horizon 8 安装完整虚拟桌面基础架构（Virtual Desktop Infrastructure）的每个步骤会非常有用。每篇文章都包含解决方案概述和分步操作指南，因此它不像 VMware 官方文档那样面面俱到，而是对最重要信息和所需知识的总结。我相信写作能帮助我深入理解每个主题，同时也能为对 Horizon 感兴趣的读者提供有价值的参考信息。那么，让我们开始吧！

## <strong>Horizon 8</strong> <strong>系列：</strong>

发布新文章后，相关链接将会持续更新。

- [<strong>Horizon 概述</strong>](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池 (Instant-Clone Desktop Pool)](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池 (Instant-Clone Desktop Pool)](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署与配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Horizon 8

VMware Horizon 是一款集中式[<strong>桌面虚拟化</strong>](https://blog.yahyazahedi.com/2018/06/25/horizon-view-7-part-2-introduction-of-horizon-view/)解决方案，使企业能够在云端或本地部署虚拟化桌面服务（如远程桌面和应用程序），并将这些服务提供给员工。员工可以获得熟悉且个性化的环境，并能随时随地通过任何设备访问；另一方面，管理员则能享受到集中化控制、高效率和高安全性，因为数据均存储在数据中心内部。

在这篇[文章](https://blog.yahyazahedi.com/2018/06/25/horizon-view-7-part-2-introduction-of-horizon-view/)中，我简要介绍了虚拟桌面基础架构（VDI），讨论了虚拟桌面基础架构的优势，随后引出了 VMware Horizon。VMware Horizon 8 的最新版本引入了多项新功能，提供扩展服务、更出色的安全性、工具优化以及增强的管理员和最终用户体验。如需查看完整列表，请访问 [<strong>VMware Horizon 8 2209 发行说明</strong>](https://docs.vmware.com/en/VMware-Horizon/8-2209/rn/vmware-horizon-8-2209-release-notes/index.html)。

## 核心组件

Horizon 包含多个相互配合、密不可分的核心组件与集成产品。在开始安装之前，我们先简要了解一下这些组件：

![图片](img_001.webp)

如图所示，在最上层是 <strong>Horizon Client</strong>，它是一款可安装在各种设备和操作系统（包括 Windows、macOS、iOS、Linux、Chrome 或 Android）上的应用程序，为用户提供访问其虚拟桌面和已发布应用程序的入口。

<strong>Workspace ONE Access</strong>（前身为 VMware Identity Manager）是 <strong>Workspace ONE</strong> 解决方案的一部分，为用户提供多因素身份验证、条件访问控制以及单点登录功能。

<strong>Unified Access Gateway</strong>（前身为 Access Point）提供安全的网关，允许用户从企业防火墙外部访问其桌面和应用程序，并在内网和外网之间充当代理。

<strong>Horizon Connection Server</strong> 充当客户端连接的中介，客户端通过 Unified Access Gateway 连接到它，进而访问其虚拟桌面以及本机、虚拟或基于 RDSH 的应用程序。

<strong>Dynamic Environment Manager</strong> (DEM) 为管理员提供了一套强大的解决方案，用于配置用户特定的 Windows 桌面和应用程序设置（配置文件管理）。

<strong>桌面和应用程序资源（Desktop and Application Resources）</strong>是由 <strong>RDSH 场（RDSH Farms）</strong>（相同远程桌面会话主机的集合）或 <strong>桌面池（Desktop Pools）</strong>（虚拟机或非虚拟机的集合）提供的资源。这些资源通过 Horizon Agent 与用户端点上的 Horizon Client 进行通信，以确定向用户提供哪些应用程序和桌面。

<strong>App Volumes</strong> 应用程序容器是包含运行应用程序所需的所有组件的虚拟磁盘，无需最终用户安装即可在几秒钟内投入使用。这简化了应用程序的维护、部署和升级。

<strong>即时克隆置备（Instant-clone provisioning）</strong>是一种用于克隆桌面和 RDSH 服务器的技术。它允许管理员快速创建共享虚拟磁盘的虚拟机，从而节省存储空间并简化操作系统更新管理。

<strong>vCenter Server 和 vSphere 主机</strong>是用于构建和管理虚拟基础设施的知名解决方案。

除了我已经介绍的组件之外，还有更多组件，但这些是 Horizon 的主要组件，我将尝试结合不同的场景涵盖 Horizon 8 的更多组件和方面。现在该通过安装第一个组件“Horizon Connection Server”来搭建环境了。

如果您觉得这篇文章值得分享，请分享它。如果您有任何问题，请随时通过 LinkedIn、电子邮件或在此发表评论与我联系。
