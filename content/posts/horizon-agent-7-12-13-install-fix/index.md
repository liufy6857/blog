---
title: "在Windows 7安装Horizon Agent 7.12和7.13失败的解决方法"
date: 2021-12-25T12:30:06
lastmod: 2021-12-25T12:31:21
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "Horizon View", "View", "虚拟桌面"]
params:
aliases:
  - "/posts/在windows-7安装horizon-agent-7-12和7-13失败的解决方法/"
---

## 问题现象

在 64 位 Windows 7 （集成 SP1）补丁的虚拟机安装 Horizon Agent 7.12 或者 7.13 的时候，可能会失败，如图 1、图 2、图 3 所示。
![](/blog/images/2021/12/25/DpeDoX.webp)
图 1 Windows 7 企业版
![](/blog/images/2021/12/25/oDAwRD.webp)
图 2 安装 Horizon Agent 7.12
![](/blog/images/2021/12/25/l1zxYQ.webp)
图 3 安装失败

## 解决方法

对于这个问题，在 Windows 7 上启用 Windows Update 服务，安装 `Windows6.1-KB3033929-x64.msu` 补丁即可解决。安装完[KB3033929 补丁](https://www.microsoft.com/zh-CN/download/details.aspx?id=46148)之后重新启动虚拟机。
![](/blog/images/2021/12/25/eEC9gF.webp)
图 4 启用 Windows Update 服务
![](/blog/images/2021/12/25/f3VAOw.webp)
图 5 安装 KB3033929 补丁
再次安装 Horizon Agent 7.12，安装成功，如图 6、图 7 所示。
![](/blog/images/2021/12/25/8PCXSZ.webp)
图 6 安装完成
![](/blog/images/2021/12/25/eHjVUK.webp)
