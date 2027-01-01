---
title: "面向 VMware 的 NetApp VSC 9.7 存储置备"
date: 2021-01-27T18:49:44Z
lastmod: 2021-01-27T18:49:44Z
categories:
  - "storage"
tags: ["存储", "NetApp", "NetApp VSC", "VMware"]
---

作为本系列的第三部分，本文将重点介绍面向 VMware 的 NetApp VSC 9.7 存储置备（Storage Provisioning）。本文接续了[部署 NetApp](https://domalab.com/netapp-vsc-9-7-vmware/) 虚拟设备并运行[首次设置](https://domalab.com/netapp-vsc-9-7-setup-vmware/)的前期准备步骤。该流程的下一步也是最后一部分，是配置并启用 NetApp VSC 插件以与 vCenter 进行通信。这还包括激活 VASA Provider，它允许存储控制器（此处为 NetApp）绕过 vCenter 直接在存储上运行特定指令，从而带来更高的灵活性、可扩展性和性能。现在，所有这些都可以在[家庭实验室（homelab）](https://domalab.com/build-homelab-setup-idea/)中实现，用于测试并深入学习这些功能。本系列目前仅涵盖 VASA 集成。NetApp VSC 9.7 存储设备还可以利用 Storage Replication Adapter (SRA) 和 NFS VAAI 插件。SRA 可与 VMware Site Recovery Manager 等产品配合使用，而 NFS VAAI 插件则专用于 NFS VMware 数据存储。该插件可从 [NetApp](https://netapp.com) 官网额外下载。

## NetApp VSC 9.7 存储置备

在 VMware 上配置 NetApp VSC 9.7 存储时，该插件提供了极其丰富的使用体验。所有最重要的操作均可在 vCenter vSphere Client 中完成。其他管理类操作（如重置证书、重启服务、管理维护用户等）则都可以在 NetApp VSC 控制台中进行。在“概览”>“开始使用”（Overview > Getting Started）部分，提供了发现网络中可用的存储系统（如 [NetApp ONTAP](https://domalab.com/tag/netapp-ontap/)）或手动添加它们的功能。此时，既可以检索信息并使用已在 ONTAP 存储阵列上创建的现有 VMware 数据存储，也可以新建数据存储。该插件非常便捷地提供了仪表板等多种功能来查看和监控数据存储，并提供了指向更多设置和功能的链接。

![domalab.com NetApp VSC 9.7 storage VMware](img_001.webp)

验证 ONTAP 存储阵列与 NetApp VSC 之间连接性的一个好方法是启动“发现”（Discovery）操作，这将在网络上触发一次快速扫描。

![图片](img_002.webp)

作为发现过程的一部分，还会对关联的主机进行重新扫描。

![图片](img_003.webp)

下一步是转到“设置”（Settings）部分，配置用于访问 ONTAP 阵列的默认凭据。因此，现在正是确保凭据保持一致的好时机。在功能方面，控制台还会显示 VASA 和 SRA 的状态。

![domalab.com NetApp VSC 9.7 storage VMware](img_004.webp)

此时，下一步是启用 VASA Provider 并单击“应用”（Apply）使更改生效。直接在设备上访问 NetApp VSC 控制台时，可以检查 VASA 服务的状态，并在需要时重新启动。

![domalab.com NetApp VSC 9.7 storage VMware](img_005.webp)

除了“自动发现”（Auto Discovery）之外，另一种选择是通过指定 VMware vCenter 地址或名称（借助插件注册，此处默认应已存在）、ONTAP 存储集群的名称（单节点或多节点）及其管理员凭据来添加 ONTAP 阵列。

![domalab.com NetApp VSC 9.7 storage VMware](img_006.webp)

在此示例中，还可以添加一个用于灾难恢复（DR）的备用 NetApp ONTAP，并通过同一控制台进行管理。

![图片](img_007.webp)

添加 NetApp ONTAP 存储阵列后，VSC 控制台将显示类似于此界面的内容，最重要的信息一目了然。

![domalab.com NetApp VSC 9.7 storage VMware](img_008.webp)

对于每个添加的存储系统，NetApp VSC 还会显示更多实用的详细信息，例如已配置的网络接口及其用途，以及现有的 VMware 数据存储和在这些存储卷上运行的任何虚拟机。

![domalab.com NetApp VSC 9.7 storage VMware](img_009.webp)

当然，也可以直接从 NetApp VSC 9.7 插件中置备和管理 VMware 数据存储。在这种情况下，可以从同一个位置轻松集中置备基于 iSCSI 和 FC/FCoE 的 NFS、VMFS 以及 vVOL。

![domalab.com NetApp VSC 9.7 storage VMware](img_010.webp)

同样非常有趣的是功能配置文件的使用，这与 VMware 中基于存储策略的管理（Storage Policy Based Management）理念高度一致。这意味着可以基于 SLA 配置文件、加密、重复数据删除等特性来置备数据存储。

![图片](img_011.webp)

最后但同样重要的是，可以选择 ONTAP 磁盘聚合（Disk Aggregate）配置。

![图片](img_012.webp)

在提交配置之前，还会提供一个简要汇总以复核主要详情。

![domalab.com NetApp VSC 9.7 storage VMware](img_013.webp)

总体而言，置备新存储的过程非常直观，并且易于在一个统一位置进行集中管理。在下一篇文章中，我们将介绍将 NetApp VSC 升级至最新补丁的操作步骤。
