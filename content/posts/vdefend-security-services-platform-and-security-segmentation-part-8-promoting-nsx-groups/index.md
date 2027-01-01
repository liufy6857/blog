---
title: "vDefend 安全服务平台与安全分段 – 第 8 部分 – 提升 NSX 组 (Promoting NSX Groups)"
date: 2026-01-10T13:26:56Z
lastmod: 2026-01-10T13:26:56Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "微隔离", "NSX"]
---

![图片](img_001.webp)

欢迎阅读 vDefend Security Services Platform 与安全分段系列博客的<strong>[第 8 部分](https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/)</strong>。在前面的章节中，我们演示了基于数据中心/应用程序拓扑的完整和部分层级导入，并且 Security Intelligence 自动完成了对工作负载的安全标签分配、资产与 NSX 组的创建，以及必要的基础架构、环境和应用程序微服务分段策略。

希望您已经注意到了已发布清单资产的命名规范。清单资产及对应的 NSX 组遵循基于导入层级的规范性命名标准。例如，在完整层级导入（5 个作用域）中，应用程序层资产会按照 <Region>_<Zone>_<ENV>_<APP>_<APP_TIER> 格式进行命名。虽然这种命名方式非常适合全新部署（Greenfield）环境，但我们也会遇到已建（Brownfield）用例，即 NSX Manager 中已经完成了应用程序分组，而我们希望将这些现有的安全组作为应用程序或环境资产载入到 SSP 中，同时保留原始组名。在 SSP 5.1 Security Journey 中，该过程被称为<strong>提升 NSX 组（NSX Groups Promotion）</strong>，在本章中，我们将通过两个用例更详细地讨论这一功能：

- 在 SSP 中将 NSX 组提升为环境资产
- 在 SSP 中将 NSX 组提升为应用程序资产

如果您之前没有跟进阅读，强烈建议在继续阅读本章之前查看前面关于完整和部分层级导入的章节：

<strong>第 4 部分：应用程序层级导入</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>第 5 部分：发布资产和策略</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>第 6 部分：分段监控与策略建议</strong>https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>第 7 部分：部分层级与增量导入</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

让我们开始吧：

#### 在 SSP 中将 NSX 组提升为环境资产

为了演示该用例，我在名为“Labs”的新 vCenter 资源池下部署了一个名为“<strong>ALL_InsiderLabs</strong>”的新环境，与 Prod、Dev 和 BDA 环境并存。该 Labs 环境目前包含 10 台 IaaS 实验虚拟机（未来可能扩容），并将与其余环境完全隔离。该环境不在微服务分段范围内，我们的目标仅限于环境隔离（或区域分段）。

![图片](img_002.webp)

我们在 NSX 中为 Labs 环境创建了一个安全组（名为 ALL_InsiderLabs），该组具有基于标签和计算机名称的动态成员条件。虚拟机分配了少量标签，其中一个标签为“Scope: environment 和 Tag: <strong>labs</strong>”。专门应用该特定标签是为了在向 SSP 导入时讨论标签冲突及其解决方式。

![图片](img_003.webp)

![图片](img_004.webp)

<strong>导入拓扑</strong>

由于目标是将 NSX 组作为环境资产载入到 SSP 中，我们将创建一个包含部分层级信息的新 CSV 文件，仅包含 region、zone 和 environment 字段，跳过 application 和 application tier 字段。务必将该 NSX 组以及预期属于该组的所有虚拟机一同包含在内，以便 SSP 能够分配层级标签，并根据基于动态标签的条件将虚拟机与组成员资格相匹配。

![图片](img_005.webp)

在映射列标题时，我们将 application 和 application tier 字段留空。

![图片](img_006.webp)

![图片](img_007.webp)

<strong>处理标签冲突</strong>

分析完成后，系统显示所有实验虚拟机都存在标签冲突。这是因为虚拟机上已有的标签是“Scope: environment 和 Tag: <strong>labs</strong>”，但导入的 CSV 中“environment”层级列的值为“<strong>Labs</strong>”（首字母 L 大写），从而导致冲突。标签冲突是在这些存量 NSX 组导入中常见的预期情况之一。

![图片](img_008.webp)

在继续之前，让我们先移除存在冲突的标签。

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

并且我们可以从 NSX 清单中确认已从虚拟机中移除了冲突的标签

![图片](img_012.webp)

<strong>发布清单资产 (Publishing Inventory Assets)</strong>

由于 Region（区域）和 Zone（可用区）资产在之前的层级导入中已存在于 SSP 中，因此我们看到的发布操作为“刷新 (Refresh)”。此发布操作将使用 Region 和 Zone 标签更新虚拟机（如下突出显示）

![图片](img_013.webp)

![图片](img_014.webp)

在发布 Environment（环境）资产之前，我们需要做出一个决定：

- 是保留 NSX 组的名称，还是
- 按照定义的层级重命名该 NSX 组。

由于我们的需求是保持现有的组名称，因此我们将选择第一个选项

![图片](img_015.webp)

现在我们将发布 Environment 资产。请注意，发布操作为“提升 (Promote)”。

![图片](img_016.webp)

![图片](img_017.webp)

如果我们检查环境资产的 SSP 清单，会发现现有的 NSX 组名称已被保留。

![图片](img_018.webp)

我们还应该看到为虚拟机分配了一个新的环境标签（范围：environment，标签：<strong>Labs</strong>），该标签之前作为标签冲突解决的一部分被移除（范围：environment，标签：labs）

![图片](img_019.webp)

并且向该组中添加了一个新的动态条件，以匹配并包含属于 CSV 导入过程一部分的虚拟机。

![图片](img_020.webp)

<strong>发布环境策略 (Publishing Environment Policies)</strong>

由于我们将 NSX 组提升为 Environment 资产，因此无需发布任何基础架构或应用程序策略。我们来发布 Labs 环境的环境内策略。请注意，此规则的操作为“跳转至应用程序 (Jump to Application)”，无法在 SSP 中修改。环境类别的默认规则已在上一章中创建，因此我们可以从建议中将其删除。

<strong>注意：</strong>发布环境内策略时，规则操作为“跳转至应用程序 (Jump to Application)”。策略发布后，需要从 NSX Manager 将其更改为“允许 (Allow)”。

![图片](img_021.webp)

![图片](img_022.webp)

因为我们接入了一个新环境，所以有以下 6 个环境对用于创建环境间策略。

- ALL_InsiderLabs 到 Prod
- Prod 到 ALL_InsiderLabs
- ALL_InsiderLabs 到 Dev
- Dev 到 ALL_InsiderLabs
- ALL_InsiderLabs 到 BDA
- BDA 到 ALL_InsiderLabs

![图片](img_023.webp)

如前所述，此 Labs 环境完全隔离且没有环境间流量，因此实施操作为“拒绝 (Deny)”的环境间防护规则是安全的

![图片](img_024.webp)

我们现在将策略发布到 NSX Manager。

![图片](img_025.webp)

最后，对于已发布的环境内策略，我们将规则操作<strong>从“跳转至应用程序 (Jump to Application)”更改为“允许 (Allow)”</strong>以促进区域分段。否则，流量将针对应用程序类别规则进行评估，这并非预期行为。

![图片](img_026.webp)

现在，让我们讨论下一个用例，即在 SSP 中将 NSX 组提升为应用程序资产。

#### 在 SSP 中将 NSX 组提升为应用程序资产

为了演示该用例，我在已有的 Prod 环境中部署了一个名为“<strong>LiveNews</strong>”的新应用程序。这是一个简单的独立应用程序，与我们之前部署的任何应用程序均不存在相互依赖关系。

![图片](img_027.webp)

我们已在 NSX Manager 中为该应用程序预先创建了一个名为“PRD_LiveNews”且具有静态成员资格的安全组。各层（Tier）的安全组尚未创建，将由 SSP 作为 CSV 导入的一部分来完成。

![图片](img_028.webp)

下表显示了应用程序详细信息、层级以及构成该应用程序的虚拟机。

![图片](img_029.webp)

<strong>导入拓扑</strong>

由于目标是将 NSX 组作为应用程序资产载入 SSP，我们将创建一个包含完整分层信息（包括所有 5 个分层范围）的新 CSV 文件。请务必将该 NSX 组以及预期属于该组的所有虚拟机一并包含在内，以便 SSP 可以分配分层标签，并根据基于动态标签的条件将虚拟机与组成员资格进行匹配。

![图片](img_030.webp)

我们将 CSV 列标题与相应字段进行映射。

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

由于我们尚未在 NSX 中向虚拟机应用任何标签，因此不会遇到任何标签冲突情况。

<strong>发布清单资产</strong>

由于 Region、Zone 和 Environment 资产在之前的分层导入中已存在于 SSP 中，因此我们看到的发布操作为 Refresh。此发布操作将使用 Region、Zone 和 Environment 标签更新虚拟机（如下文高亮所示）

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

与之前一样，在发布 Application 资产之前，我们需要做出一个决定：

- 是保留 NSX 组的名称，还是
- 根据定义的分层重命名 NSX 组。

由于我们的要求是保留现有的组名称，因此我们将选择第一个选项。

![图片](img_037.webp)

现在，我们将发布 Application 资产。请注意，发布操作为“Promote”。

![图片](img_038.webp)

![图片](img_039.webp)

由于我们未在 NSX 中预先为应用程序层创建安全组，因此在 CSV 导入期间未提供其资产信息。因此，应用程序层是根据规范的分层命名格式创建的。

![图片](img_040.webp)

如果检查 NSX 清单，我们可以看到现有的应用程序组名称得到了保留，并且应用程序层组已成功创建。

![图片](img_041.webp)

我们应该会看到分配给虚拟机的全部五个标签。

![图片](img_042.webp)

应用程序和应用程序层的 NSX 组将具有基于动态标签的条件，以匹配并包含属于 CSV 导入过程一部分的虚拟机

![图片](img_043.webp)

<strong>发布应用程序微分段策略</strong>

让我们检查一下 LiveNews 应用程序的流量。我们可以看到，流向共享基础架构服务的流量是允许的，因为我们已经配置了必要的基础架构策略。

![图片](img_044.webp)

![图片](img_045.webp)

现在，我们将运行一项建议，并加入一个包含默认 Deny 规则的分段策略（因为我们对应用程序的预期流量很有把握）

![图片](img_046.webp)

我们将把建议发布到 NSX manager。

![图片](img_047.webp)

最后，我们将查看 Security Explorer 画布，排查任何未受保护的流量。

![图片](img_048.webp)

<strong>太棒了！！！</strong> 我们已成功将 NSX 安全组提升为 SSP 清单资产，并根据它们的安全边界要求对其进行了保护。我知道本篇内容比较冗长，因为我们需要详细介绍整个过程，但我希望这对您有所帮助。

我们还有两个场景需要介绍，分别是应用程序横向扩展（scale-out）和应用程序过渡（transition），不过我们先休息一下，在<strong>[下一章](https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/)</strong>中再见。

敬请关注！！！感谢阅读。

继续阅读？以下是本系列的其他部分：

<strong>第 1 部分：简介</strong>
https://vxplanet.com/2025/12/18/vdefend-security-services-platform-and-security-segmentation-part-1-introduction/

<strong>第 2 部分：平台部署</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-2-platform-deployment/

<strong>第 3 部分：NSX 接入与功能激活</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/

<strong>第 4 部分：应用程序层级结构导入</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>第 5 部分：发布资产与策略</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>第 6 部分：分段监控与策略建议</strong>
https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>第 7 部分：部分层级结构与增量导入</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

<strong>第 9 部分：处理应用程序扩展</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/

<strong>第 10 部分：处理应用程序过渡</strong>
https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/

<strong>第 11 部分：DFW 规则分析</strong>
https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/

![图片](img_049.webp)
