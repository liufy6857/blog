---
title: "NSX 身份防火墙（IDFW）"
date: 2023-08-31T23:03:28
lastmod: 2023-09-01T12:01:17
categories:
  - "security"
tags: ["NSX", "身份防火墙", "IDFW", "安全"]
params:
aliases:
  - "/posts/NSX身份防火墙（IDFW）/"
---
欢迎回来！！

在这篇博客中，我们将讨论 NSX 身份防火墙（Identity Firewall，简称 IDFW），并实现其中一个规则。

**以下是本文将要讨论的高层要点。**

- 什么是 IDFW？
- 何时使用 IDFW？
- 如何启用它？
- 编写一条 IDFW 规则。
- 验证

## 什么是 IDFW

- IDFW 增强了传统防火墙，使其能够基于身份编写防火墙规则。
- 我们可以集成 Active Directory，并将同一 AD 中的用户或组用于防火墙规则定义。
- 在防火墙规则中，用户身份<u>只能用作源，不能用作目标</u>。
- 仅适用于分布式防火墙，不适用于网关防火墙。
- Active Directory / LDAP 是前提条件，因为在创建防火墙规则时，我们会将其用于源字段。

## 何时使用 IDFW

- 我看到的一个主要用例是管理需要多个用户同时登录的环境，例如 VDI 会话、RDSH、跳板机（Jump Server）。
- 我们可以通过 AD 组来筛选访问需求，例如允许 Group X 访问目标机器，但不允许 Group Y 访问。

## 启用身份防火墙

默认情况下 IDFW 处于禁用状态，我们需要通过以下选项启用它。

**安全（Security）> 分布式防火墙（Distributed Firewall）> 操作（Actions）> 常规设置（General Settings）> 身份防火墙状态（Identity Firewall Status）> 开启（ON）**

![](img_001.webp)

![](img_002.webp)

![](img_003.webp)

启用 IDFW 后，我们可以选择在特定集群和独立主机上启用它。

在我们的用例中，仅在 compute-cluster 上启用了它。

![](img_004.webp)

## **添加 Active Directory 域**

- 添加 Active Directory 是 IDFW 的前提条件，因为我们会将用户或组用于防火墙规则的源字段。

![](img_005.webp)

![](img_006.webp)

![](img_007.webp)

## 创建身份防火墙规则

- 集成 AD 后，我们就可以继续创建 IDFW 规则了。
- 让我们在 **NSX 清单（NSX inventory）** 中创建一个名为 developers 的用户组，该组已存在于我们集成的 AD 中。
- 将其添加到 NSX 清单的目的是为了在 DFW 规则中引用这个组。

![](img_008.webp)

![](img_009.webp)

![](img_010.webp)

![](img_011.webp)

![](img_012.webp)

## 创建 IDFW 策略

- 让我们创建一个策略，对属于 **developers AD 组**的用户**阻止 SSH 流量**。
    - **规则定义：** 如果**属于 Developers AD 组的用户**访问**任意目标**的 **TCP 22 / SSH**，该访问将被拒绝。

![](img_013.webp)

![](img_014.webp)

![](img_015.webp)

![](img_016.webp)

## 验证

- 添加了以下拓扑以便参考。
- 在我们的测试中，源机器是 VM-Win10，它可以是 VDI 或跳板机。
- 需求是：如果**来自 developers 组的用户**登录到此跳板机，并访问 VM-SA-Web-01 的 TCP 22/SSH 端口，则**应被拒绝**，而其他服务仍可访问；我们已使用 ICMP 进行测试，结果正常。
- 但是，在同一台跳板机上，如果是不属于 developers 组的其他用户通过 SSH 访问同一台服务器，则可以正常工作。

![](img_017.webp)

- 来自 **Developers 组的用户无法从 VM-Win10 SSH** 到 172.168.10.11 / VM-sa-web-01。
- ICMP 仍然可以正常工作。

![](img_018.webp)

- **非 Developers 组的用户能够从 VM-Win10 SSH** 到 172.168.10.11 / VM-sa-web-01。
- ICMP 仍然可以正常工作。

![](img_019.webp)

![](img_020.webp)

- 让我们暂时禁用当前规则，并使用 Developers 组的用户重新测试。

![](img_021.webp)

- 现在，**Developers 组的用户能够从 VM-Win10 SSH** 到 172.168.10.11 / VM-sa-web-01，符合预期结果。

![](img_022.webp)

以上就是今天博客的全部内容，后续博客中我们还会讨论一些新话题，敬请关注……！！

PS：欢迎提出任何改进点或建议。
