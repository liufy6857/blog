---
title: "VMware Horizon 7 – RDS 场/池"
date: 2016-03-26T17:04:07
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "RDS", "应用发布", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 8
aliases:
---
本文适用于所有 VMware Horizon 7 版本，包括 7.13 (ESB) 和 7.10.3 (ESB)。

- 更改日志
- RDS 场概述
- RDS 场 – 即时克隆和 Composer 链接克隆
  - 自定义规范 – 仅限 Composer
  - 创建自动 RDS 场
    - 主映像准备
    - 创建自动 RDS 场 – Horizon Console
    - 创建自动 RDS 场 – Horizon Administrator
  - 向自动 RDS 场添加 RDS 主机
    - 添加 RDS 主机 – Horizon Console
    - 添加 RDS 主机 – Horizon Administrator
  - 更新自动场
    - 主映像准备
    - 更新 RDS 场 – Horizon Console
    - 更新 RDS 场 – Horizon Administrator
  - 即时克隆维护
    - 即时克隆维护 – Horizon Console
    - 即时克隆维护 – Horizon Administrator
- RDS 场 – 手动
  - 手动场 – Horizon Console
  - 手动场 – Horizon Administrator
- 发布桌面
  - 发布桌面 – Horizon Console
  - 发布桌面 – Horizon Administrator
- 发布应用程序
  - 发布应用 – Horizon Console
  - 发布应用 – Horizon Administrator
  - 反亲和性

<a id="changelog"></a>

### 更改日志

- 2019 年 7 月 7 日 – 更改已发布应用程序的图标
- 2019 年 7 月 6 日 – 更新了 Horizon 7.9 的 Horizon Console 说明
- 2019 年 3 月 23 日 – 创建自动 RDS 场 – Horizon Administrator – 添加了 Horizon Administrator 的负载均衡说明
- 2019 年 1 月 23 日 – 创建自动 RDS 场 – 添加了指向 VMware Docs 上 [升级即时克隆桌面池](https://docs.vmware.com/en/VMware-Horizon-7/7.9/horizon-upgrades/GUID-1A13F6F4-F9B6-4B3E-97AA-B2077E76EC4E.html) 的链接 – 如果 vCenter 为 6.7，必须将主机升级到 ESXi 6.7。
- 2018 年 6 月 8 日 – 添加了用于创建 RDS 场及其他 RDS 任务的 Horizon Console 说明。
- 2018 年 5 月 13 日 – 已发布应用，从 VMware Communities 的 [打开应用时呈现 RDS 桌面](https://communities.vmware.com/thread/588098) 添加了 Explorer 的 **/separate** 开关
- 2018 年 3 月 15 日 – 在更新场部分，添加了指向 VMware 2129528 [虚拟机更改未保存在 App Volumes 中](https://kb.vmware.com/s/article/2129528) 的链接
- 2018 年 3 月 7 日 – 在创建自动场部分，添加了指向 Adam Gleeson 的 [VMware Horizon 虚拟桌面会话协作](https://www.definetomorrow.co.uk/blog/2018/3/6/vmware-horizon-virtual-desktop-session-collaboration) 局限性的链接
- 2018 年 1 月 8 日 – 在创建自动场部分，添加了场设置中的 **Session Collaboration** 复选框。

<a id="overview"></a>

### 概述

本文详细介绍 Remote Desktop Session Host (RDS) Horizon Agent 的 VMware Horizon 配置。虚拟桌面的内容详见 [主虚拟桌面](https://www.carlstalhood.com/vmware-horizon-7-master-virtual-desktop/) 和 [虚拟桌面池](https://www.carlstalhood.com/vmware-horizon-7-virtual-desktop-pools/)。

在执行以下步骤之前，先 [构建主 RDS 会话主机](https://www.carlstalhood.com/vmware-horizon-7-master-rds-host/)。

在发布应用程序或 RDS 桌面之前，必须先创建 RDS 场。RDS 场是一组相同（克隆）的 Remote Desktop Session Host。应用程序必须在场中的每台机器上以相同方式安装。如果不同的 Remote Desktop Session Host 上安装了不同的应用程序，那么它们属于不同的 RDS 场。

Horizon 7.7 及更高版本支持最多 200 个 RDS 场，每个场最多 500 台 RDS 主机。

- Horizon 7.6 及更早版本支持最多 200 个 RDS 场，每个场最多 200 台 RDS 主机。

创建 RDS 场后，通过创建桌面池或应用程序池（或两者）从中发布图标。创建桌面池或应用程序池时，会选中 RDS 场的所有成员。无法只选择场成员的一部分。

VMware 技术白皮书 [VMware Horizon 7 中已发布应用程序和桌面的最佳实践](https://techzone.vmware.com/resource/best-practices-published-applications-and-desktops-vmware-horizon-apps-and-vmware-horizon-7)：

- vSphere 最佳实践 – 硬件、网络适配器、ESXi BIOS 设置、ESXi 电源管理
- 核心服务最佳实践 – Active Directory、DNS、DHCP、NTP、KMS、RDS 许可
- ESXi 主机规模规划最佳实践
- RDSH 配置最佳实践 – 优化
- Horizon 7 最佳实践 – 即时克隆、负载均衡
- 用户环境管理最佳实践 – Horizon Smart Policies、文件夹重定向、用户配置文件、打印机、硬件图形加速
- App Volumes 最佳实践 – 专用 AppStack
- 防病毒最佳实践
- 维护操作最佳实践 – 计划重启

<a id="rdslinkedclones"></a>

## RDS 场 – 即时克隆和 Composer 链接克隆

Horizon 7.1 及更高版本提供两种创建 RDS 场链接克隆的方法：

- 即时克隆 (Instant Clones)
- Composer 链接克隆

即时克隆是首选方法。其流程如下：[VMware Horizon 7.1 中用于 RDSH 的即时克隆](https://www.youtube.com/watch?v=O5XtTpJDXLQ&feature=em-uploademail) YouTube 视频

![](img_001.webp)

1. 从主映像中选择一个快照。
2. Horizon 创建一个从主快照启动的模板 VM。经过一些准备工作后，模板 VM 关闭并创建一个新快照。
3. 将模板快照复制到每个将承载 RDS 场 VM 的 LUN（数据存储）上的副本 VM (Replica VM)。
4. 对于每个数据存储，Horizon 在集群中的每台主机上创建一个父 VM (Parent VM)。该父 VM 始终处于开机运行状态。
5. 最后，通过将父 VM fork 为新的链接克隆 VM 来创建链接克隆。注意：
  1. 一旦父 VM 创建完成，创建/重新创建链接克隆的速度很快。但创建所有父 VM 需要一些时间。
  2. 并且父 VM 会消耗每台主机上的 RAM。如果有多个数据存储和/或多个池，则每台主机上会有多个父 VM，它们都会消耗 RAM。
6. 可以为即时克隆安排定期重启，这会使即时克隆机器从父 VM 刷新（还原）。
7. 即时克隆需要采用静态绑定和固定分配的分布式 vSwitch 和分布式端口组。不支持标准 vSwitch。[VMware Horizon 7.1 中即时克隆的多 VLAN 和 vGPU](https://www.youtube.com/watch?v=snfybp2AM6k&feature=em-uploademail) YouTube 视频。

   ![](img_002.webp)

另一种 RDS 链接克隆选项是 Horizon Composer。以下是一些说明：

- Composer 创建链接克隆时，会使用带有自定义规范的 SysPrep。SysPrep 速度较慢。
- 使用新的主映像快照更新 RDS 场时也会使用 SysPrep。
- 不支持 View Storage Accelerator。
- 不支持重新平衡 (Rebalance)。
- 不支持刷新 (Refresh)。在重新撰写 (Recompose) 场之前，机器是持久化的。
  - 在重新撰写场之前，增量磁盘会持续增长。
  - 可以启用空间回收 (Space Reclamation)，以便在删除文件时缩小增量磁盘。

<a id="customspec"></a>

### 自定义规范 – 仅限 Composer 链接克隆

如果使用的是 **即时克隆**（7.1 及更高版本），请直接跳到创建 RDS 场。只有 Composer 链接克隆才需要自定义规范。

1. 在 vCenter 中，从 **Home** 页面单击 **Customization Specification Manager**。

   ![](img_003.webp)

2. 单击图标创建新的自定义规范。

   ![](img_004.webp)

3. 在 *Specify Properties* 页面中，为规范输入名称，然后单击 **Next**。

   ![](img_005.webp)

4. 在 *Set Registration Information* 页面中，输入常规设置，然后单击 **Next**。

   ![](img_006.webp)

5. 在 *Set Computer Name* 页面中，选择 **Use the virtual machine name**，然后单击 **Next**。

   ![](img_007.webp)

6. 在 *Enter Windows License* 页面中，选择 **Per seat**，然后单击 **Next**。

   ![](img_008.webp)

7. 在 *Set Administrator Password* 页面中，输入本地管理员密码，然后单击 **Next**。

   ![](img_009.webp)

8. 在 *Time Zone* 页面中，选择时区，然后单击 **Next**。

   ![](img_010.webp)

9. 在 *Run Once* 页面中，单击 **Next**。

   ![](img_011.webp)

10. 在 *Configure Network* 页面中，保持设置为 **Use standard network settings**。Horizon 要求 VM 配置为使用 DHCP。单击 **Next**。

    ![](img_012.webp)

11. 在 *Set Workgroup or Domain* 页面中，输入可将机器加入域的凭据，然后单击 **Next**。

    ![](img_013.webp)

12. 在 *Set Operating System Options* 页面中，保持复选框勾选，然后单击 **Next**。

    ![](img_014.webp)

13. 在 *Ready to complete* 页面中，单击 **Finish**。

    ![](img_015.webp)

<a id="createautomaticfarm"></a>

### 创建自动 RDS 场

如果将 vCenter 升级到 6.7，则必须同时将 ESXi 主机升级到 6.7。之后，为主映像拍摄新快照并执行推送操作。请参阅 VMware Docs 上的 [升级即时克隆桌面池](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-upgrades/GUID-1A13F6F4-F9B6-4B3E-97AA-B2077E76EC4E.html)。

<a id="rdsfarmmasterimagepreparation"></a>

#### 主映像准备

1. 确保 RDS 主 Agent 安装了 **VMware Horizon Instant Clone Agent** 功能或 **VMware Horizon View Composer Agent** 功能。可以安装其中之一，但不能同时安装两者。**Instant Clone Agent** 是首选选项。

   ![](img_016.webp)

2. 确保 RDS 主 Agent 已配置为使用 DHCP。

   ![](img_017.webp)

3. **计算机组策略** – 确保主 VM 与链接克隆位于同一 OU，以便主 VM 获得计算机级别的 GPO 设置。将 VM 移到正确的 OU 后，在主 VM 上运行 **gpupdate**。新的即时克隆不会立即刷新组策略，因此组策略设置必须已应用到主 VM。请参阅 VMware 2150495 [基于计算机且需要重启才能生效的全局策略对象 (GPO) 不会应用于即时克隆](https://kb.vmware.com/s/article/2150495)。

   ![](img_018.webp)

4. 关闭主映像。
5. 编辑主 VM 的规格，使其与链接克隆所需的规格匹配。

   ![](img_019.webp)

6. 为主映像拍摄快照。

   ![](img_020.webp)

<a id="rdsfarmautomatichorizonconsole"></a>

#### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）创建新的 RDS 场。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 在 Horizon Console 中，展开左侧的 **Inventory**，然后单击 **Farms**。
2. 在右侧单击 **Add**。

   ![](img_021.webp)

3. 在 *Type* 页面中，选择 **Automated Farm**，然后单击 **Next**。

   ![](img_022.webp)

4. 在 *vCenter Server* 页面中，选择 **Instant Clone**，选择 vCenter Server，然后单击 **Next**。

   ![](img_023.webp)

5. 在 *Storage Optimization* 页面中，单击 **Next**。

   ![](img_024.webp)

6. 在 *Identification and Settings* 页面中：
  1. 输入场的名称。将在 vCenter 中创建同名的 VM 文件夹。
  2. 注意：此处没有设置显示名称 (Display Name) 的地方。稍后在创建桌面池时再进行设置。
  3. 向下滚动到 **Farm Settings** 部分。

     ![](img_025.webp)

  4. 在 *Identification and Settings* 页面中，在 Horizon 7.3.1 及更高版本中，如果将 **Default display protocol** 设置为 **PCoIP**，那么除非将 **Allow users to choose protocol** 设置为 **Yes**，否则 HTML5 Blast 无法工作。请参阅 VMware Communities [从 7.0.1 升级到 7.3.1 后出现“You cannot access your applications or desktops”…错误](https://communities.vmware.com/thread/573558)。

     ![](img_026.webp)

  5. Horizon 7.2 及更高版本支持 **预启动 (Pre-launch)**。如果在已发布的应用上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已有预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会在下文指定的时长内保持断开状态。最小时长为 10 分钟。
  6. 将 **Empty session timeout** 设置为 **1** 分钟。将 **When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。

     ![](img_027.webp)

  7. 对于 **Log off disconnected sessions**，指定断开连接计时器。这是对 **Global Settings** 中配置的空闲计时器的补充。

     ![](img_028.webp)

  8. 要通过 Web 浏览器使用 HTML Blast 访问池/场，请勾选 **Allow HTML Access** 旁边的 **Enabled** 框。
  9. 有一个 **Allow Session Collaboration** 复选框，它会将 **VMware Horizon Collaboration** 图标添加到远程桌面的系统托盘中，从而允许邀请用户进行协作。详情请参阅 [会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

     ![](img_029.webp)

  10. 如果超过 **Max sessions per RDS Host**，将阻止连接。

      ![](img_030.webp)

7. 单击 **Next**。
8. 在 *Provisioning Settings* 页面中：
  1. 输入 **Naming Pattern**。确保名称包含 **{n:fixed=3}** 或类似内容。
  2. 在 **Farm Sizing** 中，输入要创建的机器数量。
9. 单击 **Next**。

   ![](img_031.webp)

10. 在 *vCenter Settings* 页面中，单击每个选项旁边的 **Browse** 并进行选择。这些选项不言自明。然后单击 **Next**。

    ![](img_032.webp)

11. Horizon Administrator 7.8 及更高版本允许为 RDS 场配置 **Load Balancing Settings**。目前尚无法在 Horizon Console 中配置这些设置。创建 RDS 场后，可以使用 Horizon Administrator 编辑这些设置。

    ![](img_033.webp)

12. 在 *Guest Customization* 页面中：
  1. 选择用于放置新虚拟机的 OU。该 OU 应配置了用于 RDSH 机器的组策略。
  2. 考虑 **Allow reuse of pre-existing computer accounts** 复选框。
13. 单击 **Next**。

    ![](img_034.webp)

14. 在 *Ready to Complete* 页面中，单击 **Submit**。

    ![](img_035.webp)

查看 RDS 场创建状态：

1. 单击场名称。

   ![](img_036.webp)

2. **Summary** 选项卡的底部显示发布进度的 **State**。

   ![](img_037.webp)

   ![](img_038.webp)

3. 可以在 vSphere Client 中观看进度。它会经历几个较长的任务，包括克隆快照和创建摘要文件。

   ![](img_039.webp)

4. 最终，名为 **RDS Hosts** 的选项卡将显示新虚拟机。

   ![](img_040.webp)

5. 创建 RDS 主机后，通过创建桌面池或应用程序池（或两者）从中发布资源。

<a id="rdsfarmautomatichorizonadministrator"></a>

#### Horizon Administrator

1. 在 Horizon Administrator 中，展开左侧的 **Resources**，然后单击 **Farms**。

   ![](img_041.webp)

2. 在右侧单击 **Add**。

   ![](img_042.webp)

3. 在 *Type* 页面中，选择 **Automated Farm**，然后单击 **Next**。

   ![](img_043.webp)

4. 在 *vCenter Server* 页面中，根据在 RDS 主 Agent 机器上安装的 Agent，选择 **Instant clones** 或 **View Composer linked clones**。
5. 选择 vCenter Server，然后单击 **Next**。

   ![](img_044.webp)

6. 在 *Identification and Settings* 页面中，输入场的名称。将在 vCenter 中创建同名的 VM 文件夹。

   ![](img_045.webp)

7. 在 **Farm Settings** 部分中，将 **Default Display protocol** 设置为 **VMware Blast**。
8. 在 Horizon 7.3.1 及更高版本中，如果将 **Default display protocol** 设置为 **PCoIP**，那么除非将 **Allow users to choose protocol** 设置为 **Yes**，否则 HTML5 Blast 无法工作。请参阅 VMware Communities [从 7.0.1 升级到 7.3.1 后出现“You cannot access your applications or desktops”…错误](https://communities.vmware.com/thread/573558)。

   ![](img_046.webp)

9. Horizon 7.2 及更高版本支持 **预启动 (Pre-launch)**。如果在已发布的应用上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已有预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会在下文指定的时长内保持断开状态。最小时长为 10 分钟。

   ![](img_047.webp)

10. 将 **Empty session timeout** 设置为 **1** 分钟。将 **When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。
11. 对于 **Log off disconnected sessions**，指定断开连接计时器。这是对 **View Configuration > Global Settings** 中配置的空闲计时器的补充。

    ![](img_048.webp)

12. 要通过 Web 浏览器使用 HTML Blast 访问池/场，请勾选 **Allow HTML Access** 旁边的 **Enabled** 框。

    ![](img_049.webp)

13. Horizon 7.4 新增了 **Allow Session Collaboration** 复选框，它会将 **VMware Horizon Collaboration** 图标添加到远程桌面的系统托盘中，从而允许邀请用户进行协作。详情请参阅 [会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

    ![](img_050.webp)

14. 单击 **Next**。
15. Horizon 7.8 及更高版本提供 **Load Balancing Settings** 页面，无需修改任何脚本即可配置负载评估器规则。通常，请使用稳定、不波动的规则，例如 **session count** 和 **Memory usage**。请注意，CPU 使用率往往会剧烈波动，并可能过早地禁止与 RDS 主机的连接。配置完规则后单击 **Next**。

    ![](img_051.webp)

16. 在 *Provisioning Settings* 页面中，输入命名模式。确保名称包含 **{n:fixed=3}** 或类似内容。
17. 输入要创建的机器数量，然后单击 **Next**。

    ![](img_052.webp)

18. 在 *Storage Optimization* 页面中，单击 **Next**。

    ![](img_053.webp)

19. 在 *vCenter Settings* 页面中，单击每个选项旁边的 **Browse** 并进行选择。

    ![](img_054.webp)

20. 选择数据存储时，**即时克隆** 会自动将 **Storage Overcommit** 设置为 **Unbounded**。对于 **Composer** 链接克隆，将其设置为 **Unbounded**。单击 **OK**，然后单击 **Next**。

    ![](img_055.webp)

    ![](img_056.webp)

21. 如果使用 **Composer**，在 *Advanced Storage Options* 页面中决定是否启用空间回收。空间回收确实会减少磁盘空间，但会在操作期间增加 IOPS。如果启用了空间回收，还应配置 **Blackout** 窗口，以免增加的 IOPS 影响生产使用。向下滚动。

    ![](img_057.webp)

22. 如果向下滚动，会看到 **Transparent Page Sharing** 选项。默认情况下它处于禁用状态。可以将其设置为 **Global** 来启用。这应能减少一些内存消耗。单击 **Next**。

    ![](img_058.webp)

23. 对于 **即时克隆** 和 **Composer**，在 *Guest Customization* 页面中选择一个 OU。
24. 考虑 **Allow reuse of pre-existing computer accounts** 复选框。

    ![](img_059.webp)

25. 对于 **Composer** 链接克隆，选择自定义规范，然后单击 **Next**。

    ![](img_060.webp)

26. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_061.webp)

27. 如果双击场，在 **RDS Hosts** 选项卡上可以看到场创建操作的进度。

    ![](img_062.webp)

28. Horizon 7.7 及更高版本会显示 RDS 排空模式 (Drain Mode) 的状态，可以在 RDS 主机上运行 **change logon /drain** 来启用。

    ![](img_063.webp)

29. 如果使用 **Composer**，由于 RDS 场使用 SysPrep，因此需要一些时间才能可用。
30. 创建 RDS 主机后，通过创建桌面池或应用程序池（或两者）从中发布资源。

<a id="addtoautomaticfarm"></a>

### 向自动场添加更多 RDS 主机 – 即时克隆和 Composer 链接克隆

<a id="addrdshosthorizonconsole"></a>

#### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）向现有的 RDS 自动场添加 RDS 主机。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 展开左侧的 **Inventory**，然后单击 **Farms**。
2. 在右侧选择现有的 Automated Farm，然后单击 **Edit**。

   ![](img_064.webp)

3. 切换到 **Provisioning Settings** 选项卡，更改 **Max number of machines**。然后单击 **OK**。

   ![](img_065.webp)

4. 如果父 VM 已在目标主机/数据存储上运行，则只需一分钟即可添加新 VM。
5. RDS 场的 **RDS Hosts** 选项卡显示新的 RDS 主机。

   ![](img_066.webp)

<a id="addrdshosthorizonadministrator"></a>

#### Horizon Administrator

1. 展开左侧的 **Resources**，然后单击 **Farms**。
2. 在右侧突出显示现有的 Automated Farm，然后单击 **Edit**。

   ![](img_067.webp)

3. 切换到 **Provisioning Settings** 选项卡，更改 **Max number of machines**。然后单击 **OK**。

   ![](img_068.webp)

4. 对于 **即时克隆**，如果父 VM 已在目标主机/数据存储上运行，则只需一分钟即可添加新 VM。
5. **Composer** 链接克隆使用 SysPrep，添加虚拟机需要一段时间。新 VM 在配置和自定义过程中会重启多次。
6. 该场现在有了新的 RDS 主机。

   ![](img_069.webp)

<a id="updateautomaticfarm"></a>

### 更新自动场 – 即时克隆和 Composer 链接克隆

<a id="updaterdsfarmmasterimage"></a>

#### 主映像准备

1. 打开主会话主机的电源。

   ![](img_070.webp)

2. 登录并进行更改。
  - 如果安装了 App Volumes Agent，则可能需要先禁用 **svservice** 才能进行更改。请参阅 VMware 2129528 [虚拟机更改未保存在 App Volumes 中](https://kb.vmware.com/s/article/2129528)。
3. 进行更改后，关闭主会话主机。

   ![](img_071.webp)

4. 右键单击虚拟机并拍摄快照。必须创建新快照。

   ![](img_072.webp)

5. 为快照命名，然后单击 **OK**。

   ![](img_073.webp)

6. 需要定期删除较旧的快照。右键单击主 VM，然后单击 **Manage Snapshots**。

   ![](img_074.webp)

7. 删除一个或多个快照。

   ![](img_075.webp)

<a id="updaterdsfarmhorizonconsole"></a>

#### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）向现有的 RDS 自动场添加 RDS 主机。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 在 Horizon Console 中，转到 **Inventory > Farms**。
2. 单击场名称的链接。

   ![](img_076.webp)

3. 在 **Summary** 选项卡上，单击 **Maintain**，然后单击 **Schedule**。

   ![](img_077.webp)

4. 一个选项是安排 **Recurring** 重启，这会将 RDS 主机还原到干净状态。

   ![](img_078.webp)

5. 要推送更新后的主映像，请将 **Schedule** 更改为 **Immediate**。
6. 选择 **Start Now**，或选择 **Start at** 未来的日期/时间。单击 **Next**。

   ![](img_079.webp)

7. 在 *Image* 页面中，取消勾选 **Use current parent VM image** 旁边的复选框，选择新快照，然后单击 **Next**。

   ![](img_080.webp)

8. 在 *Scheduling* 页面中，决定重启是否应等待用户注销，决定何时应用新映像，然后单击 **Next**。

   ![](img_081.webp)

9. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_082.webp)

10. RDS 场的 **Summary** 选项卡（向下滚动）显示正在发布新映像。

    ![](img_083.webp)

    ![](img_084.webp)

11. 在 **RDS Hosts** 选项卡上，可以检查维护任务的状态。

    ![](img_085.webp)

12. 创建新的父 VM 需要几分钟时间。创建父 VM 后，即时克隆会被快速删除并重新创建。

    ![](img_086.webp)

<a id="updaterdsfarmhorizonadministrator"></a>

#### Horizon Administrator

1. 在 View Administrator 中，转到 **Resources > Farms**。
2. 双击场名称。

   ![](img_087.webp)

3. 对于 **Composer** 链接克隆，在开始维护/重新撰写操作之前，编辑场，然后在 **Provisioning Settings** 选项卡上考虑指定 **minimum number of ready machines during Instant Clone (or View Composer) maintenance operations**。如果将其保留为 0，则所有机器都将处于维护模式，在维护/重新撰写完成之前没有人可以连接。**即时克隆** 的重新创建速度足够快，可能不需要此设置。

   ![](img_088.webp)

4. 如果使用 **即时克隆**，在 **Summary** 选项卡上单击 **Maintenance**，然后单击 **Schedule**。

   ![](img_089.webp)

5. 如果使用 **Composer** 链接克隆，在 **Summary** 选项卡上单击 **Recompose**。

   ![](img_090.webp)

6. **即时克隆** 允许安排定期重启，也可以将 **Schedule** 更改为 **Immediate** 以立即更新机器（或在未来某一次更新）。单击 **Next**。

   ![](img_091.webp)

7. 在 *Image* 页面中，取消勾选 **Use current parent VM image** 旁边的复选框，选择新快照，然后单击 **Next**。

   ![](img_092.webp)

   ![](img_093.webp)

8. 在 *Scheduling* 页面中，决定重启是否应等待用户注销，决定何时应用新映像，然后单击 **Next**。

   ![](img_094.webp)

   ![](img_095.webp)

9. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_096.webp)

   ![](img_097.webp)

10. 在 **RDS Hosts** 选项卡上，可以检查维护/重新撰写任务的状态。
11. Horizon 7.7 及更高版本会显示 RDS 排空模式 (Drain Mode) 的状态，可以在 RDS 主机上运行 **change logon /drain** 来启用。

    ![](img_063.webp)

12. 如果使用 **即时克隆**，创建新的父 VM 需要几分钟时间。创建父 VM 后，即时克隆会被快速删除并重新创建。
13. 如果使用 **Composer** 链接克隆，Composer 使用 SysPrep，这意味着这需要一段时间。

    ![](img_098.webp)

<a id="instantclonesmaintenance"></a>

### 即时克隆维护

<a id="icmainthorizonconsole"></a>

#### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）执行即时克隆维护。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 如果单击即时克隆 RDS 场名称…

   ![](img_099.webp)

2. 并切换到 **RDS Hosts** 选项卡，可以选择一台机器，然后单击 **Recover**，这会导致 VM 被删除并重新创建，从而恢复到主映像快照。

   ![](img_100.webp)

   ![](img_101.webp)

3. 在 RDS 场的 **Summary** 选项卡上，可以单击 **Maintain > Schedule** 来安排 RDS 场中每台 VM 的重启。重启会导致 VM 恢复到主映像快照。

   ![](img_102.webp)

4. 指定希望重启发生的频率，然后单击 **Next**。

   ![](img_103.webp)

5. 在 *Image* 页面中，无需更改快照。单击 **Next**。

   ![](img_104.webp)

6. 决定如何处理已登录用户，然后单击 **Next**。

   ![](img_105.webp)

7. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_106.webp)

8. 如果再次单击 **Maintain** 菜单，可以单击 **Reschedule** 更改重启的计划时间。或者单击 **Cancel**。

   ![](img_107.webp)

9. 如果再次单击 **Schedule**，则只能安排一次性更新，通常用于替换 RDS 场所使用的主映像快照。

   ![](img_108.webp)

10. 在 Horizon 7.1 及更高版本中，运行即时克隆的 ESXi 主机可以进入维护模式，无需任何特殊说明。

    ![](img_109.webp)

<a id="icmainthorizonadministrator"></a>

#### Horizon Administrator

1. 如果双击包含即时克隆的 RDS 场，并切换到 **RDS Hosts** 选项卡，可以右键单击一台机器，然后单击 **Recover**。这会导致 VM 被删除并重新创建，从而恢复到主映像快照。

   ![](img_110.webp)

   ![](img_111.webp)

2. 在 RDS 场的 **Summary** 选项卡上，可以单击 **Maintenance > Schedule** 来安排 RDS 场中每台 VM 的重启。重启会导致 VM 恢复到主映像快照。

   ![](img_112.webp)

3. 指定希望重启发生的频率，然后单击 **Next**。

   ![](img_113.webp)

4. 在 *Image* 页面中，无需更改快照。单击 **Next**。

   ![](img_114.webp)

5. 决定如何处理已登录用户，然后单击 **Next**。

   ![](img_115.webp)

6. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_116.webp)

7. 如果再次单击 **Maintenance** 菜单，可以单击 **Reschedule** 更改重启的计划时间。或者单击 **Cancel**。

   ![](img_117.webp)

8. 如果再次单击 **Schedule**，则只能安排一次性更新，通常用于替换 RDS 场所使用的主映像快照。

   ![](img_118.webp)

9. 在 Horizon 7.1 及更高版本中，运行即时克隆的 ESXi 主机可以进入维护模式，无需任何特殊说明。

   ![](img_119.webp)

<a id="rdsmanual"></a>

## RDS 场 – 手动

<a id="manualrdsfarmhorizonconsole"></a>

### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）发布手动 RDS 场。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 确保 RDS 服务器上既未安装 View Composer Agent 也未安装 Instant Clone Agent，并确保看到了将 Agent 注册到 Horizon Connection Server 的屏幕。

   ![](img_120.webp)

2. 在 Horizon Console 中，转到 **Settings > Registered Machines**，确保手动构建的 RDS 主机已注册并列出在 **RDS Hosts** 选项卡上。

   ![](img_121.webp)

3. 展开左侧的 **Inventory**，然后单击 **Farms**。
4. 在右侧单击 **Add**。

   ![](img_122.webp)

5. 在 *Type* 页面中，选择 **Manual Farm**，然后单击 **Next**。

   ![](img_123.webp)

6. 在 *Identification and Settings* 页面中，输入场的名称。

   ![](img_124.webp)

7. 向下滚动到 **Farm Settings** 部分。

   ![](img_125.webp)

  1. 有一个 **预启动 (pre-launch)** 选项。如果在已发布的应用上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已有预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会在下文指定的时长内保持断开状态。最小时长为 10 分钟。
  2. 将 **Empty session timeout** 设置为 1 分钟。将 **When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。
  3. 对于 **Log off disconnect sessions**，指定断开连接计时器。这是对 **View Configuration > Global Settings** 中配置的空闲计时器的补充。
  4. 勾选 **Allow HTML Access** 旁边的 **Enabled** 框。

     ![](img_126.webp)

  5. 有一个 **Allow Session Collaboration** 复选框，它会将 **VMware Horizon Collaboration** 图标添加到远程桌面的系统托盘中，从而允许邀请用户进行协作。详情请参阅 [会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。
8. 单击 **Next**。
9. Horizon Administrator 7.8 及更高版本允许为 RDS 场配置 **Load Balancing Settings**。目前尚无法在 Horizon Console 中配置这些设置。创建 RDS 场后，可以使用 Horizon Administrator 编辑这些设置。

   ![](img_033.webp)

10. 在 *Select RDS Hosts* 页面中，选择一个或多个相同的 Remote Desktop Session Host。单击 **Next**。

    ![](img_127.webp)

11. 在 *Ready to Complete* 页面中，单击 **Submit**。

    ![](img_128.webp)

12. 如果单击场名称…

    ![](img_129.webp)

13. 在 **RDS Hosts** 选项卡上，可以单击 **Add** 添加更多已注册的 RDS 主机。确保 RDS 场中的每台主机都相同。

    ![](img_130.webp)

<a id="manualrdsfarmhorizonadministrator"></a>

### Horizon Administrator

要创建手动 RDS 场（无链接克隆），请执行以下操作：

1. 确保 RDS 服务器上既未安装 View Composer Agent 也未安装 Instant Clone Agent，并确保看到了将 Agent 注册到 Horizon Connection Server 的屏幕。

   ![](img_120.webp)

2. 在 View Administrator 中，展开 **View Configuration** 并单击 **Registered Machines**。确保手动构建的 RDS 主机已注册并列出在 **RDS Hosts** 选项卡上。**![](img_131.webp)**
3. 在 View Administrator 中，展开左侧的 **Resources**，然后单击 **Farms**。

   ![](img_132.webp)

4. 在右侧单击 **Add**。

   ![](img_133.webp)

5. 在 *Type* 页面中，选择 **Manual Farm**，然后单击 **Next**。

   ![](img_134.webp)

6. 在 *Identification and Settings* 页面中，输入场的名称。

   ![](img_135.webp)

7. 在 **Farm Settings** 部分中，将 **Default display protocol** 设置为 **VMware Blast**。

   ![](img_136.webp)

8. Horizon 7.2 新增了 **预启动 (pre-launch)**。如果在已发布的应用上启用了预启动，当用户登录 Horizon Client 时，会立即建立一个空的 RDS 会话。当用户双击图标时，由于已有预启动会话，程序会快速启动。当用户关闭 Horizon Client 时，预启动会话会在下文指定的时长内保持断开状态。最小时长为 10 分钟。

   ![](img_047.webp)

9. 将 **Empty session timeout** 设置为 1 分钟。将 **When timeout occurs** 设置为 **Log off**。通常希望当用户关闭所有应用程序时会话结束。
10. 对于 **Log off disconnect sessions**，指定断开连接计时器。这是对 **View Configuration > Global Settings** 中配置的空闲计时器的补充。
11. 勾选 **Allow HTML Access** 旁边的 **Enabled** 框。

    ![](img_137.webp)

12. Horizon 7.4 新增了 **Allow Session Collaboration** 复选框，它会将 **VMware Horizon Collaboration** 图标添加到远程桌面的系统托盘中，从而允许邀请用户进行协作。详情请参阅 [会话协作](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

    ![](img_138.webp)

13. 单击 **Next**。
14. Horizon 7.8 及更高版本提供 **Load Balancing Settings** 页面，无需修改任何脚本即可配置负载评估器规则。通常，请使用稳定、不波动的规则，例如 **session count** 和 **Memory usage**。请注意，CPU 使用率往往会剧烈波动，并可能过早地禁止与 RDS 主机的连接。配置完规则后单击 **Next**。

    ![](img_139.webp)

15. 在 *Select RDS Hosts* 页面中，选择一个或多个相同的 Remote Desktop Session Host。单击 **Next**。

    ![](img_140.webp)

16. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_141.webp)

17. 如果双击场名称…

    ![](img_142.webp)

18. 在 **RDS Hosts** 选项卡上，可以单击 **Add** 添加更多已注册的 RDS 主机。确保 RDS 场中的每台主机都相同。

    ![](img_143.webp)

<a id="desktop"></a>

## 发布桌面

<a id="publishdesktophorizonconsole"></a>

### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）从 RDS 场发布桌面。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 在 Horizon Console 中，展开左侧的 **Inventory**，然后单击 **Desktops**。
2. 在右侧单击 **Add**。

   ![](img_144.webp)

3. 在 *Type* 页面中，选择 **RDS desktop Pool**，然后单击 **Next**。

   ![](img_145.webp)

4. 在 *Desktop Pool ID* 页面中，输入 ID 和名称。它们可以不同。ID 不能包含空格。单击 **Next**。

   ![](img_146.webp)

5. 在 *Desktop Pool Settings* 页面中：
  1. 可以选择 **Category Folder**，已发布图标将放置在客户端“开始”菜单中的该文件夹下。此功能需要 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 上的 [为桌面池创建快捷方式](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

     ![](img_147.webp)

  2. 可以输入新的类别文件夹名称，或选择现有名称。同时选择快捷方式位置 (Shortcut Locations)。

     ![](img_148.webp)

  3. Horizon 7.3 及更高版本有一个名为 **Client Restrictions** 的复选框。启用后，可以将客户端 **计算机** 账户添加到 AD 组，并将已发布桌面授权给该计算机 AD 组。之后只能从该 AD 组中的客户端计算机访问该已发布桌面。

     ![](img_149.webp)

  4. 关于客户端限制的说明：
    - 仅限 Windows 客户端。如果启用了此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 在 Horizon 7.8 及更高版本中，Active Directory 安全组可以包含属于任何 AD 组织单位 (OU) 或默认 **Computer** 容器的客户端计算机。对于较旧版本的 Horizon，计算机必须位于 **Computer** 容器中。
    - 请参阅 VMware Docs 上的 [为桌面池和应用程序池实施客户端限制](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-418207DA-6D4F-4E1C-85AB-DB3DF3BF205F.html)。
6. 单击 **Next**。
7. 在 *Select an RDS farm* 页面中，选择一个场，然后单击 **Next**。

   ![](img_150.webp)

8. 在 *Ready to Complete* 页面中，勾选 **Entitle users after this wizard finishes** 旁边的复选框，然后单击 **Submit**。

   ![](img_151.webp)

9. 在 *Entitlements* 窗口中，单击 **Add**。

   ![](img_152.webp)

10. 浏览到 Active Directory 组，然后单击 **OK**。
11. 然后单击 **Close**。

    ![](img_153.webp)

12. 如果转到 **Inventory > Farms**，单击场名称，会有一个 **RDS Pools** 选项卡，可以在其中查看哪个桌面池与此场关联。一个 RDS 场只能属于一个桌面池。

    ![](img_154.webp)

<a id="publishdesktophorizonadministrator"></a>

### Horizon Administrator

要从 RDS 场发布桌面，请执行以下操作：

1. 在 View Administrator 中，展开左侧的 **Catalog**，然后单击 **Desktop Pools**。

   ![](img_155.webp)

2. 在右侧单击 **Add**。

   ![](img_156.webp)

3. 在 *Type* 页面中，选择 **RDS Desktop Pool**，然后单击 **Next**。

   ![](img_157.webp)

4. 在 *Desktop Pool Identification* 页面中，输入 ID 和名称。它们可以不同。单击 **Next**。

   ![](img_158.webp)

5. 在 *Desktop Pool Settings* 页面中：
  1. Horizon 7.3 及更高版本允许选择 **Category Folder**，已发布图标将放置在客户端“开始”菜单中的该文件夹下。此功能需要 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 上的 [为桌面池创建快捷方式](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

     ![](img_159.webp)

  2. Horizon 7.5 及更高版本允许将快捷方式放置在终端计算机的桌面上。

     ![](img_160.webp)

  3. Horizon 7.3 及更高版本有一个名为 **Client Restrictions** 的复选框。启用后，可以将客户端计算机账户添加到 AD 组，并将已发布桌面授权给该计算机 AD 组。之后只能从该 AD 组中的客户端计算机访问该已发布桌面。说明：
    - 仅限 Windows 客户端。如果启用了此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 在 Horizon 7.8 及更高版本中，Active Directory 安全组可以包含属于任何 AD 组织单位 (OU) 或默认 **Computer** 容器的客户端计算机。对于较旧版本的 Horizon，计算机必须位于 **Computer** 容器中。
    - 请参阅 VMware Docs 上的 [为桌面池和应用程序池实施客户端限制](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-418207DA-6D4F-4E1C-85AB-DB3DF3BF205F.html)。
  4. Horizon 7.7 及更高版本提供了 **Allow user to initiate separate sessions from different client devices** 选项。
6. 单击 **Next**。

   ![](img_161.webp)

7. 在 *Select an RDS farm* 页面中，选择一个场，然后单击 **Next**。

   ![](img_162.webp)

8. 在 *Ready to Complete* 页面中，勾选 **Entitle users after this wizard finishes** 旁边的复选框，然后单击 **Finish**。

   ![](img_163.webp)

9. 在 *Entitlements* 窗口中，单击 **Add**。

   ![](img_164.webp)

10. 浏览到 Active Directory 组，然后单击 **OK**。
11. 然后单击 **Close**。

    ![](img_165.webp)

12. 如果转到 **Resources > Farms**，双击场，会有一个 **RDS Pools** 选项卡，可以在其中查看哪个桌面池与此场关联。

    ![](img_166.webp)

<a id="applications"></a>

## 发布应用程序

<a id="publishappshorizonconsole"></a>

### Horizon Console

本节使用 Horizon Console（**https://<View_Connection_Server>/newadmin**）从 RDS 场发布桌面。如果更喜欢使用 Horizon Administrator，或者 Horizon 版本低于 7.5，请跳到下一节。

1. 在 Horizon Console 中，展开左侧的 **Inventory**，然后单击 **Applications**。
2. 在右侧单击 **Add**，然后单击 **Add from Installed Applications**。

   ![](img_167.webp)

3. 在 *Select Applications* 页面中，选择一个 RDS 场。

   ![](img_168.webp)

4. 此向导的目的是从 RDS 场发布应用程序并为其授权。授权将应用于此页面上选择的所有应用程序。如果要为不同的应用程序设置不同的授权，请多次运行此向导并选择不同的应用程序。应用程序发布后，可以单独更改其授权。
5. 选择一个或多个应用程序。请注意，File Explorer 不在选项中。稍后可以手动添加该应用程序。

   ![](img_169.webp)

6. **Select Applications** 页面底部还有其他选项。请注意，**Entitle users** 框默认处于勾选状态。

   ![](img_170.webp)

  1. 已发布应用程序有一个 **Pre-launch** 选项。可以选择在至少一个应用程序上启用它，然后将预启动应用程序授权给需要预启动功能的用户。
  2. 可以为 **Connection Server restrictions** 分配标记，从而控制内部用户与外部用户的图标可见性。
  3. 可以选择 **Category Folder**，已发布图标将放置在客户端的“开始”菜单和/或桌面上。此功能需要 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 上的 [为桌面池创建快捷方式](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

     ![](img_171.webp)

  4. 有一个名为 **Client Restrictions** 的复选框。启用后，可以将客户端 **计算机** 账户添加到 AD 组，并将已发布应用程序授权给该计算机 AD 组。之后只能从该 AD 组中的客户端计算机访问该已发布应用程序。关于 **Client Restriction** 的说明：
    - 仅限 Windows 客户端。如果启用了此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 在 Horizon 7.8 及更高版本中，Active Directory 安全组可以包含属于任何 AD 组织单位 (OU) 或默认 **Computer** 容器的客户端计算机。对于较旧版本的 Horizon，计算机必须位于 **Computer** 容器中。
    - 请参阅 VMware Docs 上的 [为桌面池和应用程序池实施客户端限制](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-418207DA-6D4F-4E1C-85AB-DB3DF3BF205F.html)。
7. 完成后单击 **Next**。
8. *Edit Applications* 页面允许重命名已发布的图标。完成后单击 **Submit**。

   ![](img_172.webp)

9. 单击 **Add** 选择可以查看这些图标的组。这是常规的授权过程。

   ![](img_173.webp)

  1. 有一个 **Unauthenticated users** 选项，详情请参阅 VMware Docs 上的 [为已发布应用程序提供未经身份验证的访问](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-administration/GUID-268E7180-0C8E-4C5E-9AD8-97A18ADEA9A6.html)。

     ![](img_174.webp)

  2. 在为已发布应用程序配置未经身份验证的访问之前，必须在 **Users and Groups > Unauthenticated Access** 中添加将用于匿名访问的域账户。

     ![](img_175.webp)

  3. 然后转到 **Settings** > **Servers** 并 **Edit** 一个 Connection Server。

     ![](img_176.webp)

  4. 在 **Authentication** 选项卡上…

     ![](img_177.webp)

  5. …启用 **Unauthenticated Access**，并选择 **Default unauthenticated access user** 账户。

     ![](img_178.webp)

  6. Horizon 7.6 及更高版本有 **Login Deceleration Level** 选项，需要 Horizon Client 4.9。请参阅 VMware Docs 上的 [为已发布应用程序的未经身份验证访问配置登录减速](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-administration/GUID-58B58513-3A11-4D3F-9F9F-9BE4F9467E44.html)。
  7. 回到授权中，选择 **Unauthenticated Users**，并将其授权给你的匿名账户所对应的域用户。

     ![](img_179.webp)

10. 可以再次运行 Add Application Pool 向导，以发布具有不同授权的更多应用程序。
11. 如果单击其中一个应用程序池的名称…

    ![](img_180.webp)

12. …在 **Entitlements** 选项卡上，可以更改授权。

    ![](img_181.webp)

在 Horizon Console 7.11 及更高版本中，如果单击场名称，可以查看连接到该场的会话以及每个用户正在运行的已发布应用程序。**Monitor** > **Sessions** 不显示已发布应用程序信息，但 **RDS Farm** > **Sessions** 会显示。

1. 在 Horizon Console 中，展开左侧的 **Inventory**，然后单击 **Farms**。

   ![](img_182.webp)

2. 在右侧，单击其中一个场的链接。

   ![](img_183.webp)

3. 切换到名为 **Sessions** 的选项卡。

   ![](img_184.webp)

4. 向下滚动表格，会看到 **Type** = **Application** 的会话。

   ![](img_185.webp)

5. 如果向右滚动，会在最右侧的列中看到 **Application Name**。

   ![](img_186.webp)

<a id="pubappicon"></a>

#### 已发布应用程序的图标

1. 在 Horizon 7.9 及更高版本中，可以选择一个 Application Pool，然后打开 **Application Icon** 菜单并单击 **Associate Application Icon**。

   ![](img_187.webp)

   ![](img_188.webp)

2. 在较旧的 Horizon 中，使用 PowerShell 更改图标。请参阅 YouTube 视频 [自定义 Horizon RDSH 应用程序图标](https://www.youtube.com/watch?v=CWRGJhNVjPo)。

   ![](img_189.webp)

显示与 RDS 场关联的应用程序池：

1. 如果转到 **Inventory > Farms**，单击场名称…

   ![](img_190.webp)

2. …并切换到 **RDS Pools** 选项卡，可以查看哪些 Application Pool（已发布应用程序）与此场关联。可以单击池的链接进入该池的属性页面。

   ![](img_191.webp)

除了从“开始”菜单发布现有应用程序外，还可以手动添加应用程序：

1. 转到 **Inventory** > **Applications**，单击 **Add**，然后选择 **Add Manually**。

   ![](img_192.webp)

2. File Explorer 是一个必须手动添加的应用程序。

   ![](img_193.webp)

   ![](img_194.webp)

3. 发布 Explorer 时，添加 **/separate** 开关。这可以防止通过 HTML Blast 启动已发布的 Explorer 时出现完整桌面（来源 = VMware Communities 的 [打开应用时呈现 RDS 桌面](https://communities.vmware.com/thread/588098)）

<a id="publishappshorizonadministrator"></a>

### Horizon Administrator

1. 在 View Administrator 中，展开左侧的 **Catalog**，然后单击 **Application Pools**。

   ![](img_195.webp)

2. 在右侧单击 **Add**。

   ![](img_196.webp)

3. 此向导的目的是从 RDS 场发布应用程序并为其授权。授权将应用于此页面上选择的所有应用程序。如果要为不同的应用程序设置不同的授权，请多次运行此向导并选择不同的应用程序。应用程序发布后，可以单独更改其授权。
4. 在窗口顶部，选择一个 RDS 场。
5. 选择一个或多个应用程序。

   ![](img_197.webp)

6. 窗口底部还有其他选项。

   ![](img_198.webp)

  1. Horizon 7.2 及更高版本为已发布应用程序提供 **Pre-launch** 选项。在至少一个应用程序上启用它，并将该应用程序授权给需要预启动功能的用户。
  2. Horizon 7.7 及更高版本提供 **Multi-session Mode** 选项，允许用户从不同的客户端启动多个会话。
  3. Horizon 7.2 及更高版本能够为 RDS 桌面池分配标记（**Connection Server restrictions**）。
  4. Horizon 7.3 及更高版本允许选择 **Category Folder**，已发布图标将放置在客户端的“开始”菜单中的该文件夹下。这适用于 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 上的 [为桌面池创建快捷方式](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。
  5. Horizon 7.5 及更高版本允许将快捷方式放置在终端计算机的桌面上。

     ![](img_160.webp)

  6. Horizon 7.3 新增了名为 **Client Restrictions** 的复选框。启用后，可以将客户端计算机账户添加到 AD 组，并将已发布应用程序授权给该计算机 AD 组。之后只能从该 AD 组中的客户端计算机访问该已发布应用程序。说明：
    - 仅限 Windows 客户端。如果启用了此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 在 Horizon 7.8 及更高版本中，Active Directory 安全组可以包含属于任何 AD 组织单位 (OU) 或默认 **Computer** 容器的客户端计算机。对于较旧版本的 Horizon，计算机必须位于 **Computer** 容器中。
    - 请参阅 VMware Docs 上的 [为桌面池和应用程序池实施客户端限制](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-418207DA-6D4F-4E1C-85AB-DB3DF3BF205F.html)。
7. 完成后单击 **Next**。
8. 或者，可以将单选按钮改为 **Add application pool manually** 以手动添加应用程序。请注意，Explorer 不在列出的应用程序中，因此需要手动添加 Explorer。

   ![](img_199.webp)

  - 发布 Explorer 时，添加 **/separate** 开关。这可以防止通过 HTML Blast 启动已发布的 Explorer 时出现完整桌面（来源 = VMware Communities 的 [打开应用时呈现 RDS 桌面](https://communities.vmware.com/thread/588098)）
9. 请注意，**Entitle users** 框默认处于勾选状态。此列表中的所有应用程序将获得相同的授权。单击 **Finish**。

   ![](img_200.webp)

10. 然后单击 **Add** 选择可以查看这些图标的组。
11. Horizon 7.1 及更高版本支持 **Unauthenticated users**，详情请参阅 VMware Docs 上的 [为已发布应用程序提供未经身份验证的访问](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-administration/GUID-268E7180-0C8E-4C5E-9AD8-97A18ADEA9A6.html)。完成后单击 **OK**。

    ![](img_201.webp)

    ![](img_202.webp)

    ![](img_203.webp)

    ![](img_204.webp)

    ![](img_205.webp)

12. 可以再次运行向导，以发布具有不同授权的更多应用程序。
13. 如果双击其中一个应用程序池，在 **Entitlements** 选项卡上可以更改授权。

    ![](img_206.webp)

14. 在 Horizon 7.1 及更高版本中，可以使用 PowerShell 更改已发布应用的图标。请参阅 YouTube 视频 [自定义 Horizon RDSH 应用程序图标](https://www.youtube.com/watch?v=CWRGJhNVjPo)。

    ![](img_189.webp)

15. 如果转到 **Resources > Farms**，双击场，并切换到 **RDS Pools** 选项卡，可以查看哪些 Application Pool（已发布应用程序）与此场关联。请注意，在这里实际上无法执行任何操作。

    ![](img_207.webp)

<a id="antiaffinity"></a>

### 反亲和性

可以将 Horizon 配置为限制某个应用程序在特定 RDS 主机上运行的实例数。以下是一些限制：

- 如果用户已有会话，则忽略反亲和性。
- 如果应用程序是从 RDS 桌面内部启动的，则忽略反亲和性。
- 不建议用于 Horizon Mobile 客户端。

请参阅 VMware Docs 上的 [为应用程序池配置反亲和性规则](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-EF935352-C4F0-4D71-B235-15D705FA0161.html)。

要在 Horizon Console 或 Horizon Administrator 中配置反亲和性，请执行以下操作：

1. 在左侧，转到 **Inventory** > **Applications**，或转到 **Catalog > Application Pools**。
2. 在右侧，编辑现有的应用程序池。

   ![](img_208.webp)

   ![](img_209.webp)

3. 在 **Anti-Affinity Patterns** 字段中，输入要匹配的进程名称。支持通配符。每个匹配项都会被计数。
4. 在 **Anti-Affinity Count** 字段中，输入单个 RDS 主机上可以运行的进程名称匹配的最大数量。

   ![](img_210.webp)

   ![](img_211.webp)

### 相关页面

- [返回 VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
