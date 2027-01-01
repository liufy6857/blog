---
title: "配置 Workspace ONE Access – 第 1 部分"
date: 2022-12-22T15:07:38Z
lastmod: 2022-12-22T15:07:38Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "Workspace ONE"]
---

VMware <strong>Workspace ONE</strong> 是一个智能驱动的数字化工作空间平台，使您能够随时随地在任何设备上简单、安全地交付和管理任何应用。VMware <strong>Workspace ONE Access</strong> 是 VMware <strong>Workspace ONE</strong> 解决方案的一部分。<strong>Workspace ONE Access</strong> 提供多因素身份验证 (MFA)、条件访问和单点登录 (SSO)，并充当与其他身份存储和提供商的中介，从而快速、安全地实施应用程序和设备策略。

<strong>Workspace ONE Access</strong> 允许您管理用户和组、设置和管理身份验证及访问策略、管理授权，以及管理包括 Web 应用程序、Horizon 应用程序、Horizon 桌面和 Citrix 应用程序在内的资源。

VMware <strong>Workspace ONE Access connector</strong> 是 VMware Workspace ONE Access 的一个组件，可与 Active Directory、RSA SecurID、VMware Horizon 和 Citrix 等基础架构集成，以提供目录集成、用户身份验证和虚拟应用程序集成。

![图片](img_001.webp)

在这篇文章中，我将介绍如何部署和配置 <strong>Workspace ONE Access</strong>。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- <strong>[配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)</strong>
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## 部署设备

VMware Workspace ONE Access 是一款 Linux 发行版（<strong>Photon OS</strong>）虚拟设备，既可以作为新的<strong>独立</strong>服务器安装，也可以在节点<strong>群集</strong>中安装。在企业环境中，建议部署三节点 Workspace ONE Access 服务群集以实现高可用性。但现在我想安装一台<strong>独立</strong>服务器。

1- 下载 [VMware Workspace ONE Access](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_220910&productId=1340&rPId=94109&download=true&fileId=384f0322709da6a630f57d11857e5e35&uuId=64b97b71-c0fb-4fea-97b6-295dfcbe76b1) OVA 文件。

![图片](img_002.webp)

2- 登录 vCenter。右键单击<strong>群集 (Cluster)</strong> 并选择<strong>部署 OVF 模板 (Deploy OVF Template)</strong>。

![图片](img_003.webp)

3- 选择<strong>本地文件 (Local file)</strong> 并单击<strong>上传文件 (Upload files)</strong>。浏览到下载的文件并单击<strong>打开 (Open)</strong>。文件名应显示在此处。

![图片](img_004.webp)

4- 为虚拟机指定一个合适的<strong>名称 (name)</strong>并选择一个文件夹，然后单击<strong>下一步 (Next)</strong>。

![图片](img_005.webp)

5- 选择所需的目标<strong>主机 (host)</strong>或<strong>群集 (cluster)</strong>，然后单击<strong>下一步 (Next)</strong>。

![图片](img_006.webp)

6- 在<strong>查看详细信息 (Review Details)</strong> 页面上，单击<strong>下一步 (Next)</strong>。

![图片](img_007.webp)

7- 接受许可协议条款并单击<strong>下一步 (Next)</strong>。

![图片](img_008.webp)

8- 在<strong>配置 (Configuration)</strong> 页面上，选择所需的部署配置，然后单击<strong>下一步 (Next)</strong>。根据具体的部署配置，<strong>Workspace ONE Access</strong> 可以扩展以支持最大数量的用户和组。有关 <strong>Workspace ONE Access</strong> 规格调整大小的更多信息，请单击[此处](https://docs.vmware.com/en/VMware-Cloud-Foundation/services/vcf-identity-and-access-management-v1/GUID-11969096-00FE-4EC0-8726-032EA0E4F09F.html)。

![图片](img_009.webp)

9- 选择虚拟磁盘格式和数据存储，然后单击<strong>下一步 (Next)</strong>。

![图片](img_010.webp)

10- 为此设备选择<strong>端口组 (port group)</strong> 并单击<strong>下一步 (Next)</strong>。正如本文第一张图片所示，最好将设备部署在 <strong>DMZ</strong> 网络中，并将 connector 设置在内部网络中以访问资源。

![图片](img_011.webp)

11- 在<strong>自定义模板 (Customize template)</strong> 页面上，调整设备的<strong>IP 配置 (IP configuration)</strong>。

- 选择正确的<strong>时区 (time zone)</strong>。
- 输入主机名的 <strong>FQDN</strong>。
- 输入 <strong>默认网关 (Default Gateway)</strong> 的地址，<strong>域名 (Domain Name)</strong> 和 <strong>域搜索路径 (Domain Search Path)</strong> 字段[未使用](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/20.10/workspace_one_access_install/GUID-47DCE6F4-4620-4D0E-A153-186A3A157F47.html)。您可以将它们留空。

![图片](img_012.webp)

- 在 <strong>DNS</strong>、<strong>IP Address</strong> 和 <strong>Netmask</strong> 字段中输入相应地址，然后单击 <strong>Next</strong>。

![图片](img_013.webp)

12- 在 <strong>Ready to complete</strong> 页面上，单击 <strong>Finish</strong> 并将虚拟机开机。

![图片](img_014.webp)

13- 成功初始化后（需要几分钟时间），控制台屏幕将显示 <strong>IP address</strong> 和 <strong>URLs</strong>，可用于登录 <strong>Workspace ONE Access</strong> 并完成设置。

![图片](img_015.webp)

## 初始配置

1- 打开“Workspace Access One 的 <strong>https://FQDN”</strong> 以访问 <strong>Access Setup Wizard</strong>。

2- 为 <strong>Appliance Administrator</strong>、<strong>Appliance root</strong> 和 <strong>Remote User</strong> 设置密码，然后单击 <strong>Continue</strong>。

| <strong>Appliance Administrator</strong> | 管理一体机设置的用户 |
| --- | --- |
| <strong>Appliance root</strong> | 对一体机拥有完全权限的用户 |
| <strong>Remote User</strong> | 通过 SSH 连接远程登录一体机的用户 |

![图片](img_016.webp)

3- 在下一页中选择 <strong>database</strong> 类型，请注意，不建议在生产部署中使用内部数据库。我将在 <strong>Microsoft SQL Server</strong> 中创建一个新数据库以及一个将访问该数据库的新用户。

- 在 Active Directory 中创建一个新用户帐户

![图片](img_017.webp)

- 以具有 <strong>sysadmin</strong> 权限的用户帐户通过 <strong>SQL Server Management Studio</strong> 连接到 <strong>SQL Server</strong>。
- 在工具栏中，单击 <strong>New Query</strong>。

![图片](img_018.webp)

- 在编辑器窗口中输入以下命令以[创建数据库](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-8184612F-1C2D-4945-97DD-46CB963FC7B3.html)。

```sql
CREATE DATABASE <saasdb>
COLLATE <Latin1_General_CS_AS>;
ALTER DATABASE <saasdb> SET READ_COMMITTED_SNAPSHOT ON;
GO

IF NOT EXISTS
(SELECT name
FROM master.sys.server_principals
WHERE name=N'<domain\username>')
BEGIN
CREATE LOGIN [<domain\username>] FROM WINDOWS;
END
GO

USE <saasdb>; 
IF EXISTS (SELECT * FROM sys.database_principals WHERE name=N'<domain\username>')
DROP USER [<domain\username>]
GO

CREATE USER [<domain\username>] FOR LOGIN [<domain\username>] 
WITH DEFAULT_SCHEMA=saas;
GO

CREATE SCHEMA saas AUTHORIZATION "<domain\username>"
GRANT ALL ON DATABASE::<saasdb> TO "<domain\username>";
GO

ALTER ROLE db_owner ADD MEMBER "<domain\username>";
GO
```

- 尖括号“< >”内的值为<strong>示例值</strong>，应根据您的配置进行调整。我将用户名更改为专门为此目的创建的用户名，并按如下所示重命名了数据库。替换示例值后，删除尖括号并<strong>运行</strong>查询。

![图片](img_019.webp)

4- SQL 数据库服务器现在已准备好连接到 Workspace ONE Access。让我们返回数据库配置向导。选择 <strong>External Database</strong> 并输入 SQL 数据库服务器的 [JDBC URL](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/20.10/workspace_one_access_install/GUID-68AF8309-4E53-4E70-BC19-00CC821FFC04.html)。此处显示了 <strong>Windows authentication</strong> 模式下的 <strong>JDBC URL</strong> 结构。

```text
jdbc:jtds:sqlserver://db01.vmware.local/ONEAccess;integratedSecurity=true;
domain=vmware.local;useNTLMv2=true
```

```text
jdbc:jtds:sqlserver://db01.vmware.local;DatabaseName=ONEAccess;
integratedSecurity=true;domain=vmware.local;useNTLMv2=true
```

<strong>两者</strong>都<strong>正确</strong>。

![图片](img_020.webp)

6- 输入之前为此目的创建的 <strong>username</strong> 和 <strong>password</strong>，然后单击 <strong>Continue</strong>。

![图片](img_021.webp)

7- 数据库的配置需要一些时间。该过程完成后，将显示 <strong>Setup is complete</strong> 页面。单击 <strong>Appliance Configurator</strong>，以便在下一步中将自签名证书替换为有效证书。

![图片](img_022.webp)

8- 在左侧窗格中，单击 <strong>Install SSL Certificates</strong>。

![图片](img_023.webp)

9- 选择 <strong>Custom Certificate</strong> 并导入证书文件，然后单击 <strong>Save</strong>。一体机将重新启动，且不再显示证书警告。

![图片](img_024.webp)

10- 转到“Workspace ONE Access 的 <strong>https://FQDN/SAAS/admin</strong>”以登录 <strong>Admin Console</strong>。

![图片](img_025.webp)

在下一篇文章中，我将解释如何安装和配置 <strong>Workspace ONE Access Connector</strong>。

希望这些内容对您有所帮助。
