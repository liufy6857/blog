---
title: "VMware Horizon 6 – 虚拟桌面池"
date: 2015-09-12T09:51:49
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "桌面池", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 6
aliases:
---
本主题详细介绍虚拟桌面代理（Virtual Desktop Agent）的 View 配置。RDS 场（RDS Farms）的详细内容请参见 [https://www.carlstalhood.com/horizon-6-rds-farmspools/](https://www.carlstalhood.com/horizon-6-rds-farmspools/)。

<a id="prep"></a>

## 准备工作

- 每个桌面池指向一个 **vSphere 群集**。最多支持 32 台主机。如果使用 Virtual SAN，则最多支持 20 台主机。
- 确保 **vSwitch** 有足够的端口供新的虚拟桌面使用。
- 确保 **VLAN** 有足够的 DHCP 地址供该桌面池使用。
  - 同时适当缩短 DHCP 租约时间。
- Windows 7+ 和/或 Office 2010+ 需要 **KMS 许可**。
- 虚拟桌面池将使用主虚拟桌面上指定的相同**硬件规格**（例如 vCPU、内存大小、网络标签）。请按需相应调整。
- **父映像**应位于将创建链接克隆虚拟桌面的同一群集中。

磁盘空间：

- 使用一个或多个 **LUN** 存储虚拟桌面。每个 VMFS5 LUN 最多支持 140 个桌面。每个 NFS LUN 最多可支持 250+ 个桌面。
- 默认情况下，**副本（Replica）**会被复制到每个存放虚拟桌面的 LUN。也可以将副本和链接克隆放在不同的 LUN 上。如果使用专用的副本地 LUN，那么无论使用多少个 LUN 存储虚拟桌面，副本都只有一份。注意：NFS VAAI 要求将副本复制到每个虚拟桌面 LUN。
- **持久磁盘（Persistent disks）**可用于存储用户配置文件（但不适用于用户安装的应用程序）。要启用持久磁盘，桌面池必须为固定分配（Dedicated Assignment）。可以将持久磁盘放在与链接克隆 LUN 分开的 LUN 上。更好的做法是使用 View Persona 或 User Environment Manager，而不是持久磁盘。
- **一次性/临时磁盘（Disposable disks）**。在固定分配（Dedicated Assignment）桌面池中，可以选择创建一次性磁盘。这些磁盘始终与虚拟桌面存储在一起（无法选择专用的一次性磁盘 LUN）。如果计划频繁刷新桌面，则使用一次性磁盘没有意义。
- **.vswp 文件**。为内存交换和图形内存开销分配磁盘空间。任何未预留的内存都会产生一个 .vswp 文件。例如，如果主虚拟桌面配置了 2 GB 内存且没有预留任何内存，那么每个链接克隆都会有一个 2 GB 的 .vswp 文件。

<a id="floatingpool"></a>

## 浮动（非持久）桌面池

1. 在 View Administrator 中，展开左侧的 **Catalog**（目录），然后单击 **Desktop Pools**（桌面池）。

   ![](img_001.webp)

2. 在右侧，可以克隆现有桌面池。这会将现有桌面池的许多设置复制到新桌面池中。

   ![](img_002.webp)

3. 或者直接单击 **Add**（添加）。

   ![](img_003.webp)

4. 在 *Type*（类型）页面中，选择 **Automated Desktop Pool**（自动桌面池），然后单击 **Next**（下一步）。

   ![](img_004.webp)

5. 在 *User Assignment*（用户分配）页面中，选择 **Floating**（浮动），然后单击 **Next**（下一步）。

   ![](img_005.webp)

6. 在 *vCenter Server* 页面中，选择 **View Composer linked clones**（View Composer 链接克隆）。选择 vCenter Server，然后单击 **Next**（下一步）。

   ![](img_006.webp)

7. 在 *Pool Identification*（池标识）页面中，输入桌面池的名称。vCenter 中将创建一个以 Pool ID 命名的 VM 文件夹。此外，将桌面池分配到某个访问组，以限制委派管理。注意：如果打算与 VMware Identity Manager 集成，请确保选择根访问组。其他访问组将不起作用。单击 **Next**（下一步）。

   ![](img_007.webp)

8. 在 *Pool Settings*（池设置）页面中，执行以下操作：
  1. 将 **Automatically logoff after disconnect**（断开连接后自动注销）的选项更改为 **After**（之后），并指定断开连接计时器。
  2. 将 **Delete or refresh desktop on logoff**（注销时删除或刷新桌面）的选项更改为 **Refresh Immediately**（立即刷新）。
  3. 将 **Allow users to choose protocol**（允许用户选择协议）的选项更改为 **No**（否）。然后按需选择 3D 渲染和最大显示器数量。如果不使用 3D，可将显示器数量和分辨率调到最大。如果其显卡设置为自动，这将为每个桌面授予更多显存。
  4. **注意**：Windows 7 MMR（仅 H.264）需要启用 3D 渲染。
  5. 向下滚动。

     ![](img_008.webp)

  6. 勾选 **HTML Access** 旁边的复选框。
  7. HTML Access 要求显示器分辨率为 **1920×1200** 或更高。
  8. 单击 **Next**（下一步）。

     ![](img_009.webp)

9. 在 *Provisioning Settings*（置备设置）页面中，输入命名模式。可以使用 **{n:fixed=3}** 指定递增数字的位置。确保命名模式不与任何现有计算机冲突。
10. 输入要创建的最大桌面数量。可以立即创建全部桌面，也可以等到用户连接时再创建。当用户连接到其中一个桌面时，View 会立即创建另一个桌面（不超过最大值）并将其开机。
11. 输入希望保持开机的备用（空闲、未分配、未使用）桌面数量。View 会维持此数量，直至达到最大桌面数量。
12. 在 Horizon 6.2 中，每个桌面池的最大桌面数量为 2,000。确保 DHCP 作用域有足够的地址，以满足此处指定的最大桌面数量。单击 **Next**（下一步）。

    ![](img_010.webp)

13. 在 *Disposable File Redirection*（一次性文件重定向）页面中，选择 **Do not redirect disposable files**（不重定向一次性文件），然后单击 **Next**（下一步）。由于我们在注销时刷新桌面，因此无需单独的一次性磁盘。

    ![](img_011.webp)

14. 在 *Storage Optimization*（存储优化）页面中，如果要使用存储分层，请勾选 **Select separate datastores for replica and OS disk**（为副本和操作系统磁盘选择单独的数据存储）旁边的复选框。单击 **Next**（下一步）。

    ![](img_012.webp)

15. 在 *vCenter Settings*（vCenter 设置）页面中，其中大部分选项的含义不言自明。单击每个选项旁边的 **Browse**（浏览）并进行选择。

    ![](img_013.webp)

16. 如果父 VM 未显示在列表中，请勾选 **Show all parent VMs**（显示所有父 VM）旁边的复选框，然后单击 VM 旁边的 **…** 查看问题所在。

    ![](img_014.webp)

17. 对于 **Linked clone datastores**（链接克隆数据存储），选择一个或多个用于存放虚拟桌面的数据存储。选择 **Storage Overcommit**（存储超量分配）首选项。由于每次注销时都会刷新桌面，它们应保持较小的体积，因此 **Unbounded**（无限制）可能是可以接受的。VMware 建议每个支持 VAAI 的 LUN 最多运行 140 个虚拟桌面。如果 LUN 未启用 VAAI，则最多为 64 个。完成后单击 **OK**。

    ![](img_015.webp)

18. 对于 **Select Replica Disk Datastores**（选择副本磁盘数据存储），选择一个用于副本的数据存储，然后单击 **OK**。

    ![](img_016.webp)

19. 然后单击 **Next**（下一步）。
20. 在 *Advanced Storage Options*（高级存储选项）页面中，请注意以下事项：
  - View Storage Accelerator 会创建摘要文件，从而消耗磁盘空间。创建摘要文件需要 IOPS。请务必设置停用时间（blackout times），以免摘要创建在高峰时段进行。
  - 回收 VM 磁盘空间对非持久桌面没有用处。

    ![](img_017.webp)

21. 如果向下滚动，会看到一个新的 **Transparent Page Sharing Scope**（透明页共享范围）。默认值为不共享。使用其他选项之一以启用共享。单击 **Next**（下一步）。

    ![](img_018.webp)

22. 在 *Guest Customization*（客户机自定义）页面中，单击 **AD container** 旁边的 **Browse**（浏览），并选择将放置虚拟桌面计算机对象的 OU。
23. 考虑勾选 **Allow reuse of pre-existing computer accounts**（允许重用已存在的计算机帐户）旁边的复选框。单击 **Next**（下一步）。

    ![](img_019.webp)

24. 在 *Ready to Complete*（准备完成）页面中，可以现在或稍后为用户授权。单击 **Finish**（完成）。

    ![](img_020.webp)

25. 要检查虚拟桌面的状态，请转到 **Catalog > Desktop Pools**（目录 > 桌面池）。
26. 双击桌面池名称。
27. 在 **Inventory**（清单）选项卡上，单击 **Desktops (View Composer Details)**（桌面（View Composer 详细信息））。有一个刷新按钮。

    ![](img_021.webp)

28. 还可以通过查看 **Dashboard**（仪表板）来查看桌面的状态。

    ![](img_022.webp)

29. 虚拟机最终状态应为 **Available**（可用）。

    ![](img_023.webp)

30. 如果遇到 View Composer 问题，请参见 VMware 2087379 *[VMware Horizon View Composer 帮助中心](https://kb.vmware.com/s/article/2087379)*

<a id="entitle"></a>

## 为用户授权虚拟桌面

要使桌面池可由用户访问，必须对其进行授权。

1. 转到 **Catalog** > **Desktop Pools**（目录 > 桌面池）。
2. 双击桌面池名称。
3. 在 **Settings**（设置）选项卡上，单击 **Entitlements**（授权）。

   ![](img_024.webp)

4. 在 *Entitlements*（授权）窗口中，单击 **Add**（添加）。

   ![](img_025.webp)

5. 找到有权登录这些桌面的组，然后单击 **OK**。

   ![](img_026.webp)

6. 然后单击 **OK**。

   ![](img_027.webp)

7. 对于持久桌面池，转到 **Inventory**（清单）选项卡查看桌面。选择一个桌面，然后在 **More Commands**（更多命令）下单击 **Assign User**（分配用户）。

   ![](img_028.webp)

8. 找到用户并单击 **OK**。重复此操作以为其他桌面分配用户。

<a id="updatepool"></a>

## 更新桌面池

1. 打开主/父虚拟桌面的电源。

   ![](img_029.webp)

2. 完成更改后，关闭主虚拟桌面的电源。

   ![](img_030.webp)

3. 右键单击虚拟机并创建快照。必须创建一个新的快照。

   ![](img_031.webp)

4. 为快照命名，然后单击 **OK**。

   ![](img_032.webp)

5. 如果经常执行此操作，需要定期删除较早的快照。右键单击主 VM，然后单击 **Manage Snapshots**（管理快照）。

   ![](img_033.webp)

6. 删除一个或多个快照。

   ![](img_034.webp)

7. 在 View Administrator 中，转到 **Inventory > Pools**（清单 > 池）。
8. 双击桌面池名称。
9. 在 **Settings**（设置）选项卡上，单击 **View Composer**，然后单击 **Recompose**（重新撰写）。

   ![](img_035.webp)

10. 在 *Image*（映像）页面中，选择新快照，然后单击 **Next**（下一步）。

    ![](img_036.webp)

11. 在 *Scheduling*（计划）页面中，决定何时应用此新映像，然后单击 **Next**（下一步）。

    ![](img_037.webp)

12. 在 *Ready to Complete*（准备完成）页面中，单击 **Finish**（完成）。

    ![](img_038.webp)

13. 在 **Inventory**（清单）选项卡上，可以单击 **Desktops (View Composer Details)**（桌面（View Composer 详细信息））来检查重新撰写任务的状态。

    ![](img_039.webp)

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
