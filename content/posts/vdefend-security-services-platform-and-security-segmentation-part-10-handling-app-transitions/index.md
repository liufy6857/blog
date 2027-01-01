---
title: "vDefend 安全服务平台与安全分段——第 10 部分——处理应用迁移与状态变化"
date: 2026-01-11T16:47:15Z
lastmod: 2026-01-11T16:47:15Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "微隔离", "NSX"]
---

![图片](img_001.webp)

欢迎回来！！！我们来到了 vDefend Security Services Platform 与安全分段（Security Segmentation）博客系列的<strong>[第 10 部分](https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/)</strong>。在上一章中，我们演示了随着应用程序水平扩展（scale out），如何向现有层级结构执行增量导入，从而使扩展出的组件成为应用程序资产/组的一部分，接收预期的 DFW 策略并得到安全保护。如果您错过了该内容，请通过以下链接查看：

<strong>第 9 部分：处理应用程序扩展</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/

在本章中，我们将讨论另一种场景：应用程序从一个环境过渡到另一个环境，并演示如何执行增量导入，以便资产和策略随应用程序一起迁移。让我们开始吧：

#### 应用程序描述与层级结构

还记得我们在<strong>[第 4 部分](https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/)</strong>中登记上线并实现微隔离的 CRM Dev 应用程序吗？该应用程序包含 5 个层级，并通过完整层级结构导入作为应用程序资产登记到了 SSP 中。

![图片](img_002.webp)

![图片](img_003.webp)

NSX 中已存在用于环境、应用程序和应用程序层级的必要安全组，并配置了基于动态标签的匹配条件。

![图片](img_004.webp)

该应用程序已经过微隔离，并通过由分段策略驱动的默认拒绝（Deny）规则进行了锁定。以下是为 CRM Dev 应用程序配置的现有 DFW 策略：

![图片](img_005.webp)

查看安全资源管理器（Security Explorer）画布，我们可以看到该应用程序已受到保护，且不存在未受保护的流量。

![图片](img_006.webp)

随着时间的推移，CRM Dev 应用程序逐步成熟，现在具备晋升/过渡到全新临时（Staging）环境的条件。作为本次过渡的一部分，虚拟机将重定位到新的 vSphere 集群、不同的 NSX 网段，并且虚拟机已重新分配 IP。由于未启用 Spoofguard / TOFU 等网段安全功能，因此虚拟机在重新分配 IP 后仍能正常通信。这里假定所有应用程序层面的更改均已完成，但由于处于新网络中，该应用程序需要访问 Staging 环境的部分服务，因此预计应用程序互依赖关系图也会有轻微更新。过渡完成后，该应用程序将重命名为 <strong>CRM-Staging</strong>。

下表展示了应用程序详细信息，包括构成该应用程序的层级和虚拟机

![图片](img_007.webp)

下图展示了将在下一节中导入的应用程序层级结构（完整层级结构）。

![图片](img_008.webp)

#### 导入层级结构

我们来构建一个新的 CSV 导入文件，其中包含完整的层级结构信息以及更新后的环境和应用程序详细信息。

![图片](img_009.webp)

这是从 CSV 映射出的资产和层级结构的预览。请注意五个范围（Scope）以及将应用于 CSV 中所含虚拟机的新标签（已高亮显示）。

![图片](img_010.webp)

#### 处理标签冲突

分析完成后，系统显示这些虚拟机存在标签冲突。这是因为环境和应用程序的作用域（Scope）现在具有新的标签值。

![图片](img_011.webp)

在继续操作之前，让我们先移除冲突的标签。

![图片](img_012.webp)

![图片](img_013.webp)

解决标签冲突后，在资产发布之前，这些虚拟机将仅作为 Region 和 Zone 资产的一部分，不再属于 Environment、Application 或 Application tier 资产。

#### 发布清册资产

由于 Region 和 Zone 资产在之前的层级结构导入中已存在于 SSP 中，因此我们看到的发布操作为“刷新”（Refresh）。该发布操作将使用 Region 和 Zone 标签更新虚拟机（如下方高亮所示）

![图片](img_014.webp)

Staging 是正在接入的新环境（Environment）资产，因此我们可以看到其发布操作为 Create。此发布操作将使用新的环境标记更新这些虚拟机。

![图片](img_015.webp)

由于这是一个新应用程序，因此我们可以看到应用程序（Application）资产的发布操作为 Create。此发布操作将使用新的应用程序和应用程序层标记更新这些虚拟机。

![图片](img_016.webp)

发布后，我们会在 SSP 中看到一个新的应用程序资产，其中包含导入的新层级信息。该应用程序资产代表了过渡后的 CRM Staging 应用程序，其之前被称为 CRM Dev。

![图片](img_017.webp)

根据应用于虚拟机的这些新标记，它们将成为新的 CRM-Staging 应用程序和应用程序层 NSX 安全组的一部分。

![图片](img_018.webp)

这些虚拟机不再属于旧的 CRM-Dev 应用程序，因此它们不再具有任何生效的 DFW 规则。流向/来自这些虚拟机的全部流量现在均为未受保护（Unprotected）。

![图片](img_019.webp)

#### 发布环境策略

让我们为新的 STG 环境发布环境内（intra-environment）策略。

![图片](img_020.webp)

由于接入了新环境，Security Intelligence 会根据与现有环境之间的流量方向创建 8 个新的环境对（environment pair）。

- STG 到 Prod
- STG 到 Dev
- STG 到 BDA
- STG 到 ALL_InsiderLabs
- Prod 到 STG
- Dev 到 STG
- BDA 到 STG
- ALL_InsiderLabs 到 STG

![图片](img_021.webp)

与之前的操作类似，我们将审查环境间流量，创建异常规则，并添加操作为 Drop 的环境间保护规则。如果我们对立即封锁环境间通信没有把握，也可以先采用“Jump to Application”操作，监控一段时间的流量，最终分阶段封锁这些环境对。最后，预期状态如下所示——我们应该会看到所有环境对都配置了保护规则。

![图片](img_022.webp)

#### 发布应用程序微分段策略

请注意，该应用程序已完成过渡，且虚拟机已归属于新的安全组。之前为 CRM Dev 应用程序创建的 DFW 策略已不再有效，我们应该会在 Security Explorer 画布中看到未受保护的流量。

与之前的操作类似，我们将审查该应用程序的流量，确保允许流向共享基础架构服务的流量，并运行包含分段策略默认规则的建议（如果我们确信该应用程序的预期流量，则 <strong>Action: Deny</strong>；如果我们希望在封锁该应用程序之前监控一段时间的流量，则 <strong>Action: Allow</strong>）

![图片](img_023.webp)

![图片](img_024.webp)

一旦发布了建议且 DFW 规则生效，我们应该会看到该应用程序的受保护流量激增。

![图片](img_025.webp)

我们还将审查应用程序流量中是否存在任何被阻止的流量，如果有，则需要进行审查，并在必要时将所需的例外项添加到白名单中。在下面的屏幕截图中，我们看到跨应用程序通信中有两个被阻止的流量，这是由于 CRM Prod 和 BDA_Analytics 应用程序上的分段策略默认 Deny 规则所致。我们将对这些应用程序运行建议，并像我们在 <strong>[第 7 部分](https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/)</strong> 中所做的那样添加增量规则更新。

![图片](img_026.webp)

#### 清理旧资产和策略

最后一步是清理为 CRM Dev 应用程序创建的旧资产和策略。它们已不再需要。

旧策略和资产的清理在 NSX Manager 中执行，并会反映在 SSP 清单中。

![图片](img_027.webp)

![图片](img_028.webp)

最后，我们将检查 SSP 清单中的应用程序资产。CRM Dev 应用程序已不存在，现在我们拥有了过渡后的 CRM Staging 应用程序。

![图片](img_029.webp)

成功了！！！接下来我们将进入本系列的<strong>[最后一章](https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/)</strong>：DFW 规则分析（DFW rule Analysis）。在继续之前，让我们先休息一下，伸展放松片刻，喝杯咖啡。我们稍后见。敬请期待！！！

希望本文对您有所帮助。感谢阅读。

继续阅读？以下是本系列的其他部分：

<strong>第 1 部分：简介</strong>
https://vxplanet.com/2025/12/18/vdefend-security-services-platform-and-security-segmentation-part-1-introduction/

<strong>第 2 部分：平台部署</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-2-platform-deployment/

<strong>第 3 部分：NSX 接入与功能激活</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/

<strong>第 4 部分：应用层级导入</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>第 5 部分：发布资产与策略</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>第 6 部分：分段监控与策略建议</strong>
https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>第 7 部分：部分层级与增量导入</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

<strong>第 8 部分：提升 NSX 组</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/

<strong>第 9 部分：处理应用伸缩</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/

<strong>第 11 部分：DFW 规则分析</strong>
https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/

![图片](img_030.webp)
