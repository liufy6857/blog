---
title: "NSX-T 安装系列 Step 2：添加计算管理器"
date: 2019-12-22T18:43:43+00:00
lastmod: 2020-03-02T17:55:46+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "vCenter", "计算管理器", "部署"]
series: ["NSX-T 安装系列"]
series_order: 5
---

在 [上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-1-deploy-nsx-t-manager/) 中，我们部署了 NSX-T Manager，并使用了一些命令进行安装后的网络配置和服务状态健康检查。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 2 步”，展示了添加计算管理器的逐步说明。

—————————————————————————————————————————————————————
但在我们继续之前，我建议你快速浏览我下面的博客，它们可能对本步骤有用：

1. 适用于 v2.4 及更高版本的 [NSX-T 架构（改版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)。
2. 系列概述：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 上一步：[第 1 步 – 部署 NSX-T Manager](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-1-deploy-nsx-t-manager/)

<em>如果你是在家庭实验室中部署，或在嵌套 vSphere 环境中进行 PoC，我也建议你快速浏览我的博客 [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。
—————————————————————————————————————————————————————</em>

<strong>让我们从这个问题开始——什么是计算管理器？</strong>
这里的计算管理器是一台 VMware vCenter Server。它托管着一个集中式应用程序，可从单一管理界面管理多台 ESXi 主机和虚拟机。

由于 vCenter 集中保存了所有信息，NSX-T Data Center 会轮询所有计算管理器以查明变更，例如主机或虚拟机的添加或移除，并相应地更新其清单。

<strong>是否有必要添加计算管理器？</strong>
不是，添加计算管理器是可选的，因为 NSX-T 也可以在没有计算管理器的情况下获取清单信息，即从独立主机和虚拟机获取。

<strong>那么问题来了，我们为什么要添加它？</strong>
除了 NSX-T 轮询计算管理器并更新其清单之外，它还带来显著优势：可以自动部署额外的 NSX-T Manager、Edge 节点，以及将 ESXi 主机上的组件配置为传输节点。

<strong>让我们开始吧……</strong>

1. 使用 admin 凭据登录 NSX-T Manager UI https://。

2. 单击 -> 系统 -> Fabric -> 计算管理器 -> 添加：

![图片](img_001.webp)

3. 指定计算管理器的名称、描述、FQDN 或 IP、凭据，然后单击“添加”按钮：

![图片](img_002.webp)

4. 你会收到一条关于指纹的警告，可以忽略，单击“添加”：

![图片](img_003.webp)

5. NSX-T Manager 会短暂显示一条消息，提示“计算管理器”已成功创建：

![图片](img_004.webp)

添加你环境中的任何其他 vCenter Server（如有必要），并确认如下图所示的“注册”和“连接状态”：

![图片](img_005.webp)

至此，成功添加计算管理器的步骤就结束了。

让我们继续本系列中的下一篇博客 [第 3 步 – 从 UI 部署其他 NSX-T Manager 节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-3-deploy-additional-nsx-t-manager-nodes-from-ui/)。
