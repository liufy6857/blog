---
title: "NSX-T 安装系列 Step 4：配置 NSX-T 管理集群虚拟 IP"
date: 2019-12-24T00:23:10+00:00
lastmod: 2020-03-02T17:54:13+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "NSX Manager", "VIP", "高可用", "集群"]
series: ["NSX-T 安装系列"]
series_order: 7
---

在[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-3-deploy-additional-nsx-t-manager-nodes-from-ui/)中，我们部署了额外的 NSX-T Manager，并组建了 Management Cluster（管理集群）。本文是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)的"第 4 步"，逐步介绍如何配置"NSX-T Management Cluster Virtual IP"（VIP）、其工作原理以及故障处理方式。

—————————————————————————————————————————————————————
但在继续之前，我建议您快速浏览我下方的其他博客，它们可能对本步骤有用：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前一步骤：[第 3 步 – 从 UI 部署额外的 NSX-T Manager](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-3-deploy-additional-nsx-t-manager-nodes-from-ui/)

<em>如果您是在家庭实验室中部署，或在嵌套的 vSphere 环境中执行 PoC，我还建议您快速浏览我的博客</em>[<em>家庭实验室搭建 – 面向 NSX-T 的嵌套 ESXi 主机网络</em>](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

我在博客 [NSX-T 管理集群部署：第 2 部分](https://shuttletitan.com/nsx-t/nsx-t-management-cluster-deployment-part-2/)中介绍了 NSX-T Manager 的三种部署选项及其使用场景，现在我们重点配置内部"Virtual IP"，为 NSX-T Manager 节点提供容错和高可用性。

<strong>让我们从这个问题开始 – VIP 是如何工作的？</strong>当我们配置 NSX-T Management Cluster 使用内部 VIP 选项时，NSX-T Manager 节点将成为 HTTPS 组的一部分，用于处理所有 API 和 UI 请求。管理集群中的一个节点会接管所设置的 VIP，所有来自客户端的请求都会被定向到该节点，即 leader 节点。

<strong>故障处理：</strong>如果拥有 VIP 的 leader 节点宕机，将选举出一个新的 leader，它会发送 GARP 请求以接管 VIP。随后，新的 leader 节点将接收用户的所有新 API 和 UI 请求。

<strong>注意：</strong>

- VIP 故障转移到新的 leader 节点可能需要几分钟才能生效。
- 用户必须重新进行身份验证，以便 API 请求被定向到新的 leader 节点。
- VIP 不充当负载均衡器。

<strong>那么，让我们开始吧……</strong>

1. 点击 System -> Overview -> Edit（位于 Virtual IP 旁边）：

![图片](img_001.webp)

2. 根据需要指定 IP 地址，然后点击"Save"：

![图片](img_002.webp)

3. NSX-T Manager 需要一些时间来设置 VIP，并会显示如下截图所示的消息：

![图片](img_003.webp)

4. 点击"Refresh"按钮刷新 NSX-T UI：

![图片](img_004.webp)

您可能也有兴趣确定 NSX-T Management Cluster 虚拟 IP 的 leader 节点，即在某一时刻拥有 VIP 的节点。如果是这样，请按照[此处](https://shuttletitan.com/nsx-t/quick-tip-how-to-identify-the-nsx-t-management-cluster-virtual-ip-leader-node/)的"快速提示"博客操作。

至此，配置 NSX-T Management Cluster 虚拟 IP 的这一步骤顺利完成。

让我们继续本系列的下一篇博客[第 5 步 – 创建 IP 池。](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)
