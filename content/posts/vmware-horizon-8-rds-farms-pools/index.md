---
title: "Omnissa Horizon 8：RDS 场与池"
date: 2020-08-14T08:31:55
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "RDS", "应用发布", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 6
aliases:
---
本文适用于所有 Horizon 2006（即 8.0）及更高版本。

- 更新日志
- RDS 场概述
- RDS 场 – 即时克隆
  - 创建自动 RDS 场
  - 将 RDS 主机添加到自动 RDS 场
  - 更新自动场
  - 即时克隆维护
- RDS 场 – 手动
- 发布桌面
- 发布应用程序
  - 反亲和性

<a id="changelog"></a>

### 更新日志

- 2023 年 10 月 28 日 – 已发布应用程序 – Horizon 2309 中的**单应用程序启动限制**
- 2021 年 1 月 10 日 – Horizon 2012（8.1）及更高版本中禁用已发布应用程序。
- 2021 年 1 月 9 日 – 更新了 Horizon 2012（8.1）的截图
- 2020 年 8 月 14 日 – 针对 Horizon 2006（8.0）更新了整篇文章

<a id="overview"></a>

### 概述

本文详细介绍远程桌面会话主机（RDS）Horizon Agent 的 Horizon 配置。虚拟桌面详见[主虚拟桌面](https://www.carlstalhood.com/vmware-horizon-8-master-virtual-desktop/)和[虚拟桌面池](https://www.carlstalhood.com/vmware-horizon-8-virtual-desktop-pools/)。

在按照本过程操作之前，请先[构建主 RDS 会话主机](https://www.carlstalhood.com/vmware-horizon-8-master-rds-host/)。

在发布应用程序或 RDS 桌面之前，必须先创建 RDS 场。RDS 场是一组相同（克隆）的远程桌面会话主机的集合。应用程序必须在场中的每台机器上以相同方式安装。如果不同的远程桌面会话主机上安装的应用程序不同，那么它们属于不同的 RDS 场。

创建 RDS 场后，可以通过创建桌面池或应用程序池（或两者兼有）来从中发布图标。创建桌面池或应用程序池时，会选中 RDS 场的所有成员。无法只选择场成员的一个子集。

Omnissa 技术白皮书[《Horizon 中已发布应用程序和桌面的最佳实践》](https://techzone.omnissa.com/resource/best-practices-published-applications-and-desktops-vmware-horizon-and-vmware-horizon-apps)：

- vSphere 最佳实践 – 硬件、网络适配器、ESXi BIOS 设置、ESXi 电源管理
- 核心服务最佳实践 – Active Directory、DNS、DHCP、NTP、KMS、RDS 许可
- ESXi 主机规模调整最佳实践
- RDSH 配置最佳实践 – 优化
- Horizon 7 最佳实践 – 即时克隆、负载均衡
- 用户环境管理最佳实践 – Horizon Smart Policies、文件夹重定向、用户配置文件、打印机、硬件图形加速
- App Volumes 最佳实践 – 专用 AppStack
- 防病毒最佳实践
- 维护操作最佳实践 – 计划重启

<a id="rdslinkedclones"></a>

## RDS 场 – 即时克隆

有关即时克隆的说明，请参阅 YouTube 视频 [VMware Horizon 7.1 中面向 RDSH 的即时克隆](https://www.youtube.com/watch?v=O5XtTpJDXLQ&feature=em-uploademail)。

![](img_001.webp)

1. 从主映像中选择一个快照。
2. Horizon 创建一个从主快照启动的模板虚拟机。经过一些准备工作后，模板虚拟机关机并创建一个新快照。
3. 模板快照被复制到每个将承载 RDS 场虚拟机的 LUN（数据存储）上的副本虚拟机。
4. 对于每个数据存储，Horizon 在群集中的每台主机上创建一个父虚拟机。该父虚拟机始终处于开启并运行状态。
   - Horizon 2306（8.10）及更高版本现在默认不再创建父虚拟机。
5. 最终可以通过将父虚拟机分叉为新的链接克隆虚拟机来创建链接克隆。注意：
  1. 父虚拟机创建后，创建/重新创建链接克隆的速度很快。但创建所有父虚拟机需要时间。
  2. 此外，父虚拟机会消耗每台主机上的 RAM。如果存在多个数据存储和/或多个池，则每台主机上会有多个父虚拟机，它们都会消耗 RAM。
6. 可以计划即时克隆的定期重启，这会使即时克隆机器从父虚拟机刷新（还原）。
7. 即时克隆需要 Distributed vSwitch 以及具有静态绑定和固定分配的 Distributed Port Group。不支持 Standard vSwitch。YouTube 视频 [VMware Horizon 7.1 中即时克隆的多 VLAN 和 vGPU](https://www.youtube.com/watch?v=snfybp2AM6k&feature=em-uploademail)。

   ![](img_002.webp)

<a id="createautomaticfarm"></a>

### 创建自动 RDS 场

Horizon 2303 及更高版本中的即时克隆需要 vSphere 7 或更高版本。vSphere 6.7 及更早版本无法使用。

<a id="rdsfarmmasterimagepreparation"></a>

#### 主映像准备

1. 确保 RDS 黄金 Agent 已安装 **VMware Horizon Instant Clone Agent** 功能。

   ![](img_003.webp)

2. 确保 RDS 主 Agent 配置为使用 DHCP。

   ![](img_004.webp)

3. **计算机组策略** – 确保主虚拟机与即时克隆位于同一个 OU 中，以便主虚拟机获取计算机级别的 GPO 设置。将虚拟机移至正确的 OU 后，在主虚拟机上运行 **gpupdate**。新的即时克隆不会立即刷新组策略，因此组策略设置必须已经应用于主虚拟机。请参阅 Omnissa 2150495 [需要重启才能生效的基于计算机的全局策略对象 (GPO) 不会应用于即时克隆](https://kb.omnissa.com/s/article/2150495)。

   ![](img_005.webp)

4. 关闭主映像。
5. 编辑主虚拟机的规格，使其与希望链接克隆具有的规格相匹配。

   ![](img_006.webp)

6. 对主映像拍摄快照。

   ![](img_007.webp)

7. 在 Horizon Console 中，在左侧展开 **Inventory**，然后单击 **Farms**。
8. 在右侧，单击 **Add**。

   ![](img_008.webp)

9. 在 *Type* 页面中，选择 **Automated Farm**，然后单击 **Next**。

   ![](img_009.webp)

10. 在 *vCenter Server* 页面中，选择 **Instant Clone**，选择 vCenter Server，然后单击 **Next**。请注意，Composer 不再是可选项。

    ![](img_010.webp)

11. 在 *Storage Optimization* 页面中，单击 **Next**。

    ![](img_011.webp)

12. 在 *Identification and Settings* 页面中：
  1. 输入场的名称。将在 vCenter 中创建一个同名的虚拟机文件夹。
  2. 注意：此处没有位置可以设置显示名称。稍后在创建桌面池时再进行设置。
  3. 向下滚动到 **Farm Settings** 部分。

     ![](img_012.webp)

  4. Horizon 支持**预启动**。如果在已发布应用程序上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已经存在预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会断开连接，持续时间为此处指定的时长。最短持续时间为 10 分钟。

     ![](img_013.webp)

  5. 对于 **Empty session timeout**，将其设置为 **1** 分钟。对于 **When timeout occurs**，将其设置为 **Log off**。通常希望在用户关闭所有应用程序时结束会话。

     ![](img_014.webp)

  6. 对于 **Log off disconnected sessions**，指定断开连接计时器。这是在 **Global Settings** 中配置的空闲计时器之外的额外计时。

     ![](img_015.webp)

  7. 有一个 **Allow Session Collaboration** 复选框，勾选后会在远程桌面的系统托盘中添加一个 **VMware Horizon Collaboration** 图标，可让您邀请用户进行协作。详见[会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

     ![](img_016.webp)

  8. **Max sessions per RDS Host** 会在超过该数量时阻止连接。可以保持设置为 **Unlimited**。

     ![](img_017.webp)

13. 单击 **Next**。
14. *Load Balancing Settings* 页面可让您配置用于在用户之间均匀分配到场中的指标。默认仅考虑会话数。您可以添加其他指标，例如 CPU 或内存。单击 **Next**。

    ![](img_018.webp)

15. 在 *Provisioning Settings* 页面中：
  1. 输入**命名模式**。确保名称包含 **{n:fixed=3}** 或类似内容。计算机名称不得超过 15 个字符。
  2. 在 **Farm Sizing** 中，输入要创建的机器数量。
16. 单击 **Next**。

    ![](img_019.webp)

17. 在 *vCenter Settings* 页面中，单击每个选项旁边的 **Browse** 并做出选择。这些选项不言自明。确保 **VM Folder Location** 中不包含任何空格。向下滚动以查看所有选项。然后单击 **Next**。

    ![](img_020.webp)

18. 在 *Guest Customization* 页面中：
  1. 选择一个 OU 来放置新虚拟机。该 OU 应已配置针对 RDSH 机器的组策略。
  2. 考虑 **Allow reuse of pre-existing computer accounts** 复选框。
19. 单击 **Next**。

    ![](img_021.webp)

20. 在 *Ready to Complete* 页面中，单击 **Submit**。

    ![](img_022.webp)

查看 RDS 场创建状态：

1. 单击场名称。

   ![](img_023.webp)

2. **Summary** 选项卡的底部会显示发布进度的**状态**。

   ![](img_024.webp)

   ![](img_025.webp)

3. 可以在 vSphere Client 中查看进度。它会执行几个较长的任务，包括克隆快照和创建摘要文件。

   ![](img_026.webp)

4. 最终，名为 **RDS Hosts** 的选项卡会显示新的虚拟机。

   ![](img_027.webp)

5. RDS 主机创建完成后，可以通过创建桌面池或应用程序池（或两者）来从中发布资源。

<a id="addtoautomaticfarm"></a>

### 向自动场添加更多 RDS 主机

向现有的 RDS 自动场添加 RDS 主机。

1. 在左侧展开 **Inventory**，然后单击 **Farms**。
2. 单击某个自动场的链接。

   ![](img_028.webp)

3. 在右侧，单击 **Edit**。

   ![](img_029.webp)

4. 切换到 **Provisioning Settings** 选项卡并更改**最大机器数**。然后单击 **OK**。

   ![](img_030.webp)

5. 添加新虚拟机应该不需要太长时间。
6. RDS 场的 **RDS Hosts** 选项卡会显示新的 RDS 主机。

   ![](img_031.webp)

<a id="updateautomaticfarm"></a>

### 更新自动场

<a id="updaterdsfarmmasterimage"></a>

#### 主映像准备

1. 启动主会话主机。

   ![](img_032.webp)

2. 登录并进行更改。
3. 完成更改后，关闭主会话主机。

   ![](img_033.webp)

4. 右键单击虚拟机并拍摄快照。必须创建一个新快照。

   ![](img_034.webp)

5. 命名快照，然后单击 **OK**。

   ![](img_035.webp)

6. 需要定期删除较旧的快照。右键单击主虚拟机，然后单击 **Manage Snapshots**。

   ![](img_036.webp)

7. 删除一个或多个快照。

   ![](img_037.webp)

8. 在 Horizon Console 中，转到 **Inventory > Farms**。
9. 单击场名称的链接。

   ![](img_038.webp)

10. 在 **Summary** 选项卡上，单击 **Maintain**，然后单击 **Schedule**。

    ![](img_039.webp)

11. 一个选项是计划**周期性**重启，这会将 RDS 主机还原到干净状态。

    ![](img_040.webp)

12. 要推送更新的主映像，请将 **Schedule** 更改为 **Immediate**。
13. 选择 **Start Now**，或选择 **Start at** 并在将来某个日期/时间启动。单击 **Next**。

    ![](img_041.webp)

14. 在 *Image* 页面中，取消选中 **Use current golden image** 旁边的复选框，选择新快照，然后单击 **Next**。

    ![](img_042.webp)

15. 在 *Scheduling* 页面中，决定重启是等待用户注销还是强制用户注销，然后单击 **Next**。

    ![](img_043.webp)

16. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_044.webp)

17. RDS 场的 **Summary** 选项卡（向下滚动）会显示正在发布新映像。

    ![](img_045.webp)

    ![](img_046.webp)

18. 映像发布后，在 **RDS Hosts** 选项卡上可以检查维护任务的状态。

    ![](img_047.webp)

<a id="instantclonesmaintenance"></a>

### 即时克隆维护

执行即时克隆维护：

1. 如果单击某个即时克隆 RDS 场的名称……

   ![](img_048.webp)

2. 并切换到 **RDS Hosts** 选项卡，可以选择一台机器，然后单击 **Recover**，这会导致虚拟机被删除并重新创建，从而还原到主映像快照。

   ![](img_049.webp)

   ![](img_050.webp)

3. 在 RDS 场的 **Summary** 选项卡上，可以单击 **Maintain > Schedule** 来计划 RDS 场中每台虚拟机的重启。重启会使虚拟机还原到主映像快照。

   ![](img_051.webp)

4. 指定希望重启发生的频率，然后单击 **Next**。

   ![](img_052.webp)

5. 在 *Image* 页面中，无需更改快照。单击 **Next**。

   ![](img_053.webp)

6. 决定如何处理已登录的用户，然后单击 **Next**。

   ![](img_054.webp)

7. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_055.webp)

8. 如果再次单击 **Maintain** 菜单，可以单击 **Reschedule** 来更改重启的计划时间。或者单击 **Cancel**。

   ![](img_056.webp)

9. 如果再次单击 **Schedule**，只能计划一次性更新，通常用于替换 RDS 场所使用的主映像快照。

   ![](img_057.webp)

10. 运行即时克隆的 ESXi 主机可以进入维护模式，无需任何特殊操作。

    ![](img_058.webp)

<a id="rdsmanual"></a>

## RDS 场 – 手动

如果手动构建 RDSH 机器（例如在 vCenter 中手动克隆；不使用即时克隆），则将这些手动创建的机器添加到手动场。

- 添加到单个手动场的所有 RDS 机器应完全相同，因为 Horizon 会在场中的服务器之间进行负载均衡。

创建手动 RDS 场：

1. 确保手动 RDS 服务器上未安装 Instant Clone Agent，并确保看到过将 Agent 注册到 Horizon Connection Server 的屏幕。

   ![](img_059.webp)

   ![](img_060.webp)

  - 在 **Settings** > **Registered Machines** 中验证注册。

    ![](img_061.webp)

2. 在左侧展开 **Inventory**，然后单击 **Farms**。
3. 在右侧，单击 **Add**。

   ![](img_062.webp)

4. 在 *Type* 页面中，选择 **Manual Farm**，然后单击 **Next**。

   ![](img_063.webp)

5. 在 *Identification and Settings* 页面中，输入场的名称。向下滚动。

   ![](img_064.webp)

6. 向下滚动到 **Farm Settings** 部分。
  1. 有一个**预启动**选项。如果在已发布应用程序上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已经存在预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会断开连接，持续时间为此处指定的时长。最短持续时间为 10 分钟。
  2. 对于 **Empty session timeout**，将其设置为 1 分钟。对于 **When timeout occurs**，将其设置为 **Log off**。通常希望在用户关闭所有应用程序时结束会话。
  3. 对于 **Log off disconnect sessions**，指定断开连接计时器。这是在 **Configuration > Global Settings** 中配置的空闲计时器之外的额外计时。
  4. 有一个 **Allow Session Collaboration** 复选框，勾选后会在远程桌面的系统托盘中添加一个 **VMware Horizon Collaboration** 图标，可让您邀请用户进行协作。详见[会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。
7. 单击 **Next**。

   ![](img_065.webp)

8. *Load Balancing Settings* 页面可让您配置用于在用户之间均匀分配到场中的指标。默认仅考虑会话数。您可以添加其他指标，例如 CPU 或内存。单击 **Next**。

   ![](img_066.webp)

9. 在 *Select RDS Hosts* 中，选择一个或多个已注册到 Horizon Console 的相同远程桌面会话主机。单击 **Next**。

   ![](img_067.webp)

10. 在 *Ready to Complete* 页面中，单击 **Submit**。

    ![](img_068.webp)

11. 如果单击场名称……

    ![](img_069.webp)

12. 在 **RDS Hosts** 选项卡上，可以单击 **Add** 来添加更多已注册的 RDS 主机。确保 RDS 场中的每台主机都相同。

    ![](img_070.webp)

<a id="desktop"></a>

## 发布桌面

从负载均衡的 RDS 场（自动场或手动场）发布桌面：

1. 在 Horizon Console 中，在左侧展开 **Inventory**，然后单击 **Desktops**。
2. 在右侧，单击 **Add**。

   ![](img_071.webp)

3. 在 *Type* 页面中，选择 **RDS Desktop Pool**，然后单击 **Next**。

   ![](img_072.webp)

4. 在 *Desktop Pool ID* 页面中，输入 ID 和名称。它们可以不同。ID 不能包含空格。单击 **Next**。

   ![](img_073.webp)

5. 在 *Desktop Pool Settings* 页面中：
  1. 可以选择一个**类别文件夹**，已发布的图标将放置在客户端开始菜单中的该文件夹内。

     ![](img_074.webp)

  2. 可以输入新的类别文件夹名称或选择现有名称。同时选择快捷方式位置。

     ![](img_075.webp)

  3. 有一个名为 **Client Restrictions** 的复选框。启用后，可以将客户端**计算机**账户添加到 AD 组，并将已发布桌面授权给该计算机 AD 组。此后只能从该 AD 组中的客户端计算机访问已发布桌面。

     ![](img_076.webp)

  4. 关于客户端限制的说明：
    - 仅限 Windows 客户端。如果启用此功能，则所有非 Windows 客户端都会被阻止。
    - Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 包含客户端计算机的 Active Directory 安全组必须位于默认的 **Computer** 容器中。
    - 请参阅 Omnissa Docs 中的[为桌面池、已发布桌面和应用程序池实施客户端限制](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/ImplementingClientRestrictionsforDesktopPoolsPublishedDesktopsandApplicationPools.html)。
6. 单击 **Next**。
7. 在 *Select an RDS farm* 页面中，选择一个场，然后单击 **Next**。场可以是即时克隆场或手动场。

   ![](img_077.webp)

8. 在 *Ready to Complete* 页面中，勾选 **Entitle users after this wizard finishes** 旁边的复选框，然后单击 **Submit**。

   ![](img_078.webp)

9. 在 *Entitlements* 窗口中，单击 **Add**。

   ![](img_079.webp)

10. 浏览到一个 Active Directory 组，然后单击 **OK**。
11. 然后单击 **Close**。

    ![](img_080.webp)

12. 如果转到 **Inventory > Farms**，单击场名称，会看到一个 **RDS Pools** 选项卡，可以在其中查看哪个桌面池与该场关联。一个 RDS 场只能属于一个桌面池。

    ![](img_081.webp)

<a id="applications"></a>

## 发布应用程序

从 RDS 场（自动场或手动场）发布应用：

1. 在 Horizon Console 中，在左侧展开 **Inventory**，然后单击 **Applications**。
2. 在右侧，单击 **Add**，然后单击 **Add from Installed Applications**。

   ![](img_082.webp)

3. 在 *Select Applications* 页面中，选择一个 RDS 场。

   ![](img_083.webp)

4. 此向导的目的是从 RDS 场发布应用程序，然后将其分配给用户（即授权）。授权（即用户分配）将应用于您在此页面上选择的所有应用程序。如果想要为不同的应用程序设置不同的授权，请多次运行此向导并选择不同的应用程序。应用程序发布后，可以单独更改其授权。
5. 选择一个或多个应用程序。请注意，文件资源管理器不在可选项中。可以稍后手动添加该应用程序。向下滚动。

   ![](img_084.webp)

6. **Select Applications** 页面底部有更多选项。请注意，**Entitle users** 框默认处于勾选状态。

   ![](img_085.webp)

  1. 已发布应用程序有一个**预启动**选项。您可以选择在至少一个应用程序上启用它，然后将预启动应用程序授权给需要预启动功能的用户。
  2. Horizon 2309 及更高版本允许将应用程序限制为**单应用程序启动限制**。

     ![](img_086.webp)

  3. 可以为 **Connection Server restrictions** 分配标签，从而控制内部用户与外部用户看到的图标的可见性。
  4. 可以选择一个**类别文件夹**，已发布的图标将放置在客户端的开始菜单和/或桌面上的该文件夹内。

     ![](img_087.webp)

  5. 有一个名为 **Client Restrictions** 的复选框。启用后，可以将客户端**计算机**账户添加到 AD 组，并将已发布应用程序授权给该计算机 AD 组。此后只能从该 AD 组中的客户端计算机访问已发布应用程序。关于**客户端限制**的说明：
    - 仅限 Windows 客户端。如果启用此功能，则所有非 Windows 客户端都会被阻止。
    - Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 包含客户端计算机的 Active Directory 安全组必须位于默认的 **Computer** 容器中。
    - 请参阅 Omnissa Docs 中的[为桌面池、已发布桌面和应用程序池实施客户端限制](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/ImplementingClientRestrictionsforDesktopPoolsPublishedDesktopsandApplicationPools.html)。
7. 完成后单击 **Next**。
8. *Edit Applications* 页面允许重命名（显示名称）已发布的图标。完成后单击 **Submit**。

   ![](img_088.webp)

9. 单击 **Add** 以选择一个可以查看您所选全部应用程序的组。这是正常的授权流程。

   ![](img_089.webp)

  1. 有一个**未认证用户**选项，详见 Omnissa Docs 中的[为已发布应用程序授权未认证访问用户](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/EntitleUnauthenticatedAccessUserstoPublishedApplications.html)。

     ![](img_090.webp)

  2. 在已发布应用程序上配置未认证访问（Unauthenticated Access）之前，必须在 **Users and Groups > Unauthenticated Access** 中添加一个将用于匿名访问的域账户。

     ![](img_091.webp)

  3. 然后转到 **Settings** > **Servers** 并**编辑**某个 Connection Server。

     ![](img_092.webp)

  4. 在 **Authentication** 选项卡上……

     ![](img_093.webp)

  5. ……启用**未认证访问**，并选择**默认未认证访问用户**账户。

     ![](img_094.webp)

  6. 回到授权页面，选择**未认证用户**，并将其授权给作为匿名账户的域用户。

     ![](img_095.webp)

10. 可以再次运行“添加应用程序池”向导，以发布具有不同授权（即用户分配）的更多应用程序。
11. 如果单击某个应用程序池的名称……

    ![](img_096.webp)

12. ……在 **Entitlements** 选项卡上，可以更改授权

    ![](img_097.webp)

#### 手动发布应用程序

除了从开始菜单发布现有应用程序外，还可以手动添加应用程序：

1. 转到 **Inventory** > **Applications**，单击 **Add**，然后选择 **Add Manually**。

   ![](img_098.webp)

2. 文件资源管理器是必须手动添加的应用程序。选择一个 RDS 场，然后输入应用程序的路径。

   ![](img_099.webp)

   ![](img_100.webp)

3. 发布 Explorer 时，添加 **/separate** 开关。这可以防止通过 HTML Blast 启动已发布的 Explorer 时显示完整桌面。
4. 页面底部还有更多设置。

<a id="pubappicon"></a>

#### 已发布应用程序的图标

1. 可以选择一个应用程序池，然后打开 **Application Icon** 菜单并单击 **Associate Application Icon**。

   ![](img_101.webp)

   ![](img_102.webp)

#### 已发布应用监控

如果单击场名称，可以查看连接到该场的会话以及每个用户正在运行的已发布应用程序。**Monitor** > **Sessions** 不显示已发布应用程序信息，但 **RDS Farm** > **Sessions** 会显示。

1. 在 Horizon Console 中，在左侧展开 **Inventory**，然后单击 **Farms**。

   ![](img_103.webp)

2. 在右侧，单击某个场的链接。

   ![](img_104.webp)

3. 切换到名为 **Sessions** 的选项卡。

   ![](img_105.webp)

4. 向下滚动表格，会看到 **Type** = **Application** 的会话。

   ![](img_106.webp)

5. 如果向右滚动，会在最右侧列中看到**应用程序名称**。

   ![](img_107.webp)

#### 显示与 RDS 场关联的应用程序池

1. 如果转到 **Inventory > Farms**，单击场名称……

   ![](img_108.webp)

2. ……并切换到 **RDS Pools** 选项卡，可以查看哪些应用程序池（已发布的应用程序）与该场关联。可以单击池的链接跳转到池的属性页面。

   ![](img_109.webp)

<a id="disableapp"></a>

#### 禁用应用程序

Horizon 2012（8.1）及更高版本允许禁用应用程序池。转到 **Inventory** > **Applications**，选择一个或多个应用程序，单击 **More** 菜单，然后单击 **Disable Application Pool**。

应用程序被禁用后，应用程序图标会在下次刷新时从 Horizon Client 中移除。如果用户在图标被移除之前尝试启动它，则会显示消息“This application is currently not available”。

![](img_110.webp)

<a id="antiaffinity"></a>

### 反亲和性

可以配置 Horizon 来限制在特定 RDS 主机上运行的某个应用程序的实例数。以下是一些限制：

- 如果用户已有会话，则忽略反亲和性。
- 如果从 RDS 桌面内部启动应用程序，则忽略反亲和性。
- 不建议用于 Horizon Mobile 客户端。

请参阅 Omnissa Docs 中的[在 Horizon Console 中为应用程序池配置反亲和性规则](https://docs.omnissa.com/bundle/Desktops-and-Applications-in-HorizonV2406/page/ConfigureanAntiAffinityRuleforanAppPoolinHorizonConsole.html)。

在 Horizon Console 中配置反亲和性，请执行以下操作：

1. 在左侧，转到 **Inventory** > **Applications**。
2. 在右侧，编辑现有的应用程序池。

   ![](img_111.webp)

3. 向下滚动。在 **Anti-Affinity Patterns** 字段中，输入要匹配的进程名称。支持通配符。每个匹配项都会被计数。
4. 在 **Anti-Affinity Count** 字段中，输入单个 RDS 主机上可运行的进程名称匹配的最大数量。

   ![](img_112.webp)

### 相关页面

- [返回 Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
