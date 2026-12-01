---
title: "在Windows 7安装Horizon Agent 7.12和7.13失败的解决方法"
date: 2021-12-25T12:30:06
lastmod: 2021-12-25T12:31:21
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Agent", "Horizon", "Horizon View", "View", "安装失败", "虚拟桌面"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2183"
aliases:
  - "/posts/在windows-7安装horizon-agent-7-12和7-13失败的解决方法/"
---
在64位Windows 7 （集成SP1）补丁的虚拟机安装Horizon Agent 7.12或者7.13的时候，可能会失败，如图1、图2、图3所示。
![](/blog/images/2021/12/25/DpeDoX.png)
图1 Windows 7 企业版
![](/blog/images/2021/12/25/oDAwRD.png)
图2 安装Horizon Agent 7.12
![](/blog/images/2021/12/25/l1zxYQ.png)
图3 安装失败
对于这个问题，在Windows 7上启用Windows Update服务，安装Windows6.1-KB3033929-x64.msu补丁即可解决。安装完[KB3033929补丁](https://www.microsoft.com/zh-CN/download/details.aspx?id=46148)之后重新启动虚拟机。
![](/blog/images/2021/12/25/eEC9gF.png)
图4 启用Windows Update服务
![](/blog/images/2021/12/25/f3VAOw.png)
图5 安装KB3033929补丁
再次安装Horizon Agent 7.12，安装成功，如图6、图7所示。
![](/blog/images/2021/12/25/8PCXSZ.png)
图6 安装完成
![](/blog/images/2021/12/25/eHjVUK.png)
