---
title: "VMware Horizon 6 – RDS 场/池"
date: 2015-09-07T11:31:48
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "RDS", "应用发布", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 8
aliases:
---
<a id="overview"></a>

### 概述

在执行本过程之前，请先[构建主 RDS 会话主机（master RDS Session Host）](https://www.carlstalhood.com/horizon-6-master-rds-host/)。

本文详细介绍面向 Remote Desktop Session Host（远程桌面会话主机）Horizon View Agent 的 VMware Horizon 配置。虚拟桌面的内容在其他文章中详细说明。

在发布应用程序或桌面之前，必须先创建 RDS 场（RDS Farm）。RDS 场是一组完全相同的（克隆的）Remote Desktop Session Host。场中的每台机器上都必须以相同方式安装应用程序。如果不同的 Remote Desktop Session Host 上安装了不同的应用程序，那么它们属于不同的 RDS 场。

Horizon 6 最多支持 200 个 RDS 场，每个场最多可包含 200 台 RDS 主机。

RDS 场创建完成后，可以通过创建桌面池（Desktop Pool）或应用程序池（Application Pool），或两者兼有，来从场中发布资源。创建桌面池或应用程序池时，会选择 RDS 场的所有成员。无法只选择场成员的一个子集。

<a id="rdslinkedclones"></a>

## RDS 场 – 链接克隆

可以使用 View Composer 创建 RDS 链接克隆。以下是一些缺失的功能和其他注意事项：

- 不支持 QuickPrep。而是使用带有自定义规范（Customization Specification）的 SysPrep。SysPrep 比 QuickPrep 慢。在执行 Recompose 操作期间也会执行 SysPrep。
- 不支持 View Storage Accelerator。
- 不支持 Rebalance。
- 不支持 Refresh。在对场执行 Recompose 之前，这些机器是持久性的。
  - 在对场执行 Recompose 之前，增量磁盘会持续增长。
  - 可以启用空间回收（Space Reclamation），以便在删除文件时收缩增量磁盘。
- 必须使用 DHCP。

<a id="customspec"></a>

### 自定义规范

如果要使用 View Composer，则 SysPrep 需要在 vCenter 中创建自定义规范（Customization Specification）。RDS 场不支持 QuickPrep。

1. 在 vCenter 中，从 **Home** 页面单击 **Customization Specification Manager**。

   ![](img_001.webp)

2. 单击图标创建新的自定义规范。

   ![](img_002.webp)

3. 在 *Specify Properties* 页面，为规范指定名称并单击 **Next**。

   ![](img_003.webp)

4. 在 *Set Registration Information* 页面，输入常规设置并单击 **Next**。

   ![](img_004.webp)

5. 在 *Set Computer Name* 页面，选择 **Use the virtual machine name** 并单击 **Next**。

   ![](img_005.webp)

6. 在 *Enter Windows License* 页面，选择 **Per seat** 并单击 **Next**。

   ![](img_006.webp)

7. 在 *Set Administrator Password* 页面，输入本地管理员密码并单击 **Next**。

   ![](img_007.webp)

8. 在 *Time Zone* 页面，选择时区并单击 **Next**。

   ![](img_008.webp)

9. 在 *Run Once* 页面，单击 **Next**。

   ![](img_009.webp)

10. 在 *Configure Network* 页面，保留 **Use standard network settings** 设置。Horizon 6 要求虚拟机配置为使用 DHCP。单击 **Next**。

    ![](img_010.webp)

11. 在 *Set Workgroup or Domain* 页面，输入可将计算机加入域的凭据并单击 **Next**。

    ![](img_011.webp)

12. 在 *Set Operating System Options* 页面，保持复选框勾选并单击 **Next**。

    ![](img_012.webp)

13. 在 *Ready to complete* 页面，单击 **Finish**。

    ![](img_013.webp)

<a id="createautomaticfarm"></a>

### 创建自动场

要创建链接克隆的场，请执行以下操作：

1. 确保 RDS View Agent 已安装 **VMware Horizon View Composer Agent** 功能。

   ![](img_014.webp)

2. 在 View Administrator 中，展开左侧的 **Resources** 并单击 **Farms**。

   ![](img_015.webp)

3. 在右侧单击 **Add**。

   ![](img_016.webp)

4. 在 *Type* 页面，选择 **Automated Farm** 并单击 **Next**。

   ![](img_017.webp)

5. 在 *vCenter Server* 页面，选择 vCenter Server 和 View Composer，然后单击 **Next**。

   ![](img_018.webp)

6. 在 *Identification and Settings* 页面，输入场的名称。vCenter 中会创建一个同名文件夹。
7. **Allow users to choose protocol** 应设置为 **No**。
8. **Empty session timeout** 设置为 **1** 分钟。**When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。
9. **Log off disconnected sessions** 指定断开连接计时器。这是对 **View Configuration > Global Settings** 中配置的空闲计时器的补充。
10. 勾选 **Allow HTML Access** 旁的复选框并单击 **Next**。

    ![](img_019.webp)

11. 在 *Provisioning Settings* 页面，输入命名模式。确保名称包含 **{n:fixed=3}** 或类似内容。
12. 输入要创建的机器数量并单击 **Next**。

    ![](img_020.webp)

13. 在 *Storage Optimization* 页面，单击 **Next**。

    ![](img_021.webp)

14. 在 *vCenter Settings* 页面，单击各选项旁的 **Browse** 进行选择。

    ![](img_022.webp)

15. 选择数据存储时，将 **Storage Overcommit** 设置为 **Unbounded**。单击 **OK**，然后单击 **Next**。

    ![](img_023.webp)

16. 在 *Advanced Storage Options* 页面，决定是否启用空间回收。空间回收确实会减少磁盘空间，但操作进行期间会增加 IOPS。如果启用空间回收，还应配置 **Blackout** 时段，以免增加的 IOPS 影响生产使用。向下滚动。

    ![](img_024.webp)

17. 向下滚动后会看到 **Transparent Page Sharing** 选项。默认处于禁用状态。将其设置为 **Global** 即可启用。这应能减少一部分内存消耗。单击 **Next**。

    ![](img_025.webp)

18. 在 *Guest Customization* 页面，选择一个 OU。
19. 选择自定义规范并单击 **Next**。

    ![](img_026.webp)

20. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_027.webp)

21. 在 **RDS Hosts** 选项卡上可以查看场创建操作的进度。

    ![](img_028.webp)

22. 由于 RDS 场使用 SysPrep，因此需要等待一段时间后它们才可用。

    ![](img_029.webp)

23. RDS 主机创建完成后，可以通过创建桌面池或应用程序池，或两者兼有，来从中发布资源。

<a id="addtoautomaticfarm"></a>

### 向自动场添加 RDS 主机

1. 在左侧展开 **Resources** 并单击 **Farms**。
2. 在右侧选择一个现有场并单击 **Edit**。

   ![](img_030.webp)

3. 切换到 **Provisioning Settings** 选项卡并修改 **Max number of machines**。然后单击 **OK**。

   ![](img_031.webp)

4. 由于这基于 SysPrep，添加虚拟机需要一段时间。新虚拟机在置备和自定义过程中会重启多次。
5. 现在场中有了新的 RDS 主机。

   ![](img_032.webp)

<a id="updateautomaticfarm"></a>

### 更新自动场

1. 打开主会话主机的电源。

   ![](img_033.webp)

2. 完成更改后，关闭主会话主机。

   ![](img_034.webp)

3. 右键单击虚拟机并创建快照。必须创建新的快照。

   ![](img_035.webp)

4. 为快照命名并单击 **OK**。

   ![](img_036.webp)

5. 需要定期删除较旧的快照。右键单击主虚拟机并单击 **Manage Snapshots**。

   ![](img_037.webp)

6. 删除一个或多个快照。

   ![](img_038.webp)

7. 在 View Administrator 中，转到 **Resources > Farms**。

   ![](img_039.webp)

8. 双击场名称。

   ![](img_040.webp)

9. 在开始 Recompose 操作之前，编辑场并在 **Provisioning Settings** 选项卡上考虑指定 **minimum number of ready machines during View Composer maintenance operations**（View Composer 维护操作期间保持就绪的最少机器数）。如果将其保留为 0，则所有机器都会处于维护模式，在 Recompose 完成之前无人能够连接。

   ![](img_041.webp)

10. 在 **Summary** 选项卡上，单击 **Recompose**。

    ![](img_042.webp)

11. 在 *Image* 页面，选择新快照并单击 **Next**。

    ![](img_043.webp)

12. 在 *Scheduling* 页面，决定何时应用此新映像，然后单击 **Next**。

    ![](img_044.webp)

13. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_045.webp)

14. 在 **RDS Hosts** 选项卡上，可以查看 recompose 任务的状态。由于 RDS 场使用 SysPrep，这需要一段时间。

    ![](img_046.webp)

<a id="rdsmanual"></a>

## RDS 场 – 手动

要创建手动 RDS 场，请执行以下操作：

1. 确保 RDS 服务器上未安装 View Composer Agent，并确保看到过用于向 Horizon 6 Connection Server 注册 Agent 的界面。

   ![](img_047.webp)

2. 在 View Administrator 中，展开 **View Configuration** 并单击 **Registered Machines**。确保手动构建的 RDS 主机已注册并列出在 **RDS Hosts** 选项卡上。**![](img_048.webp)**
3. 在 View Administrator 中，展开左侧的 **Resources** 并单击 **Farms**。

   ![](img_049.webp)

4. 在右侧单击 **Add**。

   ![](img_016.webp)

5. 在 *Identification and Settings* 页面，输入场的名称。
6. **Empty session timeout** 设置为 1 分钟。**When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。
7. **Log off disconnect sessions** 指定断开连接计时器。这是对 **View Configuration > Global Settings** 中配置的空闲计时器的补充。
8. 勾选 **Allow HTML Access** 旁的复选框并单击 **Next**。

   ![](img_050.webp)

9. 在 *Select RDS Hosts* 页面，选择一个或多个相同的 Remote Desktop Session Host。单击 **Next**。

   ![](img_051.webp)

10. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_052.webp)

<a id="addtomanualfarm"></a>

### 向手动场添加 RDS 主机

1. 在左侧展开 **Resources** 并单击 **Farms**。
2. 在右侧双击一个现有场。

   ![](img_053.webp)

3. 在右侧切换到 **RDS Hosts** 选项卡并单击 **Add**。

   ![](img_054.webp)

4. 选择新的 RDS 主机并单击 **OK**。

   ![](img_055.webp)

5. 现在场中有了新的 RDS 主机。

   ![](img_032.webp)

<a id="desktop"></a>

## 发布的桌面

要从 RDS 场发布桌面，请执行以下操作：

1. 在 View Administrator 中，展开左侧的 **Catalog** 并单击 **Desktop Pools**。

   ![](img_056.webp)

2. 在右侧单击 **Add**。

   ![](img_057.webp)

3. 在 *Type* 页面，选择 **RDS Desktop Pool** 并单击 **Next**。

   ![](img_058.webp)

4. 在 *Desktop Pool Identification* 页面，输入 ID 和名称。二者可以不同。单击 **Next**。

   ![](img_059.webp)

5. 在 *Desktop Pool Settings* 页面，单击 **Next**。

   ![](img_060.webp)

6. 在 *Select an RDS farm* 页面，选择一个场并单击 **Next**。

   ![](img_061.webp)

7. 在 *Ready to Complete* 页面，勾选 **Entitle users after this wizard finishes** 旁的复选框并单击 **Finish**。

   ![](img_062.webp)

8. 在 *Entitlements* 窗口中，单击 **Add**。

   ![](img_063.webp)

9. 浏览选择一个 Active Directory 组并单击 **OK**。
10. 然后单击 **Close**。

    ![](img_064.webp)

11. 如果转到 **Resources > Farms**，双击你的场并切换到 **RDS Pools** 选项卡，即可看到哪个桌面池与该场关联。

    ![](img_065.webp)

<a id="applications"></a>

## 发布应用程序

1. 在 View Administrator 中，展开左侧的 **Catalog** 并单击 **Application Pools**。

   ![](img_066.webp)

2. 在右侧单击 **Add**。

   ![](img_067.webp)

3. 此向导的目的是从 RDS 场发布应用程序并为其授权。这些授权将应用于在此页面上选择的所有应用程序。如果希望为不同应用程序设置不同授权，请多次运行此向导并选择不同的应用程序。应用程序发布后，可以单独更改其授权。选择一个或多个应用程序后单击 **Next**。

   ![](img_068.webp)

4. 或者，可以通过将单选按钮切换为 **Add application pool manually** 来手动添加应用程序。请注意，Explorer 不在所列应用程序中，因此需要手动添加它。

   ![](img_069.webp)

5. 请注意，**Entitle users** 复选框默认处于勾选状态。此列表中的所有应用程序都将获得相同的授权。单击 **Finish**。

   ![](img_070.webp)

6. 然后单击 **Add** 选择可以查看这些图标的组。完成后单击 **OK**。

   ![](img_071.webp)

7. 可以再次运行该向导，以发布具有不同授权的更多应用程序。
8. 如果双击其中一个应用程序池，可以在 **Entitlements** 页面更改授权。

   ![](img_072.webp)

9. 如果转到 **Resources > Farms**，双击你的场并切换到 **RDS Pools** 选项卡，即可看到哪些应用程序池（已发布的应用程序）与该场关联。请注意，在此处实际上无法进行任何操作。

   ![](img_073.webp)

<a id="antiaffinity"></a>

### 反亲和性（Anti-affinity）

可以配置 Horizon 来限制某个应用程序在特定 RDS 主机上运行的实例数量。以下是一些限制：

- 如果用户已经拥有会话，则忽略反亲和性。
- 如果应用程序是从 RDS Desktop 内部启动的，则忽略反亲和性。
- 不建议用于 Horizon Mobile 客户端。

请参阅 pubs.vmware.com 上的 [Configure an Anti-Affinity Rule for an Application Pool](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.administration.doc/GUID-EF935352-C4F0-4D71-B235-15D705FA0161.html)。

要配置反亲和性，请执行以下操作：

1. 在左侧展开 **Catalog** 并单击 **Application Pools**。
2. 在右侧编辑一个现有应用程序/池。

   ![](img_074.webp)

3. 在 **Anti-Affinity Patterns** 字段中，输入要匹配的进程名。支持通配符。每次匹配都会被计数。
4. 在 **Anti-Affinity Count** 字段中，输入单个 RDS 主机上允许运行的最大匹配数。

   ![](img_075.webp)
