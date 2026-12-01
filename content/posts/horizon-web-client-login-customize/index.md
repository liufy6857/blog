---
title: "Horizon Web客户端自定义"
date: 2023-08-21T15:23:14
lastmod: 2023-08-21T17:05:05
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "VDI", "web", "虚拟桌面"]
params:
  original_url: "https://omom.cc:4433/?p=3007"
aliases:
  - "/posts/horizon-web客户端自定义-3007/"
---
过去我们讨论过如何自定义 Horizon Web Client 登录页面。通常，当您登录时，系统会询问您是继续使用Web客户端还是下载Windows客户端，如果需要，我们可以省略此页面。
为此，您需要更改以下值：
`enable.download=true`


此参数位于连接服务器文件夹 `C：\ProgramData\VMware\VDM\portal 中的 portal-links-html-access.properties` 文件中，如果您有连接服务器集群，则必须在所有服务器上执行切换
