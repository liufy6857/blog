---
title: "VMware Horizon 6 配置"
date: 2015-09-09T11:25:20
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "配置", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 4
aliases:
---
## 准备工作

<a id="svcaccount"></a>

### Horizon 服务账户

1. 在 Active Directory 中创建一个账户，供 View 用于登录 vCenter。该账户也可供 Composer 在 Active Directory 中创建计算机账户。
2. 确保密码永不过期。
3. Domain User 权限已足够。所需权限会按需委派。

   ![](img_001.webp)

<a id="role"></a>

### View Composer 的 vCenter 角色

该角色包含完整克隆和链接克隆所需的全部权限。

1. 在 Active Directory 中创建一个账户，供 View 用于登录 vCenter。
2. 在 vSphere Web Client 的 **Home** 界面中，点击 **Roles**。

   ![](img_002.webp)

3. 点击加号图标添加角色。

   ![](img_003.webp)

4. 将角色命名为 **View** 或类似名称。
5. 展开 **Datastore**，启用 **Allocate space**、**Browse datastore** 和 **Low level file operations**。

   ![](img_004.webp)

6. 展开 **Folder**，启用 **Create folder** 和 **Delete folder**。

   ![](img_005.webp)

7. 展开 **Global**，启用 **Act as vCenter Server**、**Disable Methods**、**Enable Methods** 和 **Manage custom attributes**。

   ![](img_006.webp)

8. 向下滚动，启用 **Set custom attribute** 和 **System tag**。

   ![](img_007.webp)

9. 展开 **Host**，展开 **Configuration**，启用 **Advanced Settings**。

   ![](img_008.webp)

10. 向下滚动，启用 **System Management**。

    ![](img_009.webp)

11. 启用 **Network** 及其下的所有权限。

    ![](img_010.webp)

12. 对于 Virtual SAN，启用 **Profile-driven storage** 及其下的所有权限。VMware 2094412 – *当尝试使用 VMware Virtual SAN (VSAN) 部署链接克隆时，会收到错误：Unable to connect to PBM sub system PB may be down
    ![](img_011.webp)*
13. 展开 **Resource**，启用 **Assign virtual machine to resource pool** 和 **Migrate powered off virtual machine**。

    ![](img_012.webp)

14. 展开 **Virtual Machine**，启用 **Configuration**、**Inventory** 和 **Snapshot Management**（或 **State**）下的所有权限。

    ![](img_013.webp)

15. 展开 **Virtual Machine** > **Interaction**，启用 **Power Off**、**Power On**、**Reset** 和 **Suspend**。

    ![](img_014.webp)

16. 展开 **Virtual Machine > Provisioning**。启用 **Allow disk access**、**Clone virtual machine**、**Customize** 和 **Deploy template**。

    ![](img_015.webp)

17. 向下滚动，启用 **Read customization specifications**。完成后点击 **OK**。

    ![](img_016.webp)

18. 浏览到 vCenter 对象。权限必须在 vCenter 层级分配，在更低层级分配不会生效。
19. 在右侧切换到 **Manage** 选项卡，选择 **Permissions** 子选项卡。
20. 点击加号图标添加权限。

    ![](img_017.webp)

21. 在 *Users and Groups* 下点击 **Add**。

    ![](img_018.webp)

22. 找到 View 登录 vCenter 所使用的 Active Directory 账户，点击 **Add**，然后点击 **OK**。

    ![](img_019.webp)

23. 在右侧的 *Assigned Role* 下，将其更改为 **View Composer Administrator**。然后点击 **OK**。

    ![](img_020.webp)

24. 此时服务账户会显示在 **Permissions** 子选项卡中。

    ![](img_021.webp)

25. 该服务账户还必须是 vCenter Server 上的本地管理员。在 Server Manager 中，进入 **Tools > Computer Management**。
26. 进入 **System Tools > Local Users and Groups > Groups**。双击 **Administrators**。添加 View 服务账户并点击 **OK**。

    ![](img_022.webp)

<a id="addelegation"></a>

### Active Directory 委派

View Composer 使用 Active Directory 账户在 Active Directory 中创建计算机对象。必须为该服务账户授予创建计算机对象的权限。

1. 在 Active Directory 中创建一个 OU，用于存放虚拟桌面计算机对象。

   ![](img_023.webp)

2. 在 Active Directory Users & Computers 中，右键单击将用于存放计算机对象的 OU，然后点击 **Delegate Control**。Active Directory Administrative Center 中不包含此向导。

   ![](img_024.webp)

3. 在 *Welcome to the Delegation of Control Wizard* 页面中，点击 **Next**。

   ![](img_025.webp)

4. 在 *Users or Groups* 页面中，添加用于 View Composer 的 Active Directory 服务账户。然后点击 **Next**。

   ![](img_026.webp)

5. 在 *Tasks to Delegate* 页面中，选择 **Create a custom task to delegate**，然后点击 **Next**。

   ![](img_027.webp)

6. 在 *Active Directory Object Type* 页面中，点击 **Next**。

   ![](img_028.webp)

7. 在 *Permissions* 页面中，勾选 *Show these permissions* 下的三个复选框。
8. 在 *Permissions* 部分，勾选 **Read All Properties** 和 **Write All Properties** 旁的复选框。
   ![](img_029.webp)**
9. 在 *Permissions* 部分，向下滚动，勾选 **Create Computer objects** 和 **Delete Computer objects** 旁的复选框。点击 **Next**。

   ![](img_030.webp)

10. 在 *Completing the Delegation of Control Wizard* 页面中，点击 **Finish**。

    ![](img_031.webp)

<a id="eventsdb"></a>

### 事件 SQL 数据库

需要一个新的空 SQL 数据库来存储 View 事件。仅支持 SQL 身份验证。

1. 在 SQL Server Management Studio 中，创建一个新数据库。

   ![](img_032.webp)

2. 将其命名为 **VMwareViewEvents** 或类似名称。切换到 **Options** 选项卡。

   ![](img_033.webp)

3. 选择所需的 *Recovery model*，然后点击 **OK**。
   ![](img_034.webp)**
4. 如果尚不存在 SQL 登录账户，请添加一个。不支持 Windows 身份验证。
5. 右键单击某个 SQL 登录账户，然后点击 **Properties**。

   ![](img_035.webp)

6. 在 **User Mapping** 页面中，勾选 **VMwareViewEvents** 数据库旁的 Map 复选框。
7. 在底部，将该用户添加到 **db_owner** 数据库角色。完成后点击 **OK**。

   ![](img_036.webp)

<a id="licensing"></a>

## 许可

1. 双击桌面快捷方式运行 Horizon 6 Administration Console。或者，访问 [https://FQDN/admin](https://fqdn/admin)。

   ![](img_037.webp)

2. 如果未安装 Flash，系统会提示你安装。在 Windows Server 2012 上，除非已安装 Desktop Experience 功能，否则无法使用。要避免此问题，请使用 Chrome。

   ![](img_038.webp)

3. 使用 Horizon View 管理员账户登录。

   ![](img_039.webp)

4. 在左侧的 View Configuration 下，点击 **Product Licensing and Usage**。

   ![](img_040.webp)

5. 在右侧窗格的左上角，点击 **Edit License**。

   ![](img_041.webp)

6. 在 *Edit License* 窗口中，输入许可证序列号并点击 **OK**。
7. 现在会显示许可证到期时间。请注意，只有 Horizon Advanced 及以上版本才支持 Application Remoting（已发布应用程序）。

   ![](img_042.webp)

<a id="administrators"></a>

## 管理员

1. 在左侧展开 **View Configuration**，然后点击 **Administrators**。

   ![](img_043.webp)

2. 在右侧靠近顶部的位置，点击 **Add User or Group**。

   ![](img_044.webp)

3. 在 *Add Administrator Or Permission* 页面中，点击 **Add**。

   ![](img_045.webp)

4. 输入要授予权限的组名称，然后点击 **Find**。
5. 找到该组后，点击它以将其高亮，然后点击 **OK**。

   ![](img_046.webp)

6. 然后点击 **Next**。
7. 选择角色（例如 **Administrators**），然后点击 **Next**。

   ![](img_047.webp)

8. 选择将应用该权限的 Access Group，然后点击 **Finish**。注意：如果你打算与 VMware Identity Manager 集成，则只有根 Access Group 中的池会与 Identity Manager 同步。其他 Access Group 不会生效。

   ![](img_048.webp)

<a id="helpdesk"></a>

### 服务台

内置角色中没有一个适合服务台使用。请创建一个新角色。

1. 在右侧切换到 **Roles** 选项卡，然后点击 **Add Role**。

   ![](img_049.webp)

2. 将角色命名为 **Help Desk** 或类似名称。
3. 勾选 **Console Interaction** 旁的复选框，然后向下滚动。

   ![](img_050.webp)

4. 勾选 **Manage Machine** 旁的复选框，然后点击 **OK**。

   ![](img_051.webp)

5. 如需进一步限制服务台权限，可在 **Access Groups** 选项卡中创建一个 Access Group。池可以放入某个 Access Group 中；如果管理员只对某一个 Access Group 有权限，则无法管理其他 Access Group 中的池。注意：如果你打算与 VMware Identity Manager 集成，则只有根 Access Group 中的池会与 Identity Manager 同步。其他 Access Group 不会生效。

   ![](img_052.webp)

   ![](img_053.webp)

6. 切换回 **Administrators and Groups** 选项卡，然后点击 **Add User or Group**。

   ![](img_054.webp)

7. 在 *Add Administrator Or Permission* 窗口中，点击 **Add**，找到你的服务台组，然后点击 **Next**。

   ![](img_055.webp)

8. 点击 **Help Desk** 角色将其高亮，然后点击 **Next**。

   ![](img_056.webp)

9. 勾选将应用该权限的 Access Group 旁的复选框，然后点击 **Finish**。注意：如果你打算与 VMware Identity Manager 集成，则只有根 Access Group 中的池会与 Identity Manager 同步。其他 Access Group 不会生效。

   ![](img_057.webp)

10. 该组已添加到列表中，角色显示在右侧。

    ![](img_058.webp)

<a id="vcenter"></a>

## vCenter 与 View Composer

如果要添加多台 vCenter Server，请确保每台 vCenter Server 都具有唯一的 ID。在 vSphere Web Client 中，进入 vCenter Server > **Manage** > **Settings** > **General** > **Edit** > **Runtime Settings**，确认每台 vCenter Server 的 ID 唯一。

![](img_059.webp)

1. 在左侧展开 **View Configuration**，然后点击 **Servers**。

   ![](img_060.webp)

2. 在右侧窗格的 *vCenter Servers* 选项卡中，点击 **Add**。

   ![](img_061.webp)

3. 在 *Server address* 字段中，输入 vCenter Server 的 FQDN。
4. 在 *User Name* 字段中，输入前文所述 View 登录 vCenter 所用的 Active Directory 账户。同时输入密码。
5. 点击 **Next**。

   ![](img_062.webp)

6. 如果看到有关证书无效的消息，点击 **View Certificate**。

   ![](img_063.webp)

7. 然后点击 **Accept**。
8. 在 *View Composer* 页面中，选择 **Standalone View Composer Server**。输入服务器的 FQDN，以及用于访问 View Composer Server 的账户凭据。该服务账户必须是 View Composer Server 上的本地管理员。点击 **Next**。

   ![](img_064.webp)

9. 如果看到证书无效，点击 **View Certificate**。

   ![](img_065.webp)

10. 然后点击 **Accept**。
11. 在 *View Composer Domains* 页面中，点击 **Add**。

    ![](img_066.webp)

12. 输入将创建虚拟桌面计算机对象的域完整名称。
13. 输入拥有[创建计算机对象权限](https://kb.vmware.com/s/article/1007659)的 Active Directory 服务账户凭据，然后点击 **OK**。然后点击 **Next**。

    ![](img_067.webp)

14. 在 *Storage* 页面中，勾选复选框以**启用 View Storage Accelerator**，并将主机缓存大小增加到 **2048**。View Storage Accelerator 会创建摘要文件，从而增加磁盘空间需求。**Reclaim VM disk space** 在运行期间会消耗 IOPS。点击 **Next**。

    ![](img_068.webp)

15. 在 *Ready to Complete* 页面中，点击 **Finish**。

    ![](img_069.webp)

<a id="tunnel"></a>

## 禁用安全隧道

默认情况下，Horizon Client 通过 Horizon 6 Connection Server 建立隧道来连接虚拟桌面。让 Horizon Client 直接连接虚拟桌面会更高效。

1. 在 View Administrator 左侧展开 **View Configuration**，然后点击 **Servers**。
2. 在右侧切换到 **Connection Servers** 选项卡。
3. 点击 Connection Server，然后点击 **Edit**。

   ![](img_070.webp)

4. 在 *General* 选项卡中，取消勾选 **HTTP(S) Secure Tunnel** 旁的复选框。同时确保未启用其他 Secure Gateway。点击 **OK**。注意：如果你在内部使用 HTML Blast，禁用网关会导致 Blast 连接直接连接到 Agent，而 Agent 证书很可能不受信任。

   ![](img_071.webp)

<a id="eventconfig"></a>

## 事件数据库与 Syslog

1. 在 View Administrator 左侧展开 **View Configuration**，然后点击 **Event Configuration**。

   ![](img_072.webp)

2. 在右侧的 *Event Database* 下，点击 **Edit**。

   ![](img_073.webp)

3. 输入 SQL 服务器的名称。
4. 将 *Database type* 选择为 **Microsoft SQL Server**。
5. 输入数据库名称。
6. 输入 SQL 凭据（不使用 Windows 身份验证）。
7. 可选地，为 *Table prefix* 输入 **VE_**（或类似前缀）。这样可以让多个 View 安装共用同一个 Events 数据库。
8. 点击 **OK**。

   ![](img_074.webp)

9. 此时 View Administrator 显示已配置好。你可以更改 View Administrator 中显示的事件保留时长。

   ![](img_075.webp)

10. 如需添加 syslog 服务器，请查看页面右侧。

    ![](img_076.webp)

11. 你可以进入 **Monitoring > Events** 查看数据库中的事件。

    ![](img_077.webp)

<a id="sqlindex"></a>

### 事件数据库 SQL 索引

VMware 知识库文章 – *[The Event database performance in VMware View 6.0.x is extremely slow (2094580):](https://kb.vmware.com/s/article/2094580)* 症状：

- 在 View 中浏览时，VMware View 6.0.x 的事件数据库性能极其缓慢
- 托管事件数据库的 SQL 服务器 CPU 使用率很高
- 事件数据库越大，查询运行得越慢。

要解决此问题，请创建一个索引。在 SQL 事件数据库上运行以下命令：

```
CREATE INDEX IX_eventid ON dbo.VDIevent_data (eventid)
```

将 VDIevent_data 替换为使用你的事件数据库前缀的表名。

<a id="eventqueries"></a>

### 事件查询

VMware Fling – *[Horizon View Event Notifier](https://labs.vmware.com/flings/horizon-view-event-notifier)*：收集告警并通过电子邮件（SMTP）发送给配置过程中指定的用户。它支持跨多个 Horizon View Pod 聚合告警，并能对原本很难收到通知的 Horizon View 告警进行近乎实时的提醒。

Chris Halstead – *[VMware Horizon View Events Database Export Utilty](https://chrisdhalstead.net/2015/01/26/vmware-horizon-view-events-database-export-utilt/)*：该实用程序允许管理员轻松地对数据进行非常细致的筛选，并将其导出为 .csv。你可以按时间范围、事件严重程度、事件来源、会话类型（Application 或 Desktop）、用户名和事件类型进行筛选。该应用程序支持对数据进行粒度极细的导出。导出的列也可以自定义，并且该应用程序会从 View Events Database 中的实时表和历史表中导出数据。

VMware 知识库文章 – *[Creating SQL views to retrieve the top 50 maximum number of concurrent desktop sessions over a period](https://kb.vmware.com/s/article/2089816)*：本文提供创建数据库视图的步骤，用于从 event_historical 表中检索某段时间内并发桌面会话最大数量的前 50 名。

要从 event_historical 表中检索某段时间内并发桌面会话最大数量的前 50 名，请运行以下查询：

```
select Count, Time from(select top 50 DOB.<prefix>_data_historical.IntValue as 'Count', DOB.<prefix>_historical.Time as 'Time' from DOB.<prefix>_historical.DOB.<prefix>_data_historical where DOB.<prefix>_historical.EventID = DOB.<prefix>_data_historical.EventID and DOB.<prefix>_data_historical.Name = 'UserCount' and DOB.<prefix>_historical.EventType='BROKER_DAILY_MAX_DESKTOP order by DOB.<prefix>_historical.Time DESC) A Order by Time
```

其中 <prefix> 是事件表的前缀。你可以通过检查其他视图定义（例如 user_events）来找到必须使用的前缀。

<a id="globalsettings"></a>

## 全局设置

1. 在左侧的 **View Configuration** 下，点击 **Global Settings**。

   ![](img_078.webp)

2. 在右侧的 *Global Settings* 下，点击 **Edit**。

   ![](img_079.webp)

3. 设置 **View Administrator Session Timeout**。该设置适用于管理员和服务台。最大值为 4320 分钟（72 小时）。
4. **Forcibly disconnect users** 是一个**活动**会话超时，而不是空闲超时，因为它不考虑用户是否正在工作。默认值为 10 小时，因此请考虑将其调大。注意：此计时器不会将用户从 Windows 注销，而只是断开用户连接，并要求用户重新登录 Horizon 6 Connection Server。
5. 在 **Client-dependent settings** 下，你可以设置空闲超时。这是 Horizon 6 中的新功能。空闲超时仅适用于应用程序（不适用于桌面）。每个池的设置中还可以配置额外的断开连接超时。
6. **Enable automatic status updates** 会启用 View Administrator 左上角所显示表格的自动更新。
7. 根据需要做出其他更改。完成后点击 **OK**。

   ![](img_080.webp)

8. 要为桌面会话配置空闲超时，请使用 [http://myvirtualcloud.net/vmware-view-disconnect-logoff-or-shutdown-your-vm-when-idle/](http://myvirtualcloud.net/vmware-view-disconnect-logoff-or-shutdown-your-vm-when-idle) 中的说明。或者创建屏幕保护程序。[http://communities.vmware.com/message/1756450?tstart=0](https://communities.vmware.com/message/1756450?tstart=0)

<a id="globalpolicies"></a>

## 全局策略

1. 默认情况下，Multimedia Redirection 处于禁用状态。你可以通过进入 **Policies > Global Policies** 来启用它。

   ![](img_081.webp)

2. 在右侧点击 **Edit Policies**。

   ![](img_082.webp)

3. 将 Multimedia redirection 设置为 **Allow**，然后点击 **OK**。请注意，Multimedia redirection 不加密。

   ![](img_083.webp)

<a id="auth"></a>

## 身份验证

*[How to Set Up 2-Factor Authentication in Horizon View with Google Authenticator](https://blogs.vmware.com/consulting/files/2015/02/VMW_15Q1_TD_Horizon-View-Google-Authenticator_021715_FINAL_EMonjoin.pdf)*：

1. 使用 Likewise 加入 Active Directory 的 Linux 主机。
2. 在 Linux 上安装 Google Authenticator 软件
3. 在 Linux 上安装 Freeradius
4. 配置 View 以通过 RADIUS 进行身份验证
5. 安装并配置 Google Authenticator 客户端

<a id="backups"></a>

## 备份

1. 在左侧展开 **View Configuration**，然后点击 **Servers**。
2. 在右侧的 **Connection Servers** 选项卡中，你可以选择一个 Horizon 6 Connection Server 并点击 **Backup Now**。备份文件位于 **C:\ProgramData\VMware\VDM\backups**。

   ![](img_084.webp)

3. 如果**编辑** Horizon 6 Connection Server，在 **Backup** 选项卡中可以安排自动备份。这也会备份 View Composer 数据库，但不会备份 vCenter 数据库。VMware 1008046 – *[Performing an end-to-end backup and restore for VMware View Manager](https://kb.vmware.com/s/article/1008046)*。

   ![](img_085.webp)

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
