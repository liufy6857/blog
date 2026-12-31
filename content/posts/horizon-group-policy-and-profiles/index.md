---
title: "Horizon 组策略与配置文件"
date: 2015-09-08T11:38:27
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "GPO", "组策略", "配置文件", "VDI"]
series: ["Omnissa Horizon 8"]
series_order: 8
aliases:
---
本文适用于所有 Horizon 7.0 及更高版本，包括 Horizon 2503 (8.15)。

- 变更日志
- 漫游配置文件选项
- 漫游配置文件共享：
  - 文件共享设计
  - 创建并共享文件夹
  - 文件夹权限
  - 基于访问的枚举
- GPO 模板：
  - Windows 组策略 GPO 模板
  - Horizon GPO 模板 – ADMX 文件
  - Dynamic Environment Manager GPO 模板
  - Microsoft Edge GPO 模板
  - Google Chrome GPO 模板
- GPO：
  - 创建组策略对象
  - 用于漫游配置文件的 GPO（Persona 与 RDS）
- 计算机设置：
  - 常规计算机设置
  - Remote Desktop Users 组
  - VMware Integrated Printing
  - Dynamic Environment Manager (DEM) 策略
    - DEM 变更日志
  - Persona 配置
  - RDS 漫游配置文件
  - Horizon Agent 设置 – 空闲计时器、DPI、屏幕捕获阻止
  - PCoIP 配置
  - 实时音视频 – Microsoft Teams
  - USB 重定向设置
  - Blast 设置
  - 水印
  - Teams 优化
  - 浏览器重定向
  - UNC 路径重定向
  - URL 内容重定向
  - 协作设置
- 用户设置：
  - 用户锁定设置
  - 用户应用程序设置
  - 重定向的配置文件文件夹

💡 = [Recently Updated](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2025 April 18 – 针对 [Horizon 2503 (8.15)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2412-ENT&productId=1552&rPId=118871&download=true&fileId=ff29bdab96900dd1ebf92e7cda1e5a1f&uuId=d83c5220-5761-4187-a9b3-2e8bcc63da5a) 更新了 Horizon 模板章节。
- 2024 Jul 29 – 针对 [Horizon 2406 (8.13)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2406-STD&productId=1538&rPId=118769) 更新了 Horizon 模板章节。
  - Blast 设置 – 无损构建 (Build to lossless)
- 2023 Apr 1 – Horizon 2303 设置 **Screen-capture For Media Offloaded Solution**
  - Horizon 2303 设置 **Cursor Warping**
  - Horizon 2303 设置 **Enable server printer redirection**
  - Blast 设置 – Horizon 2212 新增 Blast Optimizer
- 2022 Oct 22 – 针对 [Horizon 2209 (8.7)](https://customerconnect.vmware.com/downloads/details?downloadGroup=HZ-2209-STD&productId=1361&rPId=95379) 更新了 Horizon 模板章节。
  - 针对 [DEM 2209（即 10.7）](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-107-ENTERPRISE&productId=1361&rPId=95381) 更新了 DEM GPO 模板章节。
  - UNC 路径重定向
- 2022 July 21 – 针对 [Horizon 2206 (8.6)](https://customerconnect.vmware.com/downloads/details?downloadGroup=HZ-2206-STD&productId=1315&rPId=90885) 更新了 Horizon 模板章节。
  - 针对 [DEM 2206（即 10.6）](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-106-ENTERPRISE&productId=1315&rPId=90887) 更新了 DEM GPO 模板章节。
- 2022 Apr 6 – 针对 [Horizon 2203 (8.5)](https://customerconnect.vmware.com/downloads/details?downloadGroup=HZ-2111-STD&productId=1227&rPId=79107) 更新了 Horizon 模板章节。

<a id="roamingoverview"></a>

## 漫游配置文件选项

用户注销时，有多种选项可用于持久保存用户配置文件设置：

- **Dynamic Environment Manager (DEM)** – DEM 是一款高度可配置的产品，通常比 Persona 和 Microsoft 漫游配置文件更受青睐。它同时适用于虚拟桌面和远程桌面会话主机 (Remote Desktop Session Host)。
  - 在 Horizon 2006 (8.0) 及更高版本中，DEM 个性化功能可用于所有版本的 Horizon。
  - 在 Horizon 7 中，只有 Horizon Enterprise Edition 才有权使用 Dynamic Environment Manager。
  - Dynamic Environment Manager (DEM) 是 User Environment Manager (UEM) 的新名称。VMware 将 User Environment Manager 9.9 及更高版本重命名为 DEM，以避免与 Workspace ONE Unified Endpoint Management（也称为 UEM，实际上是 AirWatch 移动管理）混淆。User Environment Manager 有时被称为“小 UEM”，而 AirWatch 有时被称为“大 UEM”。
  - DEM 针对特定应用程序持久保存设置，而不是持久保存整个配置文件。保存的应用程序设置存储在每个应用程序各自的 .zip 文件（即配置文件归档）中，因此可以恢复一个 .zip 文件而不影响其他 .zip 文件。许多 DEM 配置文件归档 .zip 文件可以还原到多个操作系统版本，而其他单块式配置文件解决方案则绑定到特定的操作系统版本。

    ![](img_001.webp)

  - DEM 会在其他配置文件解决方案之上恢复配置文件归档。一种选择是使用强制配置文件，这样任何未被 DEM 保存的内容都会在注销时被丢弃。
  - Omnissa KB 文章 2118056 [Migrate Persona Management to Dynamic Environment Manager](https://kb.omnissa.com/s/article/2118056)。
- **Persona** 保存整个用户配置文件，这意味着它是一种“设置后即忘”的漫游配置文件解决方案，类似于 Microsoft 的原生漫游配置文件或 Citrix Profile Management。
  - Horizon 2006 (8.0) 及更高版本不包含 Persona。如果你在 Horizon 7 中使用 Persona，请在升级前参阅 Omnissa Tech Zone [Modernizing VDI for a New Horizon](https://techzone.omnissa.com/resource/modernizing-vdi-new-horizon) 以从 Persona 迁移出来。
  - Persona 包含在 Horizon 7 的所有版本中。
  - 但是，Persona 在较新版本的 Windows 10 上无法工作，在 RDSH Horizon Agent 上无法工作，在即时克隆 (Instant Clones) 上也无法工作。
  - 实际上，DEM 是 Omnissa 唯一可行的配置文件选项，但 DEM 需要 Horizon 7 Enterprise Edition，或者升级到 Horizon 2006 (8.0)
- **App Volumes Writable Volumes** – App Volumes Writable Volumes 可以存储用户的配置文件，并将可写卷漫游到不同的 Horizon Agent 计算机。
  - App Volumes 需要 Horizon Enterprise Edition。
  - App Volumes 是一套单独的基础设施（例如单独的服务器、单独的代理），必须构建、学习、维护和支持。
  - Writable Volumes 以 .vmdk 文件的形式存储在 vSphere 数据存储上。对于备份/还原，你可以将 .vmdk 文件复制到多个数据存储，包括多个数据中心。
  - 当 Writable Volumes 与 DEM 结合使用时，Outlook 搜索索引可以存储在 Writable Volumes 上。
  - Writable Volumes 一次只能挂载到一台 Horizon Agent 计算机上。
- **Persistent Disks** – Horizon Composer 可以为每台专用桌面计算机生成持久磁盘。用户配置文件被重定向到持久磁盘，因此机器刷新后用户配置文件仍然可用。
  - 在 Horizon 2006 (8.0) 及更高版本中，Composer 和 Persistent Disks 已弃用。Composer 已从 Horizon 2012 (8.1) 及更高版本中移除。升级前，请参阅 Omnissa Tech Zone [Modernizing VDI for a New Horizon](https://techzone.omnissa.com/resource/modernizing-vdi-new-horizon) 以从 Persona 迁移。
  - Persistent Disk 仅存储用户的配置文件。它不存储用户安装的应用程序。如果需要持久保存用户安装的应用程序，请改为实施 App Volumes Writable Volumes。
  - Persistent Disks 在 Horizon 2306 (8.10) 及更高版本中被引入即时克隆。请参阅 Omnissa Docs 中的 [Using Persistent Disks for Dedicated Instant Clones](https://docs.omnissa.com/bundle/Desktops-and-Applications-in-HorizonV2406/page/UsingPersistentDisksforDedicatedWindowsInstantClones.html)。
  - Persistent Disks 仅适用于 Dedicated Assignment 池，这意味着 Persistent Disks 不会在机器之间浮动。管理员可以手动将 Persistent Disk 从一台机器分离并附加到另一台机器。
  - Persistent Disks 以 .vmdk 文件的形式存储在 vSphere 数据存储上。你如何备份和还原它们，尤其是在它们当前未挂载到正在运行的虚拟机上的情况下？
- **Microsoft FSLogix** – FSLogix Profile Containers 可以将整个用户配置文件存储在一个位于文件共享上的 .vhdx 文件中。
  - 对于几乎所有的虚拟桌面和 RDSH 客户，FSLogix 都是[免费的](https://docs.microsoft.com/en-us/fslogix/overview#requirements)。如果你没有 DEM 许可，那么 FSLogix 是一个可行的替代方案。
  - FSLogix 以漫游 Outlook 搜索索引和其他特殊 Office 365 文件而闻名。
  - FSLogix Profile Container 与 Persistent Disks 和 Microsoft User Experience Virtualization 非常相似，因为整个配置文件都存储在 .vhdx 文件中。请注意文件共享上的磁盘空间消耗。而且对 .vhdx 的并发访问可能颇具挑战。
  - FSLogix Profile Container 配置是“设置后即忘”，因为它不需要为每个应用程序单独配置。
- **Microsoft Roaming Profiles** – 最后的选择是原生 Microsoft 漫游配置文件。但是，它有许多限制。
  - Microsoft 的漫游配置文件会导致更长的登录时间，因为在用户可以与桌面或应用程序交互之前，整个配置文件都会被下载。在其他漫游配置文件解决方案中这不是问题。
  - Microsoft 的漫游配置文件不会合并来自多个会话的设置，因此如果用户连接到多个 RDS 场（或多个桌面池），那么每个 RDS 场都应具有单独的漫游配置文件共享。

<a id="filesharessummary"></a>

## 漫游配置文件文件共享

<a id="filesharessummary"></a>

### 文件共享设计

本节提供了所需共享的**摘要**。有关创建配置文件共享的**详细**步骤，请参阅创建并共享文件夹。

通常有几种类型的文件共享路径：

- **漫游配置文件 (Roaming Profiles)** – 存储 DEM 配置文件归档、FSLogix .vhdx Profile Containers 等。
  - 漫游配置文件（或 DEM 配置文件归档）存储在每个用户单独的、只有该用户可访问的子文件夹中。
  - FSLogix、Persona 和 Microsoft Roaming Profiles 是绑定到特定操作系统版本的单块式配置文件。如果你支持多个操作系统，或者用户连接到多个并发池/场，那么请为每个操作系统版本创建一个单独的漫游配置文件共享路径。例如，你可能会为 Windows 10 和 Windows Server 2019 分别设置独立的漫游配置文件共享。
    - 理论上，DEM Personalization Archives 可以跨多个操作系统版本使用。
- **文件夹重定向 (Folder Redirection)** – 存储你希望持久保存但不想与漫游配置文件一起存储的配置文件文件夹。这些文件夹通常是文档 (Documents)、下载 (Downloads)、桌面 (Desktop) 和收藏夹 (Favorites)。文件夹重定向可加快漫游配置文件的还原速度。AppData 不应重定向到此文件共享路径。
  - 每个用户都有一个单独的、只有该用户可访问的子文件夹。
  - 文件夹重定向可以从多个操作系统版本访问，因此无需创建多个文件夹重定向共享路径。
- **主目录 (Home Directories)** – 用户将文档和其他个人数据存储在主目录中。
  - 文件夹重定向可以存储在主目录中，而不是单独的文件夹重定向文件共享路径中。
  - 主目录可能位于多个文件服务器上。如果这些文件服务器位于分支机构而不是数据中心，那么文件夹重定向应存储在包含 Horizon Agent 的数据中心的文件服务器上。
- **DEM 配置共享 (DEM Configuration Share)** – Dynamic Environment Manager (DEM) 将其配置存储在文件共享中。

特定用户的这些文件共享只能位于一个数据中心。Omnissa 和 Microsoft 都不支持用户配置文件、主目录和文件夹重定向的多主复制（即合并复制）。如果使用 DFS Namespaces，那么 DFS Namespace 路径必须仅指向一个目标。

- Horizon 用户应连接到与其用户配置文件、文件夹重定向和主目录所在文件服务器处于同一数据中心的 Horizon Agent。如果你在多个数据中心有活动的 Horizon Agent，那么可以配置 Horizon Cloud Pod Home Sites，使特定用户连接到特定数据中心。如果用户连接的 Horizon Agent 与用户文件服务器不在同一数据中心，则文件会通过数据中心互联 (Data Center Interconnect) 获取，这可能比期望的更耗时。
- DEM 配置共享主要是只读的，因此多主复制不太成问题。

以下是每种配置文件文件共享类型的 NTFS 权限：

**DEM 配置文件归档**共享：

- **\\server\DEMProfiles**
  - DEM Admins = 完全控制 (Full Control)
  - DEM Support = 修改 (Modify)
  - DEM Users = 读取/执行、创建文件夹 – 仅此文件夹 (Read/Execute, Create Folders – this folder only)
  - Creator Owner = 完全控制 (Full Control)

**Dynamic Environment Manager (DEM) 配置**共享：

- **\\server\DEMConfig** – 存储 DEM 配置
  - DEM Admins = 完全控制 (Full Control)
  - DEM Users = 读取 (Read)
  - DEM Support = 读取 (Read)
  - Domain Computers = 读取 – 用于 DEM 计算机 ADMX (Read – for DEM computer ADMX)

**非 DEM 单块式漫游配置文件**共享：（示例包含针对多个操作系统的多个共享）

- **\\server\Profiles\Win10**
  - Admins = 完全控制 (Full Control)
  - Support = 修改 (Modify)
  - Users = 读取/执行、创建文件夹 – 仅此文件夹 (Read/Execute, Create Folders – this folder only)
  - Creator Owner = 完全控制 (Full Control)
- **\\server\Profiles\Win19**
  - Admins = 完全控制 (Full Control)
  - Support = 修改 (Modify)
  - Users = 读取/执行、创建文件夹 – 仅此文件夹 (Read/Execute, Create Folders – this folder only)
  - Creator Owner = 完全控制 (Full Control)

**文件夹重定向**共享：

- **\\server\Redirect**
  - Admins = 完全控制 (Full Control)
  - Users = 读取/执行、创建文件夹 – 仅此文件夹 (Read/Execute, Create Folders – this folder only)
  - Creator Owner = 完全控制 (Full Control)

根据 Omnissa 2113665 [Imports and exports in Omnissa Dynamic Environment Manager are slow](https://kb.omnissa.com/s/article/2113665)，应将两个 DEM 共享排除在防病毒扫描之外。该文章还详细介绍了安装在 Horizon Agent 计算机上的 FlexEngine 的一些防病毒排除项。

<a id="createshare"></a>

### 创建并共享文件夹

1. 在你的文件服务器上，确保已启用**文件和打印机共享** (file and printer sharing)。

   ![](img_002.webp)

2. 在将托管文件共享的文件服务器上，创建一个新文件夹，并将其命名为 **DEMConfig、** 或 **DEMProfiles** 或类似名称。有关应创建的共享路径的设计信息，请参阅文件共享设计。
3. 打开该文件夹的**属性** (Properties)。
4. 在**共享** (Sharing) 选项卡上，单击**高级共享** (Advanced Sharing)。

   ![](img_003.webp)

5. 勾选复选框以共享该文件夹。
6. 单击**权限** (Permissions)。

   ![](img_004.webp)

7. 为 **Everyone** 授予**完全控制** (Full Control)。单击**确定** (OK)。

   ![](img_005.webp)

8. 单击**缓存** (Caching)。

   ![](img_006.webp)

9. 选择**不缓存文件或程序** (No files or programs)。单击两次**确定** (OK)，然后单击**关闭** (Close)。

   ![](img_007.webp)

10. 根据 Omnissa 2113665 [Imports and exports in Omnissa Dynamic Environment Manager are slow](https://kb.omnissa.com/s/article/2113665)，应将两个 DEM 共享排除在防病毒扫描之外。该文章还详细介绍了安装在 Horizon Agent 计算机上的 FlexEngine 的一些防病毒排除项。

<a id="folderperm"></a>

### 文件夹权限

以下过程适用于文件共享设计中列出的任何配置文件和重定向文件夹，但 DEMConfig 文件夹除外。

Lieven D’hoore 提供了 [VMware Horizon View – Script to create Persona Management Repositories, Shares and Permissions](https://www.ituda.com/vmware-horizon-view-script-to-create-persona-management-repositories-shares-and-permissons/)。

1. 打开新共享文件夹的**属性** (Properties)。
2. 在**安全** (Security) 选项卡上，单击**高级** (Advanced)。

   ![](img_008.webp)

  1. 单击**禁用继承** (Disable Inheritance)。

     ![](img_009.webp)

  2. 单击**将继承的权限转换为显式权限** (Convert inherited permissions)。

     ![](img_010.webp)

  3. 单击**确定** (OK) 关闭高级安全设置 (Advanced Security Settings)。

     ![](img_011.webp)

3. 在**安全** (Security) 选项卡上，单击**编辑** (Edit)。

   ![](img_012.webp)

  1. 对于 **Everyone** 或 **Authenticated Users** 条目或 **Users** 条目，移除**完全控制** (Full Control) 和**修改** (Modify)。确保启用**写入** (Write)，以便用户可以创建新文件夹。

     ![](img_013.webp)

  2. 添加 **CREATOR OWNER**，并授予其**完全控制** (Full Control)。这会授予用户对其创建的文件夹的完全控制权限。
  3. 单击**确定** (OK) 关闭**权限** (Permissions) 窗口。

     ![](img_014.webp)

4. 再次单击**高级** (Advanced)。

   ![](img_015.webp)

5. 突出显示 **Everyone** 权限条目或 **Authenticated Users** 权限条目或 **Users** 权限条目，然后单击**编辑** (Edit)。

   ![](img_016.webp)

6. 在窗口顶部，将**应用于** (Applies to) 选择更改为**仅此文件夹** (This folder only)。这可防止 **Everyone** 权限向下传递到新建的配置文件文件夹。

   ![](img_017.webp)

7. 移除所有其他授予 Users、Domain Users、Everyone 或 Authenticated Users 访问权限的权限条目。此类权限条目应该只有一个。

   ![](img_018.webp)

8. 单击两次**确定** (OK) 关闭安全 (Security) 和属性 (Properties) 窗口。

<a id="abe"></a>

### 基于访问的枚举

启用基于访问的枚举后，用户只能看到他们有权访问的文件夹。

1. 在 Server Manager 中，单击左侧的**文件和存储服务** (File and Storage Services)。
2. 如果你没有看到**共享** (Shares)，那么你可能需要关闭 Server Manager 并重新打开它。
3. 右键单击新共享，然后单击**属性** (Properties)。

   ![](img_019.webp)

4. 在**设置** (Settings) 页面上，勾选**启用基于访问的枚举** (Enable access-based enumeration) 旁的复选框，然后单击**确定** (OK)。

   ![](img_020.webp)
## GPO 模板

<a id="windowsgpo"></a>

### Windows 组策略模板

遗憾的是，Windows Server 的 GPO 模板与 Windows 10 的 GPO 模板之间存在一些差异。你需要下载完整的模板集。

按照 [https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#admtemp](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#admtemp) 中的步骤下载并安装 Windows 10 的管理模板 (.admx)。

<a id="viewtemplates"></a>

### Horizon 组策略模板

本主题中的部分策略设置需要来自 **Horizon GPO Bundle** 的组策略模板，该模板可以从 Omnissa Horizon 下载页面下载。

对于 Horizon 2503 (8.15)，请下载 [Horizon GPO Bundle 8.15](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)（Omnissa-Horizon-Extras-Bundle-2503-8.15.0）

![](img_021.webp)

安装组策略文件：

1. 转到已下载的 **Omnissa-Horizon-View-Extras-Bundle.zip** 文件并解压文件。
2. 将 **.admx** 文件和 **en-US** 文件夹复制到剪贴板。

   ![](img_022.webp)

3. 转到 **\\domain.com\sysvol\domain.com\Policies\PolicyDefinitions**（如果存在），或组策略编辑计算机上的 **C:\Windows\PolicyDefinitions**（如果 SYSVOL 中不存在 PolicyDefinitions），然后粘贴 .admx 文件。覆盖任何较旧的文件。

   ![](img_023.webp)

   ![](img_024.webp)

4. Horizon 7.13 在 **ThinPrint\ADMX** 文件夹中有一个 .admx 文件。Horizon 2006 (8.0) 及更高版本不再包含 ThinPrint，因此此 .admx 在 Horizon 2006 (8.0) 及更高版本中不可用。
  1. 将 **.admx** 文件和 **en-US** 文件夹复制到剪贴板。

     ![](img_025.webp)

  2. 转到 **\\domain.com\sysvol\domain.com\Policies\PolicyDefinitions**（如果存在），或组策略编辑计算机上的 **C:\Windows\PolicyDefinitions**（如果 SYSVOL 中不存在 PolicyDefinitions），然后粘贴 .admx 文件。覆盖任何较旧的文件。

     ![](img_023.webp)

5. 编辑组策略对象时，你现在可以添加 Horizon 设置。早期于 2412 的 Horizon 在 **VMware** 节点中拥有设置。Horizon 2412 及更高版本在 **Omnissa** 节点中拥有设置。但是，之前配置的 **VMware** 设置不会自动迁移，而是必须在 **Omnissa** 节点中重新配置。在完成 GPO 设置的重新配置之前，不要升级你的 Horizon Agent。

   ![](img_026.webp)

6. 在所有 Horizon Agent 都升级到 2412 或更高版本之后，你可以从 **PolicyDefinitions** 中删除较旧的 **vdm** .admx 模板文件。

   ![](img_027.webp)

<a id="uemtemplates"></a>

### Dynamic Environment Manager GPO 模板

下载 DEM GPO ADMX 模板并将其复制到 **PolicyDefinitions**。DEM 也可以在没有 Active Directory（组策略）的情况下工作；有关详细信息，请参阅 Omnissa 2148324 [Configuring advanced DEM settings in NoAD mode](https://kb.omnissa.com/s/article/2148324)。

在 Horizon 2006 (8.0) 及更高版本中，DEM 可用于所有版本的 Horizon。DEM 有两个版本，各自有不同的下载项和不同的 ADMX 模板。

- Horizon 2006（或更高版本）Enterprise Edition 有权使用 [DEM Enterprise Edition](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-103-ENTERPRISE&productId=1166&rPId=68629)。
- Horizon 2006（或更高版本）Standard Edition 和 Horizon 2006（或更高版本）Advanced Edition 有权使用 [DEM Standard Edition](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-103-STANDARD&productId=1166&rPId=68627)。

在 Horizon 7 中，DEM 仅适用于 Horizon Enterprise Edition 客户。Horizon 7 Enterprise Edition 客户可以下载 **DEM Enterprise Edition**。

1. 下载 [DEM 2503 (10.15) Enterprise Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1014-ENTERPRISE&productId=1552&rPId=118871)。

   ![](img_028.webp)

2. 转到解压后的 Dynamic Environment Manager 文件，在 **Administrative Templates (ADMX)** 文件夹中复制其中的文件和文件夹。

   ![](img_029.webp)

3. 转到 **\\domain.com\sysvol\domain.com\Policies\PolicyDefinitions**（如果存在），或组策略编辑计算机上的 **C:\Windows\PolicyDefinitions**（如果 SYSVOL 中不存在 PolicyDefinitions），然后粘贴这些文件和文件夹。覆盖任何较旧的文件。

   ![](img_023.webp)

   ![](img_030.webp)

4. 如果你要从 DEM 2406 或更旧版本升级到 DEM 2412 或更新版本，请在 **PolicyDefinitions** 中查找 **VMware DEM.admx** 文件并将其删除。

   ![](img_031.webp)

5. 你将在 GPO 的用户部分 (User Half) 中找到 Omnissa DEM GPO 设置。

   ![](img_032.webp)

Omnissa DEM FlexEngine 的**高级设置** (Advanced Settings) 在另一个 GPO 模板中提供。

1. 转到 [https://kb.omnissa.com/s/article/2145286](https://kb.omnissa.com/s/article/2145286)。
2. 在右上角，单击链接下载 ADMX 文件。

   ![](img_033.webp)

3. 解压文件。然后复制 .admx 文件。

   ![](img_034.webp)

4. 转到你的 **PolicyDefinitions** 文件夹并粘贴该文件。

   ![](img_035.webp)

5. 回到解压后的文件，然后复制 .adml 文件。

   ![](img_036.webp)

6. 转到你的 **PolicyDefinitions** 文件夹，并将该文件粘贴到 **en-US** 文件夹下。

   ![](img_037.webp)

7. 在你的 **PolicyDefinitions** 中查找 **VMware DEM FlexEngine Advanced Settings.admx** 并将其删除。

<a id="edgetemplates"></a>

### Microsoft Edge GPO 模板

Horizon 浏览器重定向需要安装 Edge 扩展。安装 Edge GPO 模板，以便你可以强制安装 Edge 扩展。

1. 从 [Microsoft Edge for business](https://www.microsoft.com/en-us/edge/business/download) 下载 Edge ADMX 模板。选择你的 Edge 版本，然后单击 **GET POLICY FILES**。

   ![](img_038.webp)

2. 解压 .zip 文件。
3. 转到解压后的文件。在 **\windows\admx** 文件夹中，复制 **msedge*.admx** 文件和 **en-US** 文件夹。

   ![](img_039.webp)

4. 转到 SYSVOL 中的 PolicyDefinitions（例如 **\\domain.com\sysvol\domain.com\Policies\PolicyDefinitions**），然后粘贴 .admx 文件和 **en-US** 文件夹。

   ![](img_040.webp)

<a id="chrometemplates"></a>

### Google Chrome GPO 模板

Horizon 浏览器重定向需要安装 Chrome 扩展。安装 Chrome GPO 模板，以便你可以强制安装 Chrome 扩展。

1. 从 [Set Chrome Browser policies on managed PCs](https://support.google.com/chrome/a/answer/187202?hl=en) 下载 Google Chrome ADMX 模板。

   ![](img_041.webp)

2. 解压 .zip 文件。
3. 转到解压后的文件。在 **\policy_templates\windows\admx** 文件夹中，复制 **chrome.admx** 和 **google.admx** 文件。

   ![](img_042.webp)

4. 转到 SYSVOL 中的 PolicyDefinitions（例如 **\\domain.com\sysvol\domain.com\Policies\PolicyDefinitions**），然后粘贴 .admx 文件。

   ![](img_040.webp)

5. 回到 **\policy_templates\windows\admx** 文件夹中解压后的 Google Chrome 模板，并复制 **en-US** 文件夹。

   ![](img_043.webp)

6. 转到你的 SYSVOL 中的 **PolicyDefinitions**，然后粘贴 **en-US** 文件夹。它会将 .adml 文件添加到现有的 en-US 文件夹中。

   ![](img_044.webp)

<a id="creategpos"></a>

## 创建组策略对象

1. 在 *Active Directory 用户和计算机* 中，创建一个父组织单位 (OU)，用于容纳所有 Horizon Agent 计算机对象（虚拟桌面和远程桌面会话主机）。
2. 然后创建子 OU，每个池或 RDS 场对应一个。
3. 将 Horizon Agent 计算机从 **Computers** 容器移动到步骤 2 中创建的某个 OU。

   ![](img_045.webp)

4. 在 *组策略管理控制台* 中，创建一个名为 **Horizon Agent Computer Settings** 的组策略对象 (GPO)，并将其链接到步骤 1 中创建的父 OU。如果此策略应应用于所有池，请将其链接到父 OU。或者你也可以将其链接到特定于池的子 OU。

   ![](img_046.webp)

   ![](img_047.webp)

5. 修改该 GPO 的属性，在**详细信息** (Details) 选项卡上，禁用 GPO 的**用户配置** (User Configuration) 部分。用户设置不应放在此 GPO 中。

   ![](img_048.webp)

6. 创建两个新的 GPO 并将它们链接到会话主机 OU（除了 **Horizon Agent Computer Settings** GPO 之外）。其中一个 GPO 名为 **Horizon Agent All Users (including admins)**，另一个名为 **Horizon Agent Non-Admin Users (lockdown)**。非管理员用户 GPO 可以链接到父 OU，也可以链接到会话主机子 OU。锁定会话在远程桌面会话主机中更为常见。

   ![](img_049.webp)

   ![](img_050.webp)

7. 修改这两个 GPO 的属性，并禁用 GPO 的**计算机配置** (Computer Configuration) 部分。

   ![](img_051.webp)

8. 单击 **Horizon Agent Non-Admin Users** GPO 以将其突出显示。
9. 在右侧，切换到**委派** (Delegation) 选项卡，然后单击**添加** (Add)。

   ![](img_052.webp)

10. 找到你的 Horizon Admins 组，然后单击**确定** (OK)。

    ![](img_053.webp)

11. 将*权限*更改为**编辑设置** (Edit settings)，然后单击**确定** (OK)。

    ![](img_054.webp)

12. 然后，在**委派** (Delegation) 选项卡上，单击**高级** (Advanced)。

    ![](img_055.webp)

13. 对于 **Horizon Admins**，在**拒绝** (Deny) 列中勾选**应用组策略** (Apply Group Policy) 权限。如有需要，你还可以对 **Domain Admins** 和 **Enterprise Admins** 拒绝该 GPO。单击**确定** (OK)。

    ![](img_056.webp)

14. 当询问是否继续时，单击**是** (Yes)。
15. 对于另外两个 GPO，添加具有**编辑设置** (Edit Settings) 权限的 **Horizon Admins**。但不要拒绝应用组策略 (Apply Group Policy)。拒绝条目仅在锁定 GPO 上需要。

<a id="profilegpos"></a>

### 用于漫游配置文件的 GPO（Persona 与 RDS）

你需要为每种 Horizon Agent 类型（虚拟桌面、RDS、操作系统版本、操作系统位数等）使用单独的配置文件配置。每个配置文件配置都需要不同的 GPO。注意：如果你拥有 Dynamic Environment Manager 许可，则可以跳过本节。

1. 右键单击某个远程桌面会话主机子 OU，然后创建一个新的 GPO。

   ![](img_057.webp)

2. 将其命名为 **Horizon Agent RDS Farm 1 Profiles** 或类似名称。此策略将使用 Microsoft 的原生漫游配置文件而不是 Persona。注意：每个 RDS 场都应具有单独的漫游配置文件共享。

   ![](img_058.webp)

3. 选择新 GPO 以将其突出显示。在右侧的**委派** (Delegation) 选项卡上，添加 **Horizon Admins** 组，并为其授予**编辑设置** (Edit Settings) 权限。

   ![](img_059.webp)

4. 如果你有其他远程桌面会话主机子 OU（每个 RDS 场一个），请右键单击其中一个并创建另一个名称不同的 GPO。每个 RDS 场都需要不同的配置文件路径。

   ![](img_060.webp)

   ![](img_061.webp)

5. 右键单击虚拟桌面子 OU，然后单击**在此域中创建 GPO** (Create a GPO in this domain)。

   ![](img_062.webp)

6. 将其命名为 **Horizon Agent Persona Win10** 或类似名称，然后单击**确定** (OK)。每个操作系统版本应指向不同的文件共享，因此请在 GPO 名称中包含操作系统版本。

   ![](img_063.webp)

7. 选择新 GPO 以将其突出显示。在右侧的**委派** (Delegation) 选项卡上，添加 **Horizon Admins** 组，并为其授予**编辑设置** (Edit Settings) 权限。

   ![](img_064.webp)

8. 如果你有其他相同操作系统的虚拟桌面子 OU，请右键单击该 OU，然后单击**链接现有 GPO** (Link an Existing GPO)。

   ![](img_065.webp)

9. 选择 **Horizon Agent Persona Win10** GPO，然后单击**确定** (OK)。

   ![](img_066.webp)

10. 对于运行不同操作系统的桌面池，请创建一个新的 Persona GPO。每个 Persona GPO 将指向不同的共享。

    ![](img_067.webp)

11. 最终的组策略对象框架将如下所示：一些 GPO 链接到父 OU，特定于池的 GPO 链接到子 OU。每个子 OU 都需要不同的 GPO 以用于不同的漫游配置文件配置。

    ![](img_068.webp)
## Agent 计算机设置

这些 GPO 设置应应用于 Horizon Agent。

<a id="compsettings"></a>

### 常规计算机设置

1. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。

   ![](img_069.webp)

2. 按照 [https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#computer](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#computer) 中的详细说明配置 GPO 计算机设置。

<a id="rdsusers"></a>

### Remote Desktop Users 组

1. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。

   ![](img_069.webp)

2. 在 **Computer Config** > **Windows Settings** > **Security Settings** 下，右键单击 **Restricted Groups**，然后单击 **Add Group**。

   ![](img_070.webp)

3. 浏览到将添加到虚拟桌面上的 Remote Desktop Users 组的用户组（例如 Domain Users）。单击**确定** (OK)。

   ![](img_071.webp)

4. 在窗口的下半部分，单击**添加** (Add) 以指定此组是以下组的成员：

   ![](img_072.webp)

5. 输入 **Remote Desktop Users**，然后单击两次**确定** (OK)。

   ![](img_073.webp)

<a id="advancedprinting"></a>

### Horizon Integrated Printing

Horizon 7.7 及更高版本拥有一个名为 **Horizon Integrated Printing** 的新通用打印驱动程序。

你可以使用组策略来配置 Integrated Printing（例如选择首选本机打印驱动程序还是通用打印驱动程序）。这些 GPO 设置仅在 Horizon Agent 上安装了 Horizon Integrated Printing 功能时才会生效。

1. 确保已安装 Horizon 2012 (8.1) 或更高版本的 GPO 模板。部分 Integrated Printing GPO 设置可用于 Horizon 7.7 及更高版本。
2. 编辑 **Horizon Agent Computer Settings** GPO。

   ![](img_074.webp)

3. 转到 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration** | **Omnissa Integrated Printing**。此节点仅出现在 Horizon 7.7 及更高版本的 ADMX 模板中。
  - Integrated Printing 设置也可在用户部分中找到：User Configuration > Policies > Administrative Templates > **Omnissa Horizon Agent Configuration** > **Omnissa Integrated Printing**。用户设置会覆盖计算机设置。
4. Horizon 2106 (8.3) 及更高版本有一个名为 **Default settings for UPD printers** 的设置，可让你设置双面、颜色和压缩默认值。

   ![](img_075.webp)

   ![](img_076.webp)

5. 在 Horizon 2012 (8.1) 及更高版本中，**Do not change default printer** 可防止客户端默认打印机覆盖远程默认打印机。

   ![](img_077.webp)

6. 编辑设置 **Printer Driver Selection**。

   ![](img_078.webp)

7. 启用该设置，然后考虑将其设置为 **Always use UPD**，以避免需要在 Horizon Agent 计算机上安装任何打印机驱动程序。这对多用户 RDSH 计算机特别有益。

   ![](img_079.webp)

8. 在 Horizon 2012 (8.1) 及更高版本中，**Printer Name Schema** 允许你更改重定向打印机的名称。

   ![](img_080.webp)

   ![](img_081.webp)

9. Horizon 2303 及更高版本拥有 **Enable server printer redirection**，这会使 Horizon Agent 直接连接到打印服务器，而不是通过 Horizon Client 路由打印作业。Agent 计算机上可能需要打印机驱动程序。

   ![](img_082.webp)

10. Horizon 7.8 及更高版本支持筛选重定向的客户端打印机。

    ![](img_083.webp)

    ![](img_084.webp)

Omnissa Integrated Printing 还支持基于位置的打印 (Location Based Printing)。

1. 在 Horizon 7.7 或更高版本的 Extras Bundle（GPO 模板）中，找到名为 **LBP.xml** 的文件。

   ![](img_085.webp)

2. 编辑该文件。这是一个 XML 文档，可以包含多个 <Policy> 节点。该文件带有注释。

   ![](img_086.webp)

3. 完成 **LBP.xml** 文件的编辑后，将其复制到每台 Horizon Agent 计算机上的 **C:\ProgramData\VMware**。在 Horizon Agent 计算机启动时使用组策略首选项（或计算机启动脚本）下载此文件可能是最简单的方式。

   ![](img_087.webp)

<a id="uempolicy"></a>

### Dynamic Environment Manager (DEM) 组策略

大多数 Dynamic Environment Manager GPO 设置是用户设置，而不是计算机设置。DEM 2006（即 10.0）及更高版本支持用于计算机的 ADMX 文件。

注意：UEM 9.1 也可以在没有 Active Directory（组策略）的情况下工作；有关详细信息，请参阅 Omnissa 2148324 [Configuring advanced UEM settings in NoAD mode](https://kb.omnissa.com/s/article/2148324)。

来自 Omnissa Tech Zone [Quick-Start Tutorial for VMware Dynamic Environment Manager](https://techzone.omnissa.com/resource/quick-start-tutorial-vmware-dynamic-environment-manager) 和 Chris Halstead [VMware User Environment Manager (UEM) – Part 1 – Overview / Installation](https://chrisdhalstead.net/2015/04/23/vmware-user-environment-manager-uem-part-1-overview-installation/)。

1. 确保任何 GPO 中都未启用 **Prevent access to registry editing tools**。此设置会阻止 FlexEngine 正常运行。
2. Dynamic Environment Manager 需要一项计算机设置。编辑 **Horizon Agent Computer Settings** GPO。

   ![](img_074.webp)

  1. 转到 **Computer Configuration** | Policies | Administrative Templates | **System | Logon**。
  2. 双击 **Always wait for the network at computer startup and logon**。

     ![](img_088.webp)

  3. 启用该设置，然后单击**确定** (OK)。
  4. 关闭组策略编辑器。
3. 如果你使用 DEM 9.10 或更高版本来漫游文件类型关联 (File Type Associations)，请在 **Computer Configuration** > Policies > Administrative Templates > **Windows Components** > **File Explorer** 下启用 GPO 设置 **Do not show the ‘new application installed’ notification**。

   ![](img_089.webp)

4. 其余设置是用户设置。编辑 **Horizon Agent All Users** GPO。此 GPO 应应用于 Horizon Agent，并且那些计算机上应已启用环回处理 (Loopback processing)。

   ![](img_090.webp)

5. 转到 **User Configuration** | Policies | Administrative Templates | **Omnissa DEM | FlexEngine**。
6. 如果你在强制配置文件之上运行 Dynamic Environment Manager，请双击 **Certificate support for mandatory profiles**。

   ![](img_091.webp)

  1. 启用该设置并单击**确定** (OK)。
7. 双击 **Flex config files**。

   ![](img_092.webp)

  1. 启用该设置。
  2. 输入 **\\server\demconfig\general**。general 文件夹将由 Dynamic Environment Manager 管理控制台创建。单击**确定** (OK)。

     ![](img_093.webp)

8. 双击 **FlexEngine Logging**。

   ![](img_094.webp)

  1. 启用该设置。
  2. 输入 **\\server\demprofiles\%username%\logs**。Dynamic Environment Manager 将创建这些文件夹。单击**确定** (OK)。

     ![](img_095.webp)

9. UEM 9.0 及更高版本有一个名为 **Paths unavailable at logon** 的设置。默认情况下，如果 DEM 文件共享无法访问，用户将被阻止登录。

   ![](img_096.webp)

   ![](img_097.webp)

10. 双击设置 **Profile archive backups**。

    ![](img_098.webp)

  1. 启用该设置。
  2. 输入 **\\server\demprofiles\%username%\backups**。
  3. 输入所需的备份数量，勾选每日备份复选框，然后单击**确定** (OK)。

     ![](img_099.webp)

11. 在 DEM 2111 及更高版本中，你可以通过配置 **OneDrive for Business integration** 设置将配置文件归档存储在 OneDrive for Business 中。

    ![](img_100.webp)

12. 要将配置文件归档存储在文件共享中，请双击 **Profile archives**。

    ![](img_101.webp)

  1. 启用该设置。
  2. 输入 **\\server\demprofiles\%username%\archives**。
  3. 勾选 **Retain file modification dates** 旁的复选框。
  4. 单击**确定** (OK)。

     ![](img_102.webp)

13. 在 DEM 2111 及更高版本中，只需启用 **Run FlexEngine at logon and logoff** 设置即可。

    ![](img_103.webp)

14. 对于 2111 之前版本的 DEM，请配置组策略扩展和注销脚本：
  1. 双击 **RunFlexEngine as Group Policy Extension** 设置。

     ![](img_104.webp)

  2. 启用该设置，然后单击**确定** (OK)。
  3. 转到 **User configuration | Policies | Windows Settings | Scripts (Logon/Logoff)**。
  4. 双击 **Logoff**。

     ![](img_105.webp)

  5. 单击**添加** (Add)。

     ![](img_106.webp)

  6. 在*脚本名称* (Script Name) 字段中，输入 **C:\Program Files\Immidio\Flex Profiles\FlexEngine.exe**。
  7. 在*脚本参数* (Script Parameters) 字段中，输入 **-s**。
  8. 单击**确定** (OK)。

     ![](img_107.webp)

15. 如果你使用权限提升 (Privilege Elevation) 功能，请考虑启用 **Privilege elevation logging to the Windows event log**。

    ![](img_108.webp)

    ![](img_109.webp)

16. **Application blocking logging to the Windows event log** 同样如此。

    ![](img_110.webp)

17. 你可以下载并安装包含 DEM**高级设置** (Advanced Settings) 的[单独的 ADMX 文件](https://kb.vmware.com/s/article/2145286)。
  1. 你可以使用组策略在某些 OU 上禁用 DEM 代理功能。例如，你可能不希望在有些池上启用**个性化** (Personalization)。
     ![](img_111.webp)![](img_112.webp)
  2. DEM 2111 及更高版本可以启用 DEM ADMX 设置来覆盖 GPO，方法是启用 **Override existing user policy settings** 设置。

     ![](img_113.webp)

18. 如果是 DEM 2006 或更高版本，你可以选择性地启用 DEM 计算机 ADMX 设置。
  1. 在 DEM Config 共享中，确保 **Domain Computers** 对文件夹具有**读取** (Read) 权限。

     ![](img_114.webp)

  2. 编辑一个将计算机设置应用于 Horizon Agent 计算机的 GPO（例如 Horizon Agent Computer Settings）。

     ![](img_115.webp)

  3. 转到 **Computer** Configuration | **Preferences** | Windows Settings | **Registry**。
  4. 添加一个新的**注册表项** (Registry Item)。

     ![](img_116.webp)

    1. 键路径 (Key Path) = SOFTWARE\VMware, Inc.\VMware UEM\Agent\​Computer Configuration
    2. 值名称 (Value name) = Enabled
    3. 值类型 (Value type) = REG_DWORD
    4. 值数据 (Value data) = 1。单击**确定** (OK)。

       ![](img_117.webp)

  5. 再创建一个注册表项。

     ![](img_118.webp)

    1. 键路径 (Key Path) = SOFTWARE\VMware, Inc.\VMware UEM\Agent\​Computer Configuration
    2. 值名称 (Value name) = ConfigFilePath
    3. 值类型 (Value type) = REG_SZ
    4. 值数据 (Value data) = 你的 DEM Config 共享的路径，包括 **general** 文件夹。单击**确定** (OK)。
    5. 有关更多注册表值，请参阅 Omnissa Docs [FlexEngine Configuration for Computer Environment Settings](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/FlexEngineConfigurationforComputerEnvironmentSettings.html)。

现在 DEM 已启用，你可以使用一个单独的控制台应用程序来配置 Dynamic Environment Manager。请参阅 [https://www.carlstalhood.com/vmware-user-environment-manager/](https://www.carlstalhood.com/vmware-user-environment-manager/) 中的说明。

<a id="uemchangelog"></a>

#### DEM 变更日志

1. 在左侧，单击 **Omnissa DEM** 下名为 **Management Console** 的节点
2. 在右侧，UEM 9.6 为**变更日志** (Changelog) 添加了两个新设置。

   ![](img_119.webp)

3. **Log changes to disk** 将日志存储在 DEM 共享中的 **\\server\DEMConfig\Changelog\general**。请注意，管理员通常拥有修改此位置的权限，因此他们可以修改此变更日志。

   ![](img_120.webp)

4. **Log changes to the Windows event log** 将日志存储在本地控制台计算机的事件查看器 (Event Viewer) 的**应用程序** (Application) 日志中，而不是任何中央服务器中。

   ![](img_121.webp)

5. 你还可以在 DEM 管理控制台中通过单击名为**配置** (Configure) 的功能区按钮来启用变更日志。

   ![](img_122.webp)

6. 切换到名为**版本历史** (Version History) 的选项卡以启用这两个设置。

   ![](img_123.webp)

  - 请注意，**版本历史** (Version History) 会覆盖**记录到磁盘** (Logging to disk)。

    ![](img_124.webp)

    ![](img_125.webp)

7. DEM 管理控制台中的每个配置项在记录更改后都会显示一个名为**变更日志** (Changelog) 的选项卡。

   ![](img_126.webp)

   ![](img_127.webp)

<a id="persona"></a>

### Persona 配置

本节不适用于远程桌面会话主机、即时克隆或较新版本的 Windows 10。它也不适用于 Horizon 2006 (8.0) 及更高版本。

如果你使用 Dynamic Environment Manager，请跳过本节。

1. 验证 Horizon Agent 与域控制器之间，以及 Horizon Agent 与 Persona Management Repository 之间已启用 ICMP。
2. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
3. 编辑应用于虚拟桌面（而非远程桌面会话主机）的某个 **Horizon Agent Persona** GPO。

   ![](img_128.webp)

4. 配置以下 GPO 设置：
  - Administrative Templates | System | **User Profiles**
    - **Add the Administrators security group to roaming user profiles** = 已启用
    - **Do not check for user ownership of Roaming Profile Folders** = 已启用
5. 转到 **Computer Configuration | Policies | Administrative Templates | VMware View Agent Configuration | Persona Management | Roaming & Synchronization**。
6. 在右侧，双击 **Manage user persona**。

   ![](img_129.webp)

7. 启用该设置。它默认为 10 分钟。单击**确定** (OK)。

   ![](img_130.webp)

8. 双击 **Persona repository location**，并启用该设置。
9. 输入为 Persona 创建的文件共享路径。追加 **%username%**。
10. 勾选 **Override Active Directory user profile path** 旁的复选框。单击**确定** (OK)。

    ![](img_131.webp)

11. 双击 **Roam local settings folders**，并启用它。单击**确定** (OK)。

    ![](img_132.webp)

12. 双击 **Files and folders excluded from roaming**，并启用它。然后单击**显示** (Show)。

    ![](img_133.webp)

13. 输入下面显示的值，然后单击两次**确定** (OK)。
    $Recycle.Bin
    Tracing
    AppData\LocalLow
    AppData\Local\GroupPolicy
    AppData\Local\Packages
    AppData\Local\Microsoft\Office\15.0\Lync\Tracing
    AppData\Local\Microsoft\Windows\Temporary Internet Files
    AppData\Local\Microsoft\Windows\Burn
    AppData\Local\Microsoft\Windows\CD Burning
    AppData\Local\Microsoft\Windows Live
    AppData\Local\Microsoft\Windows Live Contacts
    AppData\Local\Microsoft\Terminal Server Client
    AppData\Local\Microsoft\Messenger
    AppData\Local\Microsoft\OneNote
    AppData\Local\Microsoft\Outlook
    AppData\Local\Windows Live
    AppData\Local\Temp
    AppData\Local\Sun
    AppData\Local\Google\Chrome\User Data\Default\Cache
    AppData\Local\Google\Chrome\User Data\Default\Cached Theme Images
    AppData\Local\Google\Chrome\User Data\Default\JumpListIcons
    AppData\Local\Google\Chrome\User Data\Default\JumpListIconsOld
    AppData\Roaming\Sun\Java\Deployment\cache
    AppData\Roaming\Sun\Java\Deployment\log
    AppData\Roaming\Sun\Java\Deployment\tmp
14. 双击 **Files and folders excluded from roaming (exceptions)**，并启用它。然后单击**显示** (Show)。

    ![](img_134.webp)

15. 输入下面显示的例外项，并单击两次**确定** (OK)。
    AppData\LocalLow\Sun\Java\Deployment\security\exception.sites
    AppData\LocalLow\Sun\Java\Deployment\security\trusted.certs
    AppData\LocalLow\Sun\Java\Deployment\deployment.properties
16. 将 **%AppData%\Thinstall** 配置为要在后台下载的文件夹。如果你使用 Thinapp，这将加快 Thinapp 的启动时间。

    ![](img_135.webp)

<a id="rdsprofiles"></a>

### RDS 漫游配置文件

本节适用于远程桌面会话主机，而非虚拟桌面。

如果你使用 Dynamic Environment Manager 或 FSLogix，请跳过本节。

1. 编辑 **Horizon Agent RDS Farm1 Profiles** GPO。

   ![](img_136.webp)

2. 配置以下 GPO 设置。
  - Administrative Templates | **System | User Profiles**
    - **Add the Administrators security group to roaming user profiles** = 已启用
    - **Delete cached copies of roaming profiles** = 已启用
    - **Do not check for user ownership of Roaming Profile Folders** = 已启用
3. 转到 **Computer Configuration**| Policies | Administrative Templates |**Windows Components | Remote Desktop Services | Remote Desktop Session Host | Profiles**。
4. 在右侧，打开设置 **Set path for Remote Desktop Services Roaming User Profile**。

   ![](img_137.webp)

5. 启用该设置并输入文件共享路径。不要追加 %username%。

   ![](img_138.webp)

6. 如果你尚未在父 OU 中执行此操作，请按照 [https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#computer](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#computer) 中的详细说明配置远程桌面服务设置。
7. 如果你希望为远程桌面会话主机会话启用 Aero 样式，请转到 **User Configuration**| Policies | Administrative Templates |**Control Panel | Personalization**。
8. 打开设置 **Force a specific visual style file**。

   ![](img_139.webp)

9. 启用该设置并输入以下路径：%windir%\resources\Themes\Aero\aero.msstyles

   ![](img_140.webp)

10. VMware 建议按照 [https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#runonce](https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#runonce) 中的详细说明启用 RunOnce。

<a id="horizonagentsettings"></a>

### Horizon Agent 设置

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 在左侧，展开 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration**。单击 **Agent Configuration**。
4. Horizon 2306 及更高版本有一个名为 **Allow FIDO2 authenticator access** 的设置。将其与 **FIDO2 allow list** 结合使用，后者默认仅允许 Chrome、Edge 和 Firefox。

   ![](img_141.webp)

   ![](img_142.webp)

5. RDSH 空闲计时器使用 [Microsoft RDSH GPO 设置](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#rdstimers) 进行配置，并非 Horizon 专用。Horizon 2106 及更高版本的 GPO 模板在 **Omnissa Horizon Agent Configuration** 节点中提供了 RDS 计时器，或者你可以在标准的 Microsoft Remote Desktop Session Host 节点中配置 RDS 计时器。这两组 GPO 设置设置的是相同的注册表值。

   ![](img_143.webp)

6. Horizon 7.10 及更高版本为虚拟桌面提供了 **Idle Time Until Disconnect (VDI)**。此设置不适用于 RDSH。

   ![](img_144.webp)

7. 在 Horizon 7.10 或更高版本中，你可以使用组策略为虚拟桌面配置 **Disconnect Session Time Limit**。此 GPO 设置会覆盖池设置 **Logoff after Disconnect**。

   ![](img_145.webp)

8. Horizon 2106 及更高版本有一个 **Screen-capture blocking** 设置。此设置可在 GPO 的计算机部分和用户部分中使用。用户部分会覆盖计算机部分。

   ![](img_146.webp)

  - **Screen-capture blocking** 需要 Horizon Agent 2106 和 Horizon Client 2106 (8.3)。要阻止较旧的 Horizon Client 连接，请在 Horizon Console 中转到 **Settings** > **Global Settings**。在右侧有一个名为 **Client Restriction Settings** 的选项卡。单击 **Edit**。勾选各个客户端操作系统的复选框，并输入 **8.3.0** (2106) 作为要求的最低版本。

    ![](img_147.webp)

    ![](img_148.webp)

9. Horizon 2303 及更高版本有一个名为 **Screen-capture For Media Offloaded Solution** 的设置。此设置会在 Horizon Client 工具栏中添加一个**截屏** (Print Screen) 按钮。按下后，截图会保存到远程桌面上的**图片** (Pictures) 文件夹中。此功能的优势在于它可以捕获 Teams 重定向、多媒体重定向、多显示器和水印。

   ![](img_149.webp)

   ![](img_150.webp)

   ![](img_151.webp)

   ![](img_152.webp)

10. Horizon 2111 及更高版本有一个 **Key Logger Blocking** 设置。此设置可在 GPO 的计算机部分和用户部分中使用。用户部分会覆盖计算机部分。使用 **Client Restriction Settings** 阻止早于 2111 的 Horizon Client 连接。

    ![](img_153.webp)
<a id="pcoip"></a>

### PCoIP 配置

Steve Dunne：

- [Horizon View 6 PCoIP – WAN, Limited Bandwidth, Optimise, Tune](http://www.virtuallyvirtuoso.com/horizon-view-6-pcoip-tune-limited-bandwidth/) 包含 PCoIP 优化设置及其通过 WAN 模拟器得到的结果。
- [PCoIP Sizing and What’s New from VMworld 2013\2014](http://www.virtuallyvirtuoso.com/pcoip-sizing-and-whats-new-vmworld-2013-2014/)

以下是一些通用的 PCoIP 优化设置：

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 在左侧，展开 **Computer Configuration** | Policies | Administrative Templates | **PCoIP Session Variables**。单击 **Overridable Administrator Defaults**。
4. 在右侧，双击 **Configure clipboard redirection**。

   ![](img_154.webp)

  - 启用该设置，然后选择 **Enabled in both directions**。单击**确定** (OK)。

    ![](img_155.webp)

5. Horizon 7.6 及更高版本有一个 **Configure clipboard audit** 设置，用于在 Agent 的事件查看器中审核任何从 Agent 到 Client 的剪贴板复制/粘贴操作。

   ![](img_156.webp)

   ![](img_157.webp)

6. Horizon 7.7 及更高版本有一个名为 **Configure drag and drop direction** 的设置。

   ![](img_158.webp)

   ![](img_159.webp)

7. Horizon 7.9 及更高版本具有 **Configure drag and drop format**（每种格式的拖放方向）和 **Configure drag and drop size threshold** 设置。

   ![](img_160.webp)

   ![](img_161.webp)

   ![](img_162.webp)

8. Horizon 7.0.2 及更高版本能够筛选特定的剪贴板格式。

   ![](img_163.webp)

9. 双击 **Configure the PCoIP session audio bandwidth limit**。对于 WAN 连接用户，Omnissa 建议将其设置为 **100 – 150**，或者你可以从 **300** Kbps 开始并根据需要降低。

   ![](img_164.webp)

<a id="rtav"></a>

### 实时音视频 (Real-Time Audio-Video)

Omnissa 已验证 Horizon 7.9 的实时音视频功能与 Microsoft Teams 配合使用。以下是规模建议：

- 已发布桌面配置的最低设置为 4vCPU 4GB RAM
- RTAV 视频分辨率配置为 640 x 480p

实时音视频 (RTAV) 是安装 Horizon Agent 时可选的一个选项。为了确保音频由 RTAV 而不是 USB 重定向捕获，请从 USB 重定向中排除音频，具体说明将在下一节中介绍。

要配置 RTAV 视频分辨率，请执行以下操作：

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 展开 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration**，展开 **View RTAV Configuration**，然后单击 **View RTAV Webcam Settings**。
4. 在右侧，双击 **Resolution – Default image resolution height in pixels**

   ![](img_165.webp)

5. 启用该设置并将其设置为 480 像素。单击**确定** (OK)。

   ![](img_166.webp)

6. 在右侧，双击 **Resolution – Default image resolution width in pixels**。

   ![](img_167.webp)

7. 启用该设置并输入 **640**。单击**确定** (OK)。

   ![](img_168.webp)

8. 还有两个用于**最大** (Max) 高度和宽度的 GPO 设置。如果未配置这些设置，则没有最大值限制。

<a id="usbredirection"></a>

### USB 重定向设置

VMware 技术白皮书 [USB Device Redirection, Configuration, and Usage in View Virtual Desktops](https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/techpaper/vmware-horizon-view-usb-device-redirection.pdf) 详细介绍了以下内容：

- PCoIP 零客户端使用 PCoIP 虚拟通道进行 USB 传输。无需额外的网络端口。
- 所有其他 PCoIP 客户端（包括 Windows、Mac 等）在 Horizon Client 和 Horizon Agent 之间使用 TCP 32111。
- 如果启用了安全隧道 (Secure Tunnel)，则 USB 流量会通过 TCP 443 发送到 Horizon Security Server。然后通过 32111 转发到 Horizon Agent。
- 跨 WAN 的 USB 性能可能较慢。
- 网络摄像头仅支持通过 RTAV（实时音视频）使用。
- 对于大多数 WAN 而言，USB3 占用的带宽过多。Horizon Agent 6.0.1 和 Horizon Client 3.1 支持 USB3。
- Linux 客户端不允许你选择 USB 设备，而是重定向所有 USB 设备。
- 可以筛选 USB 设备重定向。多接口 USB 设备可以被拆分。有关详细信息，请参阅技术白皮书。
- 在 Horizon 6.1 和 Horizon Client 3.3 中，USB 存储设备可以重定向到远程桌面会话主机。
- **Client Downloadable only** GPO 设置在 Horizon Client 首次连接到 Horizon Agent 时会下载到 Horizon Client。
- Horizon Agent 上的 USB GPO 设置可以覆盖或合并 Horizon Client USB GPO 设置。合并意味着如果存在 Horizon Client 设置，则忽略 Horizon Agent 设置。
- **Exclude All Devices** 设置会被其他 **Include** 覆盖
- USB 重定向日志位于 **%PROGRAMDATA%\VMware\VDM\logs\debug-*.txt**。查找 **<vmware-view-usbd>**
- 如何在 Windows、Mac 和 Linux 上配置 USB 重定向规则。

如果你打算使用实时音视频功能，请禁用音频和视频的 USB 重定向，以便改为通过优化的虚拟通道进行访问。RTAV 和 USB 重定向不适用于远程桌面会话主机。

你也可以使用此过程来阻止 USB 存储设备被映射。

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 展开 **Policies | Administrative Templates | Omnissa Horizon Agent Configuration** 并单击 **Horizon USB Configuration.**
4. 在右侧，双击 **Exclude Device Family**。

   ![](img_169.webp)

5. 将选择更改为**已启用** (Enabled)。
6. 输入 **o:audio-in;o:video.**
7. 如果你想阻止 USB 存储设备，请将 **o:storage** 添加到列表中。单击**确定** (OK)。

   ![](img_170.webp)

<a id="htmlblast"></a>

### Blast 设置

完整版 Horizon Client 4.0 及更高版本在使用 Blast 连接到 Horizon 7 Agent 时可以使用 UDP。

- Omnissa Tech Zone [VMware Blast Extreme Optimization Guide](https://techzone.omnissa.com/resource/vmware-blast-extreme-optimization-guide)
- VMware 博客文章 [Deep Dive into VMware Horizon Blast Extreme Adaptive Transport](https://blogs.vmware.com/euc/2017/09/deep-dive-horizon-blast-extreme-adaptive-transport.html) – **Blast Extreme Adaptive Transport** 在 VMware Horizon View 7.1 和 Horizon Client 4.4 中默认启用。如果客户端从隔离区 (DMZ) 之外连接，你还需要 VMware Unified Access Gateway（而非 Security Server）才能充分利用新传输方式。自适应传输会自动检测网络是否支持 UDP，如果 UDP 不可用，则会回退到旧版 Blast TCP。

Blast 默认仅允许从客户端到服务器的剪贴板重定向。可以在组策略中更改此设置。

如果你希望在 HTML5 Blast 中进行文件传输，则必须配置从服务器到客户端（或双向）的剪贴板重定向。

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 在 Horizon 2012 (8.1) 及更高版本中，展开 Computer Configuration | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration**，然后单击 **Clipboard Redirection**。
  1. 在早于 Horizon 2012 (8.1) 的版本中，展开 **Policies | Administrative Templates**，然后单击 **VMware Blast**。
4. 在右侧，双击 **Configure clipboard redirection**。

   ![](img_171.webp)

  - 启用该设置，然后做出选择。单击**确定** (OK)。

    ![](img_172.webp)

5. Horizon 7.6 及更高版本有一个 **Configure clipboard audit** 设置，用于在 Agent 的事件查看器中审核任何从 Agent 到 Client 的剪贴板复制/粘贴操作。

   ![](img_173.webp)

   ![](img_174.webp)

6. Horizon 7.7 及更高版本有一个用于 **Configure drag and drop direction** 的设置。在 Horizon 2012 (8.1) 及更高版本中，它位于单独的 **Omnissa Horizon Agent Configuration** | **Drag and Drop** 节点下，而不是 **VMware Blast** 下。

   ![](img_175.webp)

   ![](img_176.webp)

7. Horizon 7.9 及更高版本具有 **Configure drag and drop format**（每种格式的拖放方向）和 **Configure drag and drop size threshold** 设置。在 Horizon 2012 (8.1) 及更高版本中，它位于单独的 **Omnissa Horizon Agent Configuration** | **Drag and Drop** 节点下，而不是 **VMware Blast** 下。

   ![](img_177.webp)

   ![](img_161.webp)

   ![](img_162.webp)

8. 在 **Horizon Blast** 节点中，Horizon 2212 及更高版本有一个名为 **Blast Optimizer** 的设置，可调整多个设置以获得更好的用户体验或更好的性能。

   ![](img_178.webp)

   ![](img_179.webp)

9. Horizon 2312 及更高版本支持 **Build to Lossless**。

   ![](img_180.webp)

10. Horizon 2303 及更高版本有一个名为 **Cursor Warping** 的设置，当在远程 Agent 中检测到突然的光标移动时，会移动客户端鼠标。

    ![](img_181.webp)

    ![](img_182.webp)

11. Horizon 7.6 及更高版本具有为 Blast 协议添加 DSCP 标记的设置。请参阅 Omnissa Docs 中的 [VMware Blast Policy Settings](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/BlastPolicySettings.html)。

    ![](img_183.webp)

12. 在右侧，双击 **UDP Protocol**。

    ![](img_184.webp)

13. 你可以选择性地启用 UDP 协议。单击**确定** (OK)。

    ![](img_185.webp)

14. Horizon 7.4 引入了 **H.264 High Color Accuracy** 设置。

    ![](img_186.webp)

    ![](img_187.webp)

15. Horizon 7.0.2 及更高版本有一个用于 **H.264 Quality** 级别的设置。

    ![](img_188.webp)

    ![](img_189.webp)

16. 如果你启用了 UDP 协议，请在你的主映像上重新启动计算机，以便其读取 GPO 设置。查看文件 **C:\ProgramData\Omnissa\Horizon Blast\Blast-Service.log** 以确保 UDP 已启用。如果没有，请再次重新启动计算机。启用后，为主映像创建快照并将其推送至你的池。

    ![](img_190.webp)

    ![](img_191.webp)

<a id="watermark"></a>

### 水印 (Watermark)

Horizon 2006 (8.0) 及更高版本具有水印功能。它同时适用于应用程序和桌面。

![](img_192.webp)

有关此功能的限制，请参阅 Omnissa Docs 中的 [Configuring a Digital Watermark](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/ConfiguringaDigitalWatermark.html)。

1. 确保已安装 Horizon 2006 或更高版本的 GPO 模板。
2. 编辑 **Horizon Agent All Users Settings** GPO。这是一个用户 GPO 设置，因此请确保在计算机设置 GPO 中启用了 GPO 环回处理 (Loopback Processing)。

   ![](img_193.webp)

3. 转到 **User Configuration** | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration** | **Watermark**。
4. 编辑设置 **Watermark Configuration**。

   ![](img_194.webp)

5. 查看**帮助** (Help) 文本以了解该设置的说明。

   ![](img_195.webp)

<a id="teams"></a>

### Teams 优化

Horizon Agent 2006（或更高版本）和 Horizon Client 2006（或更高版本）可以将 Microsoft Teams 媒体（音频/视频）卸载到客户端设备。Horizon 7.13 配合 Horizon Client 5.5 可以将 Microsoft Teams 媒体（音频/视频）卸载到客户端设备。

较新版本的 Horizon 支持更多 Teams 功能：

- Horizon 2312 (8.12) 及更高版本支持模糊背景、选择效果或选择可用的背景图像。
- Horizon 2306 (8.10) 及更高版本支持 simulcast，即允许多个流以多种分辨率传输。
- Horizon 2303 (8.9) 及更高版本支持在 VDI 和 RDSH 桌面会话中进行单个应用程序共享。
- Horizon 2203 (8.5) 及更高版本支持授予和接管屏幕共享控制权。
- Horizon 2106 (8.3) 及更高版本除 Windows 客户端外，还可以卸载到 Linux 和 Mac 客户端。
- E911 和基于位置的路由仅需要 Mac 客户端（2111 及更高版本）和 Windows 客户端（5.5.4 及更高版本；2111 及更高版本）。不支持 Linux 客户端。

在 Horizon 2212 及更高版本中，Teams 优化默认启用。在较旧的 Horizon 中，它默认禁用。有关要求和限制，请参阅 Omnissa Docs 中的 [Configuring Media Optimization for Microsoft Teams](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/MediaOptimizationforMicrosoftTeams.html)。

1. 确保已安装 Horizon 7.13 或 Horizon 2006 或更高版本的 GPO 模板。
2. 编辑 **Horizon Agent Computer Settings** GPO。

   ![](img_196.webp)

3. 转到 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Agent Configuration** | **VMware HTML5 Features** | **Horizon WebRTC Redirection Features**。
4. 编辑设置 **Enable Media Optimization for Microsoft Teams**。

   ![](img_197.webp)

5. 将其设置为**已启用** (Enabled)。

   ![](img_198.webp)

<a id="html5redirection"></a>

### 浏览器内容重定向 (Browser Content Redirection)

浏览器内容重定向会将浏览器内容重定向为由客户端计算机渲染，而不是由 Horizon Agent 计算机渲染。Horizon 2106 及更高版本中的浏览器内容重定向同时支持 Chrome 和 Edge。[HTML5 Multimedia Redirection](https://docs.vmware.com/en/VMware-Horizon/2309/horizon-remote-desktop-features/GUID-6A68ECA4-6B9C-43C5-B437-D39B71005BAD.html) 是较早的功能。请参阅 [Omnissa Docs](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/ConfiguringBrowserContentRedirection.html)。

1. 编辑一个应用于 Horizon Agent 的 GPO。
2. 展开 **Computer Configuration**，展开 **Administrative Templates**，展开 **Omnissa Horizon Agent Configuration**，然后单击 **Horizon HTML5 Features**。
3. 在右侧，启用 **Enable Horizon HTML5 Features** 设置。此设置仅在 Horizon 7.10 及更高版本中可用。

   ![](img_199.webp)

   ![](img_200.webp)

4. 在 Horizon 7.10 及更高版本中：
  1. 在左侧，在 **Horizon HTML5 Features** 下，单击 **Horizon Browser Redirection**。
  2. 在右侧，启用 **Enable Horizon Browser Redirection** 设置。

     ![](img_201.webp)

  3. 同时启用 **Enable Browser Redirection feature for Microsoft Edge (Chromium) Browser** 设置。此设置需要 Horizon 2106 (8.3) 或更高版本。

     ![](img_202.webp)

  4. 在右侧，配置 **Enable URL list for VMware Browser Redirection** 设置。

     ![](img_203.webp)

  5. 启用该设置并单击**显示** (Show)。

     ![](img_204.webp)

  6. 添加你希望由客户端渲染的 URL 列表。在路径中使用通配符。

     ![](img_205.webp)

5. 较早的功能是 **HTML5 Multimedia Redirection**，你可以选择性地启用它。请参阅 Omnissa Docs 中的 [Configuring HTML5 Multimedia Redirection](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/ConfiguringHTML5MultimediaRedirection.html)。

   ![](img_206.webp)

   ![](img_207.webp)

6. 如果尚未安装 Edge GPO 模板，请安装它们。
7. 在组策略的计算机部分或用户部分中，展开 **Policies**，展开 **Administrative Templates**，展开 **Microsoft Edge**，然后单击 **Extensions**。
8. 在右侧，双击 **Control which extensions are installed silently** 设置。

   ![](img_208.webp)

  1. 启用该设置并单击**显示** (Show)。

     ![](img_209.webp)

  2. 对于 Horizon 7.10 及更高版本中的 **Horizon Browser Redirection**，输入以下内容：demgbalbngngkkgjcofhdiiipjblblob;https://clients2.google.com/service/update2/crx

     ![](img_210.webp)

  3. 对于 Horizon 7.3 及更高版本中较早的 **HTML5 Multimedia Redirection**，输入以下内容。你可以使用任一扩展，但不能同时使用两者。如果同时启用两个扩展，它们会相互冲突。ljmaegmnepbgjekghdfkgegbckolmcok;https://clients2.google.com/service/update2/crx

     ![](img_211.webp)

  4. 当你登录到 Horizon Agent 会话时，该扩展应会自动添加到 Edge。

     ![](img_212.webp)

9. 如果尚未安装 Chrome GPO 模板，请安装它们。
10. 在组策略的计算机部分或用户部分中，展开 **Policies**，展开 **Administrative Templates**，展开 **Google**，展开 **Google Chrome**，然后单击 **Extensions**。
11. 在右侧，双击 **Configure the list of force-installed apps and extensions** 设置。

    ![](img_213.webp)

  1. 启用该设置并单击**显示** (Show)。

     ![](img_214.webp)

  2. 对于 Horizon 7.10 及更高版本中的 **Horizon Browser Redirection**，输入以下内容：demgbalbngngkkgjcofhdiiipjblblob;https://clients2.google.com/service/update2/crx

     ![](img_215.webp)

  3. 对于 Horizon 7.3 及更高版本中较早的 **HTML5 Multimedia Redirection**，输入以下内容。你可以使用任一扩展，但不能同时使用两者。如果同时启用两个扩展，它们会相互冲突。ljmaegmnepbgjekghdfkgegbckolmcok;https://clients2.google.com/service/update2/crx

     ![](img_216.webp)

  4. 当你登录到 Horizon Agent 会话时，该扩展应会自动添加到 Chrome。

     ![](img_217.webp)

12. 当你导航到所配置 URL 列表中的某个 URL 时，如果重定向功能正常工作，则 Chrome 扩展将显示 **REDR**。

    ![](img_218.webp)

    ![](img_219.webp)

13. 并且你会在客户端看到 **HTML5VideoPlayer.exe**。

    ![](img_220.webp)

<a id="uncredirection"></a>

### UNC 路径重定向

Horizon 2209 及更高版本可以在 Outlook 中将网络链接从 Agent 重定向到 Client，或从 Client 重定向到 Agent。

1. 如果尚未安装 Horizon 2209 或更高版本的 GPO ADMX 文件，请安装它们。
2. 在 GPO 的计算机部分中，在 **Computer Configuration | Policies | Administrative Templates** 下找到设置，然后单击 **Horizon UNC Path Redirection**。

   ![](img_221.webp)

3. 首先通过设置 **Enable UNC Path Redirection** 来启用该功能。
4. 然后配置 **UNC Path Redirection Filter Rule**。对于 Agent 到 Client，请在 **Client Rules** 框中添加路径。其他框用于 Client 到 Agent。Omnissa Docs 详细说明了所支持的[正则表达式 (Regular Expressions)](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2406/page/RegularExpressionRulesThatUNCPathRedirectionSupports.html)。

   ![](img_222.webp)

5. 安装 Horizon Agent 2209 或更高版本时，请在命令行中添加 `/v ENABLE_UNC_REDIRECTION=1`。

   ![](img_223.webp)

6. 安装 Horizon Client 2209 或更高版本时，请在命令行中添加 `/v ENABLE_UNC_REDIRECTION=1`。

   ![](img_224.webp)

<a id="urlredirection"></a>

### URL 内容重定向

[URL Content Redirection](https://docs.vmware.com/en/VMware-Horizon/2209/horizon-remote-desktop-features/GUID-AD2CA3C1-6C93-491F-B199-1FD8C23271B9.html) 允许将 Web 浏览器 URL 从 Agent 重定向到 Client，或从 Client 重定向到 Agent。此功能需要：

- 在 Horizon Agent 上通过命令行安装 URL Redirection 组件。
- 在 Horizon Client 上通过命令行安装 URL Redirection 组件。
- 如果 Horizon Client 安装在 Horizon Agent 计算机上，你可以为其中一方安装 URL Redirection，但不能同时为两者安装。
- 仅限 Internet Explorer 9 或更高版本
- GPO 设置

URL Redirection GPO 设置根据重定向的源同时适用于 Horizon Agent 和 Horizon Client。对于 Agent 到 Client 的重定向，请编辑应用于 Horizon Agent 的 GPO。对于 Client 到 Agent 的重定向，请编辑应用于 Horizon Client 的 GPO。

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 展开 **Computer Configuration | Policies | Administrative Templates** 并单击 **Horizon URL Redirection**。
3. 在右侧，双击 **IE policy: Automatically enable URL Redirection plugin**，并启用它。如果你不配置此项，则用户需要手动激活 IE 加载项。

   ![](img_225.webp)

4. 在右侧，双击 **Url Redirection Enabled** 并启用该设置。设置描述称其默认启用，但实际上并非如此。

   ![](img_226.webp)

5. 在右侧，双击 **Url** **Redirection Protocol ‘http’**。

   ![](img_227.webp)

6. 对于 Agent 到 Client，配置 **clientRules** 和 **agentRules**。clientRules 会从 Agent 重定向到 Client。但是，agentRules 会覆盖 clientRules。这使你可以将每个 URL 重定向到 Client，同时将某些 URL 保留在 Agent 上。用分号分隔多个规则。

   ![](img_228.webp)

7. 对于 Client 到 Agent，配置 **agentRules**。任何匹配的内容都将被重定向到可通过 **brokerHostname** 访问的 **remoteItem**（已发布图标的名称）。

   ![](img_229.webp)

8. 在应用于已启用环回处理 (Loopback Processing) 的 Horizon Agent 的 GPO 的**用户** (User) 部分中，Horizon 7.4 添加了一个新的策略设置，用于在 Chrome 中自动安装 URL Content Redirection 扩展。此设置应同时应用于 Horizon Agent 和 Horizon Client。

   ![](img_230.webp)

   ![](img_231.webp)

<a id="collaboration"></a>

### 协作设置

Horizon 7.4 及更高版本具有协作功能，该功能有一些组策略设置。

1. 如果尚未安装 Horizon GPO ADMX 文件，请安装它们。
2. 右键单击 **Horizon Agent Computer Settings** GPO，然后单击**编辑** (Edit)。
3. 展开 **Computer Configuration | Policies | Administrative Templates**，展开 **Omnissa Horizon Agent Configuration**，然后单击 **Collaboration**。

   ![](img_232.webp)

   ![](img_233.webp)

4. 在右侧，你可以配置诸如**被邀请协作者的最大数量** (Maximum number of invited collaborators) 等设置。上限为 10。

   ![](img_234.webp)

<a id="lockdown"></a>

## 用户锁定设置

编辑 **Horizon Agent Non-Admin Users** GPO，并按照 [https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#lockdown](https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#lockdown) 中的详细说明配置设置。

![](img_235.webp)

<a id="appsettings"></a>

## 用户应用程序设置

编辑 Horizon All Users GPO，并按照 [https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#ie](https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#ie) 和 [https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#office2013](https://www.carlstalhood.com/group-policy-objects-vda-user-settings/#office2013) 中的详细说明配置应用程序设置（Internet Explorer、Office 等）。

<a id="redirected"></a>

## 重定向的配置文件文件夹

除了漫游配置文件之外，还请按照 [https://www.carlstalhood.com/citrix-profile-management/#redirected](https://www.carlstalhood.com/citrix-profile-management/#redirected) 中的详细说明配置重定向的配置文件文件夹。任何被重定向的内容都不会由 Persona、RDS 配置文件或 DEM 复制到本地。

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
