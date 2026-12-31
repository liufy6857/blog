---
title: "VMware NSX Federation —— 第 2 部分"
date: 2022-12-07T21:59:15
lastmod: 2022-12-15T21:19:42
categories:
  - "network"
tags: ["NSX", "Federation", "多站点", "网络"]
series: ["VMware NSX Federation"]
series_order: 2
params:
aliases:
  - "/posts/VMwareNSXFederation——第2部分/"
---
欢迎回来！

在上一篇博客中，我们讨论了 Federation 的基础知识和关键概念，今天我们将进一步探讨，看看如何实施 Federation，例如……

- 将某个站点/位置提升为 Active、Standby。
- 添加 On-Prem 位置。

**注意事项**——

- 我们有 2 个物理站点，希望将 location-1 作为 Active，location-2 作为 Stand-by
- 因此，GM Active 集群将属于 location-1，GM Standby 集群将属于 location-2；值得注意的是，LM 集群始终处于 Active 状态。
- 由于我们要讨论 Federation 的部署步骤，前提自然是本地站点/LM 已经就绪，并且 GM 集群也已在两个站点部署完成。

![](img_001.webp)

现在我们将进一步讨论并实施以下几点。

1. 将 Site-1/Location-1 的 GM 配置为 Active
2. 将 Site-2/Location-2 的 GM 配置为 Standby
3. 添加 On-Prem Site-1/location-1 的 LM
4. 添加 On-Prem Site-2/location-2 的 LM

=======================================================

1. 登录到 Primary 站点/Active GM VIP。

进入以下路径，将 Site-1 配置为 Active。

System > Location Manager > Make Active

![](img_002.webp)

可能需要几分钟才能完成操作，完成后我们将看到该站点变为 **Active**。

可以忽略为 HA 添加 standby GM 的警告。（因为我们会在接下来的步骤中完成该操作）

![](img_003.webp)

2. 从同一个 Active GM VIP 进行操作

System > Location Manager > Add Stand By

![](img_004.webp)

这一步需要提供 standby GM 的所有详细信息，例如……

名称、FQDN/IP、凭据，以及最重要的 **Thumbprint**。

![](img_005.webp)

要获取 Thumbprint：

- 登录 NSX Manager（在本例中为 Secondary GM VIP）
- 运行命令——**get certificate api thumbprint**
- 复制 Thumbprint 以便使用

使用以上所有信息，将 location-2 注册为 standby。

![](img_006.webp)

可能需要几分钟才能完成操作，完成后我们将看到该站点变为 standby。

![](img_007.webp)

3. 添加 ON-PREM Site-A

进入以下路径添加 Site-A

System > Fabric > Add On-Prem locations

![](img_008.webp)

![](img_009.webp)

要获取 Thumbprint：

- 登录 NSX Manager（在本例中为 LM-1 VIP）
- 运行命令——**get certificate api thumbprint**
- 复制 Thumbprint 以便使用

使用以上所有信息注册 LM-1。

![](img_010.webp)

![](img_011.webp)

可以忽略 Site-A-LM 站点上 Local Manager 的“Default transport zone not found”错误，该错误会在 Local Manager 与 Global Manager 同步完成后消失。

Site-A-LM 需要 5 分钟才能与 Global Manager 完全同步，并将状态变为绿色。

![](img_012.webp)

4. 添加 ON-PREM Site-B（以类似方式添加另一个位置）

进入以下路径添加 Site-B

System > Fabric > Add On-Prem locations

![](img_013.webp)

要获取 Thumbprint：

- 登录 NSX Manager（在本例中为 LM-2 VIP）
- 运行命令——**get certificate api thumbprint**
- 复制 Thumbprint 以便使用

使用以上所有信息注册 LM-2。

![](img_014.webp)

一旦两个位置都已添加，现在我们可以仅通过 Active GM VIP 看到 Site-A LM 与 Site-B LM，并且也可以切换到它们进行任何本地配置。

![](img_015.webp)

今天的博客就到这里。下一篇博客我们将讨论“**将本地对象导入 Global Manager**”以及“**Remote Tunnel End-Points**”。

附：欢迎提出任何改进意见或建议。
