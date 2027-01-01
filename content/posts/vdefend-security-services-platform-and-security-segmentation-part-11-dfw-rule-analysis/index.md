---
title: "vDefend 安全服务平台与安全分段——第 11 部分——DFW 规则分析"
date: 2026-01-12T21:37:49Z
lastmod: 2026-01-12T21:37:49Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "微隔离", "NSX", "DFW"]
---

![图片](img_001.webp)

恭喜！！！如果您正在阅读本文，说明您已经来到了这个为期一个月的 vDefend Security Services Platform (SSP) 和安全分段博客系列的<strong>[最终篇章](https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/)</strong>。在之前的文章中，我们接入了多个应用程序以演示各种导入流程和使用场景，并实例化了若干 DFW 策略集（我估计少于 50 条规则）。随着时间的推移，这家虚构客户接入的应用程序越来越多，DFW 规则不断增长（或泛滥），管理大量规则可能会导致策略偏差、效率低下和潜在的安全漏洞。试想在一个拥有 2.5 万条以上 DFW 规则的环境中，要想评估其是否存在规则重复、无关、矛盾、过度宽松等问题，在实际操作中是极其复杂的。

SSP 5.1 引入了 DFW 规则分析引擎，用于分析现有 DFW 规则是否存在以下异常情况：

- 规则重复 (Rule Duplication)
- 规则矛盾 (Rule Contradiction)
- 规则冗余 (Rule Redundancy)
- 规则遮蔽 (Rule Shadowing)
- 规则合并 (Rule Consolidation)
- 规则无关 (Rule Irrelevancy)
- 规则宽松 (Rule Permissiveness)

在本章中，我们将在现有的应用程序策略中手动添加几条规则，以触发上述异常情况，激活并运行 DFW 规则分析，查看结果并确认其与预期输出一致。请注意，DFW 规则分析功能已在<strong>[第 3 部分](https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/)</strong>中激活。

让我们开始吧：

#### 规则重复 (Rule Duplication)

当两条或多条规则具有相同的配置且具有<strong>相同的操作 (Action)</strong> 时，就会发生规则重复。只有第一条规则会被评估，其余规则将被跳过，但所有这些规则仍会配置在数据平面中，并存在于虚拟机的 vNIC 上。要将规则归类为重复规则，以下字段必须匹配：

- 源 (Source)
- 目标 (Destination)
- 服务 (Services)
- 上下文配置文件 (Context Profiles)
- 应用于 (Applied-To)
- 方向性 (Directionality)，以及
- 操作 (Action)

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加一条重复规则（ID 4150），如下高亮所示：

![图片](img_002.webp)

#### 规则矛盾 (Rule Contradiction)

当两条或多条规则具有相同的配置但具有<strong>不同的操作 (Action)</strong> 时，就会发生规则矛盾。只有第一条规则会被评估，其余规则将被跳过，但所有这些规则仍会配置在数据平面中，并存在于虚拟机的 vNIC 上。要将规则归类为矛盾规则，以下字段必须匹配：

- 源 (Source)
- 目标 (Destination)
- 服务 (Services)
- 上下文配置文件 (Context Profiles)
- 应用于 (Applied-To)，以及
- 方向性 (Directionality)

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加一条矛盾规则（ID 4151），如下高亮所示：

![图片](img_003.webp)

#### 规则冗余 (Rule Redundancy)

当某条规则取代了其下方的一条或多条规则，且所有这些规则<strong>具有相同的操作 (Action)</strong> 时，就会发生规则冗余。只有第一条规则会被评估，其余规则将被跳过，但所有这些规则仍会配置在数据平面中，并存在于虚拟机的 vNIC 上。要使一条规则取代其他规则，取代规则中的以下一个或多个字段必须是超集 (Superset)：

- 源 (Source)
- 目标 (Destination)
- 服务 (Services)
- 上下文配置文件 (Context Profiles)
- 应用于 (Applied-To)

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加一条取代规则（ID 4152），如下高亮所示：

![图片](img_004.webp)

#### 规则遮蔽 (Rule Shadowing)

当某条规则取代了其下方的一条或多条规则，且这些规则<strong>具有不同的操作 (Action)</strong> 时，就会发生规则遮蔽。只有第一条规则会被评估，其余规则将被跳过，但所有这些规则仍会配置在数据平面中，并存在于虚拟机的 vNIC 上。要使一条规则遮蔽其他规则，取代规则中的以下一个或多个字段必须是超集 (Superset)，但具有不同的操作：

- 源 (Source)
- 目标 (Destination)
- 服务 (Services)
- 上下文配置文件 (Context Profiles)
- 应用于 (Applied-To)

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加一条隐藏规则（ID 4153），如下突出显示所示：

![图片](img_005.webp)

#### 规则整合 (Rule Consolidation)

当一条或多条规则具有相同的源、目标、应用于和操作字段，但在服务和上下文配置文件字段上有所不同时，可以进行规则整合。

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加下方突出显示的规则（ID 4154）：

![图片](img_006.webp)

#### 规则不相关性 (Rule Irrelevancy)

在以下情况下会发生规则不相关：

- 源、目标或应用于字段引用了一个空组。
- 应用于字段引用了一个基于 IP 的组

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加下方突出显示的规则（ID 4156）：

![图片](img_007.webp)

#### 规则过度宽松 (Rule Permissiveness)

当源、目标、服务和上下文配置文件均设置为 ANY 且操作设置为 Allow 时，即会出现规则过度宽松。作为应用程序微隔离和锁定时的一部分，如果我们出于监控目的添加了默认规则为 Allow 的分段策略，除非将其操作锁定为 Drop / Reject，否则仍会被视为过度宽松。

为了在规则分析中触发此异常，我们在 CRM Prod 应用程序的现有规则集中添加下方突出显示的规则（ID 4155）：

![图片](img_008.webp)

#### 运行规则分析 (Running the Rule Analysis)

现在所有触发规则均已就绪，让我们运行规则分析 (Rule Analysis) 并检查结果是否符合预期：

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

规则分析已成功完成，我们可以看到针对各个异常类别的待处理操作项：

![图片](img_012.webp)

#### 查看规则分析结果 (Reviewing the Rule Analysis Result)

对于规则重复 (rule duplicates) 异常，可以看到我们用于触发的规则 4150 已被成功标记：

![图片](img_013.webp)

对于规则冲突 (rule contradictions) 异常，可以看到我们用于触发的规则 4151 已被成功标记：

![图片](img_014.webp)

对于规则冗余 (rule redundancy) 异常，可以看到我们用于触发的规则 4152 已被成功标记：

![图片](img_015.webp)

对于规则隐藏 (rule shadowing) 异常，可以看到我们用于触发的规则 4153 已被成功标记：

![图片](img_016.webp)

对于规则合并（Rule Consolidation），我们可以看到触发规则 4154 已被成功标记：

![图片](img_017.webp)

对于规则无关性异常（Rule Irrelevance），我们可以看到触发规则 4156 已被成功标记：

![图片](img_018.webp)

最后，对于规则宽松性（Rule Permissiveness），我们可以看到触发规则 4155 已被成功标记：

![图片](img_019.webp)

#### 添加规则分析例外

如果在规则分析期间触发了某些规则，而我们认为这些是刻意如此配置的，可以将它们添加到例外列表中。这些规则在下一次分析中将不会再被触发。

![图片](img_020.webp)

例如，我将合并规则添加到了该列表中，因为出于日志记录目的我想将它们保留为两条单独的规则，这样它们就不会再次被触发。

![图片](img_021.webp)

#### 计划规则分析

规则分析还可以计划按固定时间间隔运行，每周一次的频率是较为理想的选择。

![图片](img_022.webp)

<strong>祝贺大家</strong>，我们做到了！！！本系列到此圆满结束。如果您一直读到了这里，非常<strong>感谢</strong>您抽出时间阅读我的内容，希望本系列能让您对全新 vDefend SSP 5.1 以及基于 DFW 1-2-3-4 方法论的安全分段之旅有更深入的了解。

稍后我们将在新的 VCF / NSX 主题中再会。

继续阅读？本系列的其他部分如下：

<strong>第 1 部分：简介</strong>
https://vxplanet.com/2025/12/18/vdefend-security-services-platform-and-security-segmentation-part-1-introduction/

<strong>第 2 部分：平台部署</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-2-platform-deployment/

<strong>第 3 部分：NSX 载入与功能激活</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/

<strong>第 4 部分：应用程序层级导入</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>第 5 部分：发布资产与策略</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>第 6 部分：分段监控与策略建议</strong>
https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>第 7 部分：部分层级与增量导入</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

<strong>第 8 部分：提升 NSX 组</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/

<strong>第 9 部分：处理应用扩展</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/

<strong>第 10 部分：处理应用过渡</strong>
https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/

![图片](img_023.webp)
