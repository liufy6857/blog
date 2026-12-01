---
title: "确定 View 连接服务器是独立连接服务器还是副本连接服务器？"
date: 2023-07-17T14:27:16
categories:
  - "virtual-desktop"
tags: ["虚拟化", "CSV", "Horizon", "VMware", "注册表", "虚拟桌面"]
params:
  original_url: "https://omom.cc:4433/?p=2971"
aliases:
  - "/posts/确定-view-连接服务器是独立连接服务器还是副本连接服务器/"
---
如果出于任何原因需要确定 VMWare View 连接服务器的特定实例是作为独立服务器还是副本服务器安装，可以通过查看注册表来实现。

在` HKEY_LOCAL_MACHINE\Software\VMware,Inc.\VMware VDM `中，值 `ServerInstanceType `将指示 CS 的类型：

`1 = 独立/第一个 CS `
`2 = 副本 CS`

请注意，这并不重要，因为它们之间的唯一区别是它们是设置新的 ADAM 实例还是连接到现有实例。安装 VCS 后，它们是相同的。
