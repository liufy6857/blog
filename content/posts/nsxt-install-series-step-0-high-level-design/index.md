---
title: "NSX-T 安装系列 Step 0：整体架构设计"
date: 2019-12-18T22:32:08+00:00
lastmod: 2020-03-02T17:58:34+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "架构设计", "规划", "ESXi"]
series: ["NSX-T 安装系列"]
series_order: 3
---

在任何产品部署之前，通常会记录一份架构设计，大多数企业会遵循某种框架（例如 TOGAF），以帮助组织概念、知识和理解。因此，我认为编写这个“逐步”[NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 0 步”是理想的，有助于直观展示整体设计和组件放置。

<strong>假定你：</strong>

1. 熟悉 VMware vSphere
2. 具备基本的网络概念知识
3. 理解 NSX-T 架构

-
  - 如果你对上述前两点有足够的接触，那么理解和领会这个安装系列可能会更快。
  - 对于上述第三点，NSX-T 在 v2.3（及更早版本）和 v2.4（及更高版本）中有不同的架构。本系列基于 NSX-T v2.4（及更高版本），并部署在 VMware vSphere 上。如果你是 NSX-T 新手，我鼓励你参考我的 [NSX-T 架构（改版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/) 博客文章，以进一步了解并简要接触新架构。

<em>下面的设计也可以在家庭实验室的嵌套 ESXi 环境中模拟。如果你想了解/搭建嵌套 ESXi 网络，欢迎访问我的另一篇博客</em><em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。</em>

我无意把这个“第 0 步”写成长篇教科书，而是通过几张 Visio 图和几个要点来提供视角：

<strong>组件放置：</strong>

![图片](img_001.webp)

<strong>要点：</strong>

- 多站点 – 两个站点，每个站点各有一个 vCenter Server
- 站点 A – 主站点，包含计算集群和管理集群
- 站点 B – 辅助站点，仅包含计算集群
- 管理集群运行所有管理虚拟机，即 vCenter Server、NSX-T 管理集群、EDGE 虚拟机

<strong>逻辑路由设计：</strong>

![图片](img_002.webp)

<strong>注意：</strong>上图中站点 B 的“Edge 虚拟机”和“物理路由器”仅用于示意，相关配置将在今后单独的博客“<em>NSX-T 灾难恢复</em>”中重点介绍。对于本 NSX-T 安装系列，我们将重点关注站点 A 的 Edge 虚拟机配置以及站点 B 的一些准备工作。

<strong>要点：</strong>

1. 主备路由设计，即所有南北向通信均经由主站点（站点 A）
2. 三节点 NSX-T 管理集群运行在站点 A
3. 每个站点有一个 Edge 集群，其中包含两台 Edge 虚拟机
4. 一个 T0 网关以双活模式运行
5. T0 网关连接到站点 A 的 Edge 集群
6. 一个 T1 网关
7. 每个站点一个物理路由器

<em>你可以使用任何你熟悉的基于 Linux 的虚拟设备来模拟物理路由器，我使用的是 NSX-V Edge 虚拟机来模拟</em><em>😊</em><em>——我还没考虑写一篇关于其设置的博客，因为它与 NSX-T 无关（NSX-V 是另一种产品），但如有需要我很乐意撰写，欢迎在下方留言，我会予以考虑。</em>

<em>另外，显而易见的是，如果你在嵌套 vSphere 环境中实施本系列，VMware 不会提供支持——你需要自行在必要时解决问题。</em>

我很确定，在跟读这个“逐步”[NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 时，你会经常参考本篇博客（尤其是逻辑路由设计），因此，我会把这个“第 0 步”链接到该系列的每个其他步骤中，以便快速、便捷地访问。

这就是本步骤的全部内容。如有任何疑问——欢迎在下方留言。接下来，我们将介绍第一步 [NSX-T 安装系列：第 1 步 – 部署 NSX-T Manager](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-1-deploy-nsx-t-manager/)。
