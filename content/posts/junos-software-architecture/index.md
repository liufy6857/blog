---
title: "Junos 软件架构"
date: 2013-02-03T12:49:00.000-05:00
lastmod: 2013-02-03T12:49:08.516-05:00
categories:
  - "network"
tags: ["Juniper", "Junos", "架构", "网络"]
---

在深入剖析 Packet Forwarding Engine 之后，我又回到了 Junos 软件这个话题。

 这一次，我向大家展示一张总结 Junos 软件架构的示意图。

 要点如下：
 - Junos 软件基于 FreeBSD
 - 软件架构由多个进程或"守护进程"（Daemon）组成
 - 如果某个进程发生故障，不会影响路由器的整体运行
 - Junos 由多个"软件包"（package）组成，其中包含路由器特有的文件和功能

 详细内容请参看下面的示意图。

![图片](img_001.webp)
