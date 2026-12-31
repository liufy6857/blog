---
title: "Omnissa Horizon 8：虚拟桌面池"
date: 2020-08-13T14:21:26
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "桌面池", "VDI", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 4
aliases:
---
本文详细介绍虚拟桌面（Virtual Desktop）的 Horizon 桌面池配置。RDS 服务器场（Farm）和 RDS 桌面池在另一篇文章中介绍：[https://www.carlstalhood.com/vmware-horizon-8-rds-farms-pools/](https://www.carlstalhood.com/vmware-horizon-8-rds-farms-pools/)。

本文适用于所有 Horizon 2006 (8.0) 及更新版本。

- 变更日志
- 非持久化 - 即时克隆（Instant Clones）
  - 基础架构准备
  - 浮动（非持久化）桌面池
  - 为虚拟桌面授权
  - 向桌面池添加计算机
  - 更新非持久化桌面池
  - 主机维护 - 即时克隆
- 持久化完整克隆 - 自动化
  - 自定义规范（Customization Specification）
  - 黄金镜像模板（Gold Image Template）
  - 自动化完整克隆桌面池
  - 完整克隆计算机管理

<a id="changelog"></a>

### 变更日志

- 2023 年 1 月 13 日 – 自动化完整克隆桌面池 – Horizon 2212 允许你指定 OU。
- 2021 年 3 月 28 日 – 新增自动化持久化完整克隆章节。
- 2021 年 1 月 10 日 – 即时克隆 ESXi 维护 – 针对 VUM 新增 **Disable ParentVMs** 功能
- 2021 年 1 月 9 日 – 更新了 Horizon 2012 (8.1) 的截图
- 2020 年 8 月 14 日 – 针对 Horizon 2006 (8.0) 更新了整篇文章

<a id="nonpersistent"></a>

## 非持久化 - 即时克隆

Horizon 2006 及更新版本的所有版本都包含即时克隆，因此无需使用 Composer。Composer 在 Horizon 2006 中已弃用，并在 Horizon 2012 (8.1) 及更新版本中被移除。

关于即时克隆的**注意事项**：

- 主虚拟机（master VM）快照会被复制到每个包含即时克隆的 LUN。Composer 也是如此。
- 如果同一桌面池中每台主机部署 12 台以上虚拟机，则会为每个 ESXi 主机上的每个数据存储创建“Parent”计算机。这些“parent”计算机处于开机状态，会消耗 CPU/内存/磁盘资源。如果有六台主机和三个包含即时克隆的数据存储，Horizon 会创建 18 台 parent 虚拟机。Composer 则不需要 parent 虚拟机。
  - 对于较低的密度，Horizon 2006 及更新版本支持智能置备（Smart Provisioning），从而无需“Parent”计算机。请观看 [Smart Provisioning YouTube 视频](https://www.youtube.com/watch?v=6S2AMIzWOqY) 了解概览。
  - Horizon 2306 (8.10) 及更新版本现在默认不再创建 parent 虚拟机。
- Horizon 2306 (8.10) 及更新版本支持为专用即时克隆（dedicated Instant Clones）配置持久化磁盘（Persistent Disks）。参见 Omnissa 93091 [Guidelines for Persistent Disk Migration from Horizon 7 Environments to Horizon 8](https://kb.omnissa.com/s/article/93091)。
  - 另一种选择是 Microsoft FSLogix 或 App Volumes 可写卷（Writable Volumes）
- 请参阅 Omnissa 文档中的 [Instant-Clone Desktop Pools](https://docs.omnissa.com/bundle/Desktops-and-Applications-in-HorizonV2406/page/InstantCloneDesktopPools.html)。

<a id="prep"></a>

## 基础架构准备

- Horizon 2303 及更新版本的即时克隆要求 vSphere 7 或更新版本。vSphere 6.7 及更早版本将无法使用。
- 每个桌面池指向一个 **vSphere 集群**。
  - 关于最大集群规模和每个集群的最大虚拟机数量，参见 2150348 [Horizon 7 sizing limits and recommendations](https://kb.omnissa.com/s/article/2150348)。
- 确保 **vSwitch** 有足够的端口用于新的虚拟桌面。
  - Horizon 8.1 及更新版本的即时克隆支持所有端口绑定方式，包括临时绑定（ephemeral）。较旧的 Horizon 版本（包括 Horizon 7.x）要求静态端口绑定。
- 确保 **VLAN** 有足够的 **DHCP** 地址供桌面池使用。
  - 同时降低 DHCP 租约时间。
  - DHCP 应具有高可用性（例如 Windows DHCP 故障转移）
  - 启用 **DNS** 清理（Scavenging）。
  - 参见 2005210 [Unable to connect to linked clone pools after recomposing when using secure only dynamic updates with DNS](https://kb.vmware.com/s/article/2005210)，了解如何更改 DNS 区域的权限，以便虚拟桌面在推送镜像（Push Image）后能够更新其 DNS 记录。
- 需要 **KMS 授权**，最好使用 [基于 Active Directory 的激活](https://learn.microsoft.com/en-us/windows/deployment/volume-activation/activate-using-active-directory-based-activation-client) – [MAK 授权（Omnissa 文档）](https://docs.omnissa.com/bundle/Desktops-and-Applications-in-HorizonV2406/page/ActivatingWindowsonInstantClones.html) 在 Horizon 2212 及更新版本之前不受支持。
- 虚拟桌面池将使用主虚拟桌面（master virtual desktop）上指定的相同**硬件规格**（例如 vCPU、内存大小、网络标签、GPU）。请相应调整。
- **主镜像**应位于将要创建即时克隆虚拟桌面的同一 vSphere 集群中。
- **ESXi 必须为版本 6 update 1** 或更新版本
- 主虚拟机（Master VM）必须为**硬件版本 11** 或更新版本
- 在 Horizon Console 中，添加 [Instant Clone Domain Accounts](https://www.carlstalhood.com/vmware-horizon-8-configuration/#instantclonedomainadmin)
- 在 Horizon Console 中，在 vCenter 连接上启用 [View Storage Accelerator](https://www.carlstalhood.com/vmware-horizon-8-configuration/#vcenter)。
- 如果将 vCenter 从 6.5 或更早版本升级到 6.7 或更高版本，则必须同时将 ESXi 主机升级到 6.7 或更高版本。之后，为主镜像拍摄新快照并执行推送操作。
- **Windows 11** – Omnissa 建议不要在黄金镜像中添加 vTPM。而是在创建即时克隆桌面池或完整克隆桌面池时再添加 vTPM。无需 vTPM 安装 Windows 11 有多种方法。参见 Omnissa KB 文章 85960 [Horizon and Horizon Cloud readiness for Microsoft Windows 11](https://kb.omnissa.com/s/article/85960)。

  ![](img_001.webp)

- vTPM 需要密钥提供程序（Key Provider）。vSphere 7 具有原生密钥提供程序（Native Key Provider），不需要任何额外的服务器或许可证。
  1. 在 vSphere Client 中，在**清单（Inventory）**下单击 vCenter 对象。在右侧的**配置（Configure）**选项卡中向下滚动到**密钥提供程序（Key Providers）**，然后添加一个**原生密钥提供程序（Native Key Provider）**。

     ![](img_002.webp)

  2. 添加完成后，选中它，然后单击**备份（Back-up）**以激活它。

     ![](img_003.webp)

     ![](img_004.webp)

#### 磁盘空间

- 一个或多个用于存储虚拟桌面的 **LUN**（数据存储）。
  - 关于每个数据存储的最大虚拟机数量，参见 [Horizon Configuration Maximums](https://configmax.esp.vmware.com/guest?vmwareproduct=Horizon&release=Horizon%202312&categories=46-51,46-52,47-53,47-54,47-55,48-0,49-0,50-0,2-0,51-0)。
- 默认情况下，**副本（Replicas）**会被复制到每个包含虚拟桌面的 LUN。
  - 可以将副本和即时克隆放在不同的 LUN 上。如果使用专用的副本 LUN，那么无论使用多少个 LUN 存储虚拟桌面，都只有一份副本。
  - 注意：NFS VAAI 要求将副本复制到每个虚拟桌面 LUN。
- **.vswp 文件** – 为内存交换和显存开销规划磁盘空间。如果主虚拟桌面配置了 4 GB 内存且未预留任何内存，则每个链接克隆都将有一个 4 GB 的 .vswp 文件。
  - 要减小 .vswp 文件的大小，请编辑每个虚拟桌面并预留其内存。预留的内存会从 .vswp 文件大小中扣除。
- **即时克隆增量磁盘（Delta disks）** – 增量磁盘在虚拟桌面启动时从很小开始，并不断增长，直到用户注销虚拟桌面并重新启动为止。

<a id="floatingpool"></a>

## 非持久化、浮动、自动、即时克隆桌面池

<a id="floatingmasterimagepreparation"></a>

### 主镜像准备

在虚拟桌面将要链接到的主镜像上执行以下操作：

1. **显存（Video Memory）** – 关闭主镜像，在 vSphere Client 中**编辑设置**（硬件），展开**显卡（Video card）**，然后设置显存。更多显存意味着可以支持更多客户端显示器。客户端显示器的最大数量和最大分辨率取决于 ESXi 版本、Horizon 版本和 Windows 版本，最新版本可提供最大数量的客户端显示器。

   ![](img_005.webp)

2. **DHCP** – 确保主虚拟机配置为使用 DHCP。

   ![](img_006.webp)

3. **加入域** – 将主虚拟机加入域。
4. **计算机组策略** – 确保主虚拟机与即时克隆位于同一 OU 中，以便主虚拟机获取计算机级别的 GPO 设置。将虚拟机移到正确的 OU 后，在主虚拟机上运行 **gpupdate**。新的即时克隆不会立即刷新组策略，因此组策略设置必须已应用到主虚拟机。参见 Omnissa 2150495 [Computer-based Global Policy Objects (GPOs) that require a reboot to take effect are not applied on instant clones](https://kb.omnissa.com/s/article/2150495)。

   ![](img_007.webp)

5. 需要 **KMS 授权**或**基于 Active Directory 的激活**（推荐）。
6. **快照** – 关闭主镜像并拍摄新快照。

   ![](img_008.webp)

<a id="floatingpoolhorizonconsole"></a>

### 浮动桌面池

使用 Horizon Console 创建即时克隆桌面池：

1. 登录 Horizon Console。
2. 在左侧**清单（Inventory）**下，单击**桌面（Desktops）**。

   ![](img_009.webp)

3. 在右侧，如果选择现有桌面池，则可以单击**克隆（Duplicate）**将设置复制到新桌面池。

   ![](img_010.webp)

4. 在右侧，单击**添加（Add）**。

   ![](img_011.webp)

5. 在*类型（Type）*页面中，选择**自动桌面池（Automated desktop pool）**。

   ![](img_012.webp)

6. 在 *vCenter Server* 页面中，选择**即时克隆（Instant Clone）**，选择 vCenter 服务器，然后单击**下一步（Next）**。注意，Composer 已不再是一个选项。

   ![](img_013.webp)

7. 在*用户分配（User Assignment）*页面中，选择**浮动（Floating）**，然后单击**下一步（Next）**。

   ![](img_014.webp)

8. 在*存储优化（Storage Optimization）*页面中，如果要使用分层存储，请勾选**为副本和 OS 磁盘选择单独的数据存储（Select separate datastores for replica and OS disk）**。单击**下一步（Next）**。

   ![](img_015.webp)

9. 在**桌面池标识（Desktop Pool Identification）**页面中，执行以下操作：
  1. 为桌面池指定一个唯一的 ID，该 ID 不会向用户显示。Horizon 会创建一个与**桌面池 ID（Pool ID）**同名的 vCenter **虚拟机文件夹**。
  2. 输入**显示名称（Display name）**，该名称会向用户显示。
  3. 如果计划使用 Omnissa Access，则将**访问组（Access group）**保留为 **/**。否则，如果要委派此桌面池的管理，请选择已为委派管理员分配的访问组。
10. 单击**下一步（Next）**。

    ![](img_016.webp)

11. 在*置备设置（Provisioning Settings）*页面中，执行以下操作：
  - 在**虚拟机命名（Virtual Machine Naming）**中，输入**命名模式（Naming Pattern）**。可以使用 **{n:fixed=3}** 来指定计算机名称中递增数字的位置。确保命名模式不与任何现有计算机冲突。请记住，计算机名称的最大长度为 15 个字符。
    - Horizon 2103 (8.2) 及更新版本允许你**手动指定名称（Specify Names Manually）**，而不是使用命名模式。
  - 在**桌面池规模（Desktop Pool Sizing）**中，输入要创建的最大桌面数量。确保 DHCP 作用域有足够的地址用于此处指定的最大桌面数量。如果桌面池规模超过单个 VLAN，则可以创建多个桌面池，并将它们合并到一个 Cloud Pod 全局授权（Global Entitlement）中。
  - 选择**预先置备所有计算机（Provision all machines up-front）**以立即创建所有计算机。
  - 或选择**按需置备计算机（Provision machines on demand）**，这会告知 Horizon 在用户连接时创建计算机（最多到最大值）。
  - 如果不是预先创建所有计算机，请指定**备用（已开机）计算机数量（Number of spare (powered on) machines）**。随着用户连接，Horizon 会创建更多计算机，以尽量保持此数量的备用计算机处于运行状态并等待新连接。

    ![](img_017.webp)

12. 如果是 Windows 11，考虑勾选**Add vTPM Device to VMs**复选框。

    ![](img_018.webp)

13. 单击**下一步（Next）**。
14. 在*vCenter 设置（vCenter Settings）*页面中，大多数设置都不言自明。在每个选项旁单击**浏览（Browse）**并做出选择。

    ![](img_019.webp)

  - 如果黄金镜像虚拟机（即 Parent VM 或 Master VM）未出现在列表中，则勾选**显示所有父虚拟机（Show all parent VMs）**旁的复选框，然后单击虚拟机旁的 **…** 查看问题。

    ![](img_020.webp)

  - **即时克隆的显示器/分辨率** – 显示主镜像（快照）上配置的显示器数量。如果不正确，请删除快照，编辑主虚拟机的硬件设置，展开**显卡（video card）**，进行所需更改，然后拍摄另一个快照。

    ![](img_021.webp)

  - 向下滚动查看更多设置。

    ![](img_022.webp)

  - **虚拟机文件夹位置（VM Folder Location）** – Horizon 会在你选择的位置（例如数据中心）下创建一个文件夹。确保文件夹名称中不包含任何空格。
  - **数据存储（Datastores）** – 选择一个或多个用于放置虚拟桌面的数据存储。
  - 如果选择将副本放在不同的数据存储上，则会有另一个用于**副本磁盘数据存储（Replica disk datastores）**的浏览按钮。

    ![](img_023.webp)

  - 选择**网络（Networks）**时，可以使用父镜像中的网络，也可以取消勾选该复选框并选择其他网络。

    ![](img_024.webp)

15. 在 Horizon 2206 及更新版本中，在 **VM Compute Profile Settings** 部分，你可以更改分配给每个新虚拟桌面的 CPU、RAM 和每插槽核心数。

    ![](img_025.webp)

16. 完成后单击**下一步（Next）**。
17. 在*桌面池设置（Desktop Pool Settings）*页面中：
  1. 可以选择**类别文件夹（Category Folder）**，已发布的图标将放置在该文件夹中，并显示在客户端的开始菜单和/或桌面上。

     ![](img_026.webp)

    1. 将选择更改为**从文件夹列表中选择类别文件夹（Select a category folder from the folder list）**。
    2. 可以输入新类别，或选择现有类别。
    3. 然后单击**提交（Submit）**。

       ![](img_027.webp)

  2. 在*桌面池设置（Desktop Pool Settings）*页面中，Horizon Enterprise Edition 允许你选择**会话类型（Session Type）**，这意味着你可以选择从虚拟桌面发布应用程序。

     ![](img_028.webp)

  3. 将**断开连接后注销（Logoff after disconnect）**的选择更改为**之后（After）**，并指定断开连接计时器。

     ![](img_029.webp)

    - 你也可以使用组策略配置此项。GPO 会覆盖桌面池设置。如果尚未安装，请安装 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)。编辑应用于 Horizon Agent 的 GPO。在 **VMware View Agent Configuration** > **Agent Configuration** 中找到 **Disconnect Session Time Limit (VDI)** 设置。

      ![](img_030.webp)

    - Horizon 还为虚拟桌面提供了**空闲至断开连接时间（Idle Time Until Disconnect (VDI)）**。注意：RDSH 空闲计时器是使用 Microsoft RDSH GPO 设置配置的，而不是 Horizon GPO 设置。

      ![](img_031.webp)

  4. 你可以允许用户重新启动其计算机。

     ![](img_032.webp)

  5. 如果选择专用分配（Dedicated assignment）而不是浮动分配（Floating assignment），则有一个**注销后刷新 OS 磁盘（Refresh OS disk after logoff）**选项。强烈建议将其保留为**始终（Always）**。其他选项会导致增量磁盘不断增长，并在你之后推送新镜像时给用户带来意外的数据丢失。即时克隆浮动分配桌面池始终在注销时刷新。

     ![](img_033.webp)

  6. **回收虚拟机磁盘空间（Reclaim VM disk space）**也是专用分配桌面池的一个选项。浮动分配桌面池始终在注销时刷新，因此无需回收磁盘空间。

     ![](img_034.webp)

18. 单击**下一步（Next）**。
19. 在*远程显示设置（Remote Display Settings）*页面中：
  1. 在 **3D 渲染器（3D Renderer）**中，如果安装了 GPU，则有 NVIDIA GRID VGPU 选项。
  2. 有一个**允许会话协作（Allow Session Collaboration）**复选框，它会在远程桌面的系统托盘中添加一个 **VMware Horizon Collaboration** 图标，允许你邀请用户进行协作。详情请参阅 [Session Collaboration](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

     ![](img_035.webp)

20. 单击**下一步（Next）**。
21. 在*客户机自定义（Guest Customization）*页面中，
  1. 在 **AD 容器（AD container）**旁，单击**浏览（Browse）**，然后选择将放置虚拟桌面计算机对象的 OU。你可以向 **AD 容器（AD container）**字段中键入（粘贴）。
  
     ![](img_036.webp)

  2. 考虑勾选**允许重用已存在的计算机帐户（Allow reuse of pre-existing computer accounts）**旁的复选框。

     ![](img_037.webp)

22. 单击**下一步（Next）**。
23. 在*准备完成（Ready to Complete）*页面中，你可以现在为用户授权，也可以不勾选稍后再做。单击**提交（Submit）**。

    ![](img_038.webp)

如果选择现在添加授权：

1. 在*添加授权（Add Entitlements）*窗口中，单击**添加（Add）**。

   ![](img_039.webp)

2. 找到有权登录这些桌面的组，然后单击**确定（OK）**。

   ![](img_040.webp)

3. 然后单击**确定（OK）**。

   ![](img_041.webp)

要检查虚拟桌面的状态：

1. 转到**清单（Inventory）> 桌面（Desktops）**。
2. 你可能需要单击右上角的刷新图标才能看到新的桌面池。

   ![](img_042.webp)

3. 单击桌面池名称的链接。

   ![](img_043.webp)

4. 在**摘要（Summary）**页面中，如果向下滚动，**vCenter Server** 部分有一个**状态（State）**字段，可查看桌面池创建过程的进度。发布主镜像快照需要几分钟。快照复制到副本后，vSphere 会为 View Storage Accelerator 创建摘要文件，这还需要几分钟。
5. Horizon Console 有一个**待处理镜像（Pending Image）**进度条，它不会自动更新。要刷新它，请向上滚动并单击刷新图标。

   ![](img_044.webp)

   ![](img_045.webp)

6. 你可以在 vSphere Client 的**近期任务（Recent Tasks）**列表中观察进度。在高密度桌面池中，即时克隆是从 **cp-parent** 计算机**分叉（forked）**而来。在低密度桌面池中，即时克隆是从 **cp-replica** **克隆（cloned）**而来。

   ![](img_046.webp)

   ![](img_047.webp)

   ![](img_048.webp)

7. 最终，桌面池中名为**计算机（Machines）**和**计算机（即时克隆详细信息）（Machines (InstantClone Details)）**的选项卡将显示新计算机。

   ![](img_049.webp)

8. **iccleanup.cmd** 可以向你显示（列出）即时克隆的结构。对于较高密度的桌面池，层次结构的底部有一个 **cp-parent**。对于较低密度桌面池的智能置备，则没有 **cp-parent**。

   ![](img_050.webp)

如果你想自动化桌面池的创建，Aresh Sarkari 在 [Automating Desktop Pool creation using PowerCLI – VMware Horizon 7.x](https://askaresh.com/2018/01/17/automating-desktop-pool-creation-using-powercli-vmware-horizon-7-x/) 中解释了 `New-HVPool -spec 'C:\temp\DesktopPool\LinkedClone.json'` 以及 JSON 文件的内容。

<a id="entitle"></a>

## 为虚拟桌面授权

要使桌面池可由用户访问，必须为其授权。

1. 在 Horizon Console 中，转到**清单（Inventory）** > **桌面（Desktops）**。
2. 单击桌面池名称的链接。

   ![](img_051.webp)

3. 切换到**授权（Entitlements）**选项卡以查看现有授权。
4. 单击**添加授权（Add entitlements）**。

   ![](img_052.webp)

5. 在*添加授权（Add Entitlements）*窗口中，单击**添加（Add）**。

   ![](img_039.webp)

6. 找到有权登录这些桌面的组，然后单击**确定（OK）**。

   ![](img_040.webp)

7. 然后单击**确定（OK）**。

   ![](img_041.webp)

<a id="addmachine"></a>

## 向桌面池添加计算机

1. 在 Horizon Console 中，在左侧展开**清单（Inventory）**，然后单击**桌面（Desktops）**。
2. 在右侧，单击现有桌面池的链接。

   ![](img_053.webp)

3. 在顶部，单击**编辑（Edit）**。

   ![](img_054.webp)

4. 切换到**置备设置（Provisioning Settings）**选项卡，向下滚动，然后更改**最大计算机数量（Max number of machines）**。然后单击**确定（OK）**。

   ![](img_055.webp)

5. 使用**即时克隆**时，这不会花费很长时间。在高密度桌面池中，新计算机是从 **cp-parent** **分叉**而来。在低密度桌面池中，新计算机是从 **cp-replica** **克隆**而来。

   ![](img_056.webp)

   ![](img_057.webp)

6. 如果打开桌面池，名为**计算机（Machines）**和**计算机（即时克隆详细信息）（Machines (InstantClone Details)）**的选项卡会显示新计算机。

   ![](img_058.webp)

<a id="updatepool"></a>

## 更新桌面池

<a id="updatemaster"></a>

### 主镜像准备

1. 启动主/父虚拟桌面。

   ![](img_059.webp)

2. 完成更改后，关闭主虚拟桌面。

   ![](img_060.webp)

3. 右键单击虚拟机并拍摄快照。你必须创建新快照。

   ![](img_061.webp)

4. 你需要定期删除较旧的快照。右键单击主虚拟机，然后单击**管理快照（Manage Snapshots）**。

   ![](img_062.webp)

5. 删除一个或多个快照。

   ![](img_063.webp)

6. 在 Horizon Console 中，转到**清单（Inventory）> 桌面（Desktops）**。
7. 单击桌面池名称的链接。

   ![](img_064.webp)

8. 在**摘要（Summary）**选项卡上，单击**维护（Maintain）**，然后单击**计划（Schedule）**。

   ![](img_065.webp)

9. 在*镜像（Image）*页面中，选择新快照。注意快照的显示器/分辨率设置。单击**下一步（Next）**。

   ![](img_066.webp)

10. 在*计划（Scheduling）*页面中，决定何时应用此新镜像。如果选择**强制用户注销（Force users to log off）**，请注意你可以在**全局设置（Global Settings）**中自定义注销消息。单击**下一步（Next）**。

    ![](img_067.webp)

11. 在*准备完成（Ready to Complete）*页面中，单击**完成（Finish）**。

    ![](img_068.webp)

12. 桌面池的**摘要（Summary）**选项卡靠近底部处会指示镜像正在推送。

    ![](img_069.webp)

    ![](img_070.webp)

13. 可以单击名为**计算机（即时克隆详细信息）（Machines (InstantClone Details)）**的选项卡来检查推送任务的状态。注意**待处理镜像（Pending Image）**。

    ![](img_071.webp)

14. 快照会被复制到每个数据存储。

    ![](img_072.webp)

15. 快照会附加到一个副本，开机，然后关机。随后计算摘要。

    ![](img_073.webp)

16. 然后副本会附加到一个父级，并且父级开机。这一切都需要一些时间。但现有的即时克隆在副本准备完成之前仍可访问。
17. 副本准备完成后，每台计算机都会重启一次。
18. 最终，**待处理镜像（Pending Image）**字段将被清除，桌面将再次可用。

    ![](img_074.webp)

<a id="maintenance"></a>

### 主机维护 - 即时克隆

Horizon 2012 (8.1) 及更新版本有一个 **Disable ParentVMs** 选项，以便 vSphere Update Manager 可以将主机置于维护模式。这使用无父级的智能置备技术。在 Settings > Servers 中找到该选项，选择 vCenter 服务器，单击 More 菜单，然后选择 Disable ParentVMs。

![](img_075.webp)

![](img_076.webp)

运行即时克隆的 ESXi 主机可以在没有任何特殊说明的情况下置于维护模式。

![](img_077.webp)

Omnissa 文档中的 [Instant-Clone Maintenance Utilities](https://docs.omnissa.com/bundle/LinuxDesktops-and-Applications-in-HorizonV2303/page/Instant-CloneMaintenanceUtilities.html)：

- **IcCleanup.cmd** – 使用此实用程序取消保护并删除即时克隆创建的某些或全部内部虚拟机。这是清理即时克隆内部计算机最简单的方法。
- **IcUnprotect.cmd** – 使用此实用程序取消保护文件夹和虚拟机、删除虚拟机，以及检测主镜像或快照已被删除的虚拟机。
- **IcMaint.cmd** – 此命令从 ESXi 主机删除主镜像（即 vCenter Server 中的父虚拟机），以便主机可以进入维护模式。通常不需要此实用程序。另请参见 Omnissa 2144808 [Entering and exiting maintenance mode for an ESXi host that has Horizon instant clones](https://kb.omnissa.com/s/article/2144808)。

<a id="persistentfullclones"></a>

### 持久化完整克隆 - 自动化

Horizon 可以将模板计算机克隆为指定数量的完整克隆。完整克隆创建完成后，你需要一个软件部署工具（如 Microsoft SCCM）来管理这些完整克隆。

<a id="customizationspecification"></a>

#### 自定义规范

Horizon 使用自定义规范（Customization Specification）来定制从模板克隆的每台计算机：

1. 在 vSphere Client 中，打开**菜单（Menu）**并单击**策略和配置文件（Policies and Profiles）**。

   ![](img_078.webp)

2. 确保你有一个包含后续步骤中详细设置的自定义规范。你可以创建新的自定义规范。

   ![](img_079.webp)

3. 在**计算机名称（Computer name）**页面中，将其设置为**使用虚拟机名称（Use the virtual machine name）**。

   ![](img_080.webp)

4. 在 **Windows 许可证（Windows license）**页面中，你可以选择将其设置为**包含服务器许可证信息（Include server license information）**，但需将其更改为**按席位（Per seat）**。

   ![](img_081.webp)

5. 在**网络（Network）**页面中，确保网络设置为 DHCP。计算机创建完成后，你可以手动将其设置为静态，或配置 DHCP 保留。
 
   ![](img_082.webp)

6. 在**工作组或域（Workgroup or domain）**页面中，输入凭据以将新的完整克隆加入域。

   ![](img_083.webp)

<a id="goldimagetemplate"></a>

#### 黄金镜像模板

1. 在黄金镜像计算机上，在 **sysdm.cpl** > **高级（Advanced）** > **用户配置文件（User Profiles）** > **设置（Settings）**中，确保除管理员配置文件和 Default Profile 之外没有其他本地配置文件。删除所有其他配置文件。如果模板上有多个配置文件，Sysprep 经常会失败。

   ![](img_084.webp)

2. 如果黄金镜像上安装了 SCCM 客户端，请参阅 [Prepare the client computer for imaging](https://docs.microsoft.com/en-us/mem/configmgr/core/clients/deploy/deploy-clients-to-windows-computers#prepare-the-client-computer-for-imaging)。
3. 关闭黄金镜像。
4. 右键单击黄金镜像，展开**模板（Template）**，然后单击**转换为模板（Convert to Template）**。

   ![](img_085.webp)

5. 在创建桌面池之前，请测试从模板部署新计算机，以确保 SysPrep 成功。
  1. 右键单击模板，然后单击**从此模板新建虚拟机（New VM from This Template）**。

     ![](img_086.webp)

  2. 在**选择克隆选项（Select clone options）**页面中，勾选**自定义操作系统（Customize the operating system）**和**创建后打开虚拟机电源（Power on virtual machine after creation）**旁的复选框。

     ![](img_087.webp)

  3. 在**自定义客户机操作系统（Customize guest OS）**页面中，选择你之前创建的自定义规范。

     ![](img_088.webp)

  4. 如果克隆失败，请参阅 Broadcom 2001932 [Locations of sysprep log files](https://knowledge.broadcom.com/external/article?legacyId=2001932)。应用商店应用（即 UWP 应用）是导致 SysPrep 失败的常见原因。你可以将模板转换回虚拟机，开机，解决问题，关机，然后再次将其转换为模板。

<a id="automatedfullclonepool"></a>

#### 自动化完整克隆桌面池

1. 在 **Horizon Console** 中，在左侧菜单中展开**清单（Inventory）**，然后单击**桌面（Desktops）**。
2. 在右侧，单击**添加（Add）**。

   ![](img_089.webp)

3. 在**类型（Type）**页面中，选择**自动桌面池（Automated Desktop Pool）**，然后单击**下一步（Next）**。

   ![](img_090.webp)

4. 在 **vCenter Server** 页面中，选择**完整虚拟机（Full Virtual Machines）**。选择你的 vCenter Server，然后单击**下一步（Next）**。

   ![](img_091.webp)

5. 在**用户分配（User Assignment）**页面中，通常需要选择**专用分配（Dedicated assignment）**。
6. **自动分配（Automatic Assignment）**是一个可选功能，可避免你必须手动将用户分配到每个完整克隆桌面。但手动分配可以让你更好地控制容量规划。单击**下一步（Next）**。

   ![](img_092.webp)

7. 在**存储优化（Storage Optimization）**页面中，单击**下一步（Next）**。

   ![](img_093.webp)

8. 在**桌面池标识（Desktop Pool Identification）**页面中，为桌面池指定一个 **ID**（不含空格）和一个向用户显示的**显示名称（Display Name）**。Horizon 会创建一个与 **ID** 同名的 vCenter 虚拟机文件夹。单击**下一步（Next）**。

   ![](img_094.webp)

9. 在**置备设置（Provisioning Settings）**页面中，指定**命名模式（Naming Pattern）**。你可以将鼠标悬停在信息图标上查看语法。然后向下滚动。

   ![](img_095.webp)

10. 向下滚动后，指定要创建的计算机数量。如果指定**预先创建所有计算机（All Machines Up-Front）**，则 Horizon 将创建**最大计算机数量（Maximum Machines）**。如果指定**备用（已开机）计算机（Spare (Powered On) Machines）**，则 Horizon 将尝试保留此指定数量的未分配计算机。单击**下一步（Next）**。

    ![](img_096.webp)

11. 在 **vCenter 设置（vCenter Settings）**页面中，单击**模板（Template）**旁的**浏览（Browse）**，然后选择你之前创建的模板。
12. 单击其他字段旁的**浏览（Browse）**，并指定你希望新计算机的创建位置。确保**虚拟机文件夹位置（VM Folder Location）**中不包含任何空格。单击**下一步（Next）**。

    ![](img_097.webp)

13. 在**桌面池设置（Desktop Pool Settings）**页面中，这些设置与即时克隆相同，但**远程计算机电源策略（Remote Machine Power Policy）**可能不同。向下滚动。

    ![](img_098.webp)

14. 向下滚动后，注意**显示已分配的计算机名称（Show Assigned Machine Name）**选项（用于替代桌面池名称）。将鼠标悬停在信息图标上。完成后单击**下一步（Next）**。

    ![](img_099.webp)

15. 在**远程显示设置（Remote Display Settings）**页面中，指定视频设置，然后单击**下一步（Next）**。Horizon 2106 (8.3) 及更新版本允许你选择 5K 和 8K 显示器（仅限 Blast）。

    ![](img_100.webp)

16. 在**高级存储选项（Advanced Storage Options）**页面中，请注意 **View Storage Accelerator** 只是读缓存（没有写缓存）。如果你的存储能够处理读取，那么启用此功能可能没有必要。单击**下一步（Next）**。

    ![](img_101.webp)

17. 在**客户机自定义（Guest Customization）**页面中，选择你之前创建的**自定义规范（Customization Specification）**。考虑勾选**允许重用现有计算机帐户（Allow Reuse of Existing Computer Accounts）**旁的复选框。
18. Horizon 2212 (8.8) 及更新版本允许你为新计算机指定 OU。否则，除非你在所需 OU 中预先创建计算机帐户，否则它们将创建在 **Computers** 容器中。单击**下一步（Next）**。

    ![](img_102.webp)

    ![](img_103.webp)

19. 在**准备完成（Ready to Complete）**页面中，你可以选择**添加桌面池后为用户授权（Entitle users After Adding Pool）**。单击**提交（Submit）**。注意：用户必须既有权访问桌面池，又被分配到某台单独的计算机。

    ![](img_104.webp)

<a id="fullclonemachineadmin"></a>

#### 计算机管理

1. **克隆进度** – 使用 vSphere Client 的**近期任务（Recent Tasks）**观察克隆进度。克隆完成需要时间，此外 SysPrep 完成也需要时间。

   ![](img_105.webp)

2. 如果单击桌面池名称链接，然后切换到**计算机（Machines）**选项卡，最终应该会看到新计算机。

   ![](img_106.webp)

3. **将用户分配到计算机** – 你可以选择一台计算机，单击**更多命令（More Commands）**的下拉菜单，然后单击**分配用户（Assign User）**。

   ![](img_107.webp)

4. **计算机别名** – 默认情况下，桌面池的**显示名称（Display name）**会显示给每个用户。你也可以将其更改为单独的计算机名称，或管理员指定的计算机别名。
  1. 转到桌面池的**摘要（Summary）**选项卡并单击**编辑（Edit）**。
  2. 切换到名为**桌面池设置（Desktop Pool Settings）**的选项卡。

     ![](img_108.webp)

  3. 向下滚动，找到**显示已分配的计算机名称（Show Assigned Machine Name）**和**显示计算机别名名称（Show Machine Alias Name）**复选框。如果选择别名名称，则**计算机（Machines）**页面上会出现一个额外的命令。

     ![](img_109.webp)

  4. 编辑桌面池并启用**显示计算机别名名称（Show Machine Alias Name）**后，在**计算机（Machines）**选项卡上选择一台计算机，然后单击**更新计算机别名（Update Machine Aliases）**的下拉菜单。别名会显示给用户，而不是桌面池的显示名称或实际的计算机名称。

     ![](img_110.webp)

5. **添加计算机** – 要从同一模板创建更多完整克隆计算机：
  1. 单击桌面池的名称（链接）。
  2. 在**摘要（Summary）**选项卡上，单击**编辑（Edit）**。

     ![](img_111.webp)

  3. 在**置备设置（Provisioning Settings）**选项卡上，向下滚动并输入更大的**最大计算机数量（Maximum Machines）**。

     ![](img_112.webp)

     ![](img_113.webp)

6. **更新模板** – 如果你计划在未来几个月内创建更多完整克隆计算机，则应该通过将模板转换为虚拟机、更新虚拟机、然后将其转换回模板来更新模板。注意，更新后的模板仅适用于新的完整克隆，对现有完整克隆没有影响。要更新现有完整克隆，请使用软件部署工具（如 Microsoft SCCM）。

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)

