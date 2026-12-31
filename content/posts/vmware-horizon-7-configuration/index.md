---
title: "VMware Horizon 7.13.3 配置"
date: 2016-03-26T08:08:07
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "配置", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 4
aliases:
---
本文适用于所有 VMware Horizon 7 版本，包括 7.13.3。

- 变更日志
- 准备工作：
  - Horizon 服务账户
  - View Composer 的 vCenter 角色
  - Active Directory 委派
  - 事件 SQL 数据库
- Horizon 控制台
- 许可
- 管理员
- 服务台
- vCenter 与 View Composer
- 即时克隆域账户
- 限制远程访问（7.0.2 及更高版本）
- 禁用安全隧道
  - 禁用检查来源（Check Origin）
- 事件配置
  - 事件数据库与 Syslog
  - 事件数据库 SQL 索引
  - 事件查询
- 全局设置
- 全局策略
- 备份
- 技巧

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2019 年 12 月 14 日 – 新增 Horizon 控制台章节
- 2019 年 9 月 23 日 – 更新 Horizon 7.10 的文档链接。新增更多 Horizon Console 截图。
- 2019 年 7 月 28 日 – 全局设置 – 添加指向 [Lithnet.IdleLogoff – 空闲一段时间后注销用户（支持组策略）](https://blog.lithnet.io/2012/01/lithnetidlelogoff-log-off-users-after.html) 的链接
  - 并添加 Raymond Chen 的链接 [如何在一段时间无操作后注销用户，而不是仅仅锁定工作站？](https://devblogs.microsoft.com/oldnewthing/20190723-00/?p=102727)
- 2019 年 7 月 5 日 – 为 Horizon 7.9 新增更多 Horizon Console 操作说明
- 2019 年 3 月 23 日 – 全局设置 – 新增启用域列表和以当前用户身份登录的步骤
- 2018 年 8 月 2 日 – 服务台 – 添加指向 [Horizon Helpdesk Utility Fling](https://labs.vmware.com/flings/horizon-helpdesk-utility#summary) 的链接
- 2018 年 5 月 29 日 – 更新 Horizon 7.5 的文档链接
- 2018 年 1 月 5 日 – 更新 Horizon 7.4 的文档链接

## 准备工作

<a id="svcaccount"></a>

### Horizon 服务账户

1. 在 Active Directory 中创建一个账户，供 Horizon View 用于登录 vCenter。该账户也可供 Composer 和即时克隆（Instant Clones）用于在 Active Directory 中创建计算机账户。
2. 确保密码永不过期。
3. 域用户（Domain User）权限即可。所需权限将通过委派方式授予。

   ![](img_001.webp)

   ![](img_002.webp)

<a id="role"></a>

### View Composer 的 vCenter 角色

该角色拥有完整克隆和链接克隆所需的全部权限。请参阅 VMware Docs 上的 [vCenter Server 用户所需的特权](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-A878F876-B359-42FC-9124-A1E34BFB3319.html) 和 [View Composer 与即时克隆的 vCenter Server 用户所需的特权](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-467F552F-3034-4917-A985-B5E5FEC5C68F.html)。

请参阅 [产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&2=&260=&153=&154=&140=&23=) 了解支持的 vCenter 版本。

创建 vSphere 角色：

1. 在 vSphere Web Client 中，转到 **Administration**。

   ![](img_003.webp)

2. 在 **Roles** 节点中，单击加号图标以添加角色。

   ![](img_004.webp)

3. 如果使用 vTPM，则在左侧单击 **Cryptographic operations**。在右侧启用 **Clone**、**Decrypt**、**Direct Access**、**Encrypt** 和 **Manage KMS**。在右侧向下滚动以查看更多 **Cryptographic operations** 权限。

   ![](img_005.webp)

   1. 仍在 **Cryptographic operations** 中，向下滚动并启用 **Migrate** 和 **Register host**。

      ![](img_006.webp)

4. 在左侧单击 **Datastore**。在右侧启用 **Allocate space**、**Browse datastore** 和 **Low level file operations**。

   ![](img_007.webp)

5. 在左侧单击 **Folder**。在右侧启用 **Create folder** 和 **Delete folder**。

   ![](img_008.webp)

6. 在左侧单击 **Global**。在右侧启用 **Act as vCenter Server**、**Disable Methods** 和 **Enable Methods**，然后在右侧向下滚动以查看更多 **Global** 权限。

   ![](img_009.webp)

   1. 仍在 **Global** 中，启用 **Manage custom attributes**、**Set custom attribute** 和 **System tag**。

      ![](img_010.webp)

7. 在左侧单击 **Host**。在右侧的 Configuration 部分中启用 **Advanced Settings**。然后在右侧向下滚动以查看更多 **Host** 设置。

   ![](img_011.webp)

   1. 仍在 **Host** 中，向下滚动到 **Inventory** 部分，并单击 **Modify cluster**。

      ![](img_012.webp)

8. 在左侧单击 **Network**。在右侧启用 **All Network Privileges**。

   ![](img_013.webp)

9. 对于 Virtual SAN，启用 **Profile-driven storage** 及其下的所有权限。VMware 2094412 [在使用 VMware Virtual SAN (VSAN) 尝试部署链接克隆时，收到错误：Unable to connect to PBM sub system PB may be down](https://kb.vmware.com/s/article/2094412)

   ![](img_014.webp)

10. 在左侧单击 **Resource**。在右侧启用 **Assign virtual machine to resource pool** 和 **Migrate powered off virtual machine**。

    ![](img_015.webp)

11. 在左侧单击 **Storage views**。在右侧启用 **View**。

    ![](img_016.webp)

12. 在左侧单击 **Virtual Machine**。在右侧单击 **Change Configuration** 以启用所有 Configuration 权限。在右侧向下滚动以查看更多 **Virtual machine** 权限。

    ![](img_017.webp)

   1. 仍在 **Virtual Machine** 中，向下滚动并单击 **Edit Inventory** 以启用所有 Inventory 权限。

      ![](img_018.webp)

   2. 仍在 **Virtual Machine** 中，向下滚动到 **Interaction** 部分，启用 **Connect devices**，然后单击 **See more privileges**。

      ![](img_019.webp)

   3. 仍在 **Virtual Machine** 中，向下滚动并启用 **Perform wipe or shrink operations**、**Power Off**、**Power On**、**Reset** 和 **Suspend**。

      ![](img_020.webp)

   4. 仍在 **Virtual Machine** 中，向下滚动到 **Provisioning** 部分，启用 **Allow disk access**、**Clone template** 和 **Clone virtual machine**。然后单击 **See more privileges**。

      ![](img_021.webp)

   5. 仍在 **Virtual Machine** 中，向下滚动并启用 **Customize guest**、**Deploy template** 和 **Read customization specifications**。

      ![](img_022.webp)

   6. 仍在 **Virtual Machine** 中，向下滚动并单击 **Snapshot Management** 以启用所有 Snapshot 权限。

      ![](img_023.webp)

13. 单击 **Next**。

    ![](img_024.webp)

14. 将其命名为 **Horizon** 或类似名称。然后单击 **Finish**。

    ![](img_025.webp)

将角色分配给服务账户：

1. 在 Active Directory 中创建一个账户，供 Horizon View 用于登录 vCenter。
2. 在 vSphere Web Client 的 **Hosts and Clusters** 视图中，浏览到 vCenter 对象。必须在 vCenter 级别分配权限。在任何更低级别分配都不会生效。

   ![](img_026.webp)

3. 在右侧选择名为 **Permissions** 的选项卡。
4. 单击加号图标以添加权限。

   ![](img_027.webp)

5. 在 **Add Permission** 对话框中，执行以下操作：
  1. 更改 **User** 域。
  2. 搜索服务账户。
  3. 将 **Role** 更改为您在上一节中创建的角色。
  4. 勾选 **Propagate to children** 旁的复选框。
6. 单击 **OK**。

   ![](img_028.webp)

7. 服务账户现在显示在 **Permissions** 选项卡上。

   ![](img_029.webp)

8. 来自 VMware Docs [为 Horizon 7 和 View Composer 配置 vCenter Server 用户](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-80D653FA-BCC0-45B9-AF84-5E0EEC2AD139.html)：如果将 Horizon Composer 与 Windows vCenter Server 安装在同一台计算机上，则必须将 Horizon 服务账户设为该 Windows vCenter Server 计算机上的本地系统管理员。
  - 如果将 Horizon Composer 安装在与 Windows vCenter Server 不同的计算机上，则无需将 Horizon 服务账户设为 Windows vCenter Server 计算机上的本地管理员。但是，Horizon 服务账户必须是 Horizon Composer 独立计算机上的本地管理员。
9. 在 Horizon Composer 服务器上，右键单击开始按钮，然后单击 **Computer Management**。

   ![](img_030.webp)

10. 转到 **System Tools > Local Users and Groups > Groups**。双击 **Administrators**。添加 Horizon 服务账户，然后单击 **OK**。

    ![](img_031.webp)

<a id="addelegation"></a>

### 即时克隆和 Composer 的 Active Directory 委派

Horizon Composer 和即时克隆会在 Active Directory 中创建计算机对象。Horizon 配置了一个 Active Directory 服务账户，必须授予该账户创建计算机对象的权限。请参阅 VMware Docs 上的 [为即时克隆操作创建用户账户](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-E91881F4-F8C0-48A5-A1A4-61577E287E29.html)。

1. 在 Active Directory 中创建一个 OU，用于存放 Horizon Agent 计算机对象。

   ![](img_032.webp)

2. 在 Active Directory Users & Computers 中，右键单击 Horizon Agents OU，然后单击 **Delegate Control**。

   ![](img_033.webp)

3. 在 *Welcome to the Delegation of Control Wizard* 页面中，单击 **Next**。

   ![](img_034.webp)

4. 在 *Users or Groups* 页面中，为即时克隆和/或 Horizon Composer 添加 Active Directory 服务账户。然后单击 **Next**。

   ![](img_035.webp)

5. 在 *Tasks to Delegate* 页面中，选择 **Create a custom task to delegate**，然后单击 **Next**。

   ![](img_036.webp)

6. 在 *Active Directory Object Type* 页面中，执行以下操作：
  1. 将单选按钮切换为选择 **Only the following objects in the folder**。
  2. 勾选 **Create select objects in this folder** 和 **Delete selected objects in this folder** 旁的复选框。
7. 单击 **Next**。

   ![](img_037.webp)

8. 在 *Permissions* 页面中，勾选 **Read All Properties**、**Write All Properties** 和 **Reset Password** 旁的复选框。然后单击 **Next**。

   ![](img_038.webp)

9. 在 *Completing the Delegation of Control Wizard* 页面中，单击 **Finish**。

   ![](img_039.webp)

10. 如果在 **Active Directory Users & Computers** 中启用了 **Advanced Features**，查看该 OU 的属性，在 **Security** 选项卡上单击 **Advanced**，找到您的服务账户，应能看到类似下面的权限。

    ![](img_040.webp)

<a id="eventsdb"></a>

### 事件 SQL 数据库

需要一个全新的空 SQL 数据库来存储 View 事件。

1. 仅支持 SQL Server 身份验证，因此请确保在 SQL Server 的 **Properties** > **Security** 页面上启用了该验证方式。

   ![](img_041.webp)

2. 在 SQL Server Management Studio 中，创建一个新数据库。

   ![](img_042.webp)

3. 将其命名为 **VMwareHorizonEvents** 或类似名称。切换到 **Options** 选项卡。

   ![](img_043.webp)

4. 选择所需的 *Recovery model*，然后单击 **OK**。

   ![](img_044.webp)

5. 在 **Security > Logins** 下，如果尚不存在 SQL 登录，则添加一个。不支持 Windows 身份验证。
6. 右键单击某个 SQL 登录，然后单击 **Properties**。

   ![](img_045.webp)

7. 在 **User Mapping** 页面上，勾选 **VMwareHorizonEvents** 数据库旁的 Map 复选框。
8. 在底部，将该用户添加到 **db_owner** 数据库角色。完成后单击 **OK**。

   ![](img_046.webp)

<a id="horizonconsoles"></a>

## Horizon 控制台

Horizon Connection Server 桌面上有一个图标，用于启动 Horizon 7 Administrator Console。

![](img_047.webp)

Horizon 7.5 及更高版本有两个管理控制台：

- Horizon Console（HTML5）
- Horizon Administrator（Flex）——基于 Flash

在 Horizon 7.5 至 7.10 版本中，Horizon Console 的功能尚不完整，因此大多数管理员仍继续使用基于 Flash 的 Horizon Administrator。在这些版本中，可以通过导航到 https://viewConnectionServer/newadmin 来访问 Horizon Console（在 Connection Server FQDN 末尾添加 **/newadmin**）。或者单击 Horizon Administrator 控制台右上角的 Horizon Console 链接。

在 Horizon 7.10 及更高版本中，Horizon Console 功能已完整，现在成为主要的管理界面。基于 Flash 的 Horizon Administrator 现已弃用。

在 Horizon 7.11 及更高版本中：

- 当您连接到 Horizon Administrator（在 Connection Server URL 末尾添加 **/admin**）时，系统会提示您在 Horizon Console 和 Horizon Administrator 之间选择。在早期版本的 Horizon 中，访问 **/admin** 总是会打开基于 Flash 的管理控制台。

  ![](img_048.webp)

- 如果导航到 **/newadmin**，系统会重定向到 **/admin**，在那里您可以在两个控制台之间进行选择。
- 可以通过导航到 **/flexadmin** 直接进入基于 Flash 的管理控制台。

Horizon Console 7.11 及更高版本的 Dashboard 可以显示 Connection Server 的 CPU/内存信息：

1. 在左上角，展开 **Monitor** 并单击 **Dashboard**。

   ![](img_049.webp)

2. 在右侧，左上角名为 **System Health** 的块中，单击 **VIEW**。

   ![](img_050.webp)

3. 在左侧选中 **Components** 的情况下，右侧的第一个选项卡是 **Connection Servers**。它显示 pod 中的 Connection Server 列表以及每台服务器的 **CPU** 和 **Memory** 消耗情况。

   ![](img_051.webp)

<a id="licensing"></a>

## 许可

从 Horizon 7.9 开始，可以在**新的基于 HTML5 的 Horizon Console** 或**经典的基于 Flash 的 Horizon Administrator** 中配置 Horizon 许可。

1. 打开 Horizon Console 或 Horizon Administrator。
2. 使用 Horizon 管理员账户登录。

   ![](img_052.webp)

   ![](img_053.webp)

3. 在 Horizon Console 左侧，展开 **Settings** 并单击 **Product Licensing and Usage**。

   ![](img_054.webp)

   1. 或者在 Horizon Administrator 左侧的 **View Configuration** 下，单击 **Product Licensing and Usage**。

      ![](img_055.webp)

4. 在右侧窗格的左上角，单击 **Edit License**。

   ![](img_056.webp)

   ![](img_057.webp)

5. 在 *Edit License* 窗口中，输入您的许可证序列号，然后单击 **OK**。
6. 将显示许可信息：
  - 显示许可证到期时间。
  - **Application Remoting**（已发布的应用程序）需要 Horizon **Advanced** 版。
  - **Skype Optimization** 需要 Horizon **Advanced** 版。
  - 在 Horizon 7.13 中，**Instant Clones** 在所有 Horizon 版本中均可用。在 7.13 之前，即时克隆需要 Horizon **Enterprise** 版。
  - **Session Collaboration** 需要 Horizon **Enterprise** 版。
  - **Help Desk tool** 需要 Horizon **Enterprise** 版。

    ![](img_058.webp)

    ![](img_059.webp)

<a id="administrators"></a>

## Horizon 管理员

要配置 Horizon 管理员：

1. 在 Horizon Console 7.8 或更高版本中，在左侧展开 **Settings**，然后单击 **Administrators**。

   ![](img_060.webp)

  - 或者在 Horizon Administrator 左侧，展开 **View Configuration**，然后单击 **Administrators**。

    ![](img_061.webp)

2. 在右侧靠近顶部的位置，单击 **Add User or Group**。

   ![](img_062.webp)

   ![](img_063.webp)

3. 在 *Select administrators or groups* 页面中，单击 **Add**。

   ![](img_064.webp)

   ![](img_065.webp)

4. 输入您想授予 Horizon Administrator 权限的组名称，然后单击 **Find**。
5. 找到组后，勾选该组旁的复选框（或突出显示该组），然后单击 **OK**。

   ![](img_066.webp)

   ![](img_067.webp)

6. 继续添加组，或直接单击 **Next**。
   注意：此向导只允许选择一个角色；因此，只能添加将被分配相同角色的组。您可以多次运行该向导。
7. 在 *Select a role* 页面中，选择角色（例如 **Administrators**）。较新版本的 Horizon 包含内置的 **Help Desk Administrators** 角色，可授予对服务台工具的访问权限。然后单击 **Next**。

   ![](img_068.webp)

   ![](img_069.webp)

8. 选择一个将应用该权限的访问组，然后单击 **Finish**。
  - 访问组（Access Group）允许您将权限指定给特定池，而不是所有池。
  - 注意：如果您打算将 Horizon 与 VMware Identity Manager（又名 VMware Access）集成，则只有 **Root** 访问组中的池会与 Identity Manager 同步。其他访问组将不起作用。

    ![](img_070.webp)

    ![](img_071.webp)

<a id="helpdesk"></a>

### 服务台网站

Horizon 7.2 及更高版本在 Horizon Connection Server 中内置了一个新的基于 Web 的服务台工具。

- 在 Horizon Console（Horizon 7.5 及更高版本）中，只需在搜索框中输入用户名。

  ![](img_072.webp)

- VMware 还提供了一个备选工具 [Horizon Helpdesk Utility Fling](https://labs.vmware.com/flings/horizon-helpdesk-utility#summary)

  ![](img_073.webp)

- 对于 Horizon 7.2 至 7.4，请转到 **https://HorizonFQDN/helpdesk**（例如 https://view.corp.com/helpdesk）。

  ![](img_074.webp)

**Desktops** 和 **Applications** 选项卡可让您查看该用户有权使用的内容。您甚至可以导出这些列表。

![](img_075.webp)

在 **Sessions** 选项卡上，单击某个会话以查看更多详细信息。

![](img_076.webp)

在 **Details** 选项卡上，向下滚动可找到 **Remote Assistance** 之类的操作按钮。这些按钮有些隐蔽。

![](img_077.webp)

继续向下滚动，您会看到 **Logon Segments**。

![](img_078.webp)

**Processes** 选项卡可让您结束用户会话中的进程。

![](img_079.webp)

关于服务台功能的说明：

- **Enterprise Licensing** – 服务台工具需要 Horizon Enterprise 版许可证，或 Horizon Apps Advanced 版许可证。Horizon Standard Edition 许可证不包含此工具。在 Horizon 7.3 及更高版本中，**Product Licensing** 页面会指示服务台是否已获得许可。

  ![](img_080.webp)

  ![](img_081.webp)

- 在 Horizon 7.2 中，只有 **Full Horizon Administrators** 可以登录服务台网页。
- Horizon 7.3 及更高版本内置了可登录服务台工具的 **Help Desk Administrators** 角色。

  ![](img_082.webp)

  ![](img_083.webp)

  - 将服务台用户添加到 **Administrators and Groups** 选项卡，并为其分配一种服务台角色。

    ![](img_084.webp)

    ![](img_085.webp)

- **15 minutes of History** – 仅收集 15 分钟的指标数据。如需更长时间的历史监控，请使用 [vRealize Operations for Horizon](https://www.carlstalhood.com/vmware-vrealize-operations-for-horizon/)。
- 请参阅 Rob Beekmans 的 [Helpdesk functionality added to VMware Horizon 7.2](https://robbeekmans.net/vmware/helpdesk-functionality-added-vmware-horizon-7-2/)。
- 根据 Pascal van de Bor 的 [Horizon 7.2: With a little helpdesk from my friends](https://www.pascalswereld.nl/2017/07/02/horizon-7-2-with-a-little-helpdesk-from-my-friends/)，需要禁用 checkOrigin，以防止出现“Authentication failed, invalid domain, username or password. Please try again”错误。

请参阅 VMware Docs 上的 [Horizon Help Desk Tool 中用户的故障排除](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-administration/GUID-AA5EA53A-8660-42C0-AD5A-3CFBA2B87340.html)。

<a id="vcenter"></a>

## vCenter 连接与可选的 Horizon Composer

Horizon 必须连接到 vCenter，原因有多个：

- 对虚拟机进行电源管理
- 使用即时克隆或 Horizon Composer 创建新虚拟机
- 使用即时克隆或 Horizon Composer 更新虚拟机

请参阅 [产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&2=&260=&153=&154=&140=&23=) 了解支持的 vCenter 版本。

如果要向 Horizon 添加多台 vCenter 服务器，请确保每台 vCenter Server 都有唯一的 ID。在 vSphere Web Client 中，转到 vCenter Server > **Manage** > **Settings** > **General** > **Edit** > **Runtime Settings**，确认每台 vCenter 服务器的 ID 都是唯一的。

![](img_086.webp)

1. 在 Horizon Console 7.8 或更高版本中，在左侧展开 **Settings**，然后单击 **Servers**。

   ![](img_087.webp)

  - 或者在 Horizon Administrator 左侧，展开 **View Configuration**，然后单击 **Servers**。

    ![](img_088.webp)

2. 在右侧窗格的 *vCenter Servers* 选项卡中，单击 **Add**。

   ![](img_089.webp)

   ![](img_090.webp)

3. 在 *VC Information* 页面中，执行以下操作：
  1. 在 **Server address** 字段中，输入 vCenter 服务器的 FQDN。
    - 请参阅 [产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&2=&260=&153=&154=&140=&23=) 了解支持的 vCenter 版本。
  2. 在 **User Name** 字段中，输入之前创建的 Active Directory 账户（domainname\username），Horizon 将使用该账户登录 vCenter。
  3. 同时输入服务账户的密码。
4. 单击 **Next**。

   ![](img_091.webp)

   ![](img_092.webp)

5. 如果看到有关无效证书的消息，请单击 **View Certificate**。然后单击 **Accept**。

   ![](img_093.webp)

   ![](img_094.webp)

   ![](img_095.webp)

6. 在 *View Composer* 页面中，如果使用 Horizon Composer，则执行以下操作：
  1. 选择 **Standalone View Composer Server**。
  2. 输入 Composer Server 的 FQDN，以及用于访问 Horizon Composer 服务器的账户凭据。该服务账户必须是 Horizon Composer Server 上的本地管理员。
7. 单击 **Next**。

   ![](img_096.webp)

   ![](img_097.webp)

8. 如果看到无效证书，请单击 **View Certificate**。然后单击 **Accept**。

   ![](img_098.webp)

   ![](img_099.webp)

   ![](img_100.webp)

9. 如果使用 Horizon Composer，则在 *View Composer Domains* 页面中执行以下操作：
  1. 单击 **Add**。

     ![](img_101.webp)

     ![](img_102.webp)

  2. 输入将在其中创建虚拟桌面计算机对象的完整域名。
  3. 输入具有[创建计算机对象权限](https://kb.vmware.com/s/article/1007659)的 Active Directory 服务账户凭据，然后单击 **Submit**。

     ![](img_103.webp)

     ![](img_104.webp)

10. 然后单击 **Next**。
11. 在 *Storage* 页面中，执行以下操作：
  1. **Reclaim VM disk space** 在操作期间需要 IOPS。即时克隆不需要此功能。
  2. 勾选 **Enable Horizon Storage Accelerator** 复选框，并将主机缓存大小增加到 **2048**。注意：
    - 即时克隆需要 Horizon Storage Accelerator。
    - Horizon Storage Accelerator 会导致创建摘要文件，从而增加磁盘空间需求并延长 Recompose 池所需的时间。
12. 单击 **Next**。

    ![](img_105.webp)

    ![](img_106.webp)

13. 在 *Ready to Complete* 页面中，单击 **Submit**。

    ![](img_107.webp)

    ![](img_108.webp)

<a id="instantclonedomainadmin"></a>

## 即时克隆域账户

如果计划使用即时克隆创建非持久性虚拟桌面，则添加一个可将计算机加入域的管理员账户。

1. 在 Horizon Console 7.9 或更高版本中，在左侧展开 **Settings** 并单击 **Instant Clone Domain Accounts**。

   ![](img_109.webp)

  - 或者在 Horizon Administrator 左侧，展开 **View Configuration**，然后单击 **Instant Clone Domain Accounts**。

    ![](img_110.webp)

2. 在右侧单击 **Add**。

   ![](img_111.webp)

   ![](img_112.webp)

3. 选择域。
4. 输入可将计算机加入域的服务账户凭据。单击 **OK**。

   ![](img_113.webp)

   ![](img_114.webp)

<a id="checkorigin"></a>

### 禁用检查来源（Check Origin）

如果使用任何与服务器 DNS 名称不匹配的 DNS 名称（例如[负载均衡 DNS 名称](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)）连接 Horizon Connection Server，则除非按照 VMware 2144768 [在 Horizon 7 中访问 Horizon View Administrator 页面时显示空白错误窗口](https://kb.vmware.com/s/article/2144768) 中所述禁用 Origin Check，否则可能无法工作。

![](img_115.webp)

<a id="restrictremoteaccess"></a>

## 限制远程访问

**Users and Groups** 节点新增了 **Remote Access** 选项卡。您可以在 Horizon Console 或 Horizon Administrator 中进行配置。

![](img_116.webp)

![](img_117.webp)

如果向此选项卡添加组或用户，则只有这些组和用户可以通过 Unified Access Gateway (UAG) 或 Security Server 登录。

![](img_118.webp)

![](img_119.webp)

不在列表中的用户无法通过 Unified Access Gateway (UAG) 或 Security Server 登录。

![](img_120.webp)

<a id="tunnel"></a>

## 禁用安全隧道

默认情况下，内部 Horizon Client 通过 Horizon Connection Server 隧道（代理）Blast 或 PCoIP 来连接 Horizon Agent。如果内部 Horizon Client 直接连接 Horizon Agent，而不是经过 Connection Server，效率会更高。

- 如果启用了隧道，并且重新启动 Connection Server，则用户连接将会断开。
- 如果禁用了隧道，则重新启动 Connection Server 不会影响现有连接。

要在 Horizon Console 或 Horizon Administrator 中禁用隧道：

1. 在 Horizon Console 左侧，展开 **Settings**，然后单击 **Servers**。

   ![](img_121.webp)

  - 或者在 Horizon Administrator 左侧，展开 **View Configuration**，然后单击 **Servers**。

    ![](img_122.webp)

2. 在右侧，切换到 **Connection Servers** 选项卡。

   ![](img_123.webp)

   ![](img_124.webp)

3. 单击 Connection Server 将其突出显示，然后单击 **Edit**。

   ![](img_125.webp)

   ![](img_126.webp)

4. 在 *General* 选项卡上，取消勾选 **HTTP(S) Secure Tunnel** 和两个 Gateway 旁的复选框。单击 **OK**。
5. 注意：如果在内部使用 HTML5 Blast，则禁用 Blast Secure Gateway 会导致 HTML5 Blast 连接直接连接到 Horizon Agent，而 Agent 证书很可能不受信任。较新版本的 Horizon 提供了 **Blast Secure Gateway only for HTML Access** 选项。

   ![](img_127.webp)

   ![](img_128.webp)

<a id="eventconfig"></a>

## 事件数据库与 Syslog

1. 在 Horizon Console 7.9 或更高版本中，在左侧展开 **Settings** 并单击 **Event Configuration**。

   ![](img_129.webp)

  - 或者在 Horizon Administrator 中，展开 **View Configuration**，然后单击 **Event Configuration**。

    ![](img_130.webp)

2. 在右侧的 *Event Database* 下，单击 **Edit**。

   ![](img_131.webp)

   ![](img_132.webp)

3. 在 **Edit Event Database** 对话框中，执行以下操作：
  1. 输入 SQL 服务器的名称。
  2. 选择 **Microsoft SQL Server** 作为 *Database type*。
  3. 输入数据库的名称。
  4. 输入 SQL 账户凭据（不支持 Windows 身份验证）。
  5. 可选择性地为 *Table prefix* 输入 **VE_**（或类似内容）。这允许您将同一个事件数据库用于多个 View 安装。
4. 单击 **OK**。

   ![](img_133.webp)

   ![](img_134.webp)

5. 在右侧的 **Event Settings** 部分，可以单击 **Edit** 来更改在 Horizon Console 或 Horizon Administrator 中显示的事件时间范围。

   ![](img_135.webp)

   ![](img_136.webp)

6. 要添加 **Syslog** 服务器，请查看页面右侧。

   ![](img_137.webp)

   ![](img_138.webp)

7. 有记录到文件（Events to File System）的配置选项。

   ![](img_139.webp)

   ![](img_140.webp)

8. 可以转到 **Monitor > Events** 查看数据库中的事件。

   ![](img_141.webp)

   ![](img_142.webp)

<a id="sqlindex"></a>

### 事件数据库 SQL 索引

VMware 知识库文章 – [VMware View 6.0.x 中的事件数据库性能极慢 (2094580)](https://kb.vmware.com/s/article/2094580)：症状：

- 在 View 中浏览时，VMware View 6.0.x 中的事件数据库性能极慢
- 承载事件数据库的 SQL 服务器 CPU 使用率很高
- 事件数据库越大，查询运行越慢。

要解决此问题，请创建索引。在 SQL 事件数据库上运行以下命令：

```
CREATE INDEX IX_eventid ON dbo.VDIevent_data (eventid)
```

将 VDIevent_data 替换为使用事件数据库前缀的表名。

<a id="eventqueries"></a>

### 事件查询

VMware Fling – [Horizon View Event Notifier](https://labs.vmware.com/flings/horizon-view-event-notifier)：收集警报并通过电子邮件 (SMTP) 发送给配置过程中指定的用户。它支持跨多个 Horizon View Pod 聚合警报，并对原本很难收到通知的 Horizon View 警报进行近乎实时的告警。

Chris Halstead – [VMware Horizon View Events Database Export Utility](https://chrisdhalstead.net/2015/01/26/vmware-horizon-view-events-database-export-utilt/)：该实用程序允许管理员轻松地对数据进行非常详细的筛选，并将其导出为 .csv。您可以根据时间范围、事件严重性、事件来源、会话类型（应用程序或桌面）、用户名和事件类型进行筛选。该应用程序允许对数据进行极其精细的导出。导出的列也可以自定义，并且该应用程序会从 View 事件数据库中的实时表和历史表中导出数据。

VMware 知识库文章 – [创建 SQL 视图以检索一段时间内并发桌面会话数的前 50 个最大值](https://kb.vmware.com/s/article/2089816)：本文提供了创建数据库视图的步骤，以便从 event_historical 表中检索一段时间内并发桌面会话数的最大值。

要从 event_historical 表中检索一段时间内并发桌面会话数的前 50 个最大值，请运行以下查询：

```
select Count, Time from(select top 50 DOB.<prefix>_data_historical.IntValue as 'Count', DOB.<prefix>_historical.Time as 'Time' from DOB.<prefix>_historical.DOB.<prefix>_data_historical where DOB.<prefix>_historical.EventID = DOB.<prefix>_data_historical.EventID and DOB.<prefix>_data_historical.Name = 'UserCount' and DOB.<prefix>_historical.EventType='BROKER_DAILY_MAX_DESKTOP order by DOB.<prefix>_historical.Time DESC) A Order by Time
```

其中 <prefix> 是事件表的前缀。您可以通过检查其他视图定义（例如 user_events）来找到必须使用的前缀。

<a id="globalsettings"></a>

## 全局设置

1. 在 Horizon Console 7.9 或更高版本中，在左侧展开 **Settings** 并单击 **Global Settings**。或者在 Horizon Administrator 左侧的 **View Configuration** 下，单击 **Global Settings**。

   ![](img_143.webp)

   ![](img_144.webp)

2. 在右侧的 *Global Settings* 下，在 **General Settings** 选项卡（或 **General** 部分）中，单击 **Edit**。

   ![](img_145.webp)

   ![](img_146.webp)

3. 设置 **Connection Server Session Timeout**（仅 7.13）或 **View Administrator session timeout**，该设置同时适用于管理员和服务台。最大值为 4320 分钟（72 小时）。

   ![](img_147.webp)

   ![](img_148.webp)

   ![](img_149.webp)

4. **Forcibly disconnect users** 是一种**活动**会话超时。它不是空闲超时，因为它不关心用户是否在工作。默认值为 10 小时，因此请考虑增加该值。注意：此计时器不会将用户从 Windows 注销。它只是断开用户连接，并要求用户重新登录 Horizon Connection Server。

   ![](img_150.webp)

   ![](img_151.webp)

5. 在 **Client-dependent settings** 下，您可以设置空闲超时。这是断开连接，而不是注销。

   ![](img_152.webp)

   ![](img_153.webp)

6. 要配置桌面会话的空闲超时：
  - [Lithnet.IdleLogoff – 空闲一段时间后注销用户（支持组策略）](https://blog.lithnet.io/2012/01/lithnetidlelogoff-log-off-users-after.html)
  - 使用 [http://myvirtualcloud.net/vmware-view-disconnect-logoff-or-shutdown-your-vm-when-idle/](http://myvirtualcloud.net/vmware-view-disconnect-logoff-or-shutdown-your-vm-when-idle) 中的说明。
  - 创建屏幕保护程序。[http://communities.vmware.com/message/1756450?tstart=0](https://communities.vmware.com/message/1756450?tstart=0)
  - Raymond Chen – [由屏幕保护程序引起的 Windows 事件日志条目触发的计划任务](https://devblogs.microsoft.com/oldnewthing/20190723-00/?p=102727)
7. **Enable automatic status updates** 启用 Horizon Administrator 左上角所显示表格的自动更新。

   ![](img_154.webp)

   ![](img_155.webp)

8. 在 Horizon 7.8 及更高版本中，Horizon Console 和 Horizon Administrator 中的 **Send domain list** 选项默认未勾选，这意味着用户必须输入域名，而不是从列表中选择。勾选此复选框可恢复 Horizon 7.7 及更早版本的功能。请参阅 VMware 博客文章 [Changes in Logon for VMware Horizon](https://blogs.vmware.com/euc/2019/03/logon-vmware-horizon.html)。注意：此设置可在 Horizon Console 7.10 及更高版本中配置。

   ![](img_156.webp)

   ![](img_157.webp)

9. 根据需要进行其他更改。完成后单击 **OK**。

Horizon 7.8 及更高版本默认禁用“Log On as Current User”。要启用此客户端功能：

1. 在 Horizon Console 7.10 或更高版本中，在左侧展开 **Settings**，然后单击 **Servers**。

   ![](img_158.webp)

  - 或者在 Horizon Administrator 左侧，展开 **View Configuration** 并单击 **Servers**。

    ![](img_159.webp)

2. 在右侧，切换到 **Connection Servers** 选项卡。

   ![](img_160.webp)

   ![](img_161.webp)

3. 突出显示一个 Connection Server，然后单击 **Edit**。

   ![](img_162.webp)

   ![](img_163.webp)

4. 切换到 **Authentication** 选项卡。

   ![](img_164.webp)

   ![](img_165.webp)

5. 向下滚动。勾选 **Accept logon as current user** 旁的复选框。单击 **OK**。

   ![](img_166.webp)

   ![](img_167.webp)

Horizon 7.11 及更高版本可以限制连接使用最低版本的 Horizon Client。💡

1. 在 Horizon Console 7.11 或更高版本中，在左侧展开 **Settings**，然后单击 **Global Settings**。
2. 在右侧，切换到名为 **Client Restriction Settings** 的选项卡。
3. 单击 **Edit**。

   ![](img_168.webp)

4. 为每种客户端类型输入最低版本号。完成后单击 **OK**。

   ![](img_169.webp)

5. 当您尝试启动图标时将强制执行客户端版本检查。

   ![](img_170.webp)

<a id="globalpolicies"></a>

## 全局策略

默认情况下，多媒体重定向处于禁用状态。您可以在全局策略中启用它。

1. 在 Horizon Console 7.8 或更高版本中，转到 **Settings > Global Policies**。或者在 Horizon Administrator 中，转到 **Policies > Global Policies**。

   ![](img_171.webp)

   ![](img_172.webp)

2. 在右侧单击 **Edit Policies**。

   ![](img_173.webp)

   ![](img_174.webp)

3. 将多媒体重定向设置为 **Allow**，然后单击 **OK**。请注意，多媒体重定向未加密。

   ![](img_175.webp)

   ![](img_176.webp)

<a id="backups"></a>

## 备份

Connection Server LDAP 备份和 Composer 数据库备份可以在 Horizon Administrator 或 Horizon Console 中配置。

1. 在 Horizon Console 7.8 或更高版本中，在左侧展开 **Settings** 并单击 **Servers**。或者在 Horizon Administrator 左侧，展开 **View Configuration**，然后单击 **Servers**。

   ![](img_177.webp)

   ![](img_178.webp)

2. 在右侧，切换到 **Connection Servers** 选项卡。

   ![](img_179.webp)

   ![](img_180.webp)

3. 选择一个 Horizon Connection Server，然后单击 **Backup Now**。备份可在 **C:\ProgramData\VMware\VDM\backups** 中找到。

   ![](img_181.webp)

   ![](img_182.webp)

4. 要更改自动备份设置，请对 Horizon Connection Server 执行 **Edit**，然后切换到 **Backup** 选项卡。

   ![](img_183.webp)

   ![](img_184.webp)

5. 您可以计划自动备份。这也会备份 View Composer 数据库，但不会备份 vCenter 数据库。请参阅 VMware 1008046 [对 VMware View Manager 执行端到端备份和还原](https://kb.vmware.com/s/article/1008046)。

   ![](img_185.webp)

   ![](img_186.webp)

<a id="tips"></a>

## 技巧

VMware 博客文章 [成功部署 Horizon VDI 的 10 个技巧](https://blogs.vmware.com/services-education-insights/2017/01/top-10-tips-successful-horizon-vdi.html)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
