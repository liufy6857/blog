---
title: "vSAN 监控与故障排除工具 – 第 1 部分"
date: 2024-04-28T16:40:55Z
lastmod: 2024-04-28T16:40:55Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "监控", "排错"]
---

这是 VMware vSAN 指南系列博文的一部分。你可以使用以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在 vSAN 学习指南的前面部分中，我主要讨论了配置、设置、功能特性以及运行和保持 vSAN 集群处于最新状态的过程。到目前为止，一切运行良好！但是，出现问题时该怎么办？vSAN 提供了哪些用于故障排除和监控的工具？在本文及后续博文中，我将致力于解答这些疑问。

有多种工具可用于实现此目的，熟悉这些工具对于加快故障排除至关重要。在本文及后续博文中，我将探讨以下目标：

- <strong>vSAN Skyline Health</strong>
- vSAN 集群级监控
- vSAN 主机监控
- vSAN 虚拟机监控

让我们从 Skyline Health 开始。

### vSAN Skyline Health

[在上一篇博文中](https://blog.yahyazahedi.com/2024/04/22/updating-the-vsan-cluster/)，我多次提到了 <strong>Skyline Health</strong>，你可能已经注意到更新前后 Skyline Health 界面（GUI）的变化。在本文中，我想深入探讨并进一步剖析此功能。

![图片](img_001.webp)

<strong>Skyline Health</strong> 是一项自助诊断功能，旨在检测和解决 vSphere 及 vSAN 环境中的问题。需要注意的是，虽然它通常与 vSAN 关联在一起，但它同样适用于 vSphere。因此，它并不是 vSAN 独有的；你也可以在 vSphere 中使用它。

![图片](img_002.webp)

今天，我想重点介绍面向 vSAN 的 Skyline Health。你可以导航至 vSAN 集群，选择 <strong>Monitor</strong>（监控）选项卡，然后在 vSAN 部分下选择 <strong>Skyline Health</strong>。在这里，你会在 Overview（概览）部分看到两个卡片：基于近期运行状况检查结果的 <strong>Cluster Health Score</strong>（集群运行状况评分），以及显示过去 24 小时内运行状况评分趋势的 <strong>Health Score Trend</strong>（运行状况评分趋势）。该趋势支持自定义，允许你指定特定的时间范围。

![图片](img_003.webp)

在 <strong>health findings</strong>（运行状况检查结果）下，有四个类别：<strong>Unhealthy</strong>（不正常）、<strong>Healthy</strong>（正常）、<strong>Info</strong>（信息）和 <strong>Silenced</strong>（已静音），你可以利用它们来诊断问题、排除故障并进行修复。让我们从第一类检查结果开始：

Unhealthy（不正常）检查结果指的是需要引起注意的重要问题。例如在我的环境中，我没有使用经 VMware 认证的存储设备；如果查看该问题的影响范围，会显示 <strong>Compliance</strong>（合规性），这意味着我的存储设备不符合 VMware 硬件兼容性列表（HCL）。

如你所见，有三个选项：

- <strong>Silence Alert</strong>（静音警报）：此选项会将警报静音，并将该卡片移至 <strong>Silenced</strong>（已静音）类别。
- <strong>Troubleshoot</strong>（故障排除）：此选项会显示一个新卡片，其中包含有关如何解决该问题的操作说明。
- <strong>View History Details</strong>（查看历史详细信息）：此选项提供该问题的历史记录。

点击 <strong>View History Details</strong>。

![图片](img_004.webp)

系统将显示一个新卡片，提供有关该特定问题的历史信息。你将能够看到它发生了多少次以及在哪些天发生的。

![图片](img_005.webp)

如果点击 <strong>Troubleshoot</strong>，将会显示一个新卡片，提供有关问题及其根本原因的信息，以便于解决问题。在“<strong>Why is the issue occurring?</strong>”（发生此问题的原因是什么？）部分，你将找到问题背后的原因。在“<strong>How to troubleshoot and fix</strong>”（如何进行故障排除和修复）部分，你将找到有关该问题的更多详细信息——在我的示例中，是哪些设备遇到了硬件兼容性问题——以及有效解决该问题的建议措施。

![图片](img_006.webp)

第二类是 <strong>Healthy</strong>，指没有任何问题的检查项，因此无需额外关注。绿色状态表明一切运行顺畅。我们的首要目标是确保所有检查结果都归入此类，使其他类别保持为空。

![图片](img_007.webp)

第三类是 <strong>Info</strong>，指可能不会直接影响 vSAN 状态，但对于提升 vSAN 集群整体健康状况与效率非常重要的检查项。该类别包含一些旨在优化性能与稳定性以改进 vSAN 集群的最佳实践与建议。

![图片](img_008.webp)

第四类是 <strong>Silenced</strong>。如果您将其他类别中的任何检查项静音，它们就会显示在这里。如果您遇到某些问题且正在长期积极处理，或出于其他任何原因不希望它们显示在 <strong>Unhealthy</strong> 或其他类别中，可以单击 <strong>Silence Alert</strong> 将其移入该类别。

![图片](img_009.webp)

在下一篇文章中，我将详细介绍 vSAN 集群监控的相关内容。
