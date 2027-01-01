---
title: "【VMware ESXi】新版VMware Host Client独立客户端Beta版现已发布。"
date: 2024-04-18T19:45:00+08:00
lastmod: 2024-09-08T13:57:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "ESXi", "虚拟化", "CLI", "Host Client"]
---

VMware by Broadcom 推出了新的VMware Host Client 独立版客户端（Beta），用于代替[VMware Host Client（Html5）](https://docs.vmware.com/cn/VMware-vSphere/8.0/rn/vmware-host-client-250-release-notes/index.html)来管理ESXi。同时，当前VMware Host Client不再进行功能更新，只解决与 GUI 的安全性或可用性相关的关键问题。

新版客户端是一个 Web 桌面应用程序，可以安装在Mac OS、Windows或Linux上。它可以连接一个或多个旧/新版的ESXi，连接到ESXi时，可以保存连接信息，以便在不同服务器之间切换。客户端用户界面的外观与vSphere Client非常相似。在设备摘要信息界面支持列表和卡片布局，并提供基于字符串的快速筛选。加入[VMware vSphere Beta](https://www.vmware.com/learn/291851_vSphere_Beta_Reg.html)即可获取Beta客户端。

![图片](img_001.webp)

目前Beta 版客户端支持以下功能，由于只是初始版本，只涵盖了主机和虚拟机的基本管理功能，未来会逐步构建并增加网络、存储等更多管理功能。

- 查看主机摘要（检查容量、硬件、配置、性能历史记录）。
- 查看位于ESXi主机上的虚拟机列表。
- 管理虚拟机（电源操作、快照、编辑 VM 设置、打开 VM 控制台）。
- 查看与ESXi主机相关的警报、事件和警告。
- 实时监控与ESXi主机相关的任务。
- 数据存储管理（查看详细信息并增加数据存储容量）。

![图片](img_002.webp)

![图片](img_003.webp)

注意，现在的VMware Host Client主机客户端未来可能会被弃用！在vSphere下一个主要版本（比如vSphere 9）正式发布之前，它也许可以继续使用并得到支持，比如vSphere 8.x中，不过当这个新的独立客户端的功能得到完善并且可以正式启用发布之后，这个内置在ESXi的VMware Host Client可能就会被移除（DCUI应该会继续保留）。

为什么要重建VMware Host Client？这篇文章（[The Future of VMware Host Client](https://core.vmware.com/blog/future-vmware-host-client)）解释了其原因，我下面摘录了其中一部分内容：

- 现有的VMware Host Client 的 UI 组件是使用 Angular JS Web 框架构建的，该框架的最新稳定版本 1.7 已于 2018 年 6 月 30 日进入[长期支持](https://docs.angularjs.org/misc/version-support-status)阶段。实际上，从 2022 年 1 月 1 日起，Google 将不再支持 Angular JS。Angular 框架的后续版本（Angular 4 及更高版本）与 Angular JS 不兼容。为了保持 VMware Host Client 的可支持性和稳定性，VMware 不能依赖对较新版本的框架的更新。
- 为了应对依赖不受支持的技术的威胁，VMware 开始将主机客户端的 UI 组件从 Angular JS 迁移到最新版本的 Angular Web 框架 （Angular 9）。迁移将消除对 Angular JS 相关技术的依赖，并将用最新版本的 Clarity 平台 （Clarity 3） 取代这些技术。

这让我想起早期基于C#的Host客户端和基于Adobe Flex的vSphere Web Client客户端。也许VMware Host Client的移除可以增加对ESXi主机资源的利用以及减少补丁的修复，或者在没有vCenter的情况下，增强对独立 ESXi主机的管理（比如同时有多台主机）。不管怎么说，顺应时代潮流吧，未来已来，让我们拭目以待~

参考：[The Beta release of the new VMware Host Client is available](https://blogs.vmware.com/code/2024/04/05/the-beta-release-of-the-new-vmware-host-client-is-available/)
