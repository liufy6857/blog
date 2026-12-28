---
title: "NSX Projects —— 第 1 部分 —— 简介"
date: 2024-10-25T22:13:43
lastmod: 2025-01-08T16:54:46
categories:
  - "network"
tags: ["NSX", "多租户", "网络", "VMware"]
params:
aliases:
  - "/posts/NSXProjects——第1部分——简介/"
---
从 4.x 版本开始，NSX 引入了 Projects 概念，这是 NSX 中真正意义上的多租户功能。

在此之前，我们通常通过 VRF-lite，或为每个租户单独部署一组 Tier-1 和 Tier-0 路由器来实现多租户；而且这也仅限于路由层面，并不是真正的多租户解决方案，因为安全对象仍然在所有租户之间共享。

借助 NSX Project 功能，我们可以在单个 NSX 部署中跨租户隔离安全对象和网络对象。

在本系列博客中，我们将详细讨论并实现 Projects，不过本篇博客会比较简短，主要侧重于理论部分，这是理解多租户概念所必需的。

### **Project 功能在各 NSX 版本中的可用性**：

- **3.2.x 或更早版本** > 不可用。
- **4.0.1.1** > 仅可通过 API 使用；在 NSX UI 中，企业管理员看到的配置为只读值，只能通过 API 调用进行编辑。
- **4.1 或更高版本** > 同时支持 GUI 和 API。<mark>**注意**：目前 NSX Federation 环境不支持多租户。</mark>

![](img_001.webp)

**<u>要点</u>**

- Project 配置位于 /orgs/default/projects/infra 下
- Tier-0 和 Edge Cluster 仅属于 Infra/default 空间。
- Tier-0 和 Edge Cluster 可由组织下的项目使用。
- 项目仅包含 Tier-1 以及项目专属的安全对象。
- 在项目下创建的对象仅属于特定项目租户，并且会在 default 空间或其他项目空间中显示。

下图显示了管理员的默认视图，**概览** 页面展示了 default 空间中对象的概要信息。

Default 空间可以查看所有项目及其专属对象，但项目无法查看 default 空间中的对象。

![](img_002.webp)

创建任意项目后，它会显示在项目下拉菜单中。

![](img_003.webp)

点击特定项目（本例中为 Dev-Project）后，我们会进入项目菜单，此时看不到任何 default 空间对象，只能看到项目专属对象。

![](img_004.webp)

### **NSX VPC**

- 虚拟私有云（Virtual Private Cloud）概念从 4.1 版本开始引入。
- 在项目内增加了一层额外的多租户能力。
- 只能在项目下创建，不能在 default 空间中创建。
- 通过 API 配置的路径类似：**/orgs/default/projects/<project-id>/vpcs/<vpc-id>**

![](img_005.webp)

到目前为止，我们讨论了 NSX 中多租户 / 项目概念的层级结构，内容主要偏理论……我们将在后续博客中继续深入并实现这个实验环境。敬请期待！！
