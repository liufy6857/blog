---
title: "VMware NSX Federation —— 升级"
date: 2023-09-28T16:54:10
categories:
  - "network"
tags: ["NSX", "Federation", "升级", "网络"]
series: ["VMware NSX Federation"]
series_order: 7
params:
aliases:
  - "/posts/VMwareNSXFederation——升级/"
---
欢迎回来！！

最近，我完成了一个 NSX Federation 环境的升级。升级 Federation 部署时有几个需要注意的点，由于显而易见的原因，它们与独立的 NSX 升级有所不同，例如：

在独立部署中，我们只有一个 NSX 集群；而在 Federation 场景中，则有多个 NSX Manager 集群（Local Manager 和 Global Manager）。

由此产生的问题是：

- Federation 升级与通常的独立 NSX 升级相比，<u>**有何相似之处，又有何不同**</u>？
- Federation 场景下的升级流程是怎样的？

我尝试总结了所有关键点，并记录在这篇博客中。

#### **相似之处**——

- 就预检查、互操作性检查、备份和最佳实践而言，**没有任何变化**，因此围绕预检查的所有内容仍然和以前一样。

#### **不同之处**——

- 无需查找 **Orchestrator 节点** 来执行升级——在独立 NSX 部署中，我们需要查找 Orchestrator 节点 IP（<u>get service install-upgrade</u>）来执行升级，无法通过 FQDN 执行。
- 在 Federation 场景中，我们从 Global Manager VIP 的用户界面执行升级，后续工作由 GM 负责处理。

#### **升级流程**——

> **升级将从 Active GM 的 VIP UI 执行。**

- **升级主 Local Manager（Primary LM）。**

上传升级包 > 升级协调器 > 升级 Edge > 升级主机 > 升级 Manager 集群。

- **升级备用 Local Manager（Secondary LM/LM）**（如果站点超过 2 个，Secondary LM 可能不止 1 个）

上传升级包 > 升级协调器 > 升级 Edge > 升级主机 > 升级 Manager 集群。

- **升级备用 Global Manager（Standby GM）。**

上传升级包 > 升级 Manager 集群。

- **升级主用 Global Manager（Active GM）。**

上传升级包 > 升级 Manager 集群。

==============================================================================================================

让我们开始升级演示——<u>当前版本 3.1.0 > 目标版本 3.2.3。</u>

登录 GM UI，依次进入“升级（Upgrade）> Site-A-LM > 升级（Upgrade）”，即可进入 Site-A-LM 的升级页面。

![](img_001.webp)

![](img_002.webp)

从本地磁盘上传已下载的升级包，也可以从远程位置上传。

![](img_003.webp)

升级包上传完成后，**运行预检查（Run Prechecks）** 选项将变为可用。我们应在此处运行预检查并进行验证，然后根据结果继续。

![](img_004.webp)

可以看到，Edge 和主机的预检查已成功通过；但 NSX Manager 上出现一个提示，指出最近 2 天没有执行备份。由于这只是一个实验环境，我忽略了该提示。

- 在生产环境中，建议在升级前成功执行一次手动备份。
- 整个升级过程中应关闭自动备份。

![](img_005.webp)

**升级顺序**——我们可以选择串行（Serial）或并行（Parallel）的升级顺序。

- **串行（Serial）**——组内的每个对象（Edge 节点/ESX 主机）将逐个升级。
- **并行（Parallel）**——组内的 Edge 节点/ESX 主机对象将同时升级，最多可同时升级 5 个节点。

我在这里选择了串行方式。由于环境中只有 2 个 Edge 节点，采用串行方式可以确保始终有一个节点处于运行状态并转发南北向（N-S）流量。

![](img_006.webp)

![](img_007.webp)

![](img_008.webp)

我在 NSX 升级过程中观察到的平均升级时间如下，不过不同环境中的时间可能有所差异。

- 每个 Edge 节点——20 分钟
- 每个主机节点——10–15 分钟
- 每个 NSX Manager 集群——30–35 分钟

![](img_009.webp)

LM 升级完成后，GM UI 将如下所示，此时我们就可以继续升级另一个 LM（Site-B）。

![](img_010.webp)

![](img_011.webp)

上传升级包，这可能需要几分钟。

![](img_012.webp)

![](img_013.webp)

完成 Edge/主机等每个模块的升级后，我们会看到一个 **运行后检查（Run Post-Checks）** 选项。这是一项内置功能，用于确认每个模块升级后状态是否正常。

![](img_014.webp)

![](img_015.webp)

Site-B LM 升级完成后，GM UI 将如下所示，此时我们就可以继续升级备用站点的另一个 GM。

![](img_016.webp)

注意：在升级摘要中可以看到，此处没有 Edge/主机，将要升级的是 Global NSX Manager。

![](img_017.webp)

![](img_018.webp)

Standby GM 升级完成后，Active GM 的 UI 将如下所示，我们就可以继续执行最后一步——升级主站点的 Active GM。

![](img_019.webp)

![](img_020.webp)

![](img_021.webp)

![](img_022.webp)

升级完成后，UI 将如下所示，我们可以看到所有站点的 LM 和 GM 前面都显示了最新版本。

![](img_023.webp)

以上就是今天博客的全部内容，后续博客中我们还会讨论一些新话题，敬请关注……！！

PS：欢迎提出任何改进点或建议。
