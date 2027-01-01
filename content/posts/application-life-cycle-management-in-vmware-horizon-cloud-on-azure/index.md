---
title: "Azure 上 VMware Horizon Cloud 的应用生命周期管理"
date: 2021-04-13T15:32:19
lastmod: 2021-04-13T15:32:24
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Microsoft Azure", "应用发布", "自动化"]
---

## 简介

VMware “App Volumes”管理应用程序的整个生命周期，包括打包、更新和停用应用程序。最初，App Volumes 功能仅在 Horizon Enterprise 本地部署中受支持，但根据 Horizon Cloud Service（HCS）2021 年 3 月 25 日的[发行说明](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/rn/horizon-service-relnotes.html)，该功能现已在 Azure 上的 HCS 中正式支持 Windows 10 企业版单会话和多会话桌面。

与 Horizon Enterprise 不同，App Volumes 基础设施组件构建在 HCS POD 管理器内部，无需手动部署 App Volumes 基础设施（如 App Volumes Manager、App Volumes 数据库和存储）。App Volumes 利用 Microsoft Azure PostgreSQL 托管服务满足数据库需求。此外，用于存储和交付应用程序的 App Volumes 文件共享会在 HCS POD 部署期间自动预配。

App Volumes 控制台无缝集成到 HCS Universal Console 中。我们可以在同一控制台中管理桌面和应用程序。App Volumes Agent 的安装也集成到 Horizon Cloud 镜像创建工作流中。

在 Horizon Universal Console 中有两种打包应用程序的方式：创建新的应用程序包或导入现有的应用程序包。在本文中，我将提供从 Horizon Universal Console 创建新应用程序包的分步指导。

## Azure 上 HCS 中 App Volumes 的逻辑架构

![图片](img_001.webp)

## App Volumes 的先决条件

在开始创建应用之前，请确认您的 POD 满足以下要求。详细信息可以在[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-9F38E65E-B522-46E8-8BB1-C4C97B9282CF.html#GUID-9F38E65E-B522-46E8-8BB1-C4C97B9282CF)找到。

- Horizon Cloud POD 版本为 3.1（清单版本 2298.0）或更高版本。
- 已配置 Broker（单 POD Broker 或 Universal Broker）。
- 已配置 Unified Access Gateway。
- 已完成 Active Directory 域注册。
- 已允许 App Volumes 所需的防火墙端口。
- 确认 Horizon Universal Console 中 Setting > Capacity > POD > Detail 下的 Fileshare 字段。
- 确认您的 POD 中有已安装 App Volumes Agent 的镜像。

## Horizon Cloud 中 App Volumes 的已知限制

当前 Azure 上的 HCS 发行版中，App Volumes 存在一些限制。详细信息可以在[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-B65DE898-616E-4555-A988-478E958AA1F1.html)找到。

## 创建应用程序和包以及 AV 应用分配

1. 登录 Horizon Cloud Universal Console > [Inventories] > [Application] > [New] > 从下拉列表中选择 [Create]。

![图片](img_002.webp)

![图片](img_003.webp)

2. 选择 [New]，填写应用程序和包的名称。选择 POD Name、Image，然后单击 [Save]。

<em>注意：此处选择的镜像用于创建应用捕获虚拟机。</em>

![图片](img_004.webp)

3. 确认应用程序名称和状态。单击应用程序名称。

![图片](img_005.webp)

4. 将鼠标指针悬停在状态图标上方，确认状态为“Desktop creating in progress”。此过程会创建应用捕获机器（步骤 5）。

![图片](img_006.webp)

5. 导航到 [Assignments] > [VDI Desktops & Apps]，确认名称以 appcapture 开头的分配正在进行中。单击分配名称上方，确认分配摘要。

![图片](img_007.webp)

![图片](img_008.webp)

<em><strong>注意</strong>：分配的位置会有所不同，如下所述。</em>

- 如果您在 <strong>Settings</strong> > <strong>Broker</strong> 中选择了 <strong>Single-Pod Broker</strong>，这些分配会出现在 <strong>Assignments</strong> > <strong>Desktops & Apps</strong> 中。
- 如果您在 <strong>Settings</strong> > <strong>Broker</strong> 中选择了 <strong>Universal Broker</strong>，并且分配基于非多云分配，则它们会出现在 <strong>Assignments</strong> > <strong>RDSH Desktops & Apps</strong> 中。
- 如果您在 <strong>Settings</strong> > <strong>Broker</strong> 中选择了 <strong>Universal Broker</strong>，并且分配基于多云分配，则它们会出现在两个位置：<strong>Assignments</strong> > <strong>VDI Desktops & Apps</strong> 和 <strong>Assignments</strong> > <strong>RDSH Desktops & Apps</strong>。
- 当分配同时出现在两个位置时，名称会略有不同。<strong>Assignments</strong> > <strong>RDSH Desktops & Apps</strong> 中的分配名称会附加一个额外的字母数字字符串。例如，在 <strong>Assignments</strong> > <strong>VDI Desktops & Apps</strong> 中名称为 `appcapture1234` 的分配，在 <strong>Assignments</strong> > <strong>RDSH Desktops & Apps</strong> 中的名称将类似于 `appcapture1234-5ab6c789`。

![图片](img_009.webp)

![图片](img_010.webp)

6. 导航到 [System Activity] 选项卡，确认应用捕获机器正在部署。这最多需要 20 分钟才能准备好进行应用捕获。

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

7. 导航到 [Desktop] 选项卡，确认机器状态为绿色且 Agent 为活动状态。同时确认已将某个用户分配到 appcapture 分配中的其中一台机器。该用户与登录 HCS Universal Console 所用的用户相同。在本例中用户名为“tadmin”。

![图片](img_014.webp)

8. 导航到 [Inventory] > [Application] > 单击您在步骤 2 和 3 中创建的应用程序名称。

![图片](img_015.webp)

9. 将鼠标指针悬停在包状态上方，确认“Desktop ready for application capture”。

![图片](img_016.webp)

10. 选择包并单击 [START CAPTURE]。

![图片](img_017.webp)

11. 您将被重定向到显示登录窗口的新浏览器选项卡（即 app blast portal）。使用用户名和密码登录并启动捕获机器。

注意：从这里开始，您将访问应用捕获机器，需要在该机器上使用登录 HCS Universal Console 时所用的用户名和密码进行登录。即您在步骤 7 中确认的用户名。

![图片](img_018.webp)

12. 您将看到 App Volumes 捕获弹出消息。在完成应用程序安装之前，请勿关闭此消息。

![图片](img_019.webp)

<em>注意：如果已登录用户没有管理权限，您将看到以下消息。用户需要具有本地管理员或域管理员权限才能安装应用程序。</em>

![图片](img_020.webp)

13. 完成应用程序安装。

![图片](img_021.webp)

14. 应用程序安装完成后，在弹出消息上单击 [Yes]。

![图片](img_022.webp)

![图片](img_023.webp)

15. 单击 [OK] 后，应用捕获机器会重新启动。浏览器上的桌面会话将断开连接。

![图片](img_024.webp)

16. 等待 1-2 分钟，直到捕获机器重新启动，然后从 app blast portal 重新启动捕获机器。在显示打包成功消息的弹出窗口上单击 [OK]。

![图片](img_025.webp)

![图片](img_026.webp)

17. 返回 HCS Universal Console > [Inventory] > [Application] > 选择您先前在步骤 2 和 3 中创建的应用程序名称 > 选择步骤 4 中的包名称，确认阶段为“Packaged”。

![图片](img_027.webp)

单击包名称以确认应用程序包的详细信息，即名称、版本、发布者等。

![图片](img_028.webp)

18. 创建应用程序分配。

导航到 [Assign Desktop & Apps] > [VDI & App Volumes] > 单击 [NEW] 旁边的下拉按钮 > 选择 [App Volumes]，并按照屏幕上的说明操作。

![图片](img_029.webp)

![图片](img_030.webp)

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

19. 确认新创建的 App Volumes 应用程序存在于列表中，状态为“绿色勾选”，配置为“Complete”。

![图片](img_035.webp)

<strong>视频片段——应用程序打包与应用程序交付验证。</strong>

[返回顶部](https://www.sharingforbetter.net/application-life-cycle-management-in-vmware-horizon-cloud-on-azure/)
