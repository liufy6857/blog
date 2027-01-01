---
title: "Horizon 初始配置"
date: 2022-11-15T14:21:18Z
lastmod: 2022-11-15T14:21:18Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

在上一篇文章中，我已经安装了 Horizon Connection Server，现在我想对 Connection Server 进行配置，以便能够创建桌面池和 RDSH 发布的应用程序池。此配置包含以下任务：

- 创建相应的域用户和 OU
- 添加 vCenter Server
- 指定即时克隆（Instant-Clone）域管理员
- 输入许可证密钥
- 设置事件数据库

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- <strong>[Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)</strong>
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## <strong>创建相应的域用户和 OU</strong>

1- 登录 Active Directory，并从服务器管理器（Server Manager）中打开 <strong>Active Directory 用户和计算机 (Active Directory Users and Computers)</strong>。

![图片](img_001.webp)

2- 为 Horizon 创建一个组织单位 (OU)，并为其创建两个分别用于用户和虚拟机服务器场（farm）的子组织单位。然后在 farm 中为桌面池（Desktop pools）和 RDSH 服务器（RDSH-Servers）创建两个组织单位。要创建 OU，请右键单击域名，选择 <strong>新建 (New)</strong>，然后选择 <strong>组织单位 (Organizational Unit)</strong>。

![图片](img_002.webp)

> 根据您的环境和架构，您可能需要不同的 OU 结构。这是我个人偏好的方式，用于区分不同类型的服务器、桌面和用户以便更好地应用策略，但它可能并不适用于您的环境。

3- 在 Active Directory 中创建一个负责创建和删除克隆桌面及服务器的用户帐户。

![图片](img_003.webp)

4- 该用户需要具备在组织单位中创建和删除虚拟机的特定权限。在此步骤中，我将向该用户分配权限，以便该用户帐户可以管理“<strong>Farm</strong>”OU 中的计算机帐户。要委派 OU 的控制权，请右键单击 OU 并选择 <strong>委派控制 (Delegate Control)</strong>。在 <strong>用户或组 (Users or Groups)</strong> 页面上，输入刚刚创建的域用户的名称；在我的示例中为 <strong>Horizonuser</strong>，然后单击 <strong>下一步 (Next)</strong>。

![图片](img_004.webp)

5- 选择“创建要委派的自定义任务 (Create a custom task to delegate)”，然后单击 <strong>下一步 (Next)</strong>。

6- 选中以下复选框并单击 <strong>下一步 (Next)</strong>。

![图片](img_005.webp)

7- 选中以下复选框，单击 <strong>下一步 (Next)</strong>，然后单击 <strong>完成 (Finish)</strong>。

![图片](img_006.webp)

现在，您可以确保已将该 OU 的控制权委派给了具有正确权限的正确用户帐户。

## <strong>添加 vCenter Server</strong>

vCenter 在 Horizon 中扮演着重要角色，它会自动创建并管理 Horizon 桌面池中使用的虚拟机。

> 建议在 vCenter 中为 Horizon 创建一个新用户，而不是使用预定义的 Administrator 用户来执行此操作。该用户必须具备特定权限，具体权限详见[此链接](https://docs.vmware.com/en/VMware-Horizon/2206/horizon-installation/GUID-467F552F-3034-4917-A985-B5E5FEC5C68F.html)。

在此示例中，我创建了一个具有[相应权限](https://docs.vmware.com/en/VMware-Horizon/2206/horizon-installation/GUID-467F552F-3034-4917-A985-B5E5FEC5C68F.html)的新角色“Horizon Administrator Role”，然后将该角色分配给了我在 Active Directory 中创建的“horizonuser”。

![图片](img_007.webp)

1- 使用管理员用户帐户登录 Horizon Web 控制台。

> URL：https://Connection 服务器 FQDN/admin/

1- 在 Horizon 控制台中，导航至<strong>Settings</strong> > <strong>Servers</strong>，然后单击<strong>vCenter Servers</strong>选项卡下的<strong>Add</strong>按钮

![图片](img_008.webp)

2- 填写以下字段，然后单击<strong>Next</strong>。

![图片](img_009.webp)

> 输入 vCenter FQDN、用户名和密码，其他文本框保留默认值。

3- 由于我在实验环境中未更改证书，因此收到了“Invalid certificate detected”消息，单击<strong>View Certificate</strong>，然后单击<strong>Accept</strong>。

4- 在其余页面上，单击<strong>Next</strong>接受默认设置，然后单击<strong>Submit</strong>。

![图片](img_010.webp)

## <strong>指定即时克隆域管理员</strong>

我已经创建了一个域用户帐户，并使用该用户将 vCenter 添加到了 Horizon。现在我想将该用户作为即时克隆域帐户添加到 Horizon 中，以便能够将克隆的虚拟机加入域，并在 Active Directory 中创建和管理计算机帐户。

1- 在 Horizon 控制台中，导航至<strong>Settings</strong> > <strong>Domains</strong>，然后单击<strong>Instant Clone Domain Accounts</strong>选项卡下的<strong>Add</strong>按钮。

![图片](img_011.webp)

2- 输入之前为此目的创建的用户的用户名和密码，然后单击<strong>Ok</strong>。

![图片](img_012.webp)

## <strong>输入许可证密钥</strong>

1- 在 Horizon 控制台中，导航至<strong>Settings</strong> > <strong>Product Licensing, and Usage</strong>，然后单击<strong>Licensing</strong>选项卡下的<strong>Edit License</strong>按钮。

![图片](img_013.webp)

2- 输入序列号并单击<strong>OK</strong>。

![图片](img_014.webp)

3- 验证许可证是否与购买的许可证一致。

## <strong>设置事件数据库</strong>

您可以配置 Horizon 将事件记录到 Microsoft SQL Server 或 Oracle 数据库中。我使用 SQL Server 来记录最终用户操作、管理员操作、系统故障警报等事件。

> 我目前已安装并配置了 SQL Server 2019。

1- 登录安装了 SQL Server 的服务器，并通过 SQL Server Management Studio <strong>连接</strong>到 SQL。如果您没有 SQL Server Management Studio，可以从[此处](https://learn.microsoft.com/en-us/sql/ssms/download-sql-server-management-studio-ssms?view=sql-server-ver16)下载。

2- 右键单击<strong>Databases</strong>，然后选择<strong>New Database</strong>。

![图片](img_015.webp)

3- 为 Horizon 事件创建一个新数据库，其他设置保留默认值，然后单击<strong>OK</strong>。

![图片](img_016.webp)

4- 要将 Horizon View 连接到 SQL Server，您需要一个登录名，因此展开<strong>Security</strong>文件夹，右键单击<strong>Logins</strong>，然后选择<strong>New Login</strong>

![图片](img_017.webp)

5- 输入登录名和相应的密码。选择 <strong>SQL Server authentication</strong>，并将默认数据库设置为此前为 Horizon 事件创建的数据库。

> 不支持 Windows 身份验证 (Windows authentication)

![图片](img_018.webp)

6- 在 <strong>Server Roles</strong> 下，勾选 <strong>sysadmin</strong> 复选框。

![图片](img_019.webp)

7- 在 <strong>User Mapping</strong> 下的 <strong>Users mapped to this login</strong> 部分中，勾选 <strong>HorizonEvents</strong> 数据库对应的复选框，然后单击 <strong>OK</strong>。

![图片](img_020.webp)

8- 现在返回 Horizon 控制台，依次导航至 <strong>Settings</strong> > <strong>Event Configuration</strong>，然后单击 <strong>Edit</strong> 按钮。

![图片](img_021.webp)

9- 填写以下字段，然后单击 <strong>OK</strong>。

![图片](img_022.webp)

10- 如您所见，事件数据库已成功配置。

![图片](img_023.webp)

至此，我已经完成了 Horizon 必要且重要的初始配置。下一步将是创建桌面池。

如果您觉得这篇文章对您有所帮助，请分享给更多人。如有任何疑问，欢迎通过 LinkedIn、电子邮件联系我，或在此留言评论。
