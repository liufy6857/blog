---
title: "部署已发布的桌面和应用程序"
date: 2022-11-29T11:34:22Z
lastmod: 2022-11-29T11:34:22Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

在上一篇文章中，我配置了基于桌面的桌面池，现在我将向您展示如何设置基于会话的池，以提供桌面会话并向多名用户交付应用程序。Horizon 使用 Microsoft 远程桌面服务 (RDS) 向用户提供桌面和应用程序会话。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆 (Instant-Clone) 桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [<strong>部署已发布的桌面和应用程序</strong>](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆 (Instant-Clone) 桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## 创建 RDS 场 (Farm)

要部署已发布的应用程序和桌面，需要满足以下前提条件：

- 您需要创建一台经过优化的<strong>虚拟机</strong>，包括 Windows 系统，并安装所需的 VMware Agent 和应用程序。该虚拟机还必须安装 RDS 角色及相应的角色服务。请参考以下主题：[准备 RDS 主机黄金映像虚拟机](https://docs.vmware.com/en/VMware-Horizon/2006/published-desktops-applications/GUID-2179AA0D-0D16-4A0C-9D4C-EB9D06471924.html#GUID-2179AA0D-0D16-4A0C-9D4C-EB9D06471924)和[为远程桌面服务 (RDS) 主机使用准备 Windows Server 操作系统](https://docs.vmware.com/en/VMware-Horizon/2006/published-desktops-applications/GUID-BE8D8285-9FEF-405F-84BA-6DB5EEAA71B8.html)。（稍后我将发布逐步创建此类虚拟机的文章）
- 为该虚拟机创建快照
- [Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [即时克隆域管理员 (Instant Clone Domain Administrator)](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Active Directory OU](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- 虚拟机文件夹（可选）– vCenter Server 清单中的特定虚拟机文件夹有助于您定位和管理虚拟桌面。请遵循[此指南创建文件夹](https://docs.vmware.com/en/VMware-vSphere/6.0/com.vmware.vsphere.vcenterhost.doc/GUID-031BDB12-D3B2-4E2D-80E6-604F304B4D0C.html)。

1- 登录 Horizon 控制台，导航至 <strong>Inventory</strong> > <strong>Farms</strong>，然后单击 <strong>Add</strong> 按钮。

![图片](img_001.webp)

2- 在 <strong>Type</strong> 页面上，选择 <strong>Automated Farm</strong> 并单击 <strong>Next</strong>。

> <strong>Automated Farm</strong>（自动场）使用黄金虚拟机自动创建场或调整场的大小。
>
> <strong>Manual Farm</strong>（手动场）使用托管在物理机或虚拟机上的远程桌面会话主机 (RDSH) 服务器，这些服务器是手动添加到场中的。

![图片](img_002.webp)

3- 在 <strong>vCenter Server</strong> 页面上，选择 <strong>Instant Clone</strong>，然后单击 <strong>Next</strong>。

4- 在 <strong>Storage Optimization</strong> 页面上，单击 <strong>Next</strong>。

5- 在 <strong>Identification and Settings</strong> 页面上，填写必填字段并单击 <strong>Next</strong>：

- <strong>ID</strong> – 用于标识池的唯一名称。在本练习中，我使用的是 <strong>RDSH-SRV16</strong>。
- <strong>Access Group</strong> – 如果未指定访问组，则该池将放置在根访问组中。有关访问组的更多信息，请参阅 <em>Horizon Administration</em> 指南中的产品文档主题[管理和查看访问组](https://docs.vmware.com/en/VMware-Horizon/2006/horizon-console-administration/GUID-BC619A6E-6990-4F6F-93D6-30E6DB5B6078.html)。
- 其他设置保持默认即可。

![图片](img_003.webp)

6- 在 <strong>Load Balancing and Settings</strong> 页面上，不作任何更改，直接单击 <strong>Next</strong>。

7- 在 <strong>Provisioning Settings</strong> 页面上，填写各字段并单击 <strong>Next</strong>：

- <strong>Naming Pattern</strong> – 在本练习中，我使用 <strong>“WIN16-”</strong>，系统会自动在名称末尾生成一个数字，因此虚拟机的命名将如下所示：
  - WIN16-1
  - WIN16-2

> - 不过，您也可以通过在命名模式中使用此类结构来生成固定长度的标记：WIN16-{n:2}，其中 <strong>n</strong> 是可以放置在名称后面的位数，因此虚拟机的命名将如下所示：
>   - WIN16-01
>   - WIN16-02

- <strong>Farm Sizing</strong> – 将 <strong>Maximum Machines</strong> 设置为您所需的数量（在本练习中，我将该值设置为 10），并将 <strong>Minimum Number of Ready (Provisioned) Machines</strong> 设置为 <strong>1</strong>。

![图片](img_004.webp)

8- 在 vCenter Settings 页面上，按如下说明完成 <strong>Default Image</strong> 设置：

- 在 <strong>Golden Image in vCenter</strong>（vCenter 中的黄金映像）设置中，点击 <strong>Browse</strong>（浏览）选择为此目的创建的 Windows 服务器，然后点击 <strong>Submit</strong>（提交）。
- 在 <strong>Snapshot</strong>（快照）设置中，点击 <strong>Browse</strong>（浏览）选择快照，然后点击 <strong>Submit</strong>（提交）。
- 在 <strong>VM Folder Location</strong>（虚拟机文件夹位置）部分，点击 <strong>Browse</strong>（浏览）选择一个虚拟机文件夹。
- 在 <strong>Cluster</strong>（集群）部分，为该服务器场选择合适的集群。虚拟机将部署在该集群中。
- 在 <strong>Resource Pool</strong>（资源池）部分，如果已创建资源池则选择该资源池，或使用默认资源池。
- 由于我实验环境的限制，我使用了一个数据存储，但建议选择两个数据存储，一个用于 <strong>Instance Clone Datastores</strong>（即时克隆数据存储），另一个用于 <strong>Replica Disk Datastores</strong>（副本磁盘数据存储），以提升性能。
- 对于 <strong>Network</strong>（网络）设置，保留默认设置，这意味着它使用黄金虚拟机映像中的网络配置。如果想要为新虚拟机分配不同的网络，请点击“Browse”（浏览）选择网络端口组。

![图片](img_005.webp)

9- 在 <strong>Complete the Guest Customization</strong>（完成客户机自定义）页面上，确认已选择正确的域和域管理员帐户。

- 这是我之前创建并在[这篇](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)文章中添加到 Horizon 的帐户。
- 对于 <strong>AD container</strong>（AD 容器），点击 <strong>Browse</strong>（浏览）并选择之前在[这篇](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)文章中创建的 OU。
- 将其他设置保留为默认值，然后点击 <strong>Next</strong>（下一步）。

![图片](img_006.webp)

10- 在 <strong>Ready to Complete</strong>（即将完成）页面上，点击 <strong>Submit</strong>（提交）。

11- 要监控服务器场的创建进度，请点击该服务器场的名称。

![图片](img_007.webp)

在 <strong>Summary</strong>（摘要）选项卡下，向下滚动到 <strong>vCenter Server</strong> 部分，并注意 <strong>State</strong>（状态）字段和 <strong>Secondary Image</strong>（二级映像）字段。<strong>Secondary Image</strong> 字段显示进度百分比，<strong>State</strong> 字段显示服务器场的当前状态。当服务器场创建成功后，<strong>State</strong> 字段将从 <strong>Publishing</strong>（正在发布）变为 <strong>Published</strong>（已发布）。

![图片](img_008.webp)

## 部署已发布应用程序

1- 已发布应用程序是运行在 RDS 主机场上的应用程序池。它们通过在服务器而不是个人计算机上运行这些应用程序，为众多用户提供无缝的应用程序访问。要发布应用程序，请导航至 <strong>Inventory</strong>（清册）> <strong>Applications</strong>（应用程序），点击 <strong>Add</strong>（添加），然后选择 <strong>Add from Installed Applications</strong>（从已安装的应用程序添加）。

![图片](img_009.webp)

2- 在 <strong>Select Application</strong>（选择应用程序）页面上，填写以下字段，然后点击 <strong>Next</strong>（下一步）。

- <strong>Application Pool Type</strong>（应用程序池类型），保留默认值，即 RDS Farm（RDS 服务器场）。

> 上一个练习中创建的服务器场应该会出现在下拉列表中。

- 在 <strong>Select installed applications</strong>（选择已安装的应用程序）列表中，勾选所需应用程序的复选框。在此示例中，我选择了 <strong>Calculator</strong>（计算器）、<strong>Paint,</strong>（画图）和 <strong>Google Chrome</strong>。

> 将为您选择的每个应用程序创建一个单独的应用程序池。

- 将其他设置保留为默认值，然后点击 <strong>Next</strong>（下一步）。

![图片](img_010.webp)

3- 在 <strong>Edit Applications</strong>（编辑应用程序）页面上，在显示名称的开头添加 <strong>RDSH-</strong>。这样可以区分本地安装的应用程序和已发布的应用程序，然后点击 <strong>Submit</strong>（提交）。

![图片](img_011.webp)

4- 将打开一个新窗口，点击 <strong>Add</strong>（添加）以选择可以访问这些应用程序的组。

![图片](img_012.webp)

5- 使用 <strong>Find</strong>（查找）搜索用户或组，然后选择要授权的用户或组，再点击 <strong>OK</strong>（确定）。

![图片](img_013.webp)

6- 现在您可以在应用程序池中看到已发布的应用程序了。

![图片](img_014.webp)

## 部署 RDS 桌面池

1- 已发布桌面是桌面池，它为用户提供 RDS 主机上的桌面会话。多个用户可以同时在同一台 RDS 主机上拥有桌面会话。要发布桌面，请导航至 <strong>Inventory</strong>（清册）> <strong><strong>Desktops</strong></strong>（桌面），然后点击 <strong>Add</strong>（添加）。

![图片](img_015.webp)

2- 选择 <strong>RDS Desktop Pool</strong>，然后点击 <strong>Next</strong>。

![图片](img_016.webp)

3- 在 <strong>Desktop Pool Identification</strong> 页面上，输入池 ID 和合适的显示名称，然后点击 <strong>Next</strong>。

![图片](img_017.webp)

4- 在 <strong>Desktop Pool Settings</strong> 页面上，保留默认设置并点击 <strong>Next</strong>。

![图片](img_018.webp)

5- 在 <strong>Select RDS Farms</strong> 页面上，我从列表中选择之前创建的 RDS 场，但这里也提供了创建新 RDS 场的选项；点击 <strong>Next</strong>。

![图片](img_019.webp)

5- 在 <strong>Ready to Complete</strong> 页面上，检查配置，然后点击 <strong>Submit</strong>。

6- 点击列表中桌面池的名称时，会显示一条警告，提示该桌面池没有任何授权（Entitlements）。

![图片](img_020.webp)

7- 点击 <strong>Entitlements</strong>，然后点击 <strong>Add</strong> <strong>Entitlements</strong>。

![图片](img_021.webp)

8- 点击 <strong>Add</strong> 选择可以访问这些桌面的组。

![图片](img_012.webp)

5- 使用 <strong>Find</strong> 搜索用户或组，然后选择要授权的用户或组，并点击 <strong>OK</strong>。

![图片](img_013.webp)

## 验证桌面和应用程序

1- 在已安装 VMware Horizon Client 的客户端计算机上启动该程序并连接到 Horizon Connection Server，或者使用浏览器访问 HTML 版本的 Horizon Client。

> 我已在[这篇文章](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)中逐步说明了该流程

2- 输入对桌面或已发布应用程序拥有授权的用户的用户名和密码，然后点击 <strong>Login</strong>。

3- 您将看到已发布的桌面和应用程序列表。要启动某个应用程序或桌面，请双击它。

![图片](img_022.webp)

希望本文对您有所帮助。如果您有任何疑问，请随时与我联系。
