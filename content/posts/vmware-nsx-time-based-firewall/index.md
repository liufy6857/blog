---
title: "VMware NSX —— 基于时间的防火墙"
date: 2023-10-31T20:02:19
lastmod: 2024-01-16T07:25:42
categories:
  - "security"
tags: ["NSX", "防火墙", "安全", "访问控制"]
params:
aliases:
  - "/posts/VMwareNSX——基于时间的防火墙/"
---
欢迎回来！！

在上一篇博客中，我们讨论了 NSX Identity Firewall（也称为 IDFW），今天我们将讨论 **基于时间的防火墙（Time-based Firewall）**，并实现它的一个用例。

借助基于时间的防火墙规则，VMware NSX 安全管理员可以根据时间窗口管理流量，也就是说，一条防火墙规则只在特定时间段内生效。

一个用例可以是：你们将某些维护工作外包给了某个团队，该团队只会在非工作时间操作特定系统，其他时间访问权限会被收回。

在本篇博客中，我们将讨论关于基于时间的防火墙你需要了解的一切，例如：

- 使用此功能时需要牢记的要点。
- 先决条件。
- 一个用例的实现。

## 要点-

- 时间窗口应用于防火墙策略及其下的规则。
- 一个防火墙策略只能应用一个时间窗口；如果同一规则需要不同的时间窗口，则需要为同一规则添加多个策略，并分别设置不同的时间窗口。
- 同一个时间窗口可以在不同的防火墙策略中重复使用。
- 时间窗口的最小时间间隔为 30 分钟。
- 时间窗口既可应用于 DFW，也可应用于 Gateway Firewall。
- 该功能在 Global Manager 上同样可用。（从 4.0.1 开始）

## 先决条件-

- 既然讨论的是基于时间的策略，那么具备 NTP（Network Time Protocol）同步就很有必要，就像在 Identity Firewall 中 AD/IDAM 是先决条件一样——我们在之前的博客中已经讨论过。
- 当然，NSX 平台应已部署并正常运行。😉
- NTP 服务应在数据面 / ESX 和 KVM 上运行。

## 实现-

让我们配置一条规则并进行验证。

- **在 ESXi 上验证 NTP 状态。**

> ***cat /etc/ntp.conf***		// 获取 NTP 服务器详情
>
> */etc/init.d/ntpd status* 	// 获取 NTP 服务状态
>
> date				// 获取 ESX 主机当前时间

![](img_001.webp)

![](img_002.webp)

- **配置基于时间的分布式防火墙规则**

安全性 > 分布式防火墙 > 添加策略 > 添加时间窗口

![](img_003.webp)

![](img_004.webp)

![](img_005.webp)

![](img_006.webp)

![](img_007.webp)

> <var>注意：</var> 时间窗口**只能接受 30 分钟的间隔。**

![](img_008.webp)

**在维护窗口策略下添加规则** – 用于 <u>拒绝 Web-APP 的 SSH 流量</u>

![](img_009.webp)

- **在“拒绝 SSH 时间窗口”开始前的连通性** – 我们可以看到 sa-web-01 机器既能 ping 通，也能 SSH 到 sa-app-01 机器。

![](img_010.webp)

- **在“拒绝 SSH 时间窗口”期间的连通性 –** 我们可以看到 sa-web-01 机器能够 ping 通 sa-app-01，**<u>但无法再 SSH。</u>**

![](img_011.webp)

- **在“拒绝 SSH 时间窗口”结束后的连通性 –** SSH 连接已恢复，因为目前没有适用的拒绝规则。

![](img_012.webp)

- **通过 CLI 验证基于时间的分布式防火墙规则**

以下命令可用于在 ESXi 主机上验证 DFW 规则。

- summarize-dvfilter			// 检查特定 vmnic / .vmk 上的 DFW 规则
- vsipioctl getrules -f nic-530730-eth0-vmware-sfw.2  // 检查特定 vmnic 上的规则 ID
- vsipioctl getfwconfig -f nic-530730-eth0-vmware-sfw.2  // 检查防火墙规则的时间窗口

![](img_013.webp)

![](img_014.webp)

![](img_015.webp)

今天的博客就到这里，我们将在后续博客中讨论一些新话题，敬请期待……！！
