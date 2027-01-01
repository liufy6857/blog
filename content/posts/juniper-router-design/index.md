---
title: "Juniper 路由器设计"
date: 2013-01-29T09:50:00.002-05:00
lastmod: 2013-01-29T10:07:35.309-05:00
categories:
  - "network"
tags: ["Juniper", "Junos", "路由", "架构", "网络"]
---

我决定参加 Juniper 认证，以拓宽自己的技术能力，同时也借此重新温习某些主题。
无论你选择哪个专业方向（Enterprise、Service Provider、Security），前提条件都是一样的：通过 JNCIA-Junos 考试学习 Junos。如果你通过该考试，你将能够：

- 理解 Juniper 路由器的内部工作原理
- 使用并配置 Junos 软件
- 维护和监控系统
- 理解路由基础
- 理解路由和过滤规则
- 理解服务质量（QoS）基础

在向你介绍 Junos 及其软件架构之前，理解 Juniper 路由器的设计方式非常重要。Juniper 路由器的控制平面运行在 "Routing Engine (RE)" 上，数据平面通常称为 "Packet Forwarding Engine (PFE)"。下图给出了 RE 和 PFE 及其交互的总体视图。

![图片](img_001.webp)
