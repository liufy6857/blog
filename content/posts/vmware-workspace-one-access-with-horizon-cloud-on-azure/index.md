---
title: "Azure 上 Horizon Cloud 与 VMware Workspace ONE Access 的集成"
date: 2020-07-18T17:07:49
lastmod: 2020-07-18T17:50:25
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Microsoft Azure", "Workspace ONE Access", "单点登录"]
---

## 概述

VMware Workspace ONE Access（WS1 Access），前身为 VMware Identity Manager（vIDM），为 Microsoft Azure 上的 Horizon Cloud Service（HCS on Azure）提供单点登录（SSO）和第三方身份提供商（iDP）集成能力。

将 WS1 Access 与 HCS on Azure 结合使用的另一个原因是，即使环境中存在多个 POD，也允许用户通过单个 FQDN 访问桌面/应用资源。

截至撰写本博客文章之日，HCS on Azure 尚不具备 Horizon 7 Enterprise 中那样的 CPA（Cloud POD Architecture）功能。单个 HCS on Azure POD（单个 Azure 订阅）存在 2000 台虚拟机的限制。对于需要超过 2000 个桌面/会话的大型组织，可以选择部署多个 POD 以进行扩展。每个 HCS on Azure POD 都有其自己独立的/唯一的 FQDN，供用户访问桌面/应用资源。

对于拥有多个 POD 的管理员来说，让组织中的所有用户通过单个 FQDN 访问 HCS on Azure 桌面/应用始终是一个挑战。WS1 Access 在此方面大有帮助，它提供了访问多个 POD 的单个 FQDN 能力。将 WS1 Access 置于 HCS on Azure POD 前端后，用户访问便可汇总为一个 FQDN。最终用户将能够使用 WS1 Access FQDN（下图中为 “https://corp.vmwareidenity.com”）访问 HCS 桌面/应用。首先，用户会通过 WS1 Access 进行身份验证，然后被重定向到与用户正在访问的桌面/应用关联的相应 POD（FQDN）。

[注意：Universal Brokering 功能自 3.1 版本起在 HCS on Azure 中可用]。

![图片](img_001.webp)

让我们来看看使用 HCS on Azure 和 WS1 Access 可以实现什么样的架构。根据用例和需求，架构设计可能有所不同，但基本上我们可以考虑以下 3 种架构选项。

<strong>选项 #1：每个 POD 使用独立的 vIDM 连接器</strong>

在此选项中，每个 POD 都将拥有一个专用的 vIDM 连接器。用户将使用专用连接器进行身份验证。如果连接器发生故障，整个 POD 都会受到影响。此选项适用于概念验证，但不太适合生产环境。

![图片](img_002.webp)

<strong>选项 #2：每个 POD 使用独立的 vIDM 连接器 + POD 之间的 Azure vNET 对等互连</strong>

在此选项中，每个 POD 都将拥有一个专用的 vIDM 连接器，并且每个连接器都可以通过 vNET 对等互连访问不同 POD 中的 SmartNode。如果 POD#1 中的连接器因某种原因发生故障，与 POD#1 关联的用户仍可通过 POD#2 中的连接器进行身份验证，反之亦然。此架构无需在选项 #1 中添加任何额外组件即可实现 HA 能力。只需在 POD 之间添加 Azure vNET 对等互连即可。

![图片](img_003.webp)

<strong>选项 #3：将 vIDM 连接器部署在 HUB vNET 中</strong>

与选项 #1 和 #2 不同，在此选项中，vIDM 连接器将托管在 HUB vNET 中。所有 HCS on Azure POD（SPOKE）都将通过 Azure vNET 对等互连连接到 HUB vNET。用户将通过 WS1 管理控制台中配置 “Virtual App Collection” 时与 POD 关联的连接器进行身份验证。

在此架构中，不一定需要为每个 POD 部署连接器。单个连接器可用于多个 HCS on Azure POD，但出于 HA 目的至少需要 2 个连接器。连接器的数量取决于总会话数，而不是 POD 的数量。有关 vIDM 连接器规模的信息，请参阅 [doc.vmware.com](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/19.03/vidm_windows_install.pdf)。此架构简化了集成、扩展和管理，并降低了 vIDM 连接器虚拟机的 Azure 成本。

![图片](img_004.webp)

[返回顶部](https://www.sharingforbetter.net/vmware-workspace-one-access-with-horizon-cloud-on-azure/)
