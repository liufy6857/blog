---
title: "MyLab：Workspace ONE Access (post v2)"
date: 2023-10-27T15:35:05Z
lastmod: 2023-10-27T15:35:05Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

## 准备部署 VMware Workspace ONE Access 虚拟设备

准备工作包括以下内容：

- 下载 VMware Workspace ONE Access OVA 文件 (customerconnect.vmware.com)
- 创建 DNS 记录（<em>必须</em>配置正向 (A) 和反向查找 (PTR) 记录）
- 获取 IP 地址
- 创建 Workspace ONE Access 服务数据库（使用 Windows 身份验证模式或本地 SQL Server 身份验证）——<em>本文稍后会详细说明</em>
- 更改 Workspace ONE Access 的 SQL Server 数据库自动增长设置——<em>本文稍后会详细说明</em>

在此步骤中，VMware 官方文档（据我所查）未作说明，但非常有用的事项：

- 创建一个 VMware Workspace ONE Access 服务账户 (svc.wsoa)
- 创建一个 VMware Workspace ONE Access 数据库账户 (svc.wsoa-db)
- 创建一个 VMware Workspace ONE Access LDAP 账户 (svc.wsoa-ldap)
- 创建一个 VMware Workspace ONE Access Kerberos 账户 (svc.wsoa-kerberos)
- 查看[部署核对清单](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-3BE4CD76-9AD4-4B7C-BFD9-33B05D0AA244.html)。
- 为 Workspace ONE Access 虚拟设备创建 TLS 证书<em>或</em>创建用于负载均衡器的 TLS 证书。
- 准备好可用的 NTP 服务器地址。

## 如何部署 VMware Workspace ONE Access 虚拟设备

Identity Manager OVA 的部署非常简单。可以使用 <strong>ESXi Host Client</strong> 或 <strong>vSphere Client</strong> 来部署该虚拟设备。在本例中，我将使用 <strong>ESXi Host Client</strong>。

![图片](img_001.webp)

输入虚拟机的名称，然后点击添加 OVA。

![图片](img_002.webp)

选择存储类型和数据存储。

![图片](img_003.webp)

查看许可协议，并在继续之前点击 <strong>I Agree</strong>（我同意）。

![图片](img_004.webp)

选择相应的部署选项。

![图片](img_005.webp)

展开 <strong>Application</strong>（应用程序）和 <strong>Networking Properties</strong>（网络属性）以填写部署参数。

![图片](img_006.webp)

检查所选设置并完成向导。

![图片](img_007.webp)

在 <strong>Recent tasks</strong>（近期任务）窗格中监控部署详情。部署完成后，选择虚拟机并在其启动时查看控制台。系统会执行一些初始化任务，完成后将显示一个蓝色控制台窗口，其中包含要在网页浏览器中访问的地址。

![图片](img_008.webp)

现在是拍摄快照的好时机！

---

## 如何对 Workspace ONE Access 虚拟设备进行初始配置

在生产环境中，建议使用外部数据库。在本例中，我将在 Microsoft SQL Server 2019 Standard 上配置数据库。

请参阅 [VMware 文档](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-1D13F575-4DB7-4FA5-AC97-5203F9F749B9.html)获取相应的脚本。我选择使用带有 Windows 身份验证的账户。我的 SQL Server 已经通过 TLS 证书进行了妥善保护。

<strong>注意：</strong>用户的域名一定要使用大写！

```
/*
Values within angle brackets (< >) are example values. When replacing the example value,
remove the angle brackets. The database name is case sensitive, and the name must be one word with no spaces. 
Make sure you enter the database name the same in all instances.
*/

CREATE DATABASE wsoadb
COLLATE Latin1_General_CS_AS;
ALTER DATABASE wsoadb SET READ_COMMITTED_SNAPSHOT ON;
GO

IF NOT EXISTS
(SELECT name
FROM master.sys.server_principals
WHERE name=N'AARONROMBAUT\svc.wsoa-db')
BEGIN
CREATE LOGIN [AARONROMBAUT\svc.wsoa-db] FROM WINDOWS;
END
GO

USE wsoadb; 
IF EXISTS (SELECT * FROM sys.database_principals WHERE name=N'AARONROMBAUT\svc.wsoa-db')
DROP USER [AARONROMBAUT\svc.wsoa-db]
GO

CREATE USER [AARONROMBAUT\svc.wsoa-db] FOR LOGIN [AARONROMBAUT\svc.wsoa-db] 
WITH DEFAULT_SCHEMA=saas;
GO

CREATE SCHEMA saas AUTHORIZATION "AARONROMBAUT\svc.wsoa-db"
GRANT ALL ON DATABASE::wsoadb TO "AARONROMBAUT\svc.wsoa-db";
GO

ALTER ROLE db_owner ADD MEMBER "AARONROMBAUT\svc.wsoa-db";
GO
```

然后执行另一个脚本将文件的自动增长量增加到 128MB。

```
ALTER DATABASE <saasdb>

        MODIFY FILE ( NAME = N'wsoadb', FILEGROWTH = 128MB )

GO
```

以下脚本将确认 Microsoft SQL 数据库已针对 Workspace ONE Access 正确配置。

```
 execute as user = 'AARONROMBAUT\svc.wsoa-db' 

/* Check if user is db owner. Return true */
SELECT IS_ROLEMEMBER('db_owner') as isRoleMember 
 
/* Make sure user is not sysadmin. Should return false */
SELECT IS_SRVROLEMEMBER('sysadmin')  as isSysAdmin
 
/* check if saas schema exists, should be not null */
SELECT SCHEMA_ID('saas') as schemaId
 
/* check schema owner, should be user provided to installer */
SELECT SCHEMA_OWNER FROM INFORMATION_SCHEMA.SCHEMATA where SCHEMA_NAME='saas'
 
/* check if saas is user default schema, should return saas */
SELECT SCHEMA_NAME() as SchemaName
 
/* check db collation, should return Latin1_General_CS_AS */
SELECT DATABASEPROPERTYEX('wsoadb', 'Collation') AS Collation
 
/* check if read committed snapshot is on, should return true */
SELECT is_read_committed_snapshot_on FROM sys.databases WHERE name='wsoadb'
```

---

## 使用设置向导配置 Workspace ONE Access 设备并完成安装

访问控制台上显示的 URL；请使用完全限定域名（FQDN），否则会出现如下所示的错误。

![图片](img_009.webp)

下图显示了配置有 HSTS 的 Firefox 阻止我继续访问。

![图片](img_010.webp)

接受证书（如果可以）。配置设备<em>需要</em>使用未启用 HSTS 策略的浏览器。

为以下用户设置密码，请注意字符长度要求：

<strong>设备管理员账户 (admin)</strong> – 8 个字符

<strong>设备 Root 账户 (root)</strong> – 14 个字符

<strong>远程用户账户 (sshuser)</strong> – 14 个字符

![图片](img_011.webp)

<strong>注意：</strong>对我来说，下面的步骤绝对是整个流程中最棘手的一步！具体情况因实际环境而异，真诚希望在您的环境中会更轻松一些！

选择数据库类型。如前文所述，建议使用外部数据库（External Database），在本例中已经预先配置了一个。详情请参阅本文前面的部分。

语法如下：

```
jdbc:sqlserver://<hostname_or_IP_address:port#>;DatabaseName=<saasdb>;integratedSecurity=true;authenticationScheme=NTLM;domain=<domainname>
```

以下是该 JDBC URL 的示例。

```
jdbc:sqlserver://sql-92-14.aaronrombaut.com:1433;DatabaseName=wsoadb;integratedSecurity=true;authenticationScheme=NTLM;domain=aaronrombaut.com
```

提供数据库用户名（Database Username）和数据库密码（Database Password）。请注意，以下内容在您的环境中<em>可能</em>不起作用。<em>请继续阅读以了解更多信息。</em>

![图片](img_012.webp)

就我而言，窗口顶部出现了一个错误：

```
Error testing DB Connection with jdbc url: jdbc:sqlserver://sql-92-14.aaronrombaut.com:1433;DatabaseName=wsoadb;integratedSecurity=true;authenticationScheme=NTLM;domain=aaronrombaut.com, user: AARONROMBAUT\svc.wsoa-db.
```

查看 Microsoft SQL 的日志文件时，我看到了一条“登录失败”（Login failed）消息。遗憾的是，并没有更多详细信息，例如登录字符串的具体格式等。无论如何，这都挺耐人寻味，因为我确信自己输入了正确的用户名和密码。

![图片](img_013.webp)

事实证明，<strong>我只需输入用户名部分，<em>而无需</em>包含域名</strong>。因此，最终成功生效的配置如下所示。

![图片](img_014.webp)

正确设置数据库和凭据后，在配置数据库期间会弹出一个窗口。

![图片](img_015.webp)

数据库配置完成且设备重新联机后，您<em>应该</em>会看到以下窗口。

![图片](img_016.webp)

---

## 我习惯执行的例行维护事项

点击 <strong>Appliance Configurator</strong> 链接，在继续下一步之前顺便执行一些基本的日常维护任务。下图展示了 Configurator 界面。

![图片](img_017.webp)

点击 <strong>Install SSL Certificates</strong>，导入证书文件和私钥（如果使用 PEM 格式），或者仅导入证书文件和密码。

![图片](img_018.webp)

点击 Save 后，<em>应该</em>会弹出以下窗口，提示证书正在安装并且服务器正在重启，

![图片](img_019.webp)

浏览器页面应会自动刷新并显示一把锁形图标，表明与该设备的连接现已处于安全状态。

![图片](img_020.webp)

点击 <strong>Time Synchronization</strong> 并添加 NTP 服务器。

![图片](img_021.webp)

![图片](img_022.webp)

至此，Workspace ONE 设备已完成完整部署和最精简的配置，可以开始进行集成了。本文接下来的部分将介绍该设备的技术管理。

---

## 安装 VMware Workspace ONE Access Connector —— 碎碎念

需要一台 Windows Server，并且<em>应该</em><em>已经</em>加入域。有关 Windows Server 的要求与兼容性详细信息，请参阅 [VMware 文档](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-4E328EAB-3345-41F4-8251-E8446B9DB764.html)。

我还将为 Kerberos 身份验证服务（Kerberos Auth service）创建一个 VMware Workspace ONE Access 服务账户（svc.wsoa-kerberos），因为它的密码要求有所不同。以下是 Kerberos 服务账户的密码要求。

`! ( & % @ / = ? * , .`

在版本 22.09.1.0 中也不支持“<strong>#</strong>”符号。

我发现，要想成功安装 Connector 并确保各项服务保持正常运行，唯一的方法是将用于安装 Connector 的域用户账户添加到本地计算机的 Administrators 组中。<em>即使该账户已包含在嵌套安全组中，也仍需添加该账户</em>。

此外，在本例中，我为 Workspace ONE Access 设备使用的证书在其使用者可选名称（SAN）中包含了该 Windows Server，因此我将直接复用该证书。否则，Kerberos 身份验证服务需要一个受信任的 TLS 证书。这可以在安装 Connector 后再配置，但我认为提前配置更容易

好了……闲话少说……我们言归正传！

## 下载 VMware Workspace ONE Access Connector

访问 Workspace ONE Access 设备，并使用 System 域的 <strong>admin</strong> 账户登录。

![图片](img_023.webp)

导航至 <strong>Integrations</strong> > <strong>Connectors</strong>，然后点击 <strong>New</strong>。

![图片](img_024.webp)

在 <strong>Connector Usage Confirmation</strong> 窗口中点击 <strong>OK</strong>。

![图片](img_025.webp)

在 <strong>Confirm Connector selection</strong> 窗口中点击 <strong>OK</strong>。

![图片](img_026.webp)

此时会打开 <strong>Add New Connector</strong> 窗口。如果您尚未下载 Connector 安装程序，请点击链接 <strong>Go To MyVMware.com</strong>。

![图片](img_027.webp)

在 <strong>Download Configuration File</strong> 页面上，按照以下指南创建密码，然后点击 <strong>Download Configuration File</strong>。

密码长度必须至少为 14 个字符，且至少包含一个数字、一个大写字母和一个特殊字符。仅允许使用以下特殊字符：

`@ ! , # $ { } ( ) _ + . < > ? *`

所有字符必须是可见的可打印 ASCII 字符。

![图片](img_028.webp)

在 <strong>Summary</strong>（摘要）页面上，单击 <strong>Close</strong>（关闭）。

![图片](img_029.webp)

将安装程序和配置文件传输到 Windows 服务器以开始安装。

---

## 安装 VMware Workspace ONE Access Connector

参考：https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-62084B58-850F-4688-BECF-C8EA594C688D.html

所有服务都可以安装在单台 Windows Server 上，也可以进行分布式安装。在本示例中，我使用的是单台 Windows Server。

在指定用于 WS1 Access Connector 的 Windows Server 上，将安装程序和配置文件放入同一个目录中。

![图片](img_030.webp)

双击 WS1 Access Connector 安装程序文件开始安装。

![图片](img_031.webp)

选择 <strong>I accept the terms in the license agreement</strong>（我接受许可协议中的条款），然后单击 <strong>Next</strong>（下一步）。

![图片](img_032.webp)

查看以下服务，并根据需要取消选择某些服务。我将在此服务器上安装所有服务，因此保留默认设置。

![图片](img_033.webp)

如果 <strong>es-config.json</strong> 文件位于同一目录中，安装程序<em>应该</em>会自动检测到它。否则，请浏览到该文件的下载位置。提供创建该文件时使用的密码。

<strong>注意：</strong>请勿启用 FIPS —— 处于 FIPS 模式的 Workspace ONE Access Connector 仅在 Workspace ONE Access FedRAMP 租户中受支持。其他类型的租户以及本地部署的 Workspace ONE Access 安装均不支持处于 FIPS 模式的连接器。

![图片](img_034.webp)

选择 <strong>Custom</strong>（自定义）安装。

![图片](img_035.webp)

如果需要，勾选 <strong>Enable Proxy?</strong>（启用代理？）。我在此处会展示这两种窗口，但我在实验环境中<em>没有</em>启用代理。

![图片](img_036.webp)

![图片](img_037.webp)

如果需要，勾选 <strong>Enable Syslog?</strong>（启用 Syslog？）。我在此处会展示这两种窗口，但我在实验环境中<em>没有</em>启用 Syslog。

![图片](img_038.webp)

![图片](img_039.webp)

在 <strong>Citrix configuration</strong>（Citrix 配置）页面上，选择适用于您方案的选项。我没有要使用的 Citrix 配置，因此我将保持这些选项为未选中状态。

![图片](img_040.webp)

在 <strong>Install Trusted Root Certificates</strong>（安装受信任的根证书）页面上，单击 <strong>Browse…</strong>（浏览…）并添加为 WS1 Access 设备证书签名的中间证书和根证书。

![图片](img_041.webp)

我保留默认端口设置。

![图片](img_042.webp)

在 <strong>Install SSL Certificate for Kerberos Auth Service</strong>（为 Kerberos 身份验证服务安装 SSL 证书）页面上，选择 <strong>Would you like to use your own SSL certificate?</strong>（是否希望使用您自己的 SSL 证书？）。我已将该服务器的可分辨名称 (DN) 包含在用于 WS1 设备的证书的主题备用名称 (SAN) 中。

浏览至证书，并根据需要提供密码。

![图片](img_043.webp)

接下来的这一步稍微有点繁琐。我发现最简单的方法是点击 <strong>Browse…</strong> 并输入 <strong>Domain or server</strong>，然后点击 <strong>Browse</strong> 来查找 <strong>User name</strong>。不过，具体情况可能因环境而异。

![图片](img_044.webp)

添加该服务帐户的密码。

Kerberos Auth 服务仅支持在域用户帐户密码中使用以下特殊字符：

! ( & % @ / = ? * , .

如果密码包含任何其他特殊字符，Kerberos Auth 服务安装将会失败。

![图片](img_045.webp)

查看 <strong>Ready to Install the Program</strong> 页面。准备就绪后，点击 <strong>Install</strong>。

![图片](img_046.webp)

稍等片刻，安装程序即可完成安装。

![图片](img_047.webp)

出现 <strong>Installation Wizard Completed</strong> 窗口后，点击 <strong>Finish</strong>。

此时，最好检查一下正在运行的服务。我采用了整合安装的方式，因此所有服务都在同一台服务器上。安装的服务包括：

- <strong>VMware Directory Sync Service</strong>
- <strong>VMware Kerberos Auth Service</strong>
- <strong>VMware User Auth Service</strong>
- <strong>VMware Virtual App Service</strong>

![图片](img_048.webp)

如果您发现服务已安装但未运行，请检查用于运行安装程序的帐户是否在安装该软件<em>之前</em>已添加到本地 Administrators 安全组中。据我所知，这是成功安装连接器及后续服务并确保它们在安装完成后正常运行的<em>唯一</em>方法。

接下来，我们需要检查 WS1 Access，以确认这些服务是否正在与设备通信。重新登录到 WS1 Access 控制台，并导航至 <strong>Integrations</strong> > <strong>Connectors</strong>。如果当前没有显示连接器，请点击刷新图标。

![图片](img_049.webp)

页面刷新后，应该会显示一个连接器以及已安装服务的列表，且所有服务都应处于正常状态（由带圆圈的绿色对勾标记表示）。

![图片](img_050.webp)

至此，Workspace ONE Access 和 Workspace ONE Access Connector 已完全安装并配置完毕。接下来的几节将说明如何集成 Active Directory、配置基于证书的身份验证（用于智能卡或 PIV）以及集成 VMware Horizon。

---

## 集成 Active Directory

在 Workspace ONE Access (WS1 Access) 中，导航至 <strong>Integrations</strong> > <strong>Directories</strong>。

![图片](img_051.webp)

点击 <strong>Add Directory</strong> > <strong>Active Directory</strong>。

提供一个 <strong>Directory Name</strong>，并确保已选中 <strong>Active Directory over LDAP</strong>。<strong>Directory Name</strong> 设置<em>仅</em>是元数据，不用于建立与目录的连接。将其余所有设置保留为默认值。

![图片](img_052.webp)

向下滚动并选择 <strong>STARTTLS required for all connections</strong>。添加该域中域控制器的中级证书和根证书。

为能够搜索用户的 LDAP 帐户添加 <strong>Base DN</strong>、<strong>Bind User DN</strong> 和 <strong>Bind User Password</strong>。我在此处使用了一个服务帐户 (svc.wsoa-ldap)。

![图片](img_053.webp)

添加完所有必要信息后，点击 <strong>Save & Configure</strong>。如果所有设置均正确，您应该会看到几个弹出消息框出现然后淡出消失。

在 <strong>Select the Domains</strong> 页面上，确认已选择正确的域，然后点击 <strong>Next</strong>。

![图片](img_054.webp)

在 <strong>Map User Attributes</strong> 页面上，请注意排在前四位的属性<em>是必填项</em>！这一点非常重要，因为如果用户的这些属性在 Active Directory 中未填充，<em>它们将无法同步</em>。

此时并不需要立即补充这些必填属性信息，但需要在首次同步之后完成填写，以便它们稍后能同步到 WS1 Access。

![图片](img_055.webp)

在 <strong>Select the groups you want to sync</strong> 页面上，添加 Active Directory 中顶级组的 DN，然后点击同一行上的绿色加号。勾选 <strong>Select All</strong> 复选框。这将选中 Active Directory 中的所有嵌套组。或者，也可以点击 <strong>Select Groups</strong> 来手动选择要同步的组。

![图片](img_056.webp)

在 <strong>Select the Users you would like to sync</strong> 页面上，点击 <strong>Specify the user DNs</strong> 行上的绿色加号。添加 Active Directory 中最高层级的 DN，然后点击同一行上的 <strong>Test</strong>。这是用户搜索的起始位置。任何不在此层级或其下方的用户都将无法被找到，因此也不会被同步。

如果有特殊帐户（例如服务帐户）不应同步，请点击 <strong>Add a filter to exclude users</strong> 行上的绿色加号。我将添加我的服务帐户，因为它们<em>不应该</em>同步到 WS1 Access。

![图片](img_057.webp)

相应地设置 <strong>Sync Frequency</strong>（同步频率）。

![图片](img_058.webp)

准备就绪后，点击 <strong>Sync Directory</strong>。此时<em>应该会</em>弹出几条消息。如果它们在您来得及阅读之前就关闭了，其内容大致是说明同步正在进行，您可以通过查看同步日志来监控进度。

![图片](img_059.webp)

要进入同步日志，请点击刚刚添加的目录的链接。

![图片](img_060.webp)

点击 <strong>Sync Log</strong> 查看同步进度。

![图片](img_061.webp)

在我的实验环境中，注意示例屏幕截图中显示有警报。点击链接即可查看这些警报。其中某些警报可以通过补充缺失信息或过滤掉不必要的用户来清除。

![图片](img_062.webp)

![图片](img_063.webp)

如果有正在同步的用户（例如我上面的服务帐户），请点击 <strong>Sync Settings</strong> > <strong>Users</strong>。在本示例中，我使用了错误的属性。请注意在接下来的屏幕截图中，我的过滤属性被设置为了 <strong>name</strong>。我需要将其更改为 <strong>sAMAccountName</strong>，因为我对服务帐户使用了标准化格式（svc.<name>）。由于我想排除所有以 <strong>svc.</strong> 开头的帐户，因此 <strong>begins with</strong>（以此开头）筛选器仍然适用。

![图片](img_064.webp)

![图片](img_065.webp)

按需配置完成后，点击 <strong>Save</strong> 并 <strong>Close</strong>。点击绿色的 <strong>Sync</strong> 按钮运行一次新的 <strong>Sync</strong>。

![图片](img_066.webp)

![图片](img_059.webp)

这一次，同步没有出现警报，并显示有 1 个用户受到影响。

![图片](img_067.webp)

至此，Active Directory 已配置完毕，并将根据设定的计划进行同步。如果发现帐户或组似乎缺失，请检查“Sync Settings”中的 DN 并运行新的同步。在下一节中，我们将查看已同步的用户和组。

---

## 查看已同步的用户和组

登录 Workspace ONE Access 控制台并导航至 <strong>Accounts</strong>。此视图将显示已同步的用户。

![图片](img_068.webp)

点击 <strong>User Groups</strong> 查看已同步的组。

![图片](img_069.webp)

请注意，<strong>Users in Groups</strong> 显示为 <strong>Not Synced</strong>。点击您想要填充用户的组。在接下来的示例中，我想为 <strong>VMware Workspace ONE Access Admins@aaronrombaut.com</strong> 用户组分配 <strong>Super Admin</strong> 角色，因此我需要同步这些用户。点击 <strong>Users</strong> 选项卡，然后点击 <strong>Sync Users.</strong>

![图片](img_070.webp)

单击 <strong>Refresh</strong>。

![图片](img_071.webp)

请注意，该组现在已同步用户。

![图片](img_072.webp)

---

## 为用户组分配角色

导航至 <strong>Accounts</strong> > <strong>Roles</strong>。选择要将该组分配到的角色对应的单选按钮。

![图片](img_073.webp)

单击 <strong>Assign</strong>。

开始键入安全组（Security Group）的名称。如果未找到，请检查目录的同步设置（Sync Settings）并重新同步目录，然后同步组中的用户。

![图片](img_074.webp)

选择该安全组并单击 <strong>Save</strong>。

![图片](img_075.webp)

要验证该角色的分配情况，请选择该角色并单击 <strong>Assign</strong>。

---

## 配置基于证书的身份验证

<strong>启用身份验证方法</strong>

登录 Workspace ONE Access 控制台并导航至 <strong>Integrations</strong> > <strong>Authentication Methods</strong>。

选择 <strong>Certificate (cloud deployment)</strong>，然后选择 <strong>Configure</strong>。

![图片](img_076.webp)

将 <strong>Enable Certificate Adapter</strong> 切换为 <strong>Yes</strong>。

添加可用于用户身份验证的<em>所有</em>根证书和中间证书。遗憾的是，此操作必须逐个文件完成。

从 <strong>User Identifier Search Order</strong> 中选择 <strong>upn | subject</strong>。将 <strong>Validate UPN Format</strong> 保持切换为 <strong>Yes</strong>。

![图片](img_077.webp)

![图片](img_078.webp)

将 <strong>Enable Consent Form before Authentication</strong> 切换为 <strong>Yes</strong>，并在 <strong>Consent Form Content</strong> 文本框中添加所有必需的用语。

![图片](img_079.webp)

启用此身份验证方法并加载证书后，<strong><em>必须</em></strong>重启该设备！若缺少此配置步骤，智能卡身份验证<em>将无法工作</em>！

---

<strong>修改身份提供程序以包含 Certificate (cloud provider) 身份验证方法。</strong>

导航至 <strong>Integrations</strong> > <strong>Identity Providers</strong>。单击用于智能卡或 PIV 的身份提供程序（Identity Provider）链接。

![图片](img_080.webp)

在 <strong>Authentication Methods</strong> 下，选中 <strong>Associate Authentication Method</strong> 复选框。

确保在 <strong>Network</strong> 下选择了 <strong>ALL RANGES</strong>。

![图片](img_081.webp)

点击 <strong>Save</strong>。

---

<strong>修改默认访问策略 (Modify the Default Access Policy)</strong>

导航至 <strong>Resources</strong> > <strong>Policies</strong> 并点击 <strong>default_access_policy_set</strong>。

![图片](img_082.webp)

点击 <strong>Edit</strong>。

![图片](img_083.webp)

点击 <strong>Configuration</strong>。在 <strong>Web Browser</strong> 这一行点击 <strong>ALL RANGES</strong>。

![图片](img_084.webp)

添加 <strong>Certificate (cloud deployment)</strong> 作为二级身份验证方法。添加 <strong>Password (cloud deployment)</strong> 作为三级身份验证方法。确保将 <strong>Password (Local Directory)</strong> 设置为最后一个选项。如有必要，请参考以下屏幕截图。

![图片](img_085.webp)

点击 <strong>Save</strong>，然后点击 <strong>Next</strong>，最后再次点击 <strong>Save</strong>。

只要在添加证书后<em>重启了设备</em>，并且已将 <strong>Super Admin</strong> 角色分配给已同步（用户已填充）的用户组，就可以安全地以 <strong>Local Admin</strong> 身份注销设备，并以分配的用户组成员身份重新登录。此时，浏览器（同样假设其已正确配置为支持智能卡或 PIV）应该会提示输入用于身份验证的用户令牌。如果浏览器仍未提示输入令牌，请尝试清除浏览器 Cookie 或打开无痕/隐私窗口。很可能是身份验证 Cookie 被缓存了。

以下屏幕截图显示了我们为 Certificate (cloud deployment) 身份验证方法配置的同意表单 (Consent Form)。

![图片](img_086.webp)

以下屏幕截图表明我们的目录同步已正确配置并已被识别。

![图片](img_087.webp)

收到证书提示表明 Certificate (cloud deployment) 身份验证方法配置正确。

![图片](img_088.webp)

---

## 集成 VMware Horizon

此处假设已经配置并建立了 [VMware Horizon](https://www.aaronrombaut.com/mylab-vmware-horizon-connection-server/) 环境，并且已配置 [True SSO](https://www.aaronrombaut.com/mylab-vmware-horizon-true-sso/)。如有必要，请查看提供的链接以供参考。

导航至 <strong>Resources</strong> > <strong>Virtual Apps Collections</strong>。点击 <strong>New</strong>。

![图片](img_089.webp)

在本示例以及我的实验环境中，我使用的是 VMware Horizon。点击 Horizon 源下的 <strong>Select</strong>。

提供一个 <strong>Name</strong>。这是一个元数据字段，不会被传递。我<em>只有</em>一个连接器，但如果您有多个连接器，可以指定要使用的连接器。

![图片](img_090.webp)

在 <strong>Pod and Federation</strong> 选项卡上，点击 <strong>Add a Pod</strong>。

![图片](img_091.webp)

在 <strong>Add a Pod</strong> 页面上，为您所在的环境添加 <strong>Horizon Connection Server</strong>。建议专门为此用途构建一台或多台专用的 Horizon Connection Server。提供相应的 <strong>Username</strong> 和 <strong>Password</strong>。确保所使用的帐户已能够登录到指定的 Horizon Connection Server，或者将该帐户添加到具有 Horizon Admin 角色的安全组中。

启用 <strong>Smart Card Authentication</strong> 和 <strong>True SSO</strong>。

![图片](img_092.webp)

单击<strong>下一步 (Next)</strong>，如有必要，可修改<strong>同步频率 (Sync Frequency)</strong>。

![图片](img_093.webp)

单击<strong>下一步 (Next)</strong>，查看<strong>摘要 (Summary)</strong>页面，准备就绪后，单击<strong>保存并配置 (Save & Configure)</strong>。

![图片](img_094.webp)

返回到<strong>虚拟应用集合 (Virtual Apps Collections)</strong>页面，选择刚刚添加的集合并注意查看<strong>同步状态 (Sync Status)</strong>。如有必要，单击<strong>同步 (Sync)</strong> > <strong>无保护措施同步 (Sync without safeguards)</strong>。<strong>同步状态 (Sync Status)</strong>应更改为<strong>已启动 (Started)</strong>。

![图片](img_095.webp)

刷新该列以查看更新后的状态。

![图片](img_096.webp)

导航至<strong>资源 (Resources)</strong> > <strong>虚拟应用 (Virtual Apps)</strong>。

![图片](img_097.webp)

此表将显示来自 VMware Horizon 的所有资源（已发布的应用和桌面）。授权将从 VMware Horizon 继承。它们<em>并非</em>在 WS1 Access 中分配。

您可以添加<strong>类别 (Categories)</strong>来帮助组织资源。如果某个类别尚不存在，请选择<strong>类别 (Categories)</strong>字段并输入所需的类别名称。设置完成后，单击<strong>添加类别 <name of category></strong>。

![图片](img_098.webp)

作为最终用户登录 Workspace ONE Access，并验证能够成功登录。同时验证预期的已发布应用或桌面是否可见。如果使用智能卡或 PIV，则<em>无法</em>使用 VMware Horizon HTML Access。最终用户计划使用的计算机上<strong>必须</strong>安装 Horizon Client。

---
