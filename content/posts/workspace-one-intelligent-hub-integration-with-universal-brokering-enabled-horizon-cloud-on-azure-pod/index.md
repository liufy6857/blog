---
title: "启用了 Universal Broker 的 Horizon Cloud 环境与 Workspace ONE Intelligent Hub 的集成"
date: 2020-11-25T03:41:50
lastmod: 2020-11-26T12:06:54
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Microsoft Azure", "Workspace ONE Access", "单点登录"]
---

根据 2020 年 11 月 4 日的更新，Horizon Cloud Universal Broker 支持与 Workspace ONE Hub Services 和 Workspace ONE Access Cloud 集成。集成后，通过 Universal Broker 代理的虚拟桌面和远程应用分配现在可以自动同步到 Workspace ONE Intelligent Hub 目录，并可在 Web 浏览器的 Hub 目录中供最终用户查看和启动。与旧版 Workspace ONE Access 与 Horizon Cloud 的集成不同，与 Intelligent Hub 集成时无需创建 Virtual App Collection。

在本文中，我将逐步指导如何将 Workspace ONE Hub Services 与 Azure 上的 Horizon Cloud 集成。

在配置了 Universal Broker 并已与 Workspace ONE Access 及 Intelligent Hub 服务集成的 Horizon Cloud 环境中，各组件的高层架构与通信流如下图所示。

![图片](img_001.webp)

通信流的详细说明可在[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-F36B79F8-90D3-46EA-B826-247641E463E6.html)找到。

## 先决条件

-Horizon Cloud on Azure 租户已启用 Universal Broker 功能

-Workspace ONE Access Cloud 租户（可选）。可以从 Horizon Cloud 管理界面创建新的云租户

-一台用于安装 Workspace One Access Connector 的 Windows Server 机器

-Workspace ONE Access Connector 软件版本 19.03.0.1 或 20.10。

<strong>注意：</strong> Universal Broker 不支持本地部署的 Workspace ONE Access 租户。[自 2020 年 11 月 4 日[发布](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-31C7340C-3021-444A-A231-F91995E41261.html)起]

## 在 Horizon Cloud 管理控制台中启用 Universal Brokering

1. 登录 Horizon Cloud on Azure 管理界面 > [Settings] > [Broker]，确认 Universal Broker 功能已启用。

如果您的 Horizon Cloud 环境中未启用 Universal Broker 功能，请按照此[链接](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-ABB21FBD-8CE9-4FA8-A658-7FC0996F7718.html)操作。

![图片](img_002.webp)

## 在 Horizon Cloud 中配置 Workspace ONE Access 云租户

2. 在 Horizon Cloud 管理界面中，导航到 [Settings] > [Access]。

如果您已有 Workspace ONE Access Cloud 租户，请从步骤 #6 继续。如果没有，请在 “ 1. Provide Workspace ONE Access Cloud Tenant” 部分的下拉菜单中选择 [Request new cloud tenant]，提供所有必需信息 > [Next]。

![图片](img_003.webp)

![图片](img_004.webp)

3. 选择 [Next] 继续。

![图片](img_005.webp)

4. 打开 [Require Intelligent Hub App]（可选）旁边的切换按钮，然后选择 [ACTIVATE]。

![图片](img_006.webp)

5. 确认您的 Workspace ONE Access Cloud 租户已成功配置。

![图片](img_007.webp)

6. 如果您已有 Workspace ONE Access Cloud 租户，请导航到 [Settings] > [Access]，在 “ 1. Provide Workspace ONE Access Cloud Tenant” 部分的下拉菜单中选择 [Add existing cloud tenant] > 提供所需信息，并按照屏幕上的说明继续。

![图片](img_008.webp)

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_009.webp)

注意：[Require Intelligent Hub App] 旁边的切换开关用于强制用户使用 Workspace ONE Access。如果启用此开关并启动 Universal Broker FQDN，将重定向到 Workspace ONE Access Hub 目录。

## 配置 Workspace ONE Access Intelligent Hub 和 Workspace ONE Access Connector 20.10。

7. 登录在步骤 #5 中创建的 Workspace ONE Access 管理控制台。在我的示例中为 <em>https://hcsazure.hwslabs.com/SAAS/login/0</em>

![图片](img_010.webp)

8. 导航到 [Identity & Access Management] > [Setup] > [NEW] > [Next]

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

9. 创建密码文件以下载配置文件，然后选择 [DOWNLOAD CONFIGURATION FILE] > [Next] > [Close]。

该配置文件将在安装 Workspace ONE Access 连接器 20.10.x 时使用。

![图片](img_014.webp)

![图片](img_015.webp)

![图片](img_016.webp)

10. 确认 Workspace ONE Access Connector 安装程序版本，并将其安装到您为连接器机器准备的 Windows Server 上。

请阅读[说明](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-DEC9A12A-D3BA-497A-A930-E1174F9E26D2.html)，以选择适当版本的 Workspace ONE Access 连接器。

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

![图片](img_026.webp)

![图片](img_027.webp)

![图片](img_028.webp)

11. 配置目录、组和用户。

在继续配置目录之前，请确认连接器状态。

![图片](img_029.webp)

导航到 [Identity & Access Management] > [manage] > [Add Directory] > [Add Active Directory Over LDAP/IWA]。

![图片](img_030.webp)

提供所需信息（1-9）> 选择 [Save and Next] > [Next]

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

定义需要访问 Horizon Cloud 桌面/应用资源的用户组 > [Next]。

![图片](img_035.webp)

指定用户 DN > [Test] > [Next]。

![图片](img_036.webp)

选择 [Save] > [Sync Directory]，并确认同步日志。

![图片](img_037.webp)

![图片](img_038.webp)

验证目标用户和组已正确同步。

![图片](img_039.webp)

![图片](img_040.webp)

12. 配置用户属性。

导航到 [Identity and Access Management] > [Setup] > [User Attributes]，添加 netBios、objectGuid、sid（区分大小写）> Save。

更多信息可在[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-DEC9A12A-D3BA-497A-A930-E1174F9E26D2.html)找到。

![图片](img_041.webp)

13. 配置映射属性。

导航到 [Identity and Access Management] > [Manage] > 从列表中选择您的目录。在我的示例中为 <em>“Example.local”</em>。

![图片](img_042.webp)

选择 [Sync Settings] > [Mapped Attributes]，提供所需信息（1-4）> [Save]。

![图片](img_043.webp)

![图片](img_044.webp)

14. 配置访问策略。

导航到 [Identity and Access Management] > [Policies] > [default_access_policy_set] > [Edit]

![图片](img_045.webp)

![图片](img_046.webp)

![图片](img_047.webp)

在 “2. Configuration” 部分选择 [ALL RANGES]

![图片](img_048.webp)

设置策略规则 > [Save] > [Next] > Save。

![图片](img_049.webp)

![图片](img_050.webp)

![图片](img_051.webp)

## 连接测试

15. 从您选择的浏览器访问 Workspace ONE Access 用户门户（在我的示例中为 <em>“https://hcsazure.hwslabs.com”</em>），并使用 Active Directory 用户名和密码登录。

![图片](img_052.webp)

16. 导航到 [Apps]，确认 Horizon Cloud POD 中已授权给用户的桌面和/或应用出现在列表中。在我的示例中，有 2 个桌面已授权给该用户。

![图片](img_053.webp)

17. 从浏览器或 Horizon Client 启动桌面。

![图片](img_054.webp)

18. 确认您能够成功启动桌面。如地址栏所示，用户被重定向到 Universal Broker FQDN。

![图片](img_055.webp)

视频片段 — 从浏览器中的 Workspace ONE Access Hub 启动 Horizon Cloud 桌面。

[返回顶部](https://www.sharingforbetter.net/workspace-one-intelligent-hub-integration-with-universal-brokering-enabled-horizon-cloud-on-azure-pod/)
