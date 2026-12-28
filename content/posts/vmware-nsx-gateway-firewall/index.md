---
title: "VMware NSX —— 网关防火墙"
date: 2023-11-29T09:49:38
lastmod: 2023-12-23T13:59:12
categories:
  - "security"
tags: ["NSX", "防火墙", "安全", "网关"]
params:
aliases:
  - "/posts/VMwareNSX——网关防火墙/"
---
欢迎回来！！

在之前的博客中，我们一直在讨论 VMware NSX 提供的安全功能，今天我们将重点关注 Gateway Firewall。

比如，Gateway Firewall 到底是什么，**在哪里** 执行防火墙规则，**什么时候** 使用它才有意义，以及相关的用例。

Gateway Firewall 实际上就是 NSX 的 **边界防火墙**，用于或可用于处理南北向流量，在 Tier-0 和 Tier-1 网关上均可使用。

需要注意的是，Gateway Firewall 应用于 / 执行在 Tier-0 和 Tier-1 的 **uplink** 上，因此 **只有当网关 uplink 位于流量路径中时，Gateway Firewall 规则才会生效。**

![](img_001.webp)

- 在上方拓扑图所示的南北向通信中，涉及两个 Gateway Firewall：Tier-0-01 和 T1-01。
- 对于这部分流量，可以由其中任意一个来处理，<u>让我们在实验环境中验证一下。</u>

## **不使用 Gateway Firewall 时的南北向通信**

- 能够从 **sa-web-01** 访问 / ping 北向 IP 172.20.10.80
- 以下是此阶段防火墙状态和 traceroute 信息的截图。

![](img_002.webp)

- Tier-0 Firewall：默认规则 – 允许

![](img_003.webp)

- Tier-1 Firewall：默认规则 – 允许

![](img_004.webp)

- 跟踪显示流量通过了 Tier-1 Firewall 和 Tier-0 Firewall。

![](img_005.webp)

## **使用 Gateway Firewall 时的南北向通信**

- Tier-0 Firewall：默认规则 – **拒绝**
- 让我们在 Tier-0 上拒绝默认流量。

![](img_006.webp)

- 我们发现南北向通信现在已被丢弃

![](img_007.webp)

- 通过 traceroute 可以看到，数据包在 Tier-0 处被丢弃。

![](img_008.webp)

- Tier-1 Firewall：默认规则 – **拒绝**
- 让我们在 Tier-1 上也拒绝默认流量。
- 预期是，数据包在向北传输时现在只会在 Tier-1 处被丢弃。

![](img_009.webp)

- 从下面的 traceroute 可以看到，数据包被防火墙规则 ID 4073 丢弃，该规则位于 Tier-1 网关上。

![](img_010.webp)

==============================================================================================================

## **使用 Gateway Firewall 时的东西向通信**

![](img_011.webp)

- 对于连接到同一个 T1 的工作负载，Gateway Firewall 不会参与，因为 uplink 不会出现在数据包路径中。
- 这种情况的解决方案是 DFW。

让我们在实验环境中验证一下。

**保持 Tier-1 和 Tier-0 Gateway Firewall 的所有默认规则为拒绝**，让我们验证上方拓扑所示的通信。

![](img_012.webp)

- Ping sa-web-01/172.168.10.11 >> sa-app-01/172.168.20.11，以及反向 Ping。

![](img_013.webp)

- Traceroute 证实，该通信中没有出现任何网关 uplink，因此不会经过 Gateway Firewall。
- 所以 Gateway Firewall 上是否有默认丢弃规则几乎无关紧要，东西向通信仍然可以正常工作。

![](img_014.webp)

今天的博客就到这里，我们将在后续博客中讨论一些新话题，敬请期待……！！
