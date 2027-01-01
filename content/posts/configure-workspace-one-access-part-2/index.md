---
title: "配置 Workspace ONE Access – 第 2 部分"
date: 2022-12-30T12:58:54Z
lastmod: 2022-12-30T12:58:54Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "Workspace ONE"]
---

欢迎来到我的 VMware Horizon 系列文章。在上一篇博文中，我部署并配置了 <strong>Workspace ONE Access</strong>，现在我打算安装并配置 <strong>Workspace ONE Access Connector</strong>。Workspace ONE Access Connector 是 VMware Workspace ONE Access 的一个组件，可与 Active Directory、RSA SecurID 和 VMware Horizon 等基础架构集成，以提供目录集成、用户身份验证以及虚拟应用集成功能。

正如我在[上一篇文章](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)中提到的，我在 DMZ 网络上配置了 Workspace ONE Access，并将在内部网络上配置 Connector，如下图所示。

![图片](img_001.webp)

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [<strong>配置 Workspace ONE Access – 第 2 部分</strong>](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## 安装 Workspace ONE Access

1- 为了安装 Workspace ONE Access Connector，您需要一台已加入域的 Windows Server。我已经创建了一台新的虚拟机，在上面安装了 Windows Server 2019 并将其加入了域。如需了解更多信息和系统要求，请点击[此处](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/21.08/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html#GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92)。

2- 准备好 Windows Server 后，以 <strong>System 域管理员</strong>身份登录 Workspace ONE Access 控制台“<strong>https://FQDN of Workspace ONE Access/SAAS/admin</strong>”。

![图片](img_002.webp)

3- 导航到 <strong>Integrations</strong>选项卡，从左侧窗格中选择 <strong>Connectors</strong>，然后点击 <strong>New</strong>。

![图片](img_003.webp)

4- 点击<strong>GO TO MYVMWARE.COM</strong>以重定向至 VMware 门户网站。

![图片](img_004.webp)

5- 下载 Workspace ONE Access Connector <strong>安装程序文件</strong>。

![图片](img_005.webp)

6- 下载安装程序后，返回 <strong>Admin Console</strong>并点击 <strong>Next</strong>。

7- 在 <strong>Download Configuration File</strong>页面上，输入该配置文件密码并下载文件。

![图片](img_006.webp)

8- 点击向导中的 <strong>Close</strong>，然后将 <strong>安装程序</strong>和<strong>配置文件</strong>复制到为此准备的 <strong>Windows Server</strong> 上。

![图片](img_007.webp)

9- 以 <strong>管理员 (Administrator)</strong>身份运行安装程序文件，并在“欢迎”页面上点击 <strong>Next</strong>。如果服务器未安装 <strong>Microsoft .NET Framework 4.8 Web</strong>，将首先安装该组件，随后继续进行安装。

![图片](img_008.webp)

10- 接受许可协议并点击 <strong>Next</strong>。

![图片](img_009.webp)

11- 在此处您可以选择要安装的服务，保留所有默认设置并选择 <strong>Next</strong>。

![图片](img_010.webp)

12- 选择<strong>下载的配置文件</strong>并输入为其设置的密码，然后点击 <strong>Next</strong>。

![图片](img_011.webp)

13- 选择 <strong>Custom</strong>自定义安装。

![图片](img_012.webp)

14- 如有需要，请勾选 <strong>Enable Proxy</strong>复选框。由于我没有代理服务器，因此跳过了该步骤并取消勾选 <strong>Enable Proxy</strong>。

![图片](img_013.webp)

15- 如果您想使用外部 <strong>Syslog</strong>服务器存储事件消息，请勾选 <strong>Enable Syslog</strong>复选框。输入 <strong>Syslog</strong>服务器的 IP 地址或 FQDN 以及端口号。由于这是我的实验环境，我没有 <strong>Syslog</strong>服务器，因此跳过了此步骤。

![图片](img_014.webp)

16- 目前我们没有 <strong>Citrix</strong> 环境，因此点击 <strong>Next</strong>。

![图片](img_015.webp)

17- 点击 <strong>Browse</strong> 上传根证书或中间 <strong>证书 (certificates)</strong>。根证书用于：

- 在 Connector 与 Horizon Connection 服务器之间建立信任关系
- 在企业服务与 Workspace ONE Access 之间建立信任关系

![图片](img_016.webp)

18- 接受 <strong>默认端口 (default port)</strong> 并点击 <strong>Next</strong>。

![图片](img_017.webp)

19- 选择用于连接器服务器的 <strong>证书 (certificate)</strong>。但是，如果您没有证书，系统将生成一个自签名证书。

![图片](img_018.webp)

如果您使用自签名证书，在下一步中将遇到此提示，提示您需要将根证书添加到客户端的信任库 (truststores) 中。

![图片](img_019.webp)

20- 输入用于运行 <strong>Kerberos Auth service</strong> 和 <strong>Virtual App service</strong> 的域用户帐户的用户名和密码，或点击 <strong>Browse</strong> 选择域和用户。

![图片](img_020.webp)

21- 查看您的选择并点击 <strong>Install</strong>。

![图片](img_021.webp)

22- 安装成功完成后，返回 <strong>Workspace ONE Access</strong> 并确认新服务已显示且处于 <strong>Active</strong> 状态。

![图片](img_022.webp)

## 配置 Active Directory 连接

1- 在 Workspace ONE Access 控制台中，在 <strong>Integrations</strong> 选项卡下选择 <strong>Directories</strong>，点击 <strong>Add Directory</strong> 并选择 <strong>Active Directory</strong>。

![图片](img_023.webp)

2- 为此目录输入一个 <strong>名称 (name)</strong>，并选择 <strong>Active Directory over Integrated Windows Authentication</strong>。

![图片](img_024.webp)

3- 按以下格式输入 <strong>用户名 (user name)</strong>，以在 <strong>Active Directory</strong> 中查询用户和组。此用户在 Active Directory 中必须具有以下权限，然后点击 <strong>Save & Configure</strong>。

- 读取 (Read)
- 读取所有属性 (Read All Properties)
- 读取权限 (Read Permissions)

> 建议使用密码永不过期的用户帐户。

![图片](img_025.webp)

4- 选择域并点击 <strong>Next</strong>。

![图片](img_026.webp)

5- 验证属性名称是否映射到正确的 Active Directory 属性。如有必要进行更改，然后点击 <strong>Next</strong>。由于这些属性标记为必填项，因此它们<strong>必须具有值</strong>。以我的情况为例，我的用户没有电子邮件地址，因此我有两个选择：我可以为该属性设置一个值，或者我可以将其从“必填 (required)”更改为“可选 (optional)”。我们继续往下看，我将作进一步说明。

![图片](img_027.webp)

6- 输入 <strong>Base DN</strong> 以搜索该 DN 下的用户和组，然后点击 <strong>加号 (Plus)</strong> 按钮。例如，如果您想搜索 <strong>Active Directory</strong> 中 <strong>Users</strong> 下的所有用户和组，请输入：

CN=users,DC=vmware,DC=local

如果像我一样指定了父 DN，则将搜索所有 Active Directory。

![图片](img_028.webp)

7- 单击 <strong>Select Groups</strong> 以指定特定组，而不是选择所有组。

![图片](img_029.webp)

8- 现在将列出该 <strong>DN</strong> 下的所有组。进行选择后单击 <strong>Save</strong>。

![图片](img_030.webp)

9- 此处会显示所选的组，单击 <strong>Next</strong> 导航至用户页面。

![图片](img_031.webp)

10- 保留 <strong>default setting</strong>（默认设置）以查找该组中的所有用户，或者像我对组所做的那样指定 <strong>DNs of the users</strong>（用户的 DN）。

![图片](img_032.webp)

11- 设置 <strong>sync schedule</strong>（同步计划）以定期同步用户和组，然后单击 <strong>Sync Directory</strong>。

![图片](img_033.webp)

12- 在我小型的实验环境中，仅需一秒钟即可从 <strong>Active Directory</strong> 同步 <strong>users and groups</strong>（用户和组）。

![图片](img_034.webp)

13- 导航至 <strong>Accounts</strong> 选项卡并选择 <strong>User Groups</strong> 时，你会注意到所选组下的用户处于“<strong>Not Synced</strong>”（未同步）状态。首次需要手动同步用户，因此请单击 <strong>group name</strong>（组名称）。

![图片](img_035.webp)

14- 在 <strong>Users</strong> 选项卡下，单击 <strong>SYNC USERS</strong>。

![图片](img_036.webp)

15- 同步成功后，并未显示用户。正如你记得我在上面所说的，为了正常同步，所有 <strong>required attributes</strong>（必需属性）都必须有值，缺少属性的用户将不会被同步。我之前提到过我实验环境中的用户没有电子邮件地址，因此该属性为空，既然该属性是 <strong>required</strong>（必需的），我想将其更改为 <strong>optional</strong>（可选的）。

![图片](img_037.webp)

16- 在 <strong>Settings</strong> 选项卡上，单击 <strong>User Attributes</strong>。此处会显示用户属性和必需属性。取消勾选 <strong>Email</strong> 并单击 <strong>Save</strong>。

![图片](img_038.webp)

17- 返回目录，你会发现已同步的用户数为 <strong>0</strong>，你可以等待 <strong>next synchronization</strong>（下一次同步）或执行 <strong>synchronization manually</strong>（手动同步）。我想手动执行，因此单击域或目录。

![图片](img_039.webp)

18- 从 <strong>Sync</strong> 菜单中，选择 <strong>Sync without Safeguards</strong>。

![图片](img_040.webp)

19- <strong>sync process</strong>（同步过程）完成后，你便可以看到这些用户。

![图片](img_041.webp)

20- 以已同步用户的身份登录 <strong>VMware Workspace ONE Access</strong> 控制台。

![图片](img_042.webp)

21- 由于 Horizon 配置尚未完成，因此没有任何应用程序或桌面，但使用来自 Active Directory 的用户已成功完成登录。在下一篇文章中，我将把 Horizon 与 Workspace ONE Access 进行集成。

![图片](img_043.webp)

希望这对你有所帮助。
