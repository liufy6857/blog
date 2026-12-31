---
title: "Omnissa Horizon 8 控制台配置"
date: 2020-08-13T07:39:49
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "配置", "VDI", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 2
aliases:
---
本文适用于所有 Omnissa Horizon 2006（即 8.0）及更高版本。

- 更新日志
- 准备工作：
  - Horizon 服务账户
  - Horizon 的 vCenter 角色
  - Active Directory 委派
  - 事件 SQL 数据库
- Horizon 控制台
- 许可
- 管理员
- 帮助台
- vCenter
- 即时克隆域账户
- 限制远程访问
- 禁用安全隧道
- 事件数据库和 Syslog
- 全局设置
  - 客户端版本限制
- 全局策略
- 备份

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 更新日志

- 2023 年 7 月 8 日 – 全局设置 – Horizon 2306 (8.10) 及更高版本中的 **Horizon Agent 限制**
- 2021 年 9 月 30 日 – Horizon 控制台 – 新增在 Horizon 2106 及更高版本中禁用 CORS 以修复 HTML Access 的步骤
- 2021 年 1 月 8 日 – 针对 Horizon 2012 (8.1) 全面更新本文
- 2020 年 8 月 14 日 – 针对 Horizon 2006（即 Horizon 8）全面更新本文

## 准备工作

<a id="svcaccount"></a>

### Horizon 服务账户

1. 在 Active Directory 中创建一个账户，供 Omnissa Horizon 用于登录 vCenter。该账户也可用于让即时克隆在 Active Directory 中创建计算机账户。
2. 确保密码永不过期。
3. 域用户（Domain User）权限即可。所需权限将在相应位置进行委派。

   ![](img_001.webp)

   ![](img_002.webp)

<a id="role"></a>

### Horizon 的 vCenter 角色

该角色包含完整克隆和即时克隆所需的全部权限。请参阅 Omnissa Docs 上的 [Privileges Required for the vCenter Server User With Instant Clones](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/PrivilegesRequiredforthevCenterServerUserWithInstantClones.html)。

受支持的 vCenter 版本请参阅 [产品互操作性矩阵](https://interopmatrix.omnissa.com/Interoperability)。

创建 vSphere 角色：

1. 在 vSphere Web Client 中，点击汉堡菜单图标，然后点击 **Administration**。

   ![](img_003.webp)

2. 在 **Roles** 节点中，点击 NEW 添加一个角色。

   ![](img_004.webp)

3. 为新角色命名。

   ![](img_005.webp)

4. 如果使用 vTPM，则在左侧点击 **Cryptographic operations**。在右侧启用 **Clone**、**Decrypt**、**Direct Access**、**Encrypt** 和 **Manage KMS**。在右侧向下滚动可查看更多 **Cryptographic operations** 权限。

   ![](img_006.webp)

   1. 仍在 **Cryptographic operations** 中，向下滚动并启用 **Migrate** 和 **Register host**。

      ![](img_007.webp)

5. 在左侧点击 **Datastore**。在右侧启用 **Allocate space** 和 **Browse datastore**。

   ![](img_008.webp)

6. 在左侧点击 **Folder**。在右侧启用 **Create folder** 和 **Delete folder**。

   ![](img_009.webp)

7. 在左侧点击 **Global**。在右侧启用 **Act as vCenter Server**、**Disable Methods** 和 **Enable Methods**，然后在右侧向下滚动以查看更多 **Global** 权限。

   ![](img_010.webp)

   1. 仍在 **Global** 中，启用 **Manage custom attributes** 和 **Set custom attribute**。

      ![](img_011.webp)

8. 在左侧点击 **Host**。在右侧的 Configuration 区域中启用 **Advanced Settings**。然后在右侧向下滚动以查看更多 **Host** 设置。

   ![](img_012.webp)

   1. 仍在 **Host** 中，向下滚动到 **Inventory** 区域并点击 **Modify cluster**。

      ![](img_013.webp)

9. 在左侧点击 **Network**。在右侧启用 **Assign network**。

   ![](img_014.webp)

10. 对于 Virtual SAN，启用 **Profile-driven storage** 及其下的所有权限。

    ![](img_015.webp)

11. 在左侧点击 **Resource**。在右侧启用 **Assign virtual machine to resource pool** 和 **Migrate powered on virtual machine**。

    ![](img_016.webp)

12. 在左侧点击 **Virtual Machine**。在右侧点击 **Change Configuration** 以启用所有 Configuration 权限。在右侧向下滚动以查看更多 **Virtual machine** 权限。

    ![](img_017.webp)

   1. 仍在 **Virtual Machine** 中，向下滚动并选中 **Edit Inventory** 下的全部权限。

      ![](img_018.webp)

   2. 仍在 **Virtual Machine** 中，向下滚动到 **Interaction** 区域，启用 **Connect devices**，然后点击 **See more privileges**。

      ![](img_019.webp)

   3. 仍在 **Virtual Machine** 中，向下滚动并启用 **Perform wipe or shrink operations**、**Power off**、**Power on**、**Reset** 和 **Suspend**。

      ![](img_020.webp)

   4. 仍在 **Virtual Machine** 中，向下滚动到 **Provisioning** 区域，启用 **Allow disk access**、**Clone template** 和 **Clone virtual machine**。然后点击 **See more privileges**。

      ![](img_021.webp)

   5. 仍在 **Virtual Machine** 中，向下滚动并启用 **Customize guest**、**Deploy template** 和 **Read customization specifications**。

      ![](img_022.webp)

   6. 仍在 **Virtual Machine** 中，向下滚动并点击 **Snapshot Management** 以启用所有 Snapshot 权限。

      ![](img_023.webp)

13. 点击 **Create**。

    ![](img_024.webp)

将角色分配给服务账户：

1. 在 Active Directory 中创建一个账户，供 Horizon 用于登录 vCenter。
2. 在 vSphere Web Client 的 **Hosts and Clusters** 视图中，浏览到 vCenter 对象。权限必须在 vCenter 级别分配，在更低的任何级别都无法生效。

   ![](img_025.webp)

3. 在右侧选择名为 **Permissions** 的选项卡。
4. 点击加号图标添加一项权限。

   ![](img_026.webp)

5. 在 **Add Permission** 对话框中执行以下操作：
   1. 更改 **User** 域。
   2. 搜索该服务账户。
   3. 将 **Role** 更改为上一节中创建的角色。
   4. 勾选 **Propagate to children** 旁边的复选框。
6. 点击 **OK**。

   ![](img_027.webp)

7. 现在，该服务账户会显示在 **Permissions** 选项卡上。

   ![](img_028.webp)

<a id="addelegation"></a>

### 即时克隆的 Active Directory 委派

Horizon 即时克隆会在 Active Directory 中创建计算机对象。Horizon 配置了一个 Active Directory 服务账户，必须为其授予创建计算机对象的权限。请参阅 Omnissa Docs 上的 [Create a User Account for Instant-Clone Operations](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/CreateaUserAccountforInstantCloneOperations.html)。

1. 在 Active Directory 中创建一个 OU，用于存放 Horizon Agent 计算机对象。

   ![](img_029.webp)

2. 在 Active Directory Users & Computers 中，右键点击 Horizon Agents OU，然后点击 **Delegate Control**。

   ![](img_030.webp)

3. 在 *Welcome to the Delegation of Control Wizard* 页面中点击 **Next**。

   ![](img_031.webp)

4. 在 *Users or Groups* 页面中添加用于即时克隆和/或 Horizon Composer 的 Active Directory 服务账户。然后点击 **Next**。

   ![](img_032.webp)

5. 在 *Tasks to Delegate* 页面中，选择 **Create a custom task to delegate**，然后点击 **Next**。

   ![](img_033.webp)

6. 在 *Active Directory Object Type* 页面中执行以下操作：
   1. 将单选按钮切换为 **Only the following objects in the folder**。
   2. 勾选 **Create select objects in this folder** 和 **Delete selected objects in this folder** 旁边的复选框。
7. 点击 **Next**。

   ![](img_034.webp)

8. 在 *Permissions* 页面中，勾选 **Read All Properties**、**Write All Properties** 和 **Reset Password** 旁边的复选框。然后点击 **Next**。

   ![](img_035.webp)

9. 在 *Completing the Delegation of Control Wizard* 页面中点击 **Finish**。

   ![](img_036.webp)

10. 如果在 **Active Directory Users & Computers** 中查看 **Advanced Features**，则在查看该 OU 的属性时，在 **Security** 选项卡中点击 **Advanced**，找到你的服务账户，应该会看到类似如下的权限。

    ![](img_037.webp)

<a id="eventsdb"></a>

### 事件 SQL 数据库

Horizon 2103 (8.2) 及更高版本支持 PostgreSQL。请参阅 Omnissa Docs 上的 [Prepare a PostgreSQL Database for Event Reporting](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/PrepareaPostgreSQLDatabaseforEventReportinginHorizonConsole.html)。

Horizon 2106 (8.3) 及更高版本支持连接事件数据库的 SSL。请参阅 Omnissa Docs 上的 [SSL Connection to Event Database](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/SSLConnectiontoEventDatabase.html)。

需要一个新的空 SQL 数据库来存储 Horizon 事件。

1. 仅支持 SQL Server 身份验证，因此请确保在 SQL Server 的 **Properties** > **Security** 页面中启用了该方式。

   ![](img_038.webp)

2. 在 SQL Server Management Studio 中创建一个新数据库。

   ![](img_039.webp)

3. 将其命名为 **OmnissaHorizonEvents** 或类似名称。切换到 **Options** 选项卡。

   ![](img_040.webp)

4. 选择所需的 *Recovery model*，然后点击 **OK**。

   ![](img_041.webp)

5. 在 **Security > Logins** 下，如果尚不存在 SQL 登录账户则添加一个。不支持 Windows 身份验证。

   ![](img_042.webp)

6. 右键点击 SQL 登录账户并点击 **Properties**。

   ![](img_043.webp)

7. 在 **User Mapping** 页面中，勾选 **OmnissaHorizonEvents** 数据库旁边的 Map 复选框。
8. 在底部将该用户添加到 **db_owner** 数据库角色中。完成后点击 **OK**。

   ![](img_044.webp)

<a id="horizonconsoles"></a>

## Horizon 控制台

Horizon Connection Server 的桌面上有一个用于启动 **Horizon Administrator Console** 的图标。不要使用 Internet Explorer。

![](img_045.webp)

在浏览器中输入的 URL 必须是 **https://127.0.0.1/admin**，或者是 **Secure Tunnel URL**（Horizon Console > Settings > Servers > Connection Servers 选项卡 > Edit）。默认情况下，Secure Tunnel URL 是 Connection Server 的 FQDN。

![](img_046.webp)

如果不使用上述任一 URL，就会看到 **421 Unknown** 或 **Login Failed** 消息。

![](img_047.webp)

![](img_048.webp)

如果你想使用不同于 Secure Tunnel URL 的 URL（例如用短名称代替 FQDN，或用负载均衡名称代替服务器名称），则转到 **C:\Program Files\Omnissa\Horizon\Server\sslgateway\conf** 或 **C:\Program Files\VMware\VMware View\Server\sslgateway\conf**，编辑或创建 **locked.properties** 文件，并输入以下内容：

```
allowUnexpectedHost=true
checkOrigin=false
enableCORS=false
```

更多详情请参阅 Omnissa 2144768 [Accessing the Horizon View Administrator page displays a blank error window in Horizon](https://kb.omnissa.com/s/article/2144768) 和 85801 [Cross-Origin Resource Sharing (CORS) with Horizon 8 and loadbalanced HTML5 access](https://kb.omnissa.com/s/article/85801)。在 Horizon 2306 和 Horizon 2212.1 及更高版本中，**allowUnexpectedHost** 默认为 **false**。另一种选择是按 Omnissa Docs 中 [Allow Omnissa Horizon Web Client Through a Gateway](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/AllowHorizonWebClientThroughaGateway.html) 的说明添加 **portalHost** 条目。

![](img_049.webp)

然后重启 **Omnissa Horizon Secure Gateway** 服务。

![](img_050.webp)

<a id="licensing"></a>

## 许可

Horizon 许可证可以是产品密钥形式，也可以是云订阅许可证。对于云订阅许可证，Horizon 2406 及更高版本无需 Edge Gateway 即可激活许可证，但仍建议使用 Edge Gateway，以避免每 90 天续订一次激活。从 Horizon Cloud 下一代控制平面下载 Edge Gateway 并将其连接到 Connection Server。请参阅 Omnissa Tech Zone 上的 [Deploying a Horizon Edge Gateway for Horizon 8 Environments](https://techzone.omnissa.com/resource/deploying-horizon-edge-gateway)。

VMware Horizon 8 许可证密钥必须在升级到 Horizon 2412 或更高版本后的 60 天内替换为 Omnissa Horizon 8 许可证密钥。

在 Horizon Administrator Console 中：

1. 打开 Horizon Administrator Console 并登录。
2. 在左侧展开 **Settings** 并点击 **Product Licensing and Usage**。

   ![](img_051.webp)

3. 系统会要求你激活 SaaS 订阅许可证或期限/永久许可证。期限和永久许可证即许可证密钥。

   ![](img_052.webp)

4. 如果是 SaaS 订阅，则登录 Horizon Cloud 并完成向导。

   ![](img_053.webp)

5. 如果是期限或永久许可证，则输入许可证密钥。

   ![](img_054.webp)

6. 如果是期限或永久许可证，则会显示许可信息：
   - 显示许可证到期时间。
   - 所有版本均支持 **Instant Clones**。
   - **Application Remoting**（已发布应用程序）需要 Horizon **Advanced** 版本。
   - **Teams Optimization** 需要 Horizon **Advanced** 版本。
   - **Session Collaboration** 需要 Horizon **Enterprise** 版本。
   - 所有版本均提供 **Help Desk tool**。
   - **App Volumes** 需要 Horizon **Enterprise** 版本。
   - **Smart Policies**（Dynamic Environment Manager）需要 Horizon **Enterprise** 版本。
   - **Rest APIs** 需要 Horizon **Enterprise** 版本。

     ![](img_055.webp)

<a id="administrators"></a>

## Horizon 管理员

配置 Horizon 管理员：

1. 在 Horizon Console 中展开 **Settings**，然后点击 **Administrators**。

   ![](img_056.webp)

2. 在右侧靠近顶部的位置，在 **Administrators and Groups** 选项卡上点击 **Add**。

   ![](img_057.webp)

3. 在 *Select administrators or groups* 页面中点击 **Add**。

   ![](img_058.webp)

4. 输入要授予 Horizon Administrator 权限的组的名称，然后点击 **Find**。
5. 找到该组后，勾选该组旁边的复选框（或高亮选中该组），然后点击 **OK**。

   ![](img_059.webp)

6. 继续添加组，或直接点击 **Next**。
   注意：此向导一次只能选择一个角色；因此，只添加将被分配相同角色的组。你可以多次运行该向导。
7. 在 *Select a role* 页面中选择角色（例如 **Administrators** 或 **Help Desk Administrators**，后者授予对 Help Desk 工具的访问权限）。然后点击 **Next**。

   ![](img_060.webp)

8. 选择将应用该权限的 Access Group，然后点击 **Finish**。
   - Access Group 允许将权限指定给特定的桌面池，而不是所有桌面池。
   - Horizon 2103 (8.2) 及更高版本提供 Federation Access Group，可将管理员权限限制到特定的 Global Entitlement（Cloud Pod Architecture）。
   - 在 Horizon 2206 及更高版本中，可将 Help Desk 角色分配给 Access Group。

     ![](img_061.webp)
<a id="helpdesk"></a>

### 帮助台网站

Horizon 内置于 Horizon Connection Server 中有一个基于 Web 的帮助台工具。

- 在 Horizon Console 中，只需在页面顶部的 **User Search** 框中输入用户名。

  ![](img_062.webp)

**Desktops** 和 **Applications** 选项卡可让你查看该用户有权访问的资源。甚至可以导出这些列表。

![](img_063.webp)

在 **Sessions** 选项卡上，点击某个会话可查看更多详细信息。

![](img_064.webp)

在 **Details** 选项卡上，向下滚动可找到 **Remote Assistance** 等操作按钮。这些按钮有些隐蔽。

![](img_065.webp)

继续向下滚动，就会看到 **Logon Segments**。

![](img_066.webp)

**Processes** 选项卡可让你结束用户会话中的进程。

![](img_067.webp)

关于帮助台功能的说明：

- **Enterprise Licensing** – 帮助台工具需要 Horizon Enterprise 版本许可证或 Horizon Apps Advanced 版本许可证。Horizon Standard Edition 许可证不包含此工具。**Product Licensing** 页面会显示是否已获得帮助台许可。

  ![](img_068.webp)

- Horizon 有一个内置的 **Help Desk Administrators** 角色，可让其成员使用帮助台工具。

  ![](img_069.webp)

  - 将帮助台用户添加到 **Administrators and Groups** 选项卡，并为其分配一种帮助台角色。

    ![](img_070.webp)

- **15 分钟历史记录** – 仅收集了 15 分钟的指标数据。

请参阅 Omnissa Docs 上的 [Using Horizon Help Desk Tool in Horizon Console](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/UsingHorizonHelpDeskToolinHorizonConsole.html)。

<a id="vcenter"></a>

## vCenter 连接

Horizon 必须连接到 vCenter，原因有以下几点：

- 对虚拟机进行电源管理
- 使用即时克隆创建新虚拟机
- 使用即时克隆更新虚拟机

受支持的 vCenter 版本请参阅 [产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&2=&569=&153=&154=&140=&23=)。

如果要向 Horizon 添加多个 vCenter Server，请确保每个 vCenter Server 都有唯一的 ID。在 vSphere Client 中，转到 vCenter Server > **Configure** > **Settings** > **General** > **Edit** > **Runtime Settings**，确认每个 vCenter Server 的 ID 均唯一。

![](img_071.webp)

![](img_072.webp)

添加 vCenter 连接：

1. 在 Horizon Console 中展开 **Settings**，然后点击 **Servers**。

   ![](img_073.webp)

2. 在右侧窗格的 *vCenter Servers* 选项卡中点击 **Add**。

   ![](img_074.webp)

3. 在 *VC Information* 页面中执行以下操作：
   1. 在 **Server address** 字段中输入 vCenter Server 的 FQDN。
     - 受支持的 vCenter 版本请参阅 [产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&2=&569=&153=&154=&140=&23=)。
   2. 在 **User Name** 字段中输入之前创建的、供 Horizon 登录 vCenter 的 Active Directory 账户（domainname\username）。
   3. 同时输入该服务账户的密码。
   4. Horizon 2106 (8.3) 及更高版本有一个 **Deployment Type** 下拉菜单。如果是本地部署，请保持为 **General**。
4. 点击 **Next**。

   ![](img_075.webp)

5. 如果看到关于证书无效的消息，点击 **View Certificate**。然后点击 **Accept**。

   ![](img_076.webp)

   ![](img_077.webp)

6. 在 Horizon 2012 及更高版本中，View Composer 不再是可选项。
   1. 在 Horizon 2006 中，在 *View Composer* 页面选择 **Do not use View Composer**。由于 Horizon 2006 及更高版本的所有版本都包含即时克隆，因此无需使用 Composer。点击 **Next**。

      ![](img_078.webp)

7. 在 *Storage* 页面中执行以下操作：
   1. **Reclaim VM disk space** 在运行期间需要消耗 IOPS。它仅适用于少见的持久化即时克隆使用场景，因此通常不勾选。
   2. 勾选 **Enable View Storage Accelerator** 复选框，并将主机缓存大小提高到最高 **32768**。说明：
     - 即时克隆副本磁盘需要 View Storage Accelerator。
     - 缓存大小数值会从 RAM 中扣除，该部分 RAM 将不再可供虚拟机使用。
     - 更高的主机缓存大小应能加快即时克隆 [Smart Provisioning](https://www.youtube.com/watch?v=6S2AMIzWOqY)（不使用父映像）的速度。
8. 点击 **Next**。

   ![](img_079.webp)

9. 在 *Ready to Complete* 页面中点击 **Submit**。

   ![](img_080.webp)

<a id="instantclonedomainadmin"></a>

## 即时克隆域账户

如果计划使用即时克隆创建非持久化虚拟桌面，则添加一个可以将计算机加入域的管理员账户。

1. 在 Horizon Console 2012 及更高版本中，在左侧展开 **Settings**，然后点击 **Domains**。

   ![](img_081.webp)

2. 在右侧，**Connection Server** 选项卡会显示 Connection Server 可见的域。

   ![](img_082.webp)

3. 在名为 **Domain Accounts** 的选项卡上点击 **Add**。

   ![](img_083.webp)

4. 选择域。
5. 输入可将计算机加入域的服务账户的凭据。点击 **OK**。

   ![](img_084.webp)

<a id="restrictremoteaccess"></a>

## 限制远程访问

**Users and Groups** 节点有一个 **Remote Access** 选项卡。如果向此选项卡中添加组或用户，则只有这些组和用户可以通过 Unified Access Gateway (UAG) 登录。

![](img_085.webp)

不在列表中的用户无法通过 Unified Access Gateway (UAG) 登录。

![](img_086.webp)

<a id="tunnel"></a>

## 禁用安全隧道

默认情况下，内部 Horizon Client 通过 Horizon Connection Server 以隧道（代理）方式传输 Blast 或 PCoIP 来连接 Horizon Agent。如果内部 Horizon Client 直接连接到 Horizon Agent 而不经过 Connection Server，效率会更高。

- 如果隧道已启用，重启 Connection Server 时用户连接会断开。
- 如果隧道已禁用，重启 Connection Server 不会影响现有连接。

禁用隧道：

1. 在 Horizon Console 中，在左侧展开 **Settings**，然后点击 **Servers**。

   ![](img_087.webp)

2. 在右侧切换到 **Connection Servers** 选项卡。

   ![](img_088.webp)

3. 点击 Connection Server 将其高亮选中，然后点击 **Edit**。

   ![](img_089.webp)

4. 在 *General* 选项卡上，取消勾选 **HTTP(S) Secure Tunnel** 和 **PCoIP Secure Gateway** 旁边的复选框。

   ![](img_090.webp)

5. 对于 Blast Secure Gateway，将其更改为 **Use Blast Secure Gateway for only HTML Access connections to machine**。点击 **OK**。

   ![](img_091.webp)

<a id="eventconfig"></a>

## 事件数据库和 Syslog

添加事件数据库：

1. 在 Horizon Console 中，在左侧展开 **Settings** 并点击 **Event Configuration**。

   ![](img_092.webp)

2. 在右侧的 *Event Database* 下点击 **Edit**。

   ![](img_093.webp)

3. 在 **Edit Event Database** 对话框中执行以下操作：
   1. 输入 SQL Server 的名称。
   2. 选择 **Microsoft SQL Server** 作为 *Database type*。注意：Horizon 2103 (8.2) 及更高版本提供 PostgreSQL 选项。
   3. 输入数据库的名称。
   4. 输入 SQL 账户凭据（不支持 Windows 身份验证）。
   5. 可选地，为 *Table prefix* 输入 **HE_**（或类似内容）。这样可以让多个 Horizon 安装共用同一个事件数据库。
4. 点击 **OK**。

   ![](img_094.webp)

5. Horizon 2106 (8.3) 及更高版本支持连接事件数据库的 SSL。请参阅 Omnissa Docs 上的 [SSL Connection to Event Database](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/SSLConnectiontoEventDatabase.html)。
6. 在右侧左栏的 **Event Settings** 区域中，可以点击 **Edit** 更改 Horizon Console 或 Horizon Administrator 中显示的事件保留时长。

   ![](img_095.webp)

7. 要添加 **Syslog** 服务器，请查看页面右侧。

   ![](img_096.webp)

8. 可以转到 **Monitor > Events** 查看数据库中的事件。

   ![](img_097.webp)
<a id="globalsettings"></a>

## 全局设置

1. 在 Horizon Administrator Console 中，在左侧展开 **Settings** 并点击 **Global Settings**。

   ![](img_098.webp)

2. 在右侧的 *Global Settings* 下，在 **General Settings** 选项卡中点击 **Edit**。

   ![](img_099.webp)

3. 在 **Horizon Console Settings** 下设置 **Horizon Console Idle Session Timeout**。最大值为 4320 分钟（72 小时）。

   ![](img_100.webp)

4. **Enable automatic status updates** 可启用自动更新 Horizon Console 左上角显示的表格。

   ![](img_101.webp)

5. 在 **SSO Settings** 下可以设置空闲超时。这是断开连接，而不是注销。

   ![](img_102.webp)

  - 在桌面池的 **Desktop Pool Settings** 中，可以配置 **Log Off After Disconnect**。

    ![](img_103.webp)

6. 配置桌面会话空闲超时的其他方法：
  - Horizon Agent GPO 设置 [Idle Time Until Disconnect (VDI)](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/ViewAgentConfigurationADMXTemplateSettings.html) – 与桌面池的断开连接计时器结合使用
  - [Lithnet.IdleLogoff – Log off users after periods of inactivity (with group policy support)](https://blog.lithnet.io/2012/01/lithnetidlelogoff-log-off-users-after.html)
  - Raymond Chen – [Scheduled Task that triggers from a Windows Event Log entry caused by screensaver](https://devblogs.microsoft.com/oldnewthing/20190723-00/?p=102727)
7. 在 **Client Settings** 下，**Forcibly disconnect users** 是**活动**会话超时。它不是空闲超时，因为它不关心用户是否正在工作。默认值为 10 小时，因此可考虑增加。注意：此计时器不会将用户从 Windows 注销，而只是断开用户连接，并要求用户重新登录 Horizon Connection Server。

   ![](img_104.webp)

8. **Send domain list** 选项默认未勾选，这意味着用户必须输入域名，而不能从列表中选择。勾选此复选框（并取消勾选 **Hide domain list**）可恢复 Horizon 7.7 及更早版本中的功能。请参阅 VMware 博客文章 [Changes in Logon for VMware Horizon](https://blogs.vmware.com/euc/2019/03/logon-vmware-horizon.html)。

   ![](img_105.webp)

9. 根据需要做其他更改。完成后点击 **OK**。
10. Horizon 2306 (8.10) 及更高版本允许限制用户可连接的 Horizon Agent 版本。可在 **Settings** > **Global Settings** > **Horizon Agent Restrictions** 中找到。
    ![](img_106.webp)![](img_107.webp)

**Log On as Current User** 默认也是禁用的。要启用此客户端功能：

1. 在 Horizon Console 中，在左侧展开 **Settings**，然后点击 **Servers**。在右侧切换到 **Connection Servers** 选项卡。高亮选中一个 Connection Server 并点击 **Edit**。

   ![](img_108.webp)

2. 切换到 **Authentication** 选项卡。

   ![](img_109.webp)

3. 向下滚动。勾选 **Accept logon as current user** 旁边的复选框。点击 **OK**。

   ![](img_110.webp)

<a id="clientversionrestrictions"></a>

### 客户端版本限制

Horizon 可以将连接限制为最低版本的 Horizon Client。

1. 在 Horizon Console 中，在左侧展开 **Settings**，然后点击 **Global Settings**。
2. 在右侧切换到名为 **Client Restriction Settings** 的选项卡。
3. 点击 **Edit**。

   ![](img_111.webp)

4. 为每种客户端类型输入最低版本号。向下滚动可查看更多选项。

   ![](img_112.webp)

5. **Block Additional Clients** 会阻止除所选客户端之外的所有客户端。一个使用场景是阻止 HTML Access。
6. 可以自定义用户客户端版本过旧时看到的消息。此功能需要 Horizon Client 2006（即 8.0）或更高版本。
7. 完成后点击 **OK**。

   ![](img_113.webp)

8. 当你尝试启动图标时，会强制执行客户端版本检查。

   ![](img_114.webp)

<a id="globalpolicies"></a>

## 全局策略

默认情况下，Multimedia Redirection 处于禁用状态。可以在全局策略中启用它。

1. 在 Horizon Console 中转到 **Settings > Global Policies**。在右侧点击 **Edit Policies**。

   ![](img_115.webp)

2. 将 **Multimedia redirection (MMR)** 设置为 **Allow**，然后点击 **OK**。注意，Multimedia redirection 未加密。

   ![](img_116.webp)

<a id="backups"></a>

## 备份

Connection Server LDAP 备份可以在 Horizon Console 中配置。

1. 在 Horizon Console 中，在左侧展开 **Settings** 并点击 **Servers**。在右侧切换到 **Connection Servers** 选项卡。选择一个 Horizon Connection Server 并点击 **Backup Now**。备份文件可在 **C:\programdata\Omnissa\Horizon\backups** 或 **C:\ProgramData\VMware\VDM\backups** 中找到。

   ![](img_117.webp)

2. 要更改自动备份设置，**Edit** Horizon Connection Server 并切换到 **Backup** 选项卡。可以安排自动备份。

   ![](img_118.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
