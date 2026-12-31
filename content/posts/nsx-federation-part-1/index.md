---
title: "VMware NSX Federation —— 第 1 部分"
date: 2022-11-30T14:27:00
lastmod: 2022-12-08T16:40:16
categories:
  - "network"
tags: ["NSX", "Federation", "多站点", "网络"]
series: ["VMware NSX Federation"]
series_order: 1
params:
aliases:
  - "/posts/VMwareNSXFederation——第1部分/"
---
**背景**——今天我们来讨论 NSX Federation（第 1 部分）。由于 Federation 是个篇幅很长的话题，我决定把它写成一个系列的多篇博客。

我们将从最基础的内容开始，最终会讨论不同的设计方法，以及我最近经历过的一个用例。

- **什么是** NSX Federation？
- **何时以及为什么**要使用 NSX Federation？
- 设计/部署 NSX Federation 之前需要牢记的**关键决策点**。
- Global 对象与 Local 对象。

### **什么是** NSX Federation？

Federation 实际上就是 VMware NSX 的一项功能，它**通过单一的 UI/API 平面，在多个物理站点/数据中心之间提供一致的网络和安全策略**。

正如我们所知，在任何生产环境中，我们通常都会因为不同的原因需要多个站点，例如：

- 应用的高可用性
- 更好的应用响应时间
- 高性价比的托管方案
- 在合并或收购期间提供配置

借助 Federation，我们可以通过跨多个物理站点延伸的网络组件（如 Tier-0、Tier-1、Segment）来实现上述用例，并且可以用单一的 UI/API 来管理它们。

### **何时以及为什么**要使用 NSX Federation？

因此，根据上面的定义，我们知道如果需要在多站点之间获得一致的网络与安全服务，就可以利用 NSX Federation。

以下几点进一步说明了何时以及为何使用它：

- **运维简单性**：用单一的 UI/API 管理多个站点
- **策略一致性**：借助 Federation，网络和安全策略可以在所有站点保持一致。
- **简化灾难恢复**：由于我们的 Segment 延伸到多个位置，且安全策略保持一致，因此只需最少的配置即可实现从一个站点到另一个站点的故障切换。

### 设计或部署 NSX Federation 之前需要牢记的**关键决策点**。

- **NSX 许可证要求**：Federation 功能仅随 NSX **Enterprise Plus 许可证**提供，任何更低级别的许可证都不支持。

- **最大位置数量**：从 NSX 3.2 开始，Federation 最多支持**八个站点**。不过，任何延伸网关（Tier-0 或 Tier-1）的最大 **Span 最多只能覆盖四个站点**。

- **最大延迟/往返时间**：从 NSX-T 3.2.1 开始，GM-Active/GM-Standby、GM/LM 以及 LM/LM 之间的最大延迟（RTT）从 150 毫秒提升到 **500 毫秒**，但跨位置的 **Edge Node 到 Edge Node** 之间的最大延迟仍为 **150 毫秒**。

- **支持的功能**：下图展示了 Federation 支持的所有功能列表。

![](img_001.webp)

- **限制**：以下是选择 NSX Federation 时应考虑的一些限制。**不过，这些功能可以在本地通过本地站点配置来使用。**

![](img_002.webp)

**Global 对象**——由 GM 创建，延伸到所有站点或特定的 LM；如果我们指定了 LM 列表，则会从 GM 将配置推送到这些 LM（将在后续博客中实际介绍）。

1. NSX 管理员通过访问 VIP URL 将配置发送到 Active GM，可以通过 UI 或 API。
2. GM 在本地存储配置，并将其复制到 Standby GM。
3. Active GM 将配置发送到相关的 LM。

![](img_003.webp)

**Local 对象**——由 LM 创建，在本地延伸到特定站点/位置。

![](img_004.webp)

## **延伸网关的经验法则：**

1. 延伸 Tier-0 的 Span 应大于或等于与之连接的 Tier-1 的 Span。
2. Segment 没有自己的 Span，而是继承其所连接网关的 Span。

![](img_005.webp)

今天的博客就到这里。内容主要是理论，但我想把关于 Federation 这些基础却非常重要的信息传递给大家，从本系列的下一篇博客开始，我们将专注于实践部分。

附：欢迎提出任何改进意见或建议。
