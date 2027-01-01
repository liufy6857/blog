---
title: "vDefend 安全服务平台与安全分段——第 9 部分——处理应用横向扩展（ScaleOut）"
date: 2026-01-10T19:41:59Z
lastmod: 2026-01-10T19:41:59Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "微隔离", "NSX"]
---

![图片](img_001.webp)

欢迎回来！！！如果您正在阅读本文，恭喜您——关于 vDefend Security Services Platform (SSP) 和安全分段的博客系列文章，我们已经走过了很长一段旅程。本章和下一章将重点讨论 SSP 中安全策略和资产清册管理的 Day 2 运维操作，例如处理应用程序横向扩展（scale-out）和应用程序迁移过渡。这是 <strong>[第 9 部分](https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/)</strong>，我们将探讨随着应用程序横向扩展，如何对现有层级结构执行增量导入。让我们开始吧！

<strong>注意：</strong> 如果您之前没有跟进阅读，请通过本文底部的链接查看本系列前面的章节。

#### 应用程序描述与层级结构

还记得我们在 <strong>[第 4 部分](https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/)</strong> 中接入并完成微隔离的 CRM Prod 应用程序吗？在本文中，我为 CRM Prod 应用程序的 Web 层和 Search 层添加了额外的虚拟机进行横向扩展。这些虚拟机出现在 NSX 清册中时没有分配任何标签和组成员身份，因此，它们不会收到任何针对 CRM Prod 应用程序构建的安全策略。

![图片](img_002.webp)

结果就是，作为应用程序分段策略驱动的默认拒绝规则的一部分，CRM Prod 应用程序与横向扩展出来的虚拟机之间的流量会被阻止。

![图片](img_003.webp)

![图片](img_004.webp)

下表显示了 CRM Prod 应用程序的详细信息，包括其层级、现有虚拟机以及横向扩展的虚拟机（高亮显示）

![图片](img_005.webp)

这是应用程序相互依赖关系图的外观。请注意，除了 Web 层和 Search 层通过添加额外虚拟机进行了横向扩展（高亮显示）之外，应用程序架构没有任何改变

![图片](img_006.webp)

以下是在 <strong>[第 4 部分](https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/)</strong> 中为该应用程序导入的应用程序层级结构（完整层级结构）。随着该应用程序的横向扩展，我们在执行 CSV 导入时需要与相同的层级结构保持一致。

![图片](img_007.webp)

#### 导入层级结构

让我们为横向扩展的虚拟机构建一个新的 CSV 导入文件，其中包含完整的层级结构信息。

![图片](img_008.webp)

这是从 CSV 映射的资产和层级结构的预览。请注意五个作用域以及将应用到 CSV 中所包含虚拟机的不同标签。

![图片](img_009.webp)

![图片](img_010.webp)

#### 发布清册资产

由于 Region 和 Zone 资产作为先前层级结构导入的一部分已存在于 SSP 中，因此我们看到的发布操作为 <strong>Refresh</strong>。此发布操作将使用 Region 和 Zone 标签更新虚拟机（如下方高亮显示）

![图片](img_011.webp)

由于 Environment 资产作为先前层级结构导入的一部分已存在于 SSP 中，因此我们再次看到发布操作为 <strong>Refresh</strong>。此发布操作将使用 Environment 标签更新虚拟机（如下方高亮显示）

![图片](img_012.webp)

由于 Application 和 Application tier 资产作为先前层级结构导入的一部分已存在于 SSP 中，因此我们再次看到发布操作为 <strong>Refresh</strong>。此发布操作将使用 Application 和 Application tier 标签更新虚拟机（如下方高亮显示）

![图片](img_013.webp)

现在我们应该能看到，横向扩展的虚拟机获得了所有五个标签，并作为成员动态添加到了 NSX 中相应的 region、zone、environment、application 和 application tier 安全组中。此时，这些虚拟机应该会接收到针对 CRM Prod 应用程序构建的 DFW 策略。

![图片](img_014.webp)

![图片](img_015.webp)

![图片](img_016.webp)

正如预期的那样，我们应该会看到该应用程序受保护流量的激增，因为该应用程序不再存在任何被阻止或未受保护的流量。

![图片](img_017.webp)

最后，我们将检查 Security Explorer 画布，查看是否存在任何未受保护的流量。此外，我们还可以运行分段评分和报告，以查看当前的安全状况。

![图片](img_018.webp)

相当简单，对吧？😊我们已成功更新 SSP 资产，以便在应用程序横向扩展时接收 DFW 策略。请注意，如果应用程序横向扩展出新的层级，我们可能需要重新运行推荐并向现有应用程序策略添加增量规则。

在[下一章](https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/)中，我们将把 CRM Dev 应用程序从 Dev（开发）环境过渡到新的 Staging（预发布）环境，并演示资产和策略如何随应用程序一起迁移过渡。敬请期待！！！

希望本文能对您有所帮助。感谢阅读。

想继续阅读？本系列的其他文章如下：

<strong>第 1 部分：简介</strong>
https://vxplanet.com/2025/12/18/vdefend-security-services-platform-and-security-segmentation-part-1-introduction/

<strong>第 2 部分：平台部署</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-2-platform-deployment/

<strong>第 3 部分：NSX 接入与功能激活</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/

<strong>第 4 部分：应用程序层次结构导入</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>第 5 部分：发布资产和策略</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>第 6 部分：分段监控与策略建议</strong>
https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>第 7 部分：部分层次结构与增量导入</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

<strong>第 8 部分：提升 NSX 组</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/

<strong>第 10 部分：处理应用程序过渡</strong>
https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/

<strong>第 11 部分：DFW 规则分析</strong>
https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/

![图片](img_019.webp)
