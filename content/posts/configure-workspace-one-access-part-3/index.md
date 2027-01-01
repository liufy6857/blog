---
title: "配置 Workspace ONE Access – 第 3 部分"
date: 2023-01-13T15:51:14Z
lastmod: 2023-01-13T15:51:14Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "Workspace ONE"]
---

欢迎阅读本系列的又一篇文章，但这并不是最后一篇！如果您已经按照我之前概述的所有步骤操作，此时应该已经配置好了 Workspace ONE 并能够登录，但里面还空无一物！在本文中，我将向您展示如何配置 Horizon，以便 Workspace ONE 能够访问应用程序和虚拟机等 Horizon 资源。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [<strong>配置 Workspace ONE Access – 第 3 部分</strong>](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## 在 Workspace ONE Access 中配置 Horizon

1- 登录 Workspace ONE Access 控制台，在 <strong>Resources</strong> 选项卡下，选择 <strong>Virtual Apps Collections</strong> 并点击 <strong>GET STARTED</strong>。如果您是再次访问此页面，请点击 <strong>New</strong>。

![图片](img_001.webp)

2- 选择 <strong>Horizon</strong> 作为源类型。

![图片](img_002.webp)

3- 在 <strong>New Horizon Collection</strong> 向导中，输入该集合的 <strong>Name</strong>，选择 <strong>connector</strong>，然后点击 <strong>Next</strong>。

![图片](img_003.webp)

4- 点击 <strong>Add a POD</strong> 以输入 Horizon 连接信息

![图片](img_004.webp)

5- 输入 Connection Server 的 FQDN，并指定该 Connection Server 的用户名和密码。其他设置暂时保持默认，然后点击 <strong>Add</strong>。

![图片](img_005.webp)

3- 授权成功后，此处应显示您的 Connection Server，点击 <strong>Next</strong>。

![图片](img_006.webp)

4- 设置 Horizon 资源与 Workspace ONE <strong>同步</strong>的<strong>频率</strong>。您还可以为每次同步时资源的变更数量设置阈值，但首次同步时会忽略此配置并不受任何限制地执行同步。默认情况下，所有类别的阈值均设置为 10%。我暂时将安全设置保持默认值，然后点击 <strong>Next</strong>。

![图片](img_007.webp)

5- 查看所选设置并点击 <strong>Save</strong>。

![图片](img_008.webp)

6- Horizon 已成功添加到 Workspace ONE 中。现在您可以根据网络范围自定义用户连接到特定 Connection Server，还可以指定 Client Access FQDN。点击您创建的虚拟应用程序集合，在 <strong>Network Ranges</strong> 选项卡上，选择 <strong>ALL RANGES</strong> 以及面向最终用户的 Client Access FQDN（在本例中我添加了外部 UAG URL）。

![图片](img_009.webp)

7- 现在，在 <strong>Overview</strong> 选项卡下，选择 <strong>SYNC</strong>，然后从下拉菜单中选择 <strong>Sync without safeguards</strong>。

![图片](img_010.webp)

8- 如果转到 <strong>Resources</strong> 选项卡下的 <strong>Virtual Apps</strong>，您将看到已同步的应用程序和桌面。

![图片](img_011.webp)

9- 在下一步中，我将配置 SAML 以允许用户使用<strong>单点登录（SSO）</strong>启动桌面和应用程序，因为如果未配置 SAML，最终用户将需要执行二次登录。

## 配置 SAML 身份验证

1- 在 Workspace ONE 的 <strong>Resources</strong> 选项卡下，选择 <strong>Virtual Apps</strong> 并点击 <strong>SETTINGS</strong>。

![图片](img_012.webp)

2- 从左侧窗格中选择 <strong>SAML Metadata</strong>，然后点击 <strong>Identity Provider (IdP) metadata</strong> 链接旁边的 <strong>Copy URL</strong>。

![图片](img_013.webp)

3- 登录 Horizon Console，从左侧窗格中选择 <strong>Servers</strong>，然后在 <strong>Connection Server</strong> 下选择对应的连接服务器并点击 <strong>Edit</strong>。

![图片](img_014.webp)

4- 在 <strong>Authentication</strong> 选项卡上，从 <strong>Delegation of authentication to VMware Horizon</strong> 下拉菜单中选择 Required，然后单击 <strong>Manage SAML Authenticators</strong>。

| <strong>Disabled</strong> | 远程桌面和应用程序<strong>仅</strong>通过 <strong>Horizon Client</strong> 运行。 |
| --- | --- |
| <strong>Allowed</strong> | 远程桌面和应用程序可同时通过 <strong>Horizon Client</strong> 与 <strong>Workspace ONE Access</strong> 或<strong>第三方</strong>设备运行。 |
| <strong>Required</strong> | 远程桌面和应用程序<strong>仅</strong>通过 <strong>Workspace ONE Access</strong> 或<strong>第三方</strong>设备运行。 |

![图片](img_015.webp)

5- 在新窗口中单击 <strong>Add</strong>。

![图片](img_016.webp)

6- 为该 <strong>Authenticator</strong> 输入一个合适的名称，并将先前步骤中复制的 URL 粘贴到 <strong>Metadata URL</strong> 字段中。

![图片](img_017.webp)

7- 如果您使用的证书无效，则会显示一条警告消息。单击 <strong>View Certificate</strong> 并接受它。

![图片](img_018.webp)

8- 如您所见，SAML 身份验证器已成功添加且状态为 <strong>enabled</strong>，单击 <strong>OK</strong>。

![图片](img_019.webp)

9- 选择 <strong>Enable Workspace ONE mode</strong> 并在该字段中输入 Workspace ONE FQDN。

![图片](img_020.webp)

10- 现在登录到 <strong>VMware Workspace ONE Access</strong> 控制台。您可以在 Workspace ONE Access 控制台中查看桌面和应用程序，也可以直接启动这些资源而无需重新输入凭据。

![图片](img_021.webp)

希望这些内容对您有所帮助。
