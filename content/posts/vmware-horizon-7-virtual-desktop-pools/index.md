---
title: "VMware Horizon 7 – 虚拟桌面池"
date: 2016-03-26T08:24:51
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "桌面池", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 6
aliases:
---
本文详细介绍虚拟桌面的 Horizon 池配置。RDS 场和池在另一篇文章 [https://www.carlstalhood.com/vmware-horizon-7-rds-farmspools/](https://www.carlstalhood.com/vmware-horizon-7-rds-farmspools/) 中详述。

本文适用于所有 VMware Horizon 7 版本，包括 7.13 (ESB) 和 7.10.3 (ESB)。

- 变更日志
- 非持久性 – Instant Clone 与 Composer 对比
- 基础设施准备
- 浮动（非持久性）桌面池
  - 主映像准备
  - 浮动池 – Horizon Console
  - 浮动池 – Horizon Administrator
- 为用户授权虚拟桌面
  - 池授权 – Horizon Console
  - 池授权 – Horizon Administrator
- 向池添加机器
  - 添加机器 – Horizon Console
  - 添加机器 – Horizon Administrator
- 更新池
  - 主映像准备
  - 更新池 – Horizon Console
  - 更新池 – Horizon Administrator
- 主机维护 – Instant Clone

<a id="changelog"></a>

### 变更日志

- 2019 Jul 6 – 更新了 **Horizon Console** 中针对 Horizon 7.9 的说明
- 2019 Jan 23 – 基础设施准备 – 在 VMware Docs 添加了 [Upgrade Instant-Clone Desktop Pools](https://docs.vmware.com/en/VMware-Horizon-7/7.9/horizon-upgrades/GUID-1A13F6F4-F9B6-4B3E-97AA-B2077E76EC4E.html) 链接 – 如果使用 vCenter 6.7，必须将主机升级到 ESXi 6.7。
- 2018 June 7 – 添加了创建 Instant Clone 池的 Horizon Console 说明。
  - 池设置中的 Category Folder 添加了 Horizon 7.5 的 **Desktop shortcut** 选项。仅在 Horizon Admin 中可用（Horizon Console 不支持）。
- 2018 Mar 7 – 在创建池部分，添加了 Adam Gleeson 关于 [VMware Horizon Virtual Desktop Session Collaboration](https://www.definetomorrow.co.uk/blog/2018/3/6/vmware-horizon-virtual-desktop-session-collaboration) 局限性的链接
- 2018 Jan 28 – 在创建池部分，添加了 Aresh Sarkari 的链接 [Automating Desktop Pool creation using PowerCLI – VMware Horizon 7.x](https://askaresh.com/2018/01/17/automating-desktop-pool-creation-using-powercli-vmware-horizon-7-x/)
- 2018 Jan 7 – 在创建池部分，添加了池设置中的 **Session Collaboration** 复选框。

<a id="nonpersistent"></a>

## 非持久性 – Instant Clone 与 Composer 对比

一般来说，尽可能使用 Instant Clone。以下是 Instant Clone 相比 Composer 的一些**优势**：

- 无需 Composer 服务器。
- 置备和重组（recompose）更快，且这些操作期间的 IOPS 更低。
- 如果使用多个数据存储，会自动重新平衡。
  - 使用 Composer 时，重新平衡需要手动操作。
- Instant Clone 不需要 Composer 的 Disposable Disks（一次性磁盘）和磁盘空间回收等功能。

Instant Clone 的**要求**：

- Horizon Enterprise 许可证
  - Horizon 7.13 的所有版本都包含 Instant Clone 许可。由于 Horizon 8 已移除 Composer，请开始[迁移](https://techzone.vmware.com/resource/modernizing-vdi-new-horizon)到 Instant Clone。
- ESXi 6 Update 1 或更高版本
- 虚拟机硬件版本 11 或更高
- 必须启用 View Storage Accelerator

Instant Clone 的**注意事项**：

- Horizon 7.9 及更高版本支持延迟桌面刷新（不推荐），就像 Composer 那样。
- Horizon 7.3 及更高版本支持专用桌面池（dedicated desktop pools）。
- Horizon 7.1 及更高版本支持 RDS 池的 Linked Clone。
- 主 VM 快照会复制到每个包含 Instant Clone 的 LUN。Composer 也是如此。
- Instant Clone 池会为每个数据存储的每台 ESXi 主机创建“父”（Parent）虚拟机。这些“父”虚拟机会开机并消耗 CPU/内存/磁盘资源。如果有六台主机和三个包含 Instant Clone 的数据存储，那么 Horizon 会创建 18 台父虚拟机。
  - 对于低密度池，Horizon 7.13 支持 Smart Provisioning，当每台主机上单池 VM 少于 12 台时，无需“父”虚拟机。请参阅 [Smart Provisioning YouTube 视频](https://www.youtube.com/watch?v=6S2AMIzWOqY)了解概览。
  - 在 Horizon 7.13 之前，无论 Instant Clone 池的大小如何，Instant Clone 池总会创建父虚拟机。
  - Composer 不需要父虚拟机。
- Instant Clone 不支持持久磁盘（Persistent disks）
  - 替代方案是 VMware App Volumes Writable Volumes
- Instant Clone 不支持 Persona。
- 请参阅 VMware Docs 中的 [Instant-Clone Desktop Pools](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-virtual-desktops/GUID-D7C0150E-18CE-4012-944D-4E9AF5B28347.html)。
- 另请参阅 VMware 技术白皮书 [VMware Horizon 7 Instant-Clone Desktops and RDSH Servers](https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/techpaper/vmware-horizon-view-instant-clone-technology.pdf)

<a id="prep"></a>

## 基础设施准备

- 每个桌面池指向一个 **vSphere 集群**。
  - 关于最大集群大小和每个集群的最大虚拟机数量，请参阅 2150348 [VMware Horizon 7 sizing limits and recommendations](https://kb.vmware.com/s/article/2150348)。
- 确保 **vSwitch** 有足够的端口供新虚拟桌面使用。
  - Instant Clone 需要使用静态端口绑定（static port binding）和弹性端口分配（elastic port allocation）。不要将端口绑定更改为临时（ephemeral）。
- 确保 **VLAN** 有足够的 **DHCP** 地址供桌面池使用。
  - 同时缩短 DHCP 租约时间。
  - DHCP 应当具备高可用性（例如 Windows DHCP Failover）
  - 启用 **DNS** Scavenging（清理）。
  - 请参阅 2005210 [Unable to connect to linked clone pools after recomposing when using secure only dynamic updates with DNS](https://kb.vmware.com/s/article/2005210)，更改 DNS Zone 上的权限，以便虚拟桌面在 Push Image 后能够更新其 DNS 记录。💡
- 需要 **KMS Licensing** – 不支持 MAK 许可
- 虚拟桌面池将使用主虚拟桌面上指定的相同**硬件规格**（例如 vCPU、内存大小、网络标签、GPU）。请相应调整。
- **主映像**应位于将要创建链接克隆虚拟桌面的同一 vSphere 集群中。
- 如果使用 Instant Clone：
  - **ESXi 必须为版本 6 update 1** 或更高
  - 主 VM 必须为**硬件版本 11** 或更高
  - 在 Horizon Administrator 中，添加 [Instant Clone Domain Accounts](https://www.carlstalhood.com/vmware-horizon-7-configuration/#instantclonedomainadmin)
  - 在 Horizon Administrator 中，在 vCenter 连接上启用 [View Storage Accelerator](https://www.carlstalhood.com/vmware-horizon-7-configuration/#vcenter)。
  - 如果将 vCenter 升级到 6.7，则必须同时将 ESXi 主机升级到 6.7。之后，对主映像拍摄新快照并执行推送操作。请参阅 VMware Docs 中的 [Upgrade Instant-Clone Desktop Pools](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-upgrades/GUID-1A13F6F4-F9B6-4B3E-97AA-B2077E76EC4E.html)。

#### 磁盘空间

- 一个或多个 **LUN**（数据存储）用于存储虚拟桌面。
  - 关于每个数据存储的最大虚拟机数量，请参阅 2150348 [VMware Horizon 7 sizing limits and recommendations](https://kb.vmware.com/s/article/2150348)。
- 默认情况下，**Replica** 会复制到每个包含虚拟桌面的 LUN。
  - 可以将 Replica 和链接克隆放置在不同的 LUN 上。如果使用专用的 Replica LUN，那么无论用于存储虚拟桌面的 LUN 有多少个，Replica 都只有一份副本。
  - 注意：NFS VAAI 要求将 Replica 复制到每个虚拟桌面 LUN。
- **.vswp 文件** – 规划磁盘空间时需考虑内存交换和显存开销。如果主虚拟桌面配置了 4 GB 内存且没有保留任何内存，那么每个链接克隆都会有一个 4 GB 的 .vswp 文件。
  - 要减小 .vswp 文件的大小，请编辑每个虚拟桌面并保留其内存。保留的内存会从 .vswp 文件大小中扣除。
- **链接克隆增量磁盘（Delta disks）** – 增量磁盘在虚拟桌面每次启动时都很小，并会一直增长，直到虚拟桌面被刷新。为保持增量磁盘较小，请在用户注销后立即刷新虚拟桌面。否则，增量磁盘可能会增长到与 C: 盘同样的大小。
- 如果使用 Composer：
  - **持久磁盘（Persistent disks）**可用于存储用户配置文件（但不能存储用户安装的应用程序）。要启用持久磁盘，池必须为 Dedicated Assignment（专用分配）。可以将持久磁盘放在与链接克隆 LUN 分开的 LUN 上。如何备份持久磁盘？更好的选择是使用 VMware User Environment Manager 而不是持久磁盘。
  - **一次性磁盘（Disposable disks）**。在 Dedicated Assignment 池中，你可以选择创建 Disposable Disks。这些磁盘始终与虚拟桌面存储在一起（无法选择专用的 disposable disk LUN）。如果你计划频繁刷新桌面，则使用 Disposable disks 没有意义。

<a id="floatingpool"></a>

## 浮动（非持久性）自动链接克隆桌面池

<a id="floatingmasterimagepreparation"></a>

### 主映像准备

在虚拟桌面将要链接到的主映像上执行以下操作：

1. **显存（Video Memory）** – 如果使用 Instant Clone，请关闭主映像，在 vSphere client 中**编辑设置**（硬件），展开 **Video card**，并设置显存。显存越多意味着支持的客户端显示器越多。客户端显示器的最大数量和最大分辨率取决于 ESXi 版本、Horizon 版本和 Windows 版本，最新版本支持最多的客户端显示器。例如，Horizon 7.9 在 Windows 10 1803 及更高版本中支持六台显示器。

   ![](img_001.webp)

2. **DHCP** – 确保主 VM 配置为使用 DHCP。

   ![](img_002.webp)

3. **加入域** – 将主 VM 加入域。
4. **计算机组策略** – 确保主 VM 与链接克隆位于同一 OU，以便主 VM 获得计算机级别的 GPO 设置。将 VM 移到正确的 OU 后，在主 VM 上运行 **gpupdate**。新的 Instant Clone 不会立即刷新组策略，因此组策略设置必须已经在主 VM 上应用。请参阅 VMware 2150495 [Computer-based Global Policy Objects (GPOs) that require a reboot to take effect are not applied on instant clones](https://kb.vmware.com/s/article/2150495)。

   ![](img_003.webp)

5. 需要 **KMS Licensing**。
6. **Provisioning Agent** – 安装 **Horizon Agent** 时，选择你打算使用的映像组件。可以安装 **Instant Clone** 或 **Composer**，但不能两者都安装。
   - Horizon 7.13 的所有版本都包含 Instant Clone 许可。由于 Horizon 8 已移除 Composer，请开始[迁移](https://techzone.vmware.com/resource/modernizing-vdi-new-horizon)到 Instant Clone。
7. 如果使用 Instant Clone，必须禁用 **Persona**。

   ![](img_004.webp)

8. **快照** – 关闭主映像并拍摄新快照。

   ![](img_005.webp)

<a id="floatingpoolhorizonconsole"></a>

### 浮动池 – Horizon Console

在 Horizon 7.5 及更高版本中，可以使用新的 Horizon Console（https://ConnectionServerFQDN/newadmin）创建 Instant Clone 池。

在 Horizon 7.8 及更高版本中，可以使用新的 Horizon Console（https://ConnectionServerFQDN/newadmin）创建 Composer 池，包括 Persistent Disks。

如果更愿意使用 Horizon Administrator，请跳到浮动池 – Horizon Administrator 部分。

1. 登录 Horizon Console（https://ConnectionServerFQDN/newadmin）
2. 在左侧 **Inventory** 下，单击 **Desktops**。

   ![](img_006.webp)

3. 在 Horizon Console 7.10 及更高版本中，在右侧，如果选择现有池，可以单击 **Duplicate** 将设置复制到新池。

   ![](img_007.webp)

4. 在右侧，单击 **Add**。

   ![](img_008.webp)

5. 在 *Type* 页面中，选择 **Automated desktop pool**。

   ![](img_009.webp)

6. 在 *vCenter Server* 页面中，选择 **Instant Clone**，选择一个 vCenter 服务器，然后单击 **Next**。

   ![](img_010.webp)

7. 在 *User Assignment* 页面中，选择 **Floating**，然后单击 **Next**。

   ![](img_011.webp)

8. 在 *Storage Optimization* 页面中，如果要使用存储分层，请勾选 **Select separate datastores for replica and OS disk** 复选框。单击 **Next**。

   ![](img_012.webp)

9. 在 **Desktop Pool Identification** 页面中，执行以下操作：
  1. 为池指定一个唯一 ID，该 ID 不会向用户显示。Horizon 会创建一个与 **Pool ID** 同名的 vCenter **VM folder**。
  2. 输入 **Display name**，该名称会显示给用户。
  3. 如果你打算使用 Identity Manager，则将 **Access group** 保留为 **/**。否则，如果你打算委派此池的管理，请选择已分配给委派管理员的 Access group。
10. 单击 **Next**。

    ![](img_013.webp)

11. 在 *Provisioning Settings* 页面中，执行以下操作：
  1. 在 **Virtual Machine Naming** 中，输入 **Naming Pattern**。可以使用 **{n:fixed=3}** 指定递增数字在机器名称中的位置。确保命名模式不与任何现有机器冲突。
  2. 在 **Desktop Pool Sizing** 中，输入要创建的最大桌面数量。确保 DHCP 作用域有足够的地址供此处指定的最大桌面数量使用。
  3. 选择 **Provision all machines up-front** 以立即创建所有机器。
  4. 或选择 **Provision machines on demand**，这会告知 Horizon 在用户连接时创建机器（最多到最大数量）。
  5. 如果你没有预先创建所有机器，则指定 **Number of spare (powered on) machines**。随着用户连接，Horizon 会创建更多机器，以尽量保持此数量的备用机器处于运行状态并等待新连接。
12. 单击 **Next**。

    ![](img_014.webp)

13. 在 *vCenter Settings* 页面中，其中大部分选项不言自明。在每个选项旁单击 **Browse** 并进行选择。

    ![](img_015.webp)

14. 如果 Parent VM（即 Master VM）未出现在列表中，则勾选 **Show all parent VMs** 旁的复选框，然后单击 VM 旁的 **…** 查看问题。

    ![](img_016.webp)

15. **Instant Clones 显示器/分辨率** – 如果使用 Instant Clone，将显示在主映像（快照）上配置的显示器数量。如果不正确，请删除快照，编辑主 VM 的 Hardware Settings，展开 **video card**，进行所需更改，然后拍摄新快照。

    ![](img_017.webp)

16. 向下滚动查看更多设置。

    ![](img_018.webp)

17. **Datastores** – 选择一个或多个用于放置虚拟桌面的数据存储。
  - 如果你选择将 Replica 放在不同的数据存储上，则还会有另一个用于 **Replica disk datastores** 的 Browse 按钮。

    ![](img_019.webp)

18. 选择 **Networks** 时，可以使用父映像中的网络，也可以取消勾选并选择其他网络。

    ![](img_020.webp)

19. 完成后单击 **Next**。

    ![](img_021.webp)

20. 在 *Desktop Pool Settings* 页面中：
  1. 可以选择 **Category Folder**，发布的图标将放置在客户端的开始菜单和/或桌面上。这适用于 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 中的 [Create Shortcuts for a Desktop Pool](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

     ![](img_022.webp)

    1. 将选项改为 **Select a category folder from the folder list**。
    2. 可以输入新类别，或选择现有类别。
    3. 较新版本的 Horizon 提供将图标放在桌面或开始菜单上的选项。
    4. 然后单击 **Submit**。

       ![](img_023.webp)

  2. 在 *Desktop Pool Settings* 页面中，Horizon 7.9 及更高版本允许选择 **Session Type**，这意味着你可以选择从虚拟桌面发布应用程序。

     ![](img_024.webp)

  3. 将 **Automatically logoff after disconnect** 的选项更改为 **After**，并指定断开连接计时器。

     ![](img_025.webp)

    - 注意：在 Horizon 7.10 或更高版本中，也可以使用组策略配置此项。GPO 会覆盖池设置。如果尚未安装，请安装 [Horizon 7.10 GPO Templates](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)。编辑应用于 Horizon Agents 的 GPO。在 **VMware View Agent Configuration** > **Agent Configuration** 中找到 **Disconnect Session Time Limit (VDI)** 设置。

      ![](img_026.webp)

    - Horizon 7.10 还为虚拟桌面提供了 **Idle Time Until Disconnect (VDI)**。RDSH 空闲计时器使用 Microsoft RDSH GPO 设置配置，而不是 Horizon GPO 设置。

      ![](img_027.webp)

  4. 可以允许用户重启其机器。

     ![](img_028.webp)

  5. 如果选择 Dedicated assignment 而不是 Floating assignment，则有一个 **Refresh OS disk after logoff** 选项。强烈建议将其保留为 **Always**。其他选项会导致增量磁盘增长，并在你之后推送新映像时给用户带来数据丢失的意外。Instant Clone 浮动分配池始终在注销时刷新。

     ![](img_029.webp)

  6. **Reclaim VM disk space** 也是 Dedicated assignment 池的选项。Floating assignment 池始终在注销时刷新，因此无需回收磁盘空间。

     ![](img_030.webp)

21. 单击 **Next**。
22. 在 *Remote Display Settings* 页面中：
  1. 在 **3D Renderer** 中，如果安装了 GPU，则有 NVIDIA GRID VGPU 选项。
  2. 勾选 **HTML Access** 旁的复选框。

     ![](img_031.webp)

  3. 有一个 **Allow Session Collaboration** 复选框，它会在远程桌面的系统托盘中添加一个 **VMware Horizon Collaboration** 图标，让你可以邀请用户进行协作。详情请参阅 [Session Collaboration](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。
23. 单击 **Next**。
24. 在 *Guest Customization* 页面中，
  1. 在 **AD container** 旁单击 **Browse**，选择将放置虚拟桌面计算机对象的 OU。也可以在 **AD container** 字段中输入（粘贴）。

     ![](img_032.webp)

  2. 考虑勾选 **Allow reuse of pre-existing computer accounts** 旁的复选框。

     ![](img_033.webp)

25. 单击 **Next**。
26. 在 *Ready to Complete* 页面中，你可以立即为用户授权，也可以保持未勾选稍后再操作。单击 **Submit**。

    ![](img_034.webp)

如果你选择立即添加授权：

1. 在 *Add Entitlements* 窗口中，单击 **Add**。

   ![](img_035.webp)

2. 找到将有权登录这些桌面的组，然后单击 **OK**。

   ![](img_036.webp)

3. 然后单击 **OK**。

   ![](img_037.webp)

要检查虚拟桌面的状态：

1. 转到 **Inventory > Desktops**。
2. 你可能需要单击右上角的刷新图标才能看到新池。

   ![](img_038.webp)

3. 单击池名称的链接。

   ![](img_039.webp)

4. 在 **Summary** 页面中，如果向下滚动，**vCenter Server** 部分有一个 **State** 字段，你可以在其中查看池创建过程的状况。发布主映像快照需要几分钟时间。将快照复制到 Replica 后，vSphere 会为 View Storage Accelerator 创建摘要文件，这又需要几分钟。
5. Horizon Console 7.11 及更高版本有一个 **Pending Image** 进度条，它不会自动更新。要刷新它，请向上滚动并单击刷新图标。

   ![](img_040.webp)

   ![](img_041.webp)

6. 你可以在 vSphere Client 的 **Recent Tasks** 列表中查看进度。

   ![](img_042.webp)

   ![](img_043.webp)

   ![](img_044.webp)

7. 最终，池的 **Machines** 和 **Machines (InstantClone Details)** 选项卡会显示新机器。

   ![](img_045.webp)

如果你想自动化创建池，Aresh Sarkari 在 [Automating Desktop Pool creation using PowerCLI – VMware Horizon 7.x](https://askaresh.com/2018/01/17/automating-desktop-pool-creation-using-powercli-vmware-horizon-7-x/) 中解释了 `New-HVPool -spec 'C:\temp\DesktopPool\LinkedClone.json'` 以及 JSON 文件的内容。

<a id="floatingpoolhorizonadministrator"></a>

### 浮动池 – Horizon Administrator

1. 在 View Administrator 中，展开左侧的 **Catalog**，然后单击 **Desktop Pools**。

   ![](img_046.webp)

2. 在右侧，可以克隆现有池。此操作会将现有池的许多设置复制到新池中。

   ![](img_047.webp)

3. 或者直接单击 **Add**。

   ![](img_048.webp)

4. 在 *Type* 页面中，选择 **Automated Desktop Pool**，然后单击 **Next**。

   ![](img_049.webp)

5. 在 *User Assignment* 页面中，选择 **Floating**，然后单击 **Next**。

   ![](img_050.webp)

6. 在 *vCenter Server* 页面中，选择 **Instant clones** 或 **View Composer linked clones**。
   - Horizon 7.13 的所有版本都包含 Instant Clone 许可。由于 Horizon 8 已移除 Composer，请开始[迁移](https://techzone.vmware.com/resource/modernizing-vdi-new-horizon)到 Instant Clone。
7. 选择 vCenter 服务器，然后单击 **Next**。

   ![](img_051.webp)

   ![](img_052.webp)

8. **Pool name** – 在 *Desktop Pool Identification* 页面中，输入池的名称。Horizon 会创建一个与 **Pool ID** 同名的 vCenter **VM folder**。
9. **Display name** 是 Horizon Client 中显示的图标名称。
10. **Access Group** – 将池分配到 Access group 以限制委派管理。注意：如果你打算与 VMware Identity Manager（即 Workspace ONE）集成，请确保选择根 (/) Access group。其他 Access Group 将无法工作。单击 **Next**。

    ![](img_053.webp)

11. 在 *Pool Settings* 页面中，执行以下操作：
  1. Horizon 7.3 允许选择 **Category Folder**，发布的图标将放置在客户端的开始菜单中。这适用于 Horizon Client 4.6 及更高版本。请参阅 VMware Docs 中的 [Create Shortcuts for a Desktop Pool](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-virtual-desktops/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

     ![](img_054.webp)

  2. Horizon 7.5 增加了将快捷方式放在端点**桌面**上的选项。

     ![](img_055.webp)

  3. 将 **Automatically logoff after disconnect** 的选项更改为 **After**，并指定断开连接计时器。

     ![](img_056.webp)

  4. 如果使用 View Composer，将 **Delete or refresh desktop on logoff** 的选项更改为 **Refresh Immediately**。Instant Clones 始终在注销后刷新。

     ![](img_057.webp)

  5. Horizon 7.1 及更高版本允许用户正常重启机器，而不是重置。

     ![](img_058.webp)

  6. 向下滚动。
  7. 在 **Remote Display Protocol** 部分中，选择 **Default display protocol**。Horizon 7 中的新选项是 **VMware Blast**。
  8. 在 Horizon 7.3.1 及更高版本中，如果将 **Default display protocol** 设置为 **PCoIP**，则除非将 **Allow users to choose protocol** 设置为 **Yes**，否则 HTML5 Blast 将无法工作。请参阅 VMware Communities [Upgraded from 7.0.1 to 7.3.1, getting “You cannot access your applications or desktops”… error](https://communities.vmware.com/thread/573558)。

     ![](img_059.webp)

  9. Composer 和 Instant Clone 在 **3D Renderer** 方面有不同的选项。Horizon 7.1 在创建 Instant Clones 时增加了 NVIDIA GRID VGPU 选项。

     ![](img_060.webp)

     ![](img_061.webp)

    - **Monitors/Resolution** – 如果使用 Composer，增加显示器数量和分辨率。这会导致为 VM 分配更多显存。如果使用 Instant Clone，这些设置是在 vSphere Client 中的 Master VM 设置上配置的。
  10. 勾选 **HTML Access** 旁的复选框。

      ![](img_062.webp)

  11. Horizon 7.4 增加了 **Allow Session Collaboration** 复选框，它会在远程桌面的系统托盘中添加一个 **VMware Horizon Collaboration** 图标，让你可以邀请用户进行协作。详情请参阅 [Session Collaboration](https://www.carlstalhood.com/horizon-clients/#sessioncollaboration)。

      ![](img_063.webp)

  12. 单击 **Next**。
12. 在 *Provisioning Settings* 页面中，输入命名模式。可以使用 **{n:fixed=3}** 指定递增数字的位置。确保命名模式不与任何现有机器冲突。注意：**Instant Clones** 不支持手动指定机器名称。
13. 输入要创建的最大桌面数量。可以现在创建所有桌面，也可以等用户连接时再创建。当用户连接到其中一台桌面时，Horizon 会立即创建另一台桌面（最多到最大数量）并将其开机。
  1. 在 Horizon 6.2 及更高版本中，每个池的最大桌面数量为 2,000。确保 DHCP 作用域有足够的地址供此处指定的最大桌面数量使用。
14. 输入你希望开机备用的空闲（未分配、未使用）桌面数量。Horizon 会保持此数量，直到达到最大桌面数量。
15. 单击 **Next**。

    ![](img_064.webp)

    ![](img_065.webp)

16. 如果使用 Horizon **Composer**，在 *Disposable File Redirection* 页面中，选择 **Do not redirect disposable files**，然后单击 **Next**。由于我们在注销时刷新桌面，因此不需要单独的 disposable disk。

    ![](img_066.webp)

17. 在 *Storage Optimization* 页面中，如果要使用存储分层，请勾选 **Select separate datastores for replica and OS disk** 复选框。单击 **Next**。

    ![](img_067.webp)

18. 在 *vCenter Settings* 页面中，其中大部分选项不言自明。在每个选项旁单击 **Browse** 并进行选择。
19. Horizon 7.1 增加了为 **Instant Clones** 选择多个 Networks 的功能。

    ![](img_068.webp)

20. 如果 Parent VM 未出现在列表中，则勾选 **Show all parent VMs** 旁的复选框，然后单击 VM 旁的 **…** 查看问题。

    ![](img_069.webp)

21. **Instant Clones 显示器/分辨率** – 如果使用 Instant Clone，将显示在主映像（快照）上配置的显示器数量。如果不正确，请删除快照，编辑主 VM 的 Hardware Settings，展开 **video card**，进行所需更改，然后拍摄新快照。

    ![](img_070.webp)

22. **Datastores** – 选择一个或多个用于放置虚拟桌面的数据存储。
23. 如果使用 **Composer** – 选择你的 **Storage Overcommit** 首选项。由于你在每次注销时刷新桌面，它们应该保持较小，因此 **Unbounded** 可能可以接受。VMware 建议每个启用 VAAI 的 LUN 不超过 140 台虚拟桌面。如果 LUN 未启用 VAAI，最大为 64 台。如果使用 Instant Clone，**Unbounded** 是唯一选项。完成后单击 **OK**。

    ![](img_071.webp)

    ![](img_072.webp)

24. 对于 **Select Replica Disk Datastores**，为副本选择一个数据存储，然后单击 **OK**。

    ![](img_073.webp)

25. 然后单击 **Next**。
26. 如果使用 **Instant Clone**，View Storage Accelerator 和 Transparent Page Sharing 默认启用且无法禁用。存储回收对 Instant Clone 没有意义。
27. 如果使用 **Composer**，在 *Advanced Storage Options* 页面中，请注意以下事项：
  - View Storage Accelerator 会创建摘要文件，这会消耗磁盘空间。创建摘要文件需要 IOPS。确保设置黑名单时间（blackout times），以便摘要创建不会在高峰时段发生。
  - 回收 VM 磁盘空间（Reclaim VM disk space）对非持久性桌面没有用处。

    ![](img_074.webp)

28. 如果向下滚动，会有一个新的 **Transparent Page Sharing Scope**。默认是不共享。使用其他选项之一来启用共享。单击 **Next**。

    ![](img_075.webp)

29. 在 *Guest Customization* 页面中，在 **AD container** 旁单击 **Browse**，选择将放置虚拟桌面计算机对象的 OU。Horizon 7.3 允许在 **AD container** 字段中输入（粘贴）。
30. 考虑勾选 **Allow reuse of pre-existing computer accounts** 旁的复选框。单击 **Next**。

    ![](img_076.webp)

    ![](img_077.webp)

31. 在 *Ready to Complete* 页面中，你可以现在或稍后为用户授权。单击 **Finish**。

    ![](img_078.webp)

32. 要检查虚拟桌面的状态，请转到 **Catalog > Desktop Pools**。
33. 双击池名称。
34. 如果向下滚动，**vCenter Server** 部分有一个 **State** 字段。

    ![](img_079.webp)

35. vSphere Client 显示最近任务。

    ![](img_080.webp)

36. 在 **Inventory** 选项卡上，单击 **Machines (View Composer** 或 **InstantClone Details**）。那里有一个刷新按钮。

    ![](img_081.webp)

37. 你也可以通过查看 **Dashboard** 来查看桌面的状态。

    ![](img_082.webp)

38. 你的 VM 最终应处于 **Available** 状态。

    ![](img_083.webp)

39. 如果遇到 View Composer 问题，请参阅 VMware 2087379 [VMware Horizon View Composer help center](https://kb.vmware.com/s/article/2087379)
40. 如果使用 Instant Clone，不得删除 Master VM 以及 Instant Clones 使用的快照。

<a id="entitle"></a>

## 为用户授权虚拟桌面

<a id="entitlehorizonconsole"></a>

### Horizon Console

本节使用新的 Horizon Console 为桌面池添加授权。如果你更愿意使用 Horizon Administrator，请跳到下一节。

要使池可供用户访问，必须对其进行授权。

1. 在 Horizon Console（https://ConnectionServerFQDN/newadmin）中，转到 **Inventory** > **Desktops**。
2. 单击池名称的链接。

   ![](img_084.webp)

3. 在 **Summary** 选项卡上，单击 **Entitlements** 下拉菜单，然后单击 **Add entitlement**。或者，你可以转到池的 **Entitlements** 选项卡并在那里添加。

   ![](img_085.webp)

4. 在 *Add Entitlements* 窗口中，单击 **Add**。

   ![](img_035.webp)

5. 找到将有权登录这些桌面的组，然后单击 **OK**。

   ![](img_036.webp)

6. 然后单击 **OK**。

   ![](img_037.webp)

<a id="entitlehorizonadministrator"></a>

### Horizon Administrator

要使池可供用户访问，必须对其进行授权。

1. 转到 **Catalog** > **Desktop** **Pools**。
2. 双击池名称。
3. 在 **Summary** 选项卡上，单击 **Entitlements**，然后单击 **Add entitlement**。

   ![](img_086.webp)

4. 在 *Add Entitlements* 窗口中，单击 **Add**。

   ![](img_087.webp)

5. 找到将有权登录这些桌面的组，然后单击 **OK**。

   ![](img_088.webp)

6. 然后单击 **OK**。

   ![](img_089.webp)

7. 对于持久性（Persistent）池，转到 **Inventory** 选项卡查看桌面。选择一个桌面，然后在 **More Commands** 下单击 **Assign User**。

   ![](img_090.webp)

8. 找到用户并单击 **OK**。重复此操作将用户分配到其他桌面。

<a id="addmachine"></a>

## 向池添加机器

<a id="addmachinehorizonconsole"></a>

### Horizon Console

本节使用 Horizon Console 向 Instant Clone 池添加机器。如果你更愿意使用 Horizon Administrator，请跳到下一节。

1. 在 Horizon Console（https://ConnectionServerFQDN/newadmin）中，展开左侧的 **Inventory**，然后单击 **Desktops**。
2. 在右侧，突出显示一个现有桌面池，然后单击 **Edit**。

   ![](img_091.webp)

3. 切换到 **Provisioning Settings** 选项卡，向下滚动，更改 **Max number of machines**。然后单击 **OK**。

   ![](img_092.webp)

4. 使用 **Instant Clones** 时，这不会花费很长时间。

   ![](img_093.webp)

5. 如果打开池，名为 **Machines** 和 **Machines (InstantClone Details)** 的选项卡会显示新机器。

   ![](img_094.webp)

<a id="addmachinehorizonadministrator"></a>

### Horizon Administrator

1. 在左侧，展开 **Catalog**，然后单击 **Desktop Pools**。
2. 在右侧，突出显示一个现有自动桌面池，然后单击 **Edit**。

   ![](img_095.webp)

3. 切换到 **Provisioning Settings** 选项卡，并更改 **Max number of machines**。然后单击 **OK**。

   ![](img_096.webp)

4. 使用 **Instant Clones** 时，这不会花费很长时间。
5. 使用 **Composer** 时，机器在运行 QuickPrep 时可能会启动几次，这可能需要几分钟。
6. 现在池中有了新机器。

   ![](img_097.webp)

<a id="updatepool"></a>

## 更新池

<a id="updatemaster"></a>

### 主映像准备

1. 启动主/父虚拟桌面。

   ![](img_098.webp)

2. 完成更改后，关闭主虚拟桌面。

   ![](img_099.webp)

3. 右键单击虚拟机并拍摄快照。必须创建新快照。

   ![](img_100.webp)

4. 你需要定期删除较旧的快照。右键单击主 VM，然后单击 **Manage Snapshots**。

   ![](img_101.webp)

5. 删除一个或多个快照。

   ![](img_102.webp)

<a id="updatepoolhorizonconsole"></a>

### Horizon Console

本节使用 Horizon Console。如果你更愿意使用 Horizon Administrator，请跳到下一节。

1. 在 Horizon Console 中，转到 **Inventory > Desktops**。
2. 单击池名称的链接。

   ![](img_103.webp)

3. 对于 **Instant Clones**，在 **Summary** 选项卡上，单击 **Maintain**，然后单击 **Schedule**。

   ![](img_104.webp)

4. 在 *Image* 页面中，选择新快照。注意快照的显示器/分辨率设置。单击 **Next**。

   ![](img_105.webp)

5. 在 *Scheduling* 页面中，决定何时应用此新映像。如果选择 **Force users to log off**，请注意你可以在 **Global Settings** 中自定义注销消息。单击 **Next**。

   ![](img_106.webp)

6. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_107.webp)

7. 池的 **Summary** 选项卡靠底部的位置会指示映像正在推送。

   ![](img_108.webp)

   ![](img_109.webp)

8. 你可以单击名为 **Machines (InstantClone Details)** 的选项卡来检查推送任务的状态。注意其中的 **Pending Image**。

   ![](img_110.webp)

9. 快照会被复制到每个数据存储。

   ![](img_111.webp)

10. 快照会附加到 Replica，开机，然后关机。随后计算 Digest。

    ![](img_112.webp)

11. 然后 Replica 会附加到父机，父机开机。这一切都需要一些时间。但在 Replica 准备完成之前，现有 Instant Clones 仍可访问。
12. 一旦 Replicas 准备就绪，每台机器会重启一次。
13. 最终 **Pending Image** 字段会被清除，桌面再次可用。

    ![](img_113.webp)

<a id="updatepoolhorizonadministrator"></a>

### Horizon Administrator

1. 在 View Administrator 中，转到 **Inventory > Pools**。
2. 双击池名称。
3. 对于 **Instant Clones**，在 **Summary** 选项卡上，单击 **Push Image**，然后单击 **Schedule**。

   ![](img_114.webp)

4. 或者如果使用 Composer，单击 **View Composer**，然后单击 **Recompose**。

   ![](img_115.webp)

5. 在 *Image* 页面中，选择新快照。注意快照的显示器/分辨率设置。单击 **Next**。

   ![](img_116.webp)

6. 在 *Scheduling* 页面中，决定何时应用此新映像，然后单击 **Next**。

   ![](img_117.webp)

7. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_118.webp)

8. 在 **Inventory** 选项卡上，你可以单击 **Machines (InstantClone Details)** 或 **Desktops (View Composer Details)** 来检查推送/重组任务的状态。注意其中的 **Pending Image**。

   ![](img_119.webp)

9. 对于两种置备方法，快照都会复制到每个数据存储。
10. 对于 **Instant Clone**，快照会附加到 Replica，开机，然后关机。随后计算 Digest。然后 Replica 会附加到父机，父机开机。这需要一些时间。但在 Replica 准备完成之前，Instant Clones 仍可访问。
11. 一旦 Replicas 准备就绪，对于 Instant Clones，每台机器会重启一次。而使用 Composer 时，每台虚拟机会重启三次，这可能很痛苦。Composer 在 Recompose 操作期间会消耗大量 IOPS 和时间。要加快 Recompose，请切换到 Instant Clones。

    ![](img_120.webp)

12. 最终 **Pending Image** 字段会被清除，桌面再次可用。

    ![](img_121.webp)

<a id="maintenance"></a>

### 主机维护 – Instant Clones

在 Horizon 7.1 及更高版本中，运行 Instant Clones 的 ESXi 主机可以进入维护模式，无需任何特殊说明。

![](img_122.webp)

VMware Docs 中的 [Instant-Clone Maintenance Utilities](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-virtual-desktops/GUID-6025D684-2E05-4857-9C24-18F16DDC38FD.html)：

- **IcUnprotect.cmd** – 使用此实用程序取消保护文件夹和 VM、删除 VM，并检测其主映像或快照已被删除的 VM。
- **IcMaint.cmd** – 此命令会从 ESXi 主机中删除主映像（即 vCenter Server 中的父 VM），以便主机可以进入维护模式。在 Horizon 7.0.3 中，此实用程序是准备 Instant Clone ESXi 主机进入维护模式的唯一方法。另请参阅 VMware 2144808 [Entering and exiting maintenance mode for an ESXi host that has Horizon instant clones](https://kb.vmware.com/s/article/2144808)。
- **IcCleanup.cmd** – 使用此实用程序取消保护并删除 Instant Clones 创建的某些或所有内部 VM。此命令在 Horizon 7.10 及更高版本中可用。

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
