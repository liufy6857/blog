---
title: "NSX-T 安装系列 Step 3：通过 UI 部署额外的 NSX-T Manager 节点"
date: 2019-12-22T20:16:43+00:00
lastmod: 2020-03-02T17:55:32+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "NSX Manager", "高可用", "集群"]
series: ["NSX-T 安装系列"]
series_order: 6
---

在 [上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/) 中，我们讨论了什么是计算管理器、它的优势以及将其添加到 NSX-T Manager 的步骤。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 3 步”，展示了从 UI 部署其他 NSX-T Manager 以组成集群的逐步说明。

—————————————————————————————————————————————————————
但在我们继续之前，我建议你快速浏览我下面的博客，它们可能对本步骤有用：

1. 适用于 v2.4 及更高版本的 [NSX-T 架构（改版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)
2. 系列概述：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 上一步：[第 2 步 – 添加计算管理器](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)
4. [NSX-T 管理集群部署](https://shuttletitan.com/nsx-t/nsx-t-management-cluster-deployment-part-1/)

<em>如果你是在家庭实验室中部署，或在嵌套 vSphere 环境中进行 PoC，我也建议你快速浏览我的博客 [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。
—————————————————————————————————————————————————————</em>

如果你有兴趣进一步了解 NSX-T Manager 的部署选项及其使用场景，请参阅我的博客 [NSX-T 管理集群部署：第 2 部分。](https://shuttletitan.com/nsx-t/nsx-t-management-cluster-deployment-part-2/)

<strong>让我们开始吧……</strong>

1. 单击“系统” -> “概览” -> “添加节点”：

![图片](img_001.webp)

2. 从下拉菜单中选择计算管理器，启用 SSH（如有需要），输入 cli 和 root 密码、DNS、NTP，并选择规格：

<strong><em>注意：</em></strong><em>选择与 [第 1 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-1-deploy-nsx-t-manager/) 中首次部署 NSX-T Manager 时相同的规格。</em>

![图片](img_002.webp)

3. 指定名称、vSphere 集群、数据存储和网络详细信息：

![图片](img_003.webp)

现在可以在同一屏幕上监控状态，下方截图显示<em>部署正在进行中</em>：

![图片](img_004.webp)

你也可以从 vCenter 的“近期任务”中监控部署：

![图片](img_005.webp)

其余进度可以从 NSX-T Manager 的“概览”页面监控——以下截图展示了逐步的渐进变化：

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

成功部署后，“管理集群”将显示为 <em>Stable</em>，“集群连接性”显示为 <em>Up</em>，“存储库状态”显示为 <em>Sync Complete</em>，如下图所示：

![图片](img_009.webp)

<strong>注意：</strong>VMware 仅支持三节点的 NSX-T Manager 集群，重复上述步骤以添加第三个节点。

至此，部署其他 NSX-T Manager 节点的步骤就成功结束了。

让我们继续本系列中的下一篇博客 [第 4 步 – 配置 NSX-T 管理集群虚拟 IP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-4-configure-nsx-t-management-cluster-virtual-ip/)。
