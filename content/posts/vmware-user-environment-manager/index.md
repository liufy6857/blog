---
title: "Omnissa Dynamic Environment Manager (DEM) 2503"
date: 2015-09-08T14:08:00
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "DEM", "动态环境管理", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 4
aliases:
---
从 9.9 版本开始，User Environment Manager（UEM）已更名为 Dynamic Environment Manager（DEM）。

本文适用于所有 Dynamic Environment Manager（即 User Environment Manager）版本，包括 DEM 2312 (10.12) ESB、DEM 2212 (10.8) ESB、DEM 2111 ESB (10.4) 以及 DEM 9.9 (ESB)。

- 变更日志
- 升级
- 安装前提条件
- 本地配置文件
- DEM Console 安装
- 配置 Dynamic Environment Manager
  - DEM 许可
  - 版本历史
  - Horizon Smart Policies
  - 应用程序阻止
  - 权限提升
  - 计算机设置
- 个性化与 DEM 模板
- 其他 DEM 配置
- DEM Application Profiler
- DEM Support Tool

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2025 年 4 月 18 日 – 更新了 [DEM 2503（即 10.15）](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1014-ENTERPRISE&productId=1552&rPId=118871) 的安装说明
- 2025 年 1 月 11 日 – 版本历史
- 2023 年 10 月 28 日 – Horizon Smart Policies – DEM 2309 新增 FIDO2 和 Storage Drive
- 2023 年 4 月 1 日 – DEM Console 2303 中的搜索按钮
- 2022 年 4 月 11 日 – 为 2203 及更高版本新增了[许可](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2203/com.vmware.dynamic.environment.manager-adminguide/GUID-EB74D74B-FCD8-4DFD-A883-9F8E1B8EB3FF.html)章节。
- 2021 年 6 月 18 日 – 新增来自 Omnissa 83679 的信息：[Dynamic Environment Manage(DEM) User File Type Association(FTA) Delay in Applying after Login](https://kb.omnissa.com/s/article/83679)。

<a id="upgrade"></a>

### 升级

如果您是全新安装，请跳到安装前提条件章节。

升级现有 DEM 或 UEM 安装时，请先在 Horizon Agent 上[升级 FlexEngine](https://www.carlstalhood.com/vmware-horizon-7-master-virtual-desktop/#uem)。

最新的 FlexEngine 仍然可以解析来自旧版 DEM Console 的 INI 文件。在客户端（FlexEngine）升级完成后，您可以升级管理控制台，从而启用新选项（例如权限提升等）；这些选项在启用后，可以被升级后的客户端（FlexEngine）正确解析。之后更新 ADMX 文件。

DEM 2203 及更高版本将 FlexEngine 许可迁移到了配置共享和 DEM Console。如果您要升级现有的 FlexEngine，则旧许可证将继续有效。新的 FlexEngine 需要采用新的许可配置方法。

<a id="prereqs"></a>

### 安装前提条件

在执行本页详述的步骤之前，请确保您已创建 [DEM 文件共享](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#filesharessummary)、导入 [DEM GPO ADMX 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uemtemplates)、创建[适用于 Horizon 的 GPO](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#creategpos)，并[为 Dynamic Environment Manager 配置 Horizon GPO](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)。

![](img_001.webp)

Omnissa Tech Zone [Horizon 环境中的防病毒注意事项](https://techzone.omnissa.com/resource/antivirus-considerations-horizon-environment)：Horizon、App Volumes、User Environment Manager、ThinApp 的排除项

Omnissa Workspace Tech Zone 提供了一份非常出色的 [Dynamic Environment Manager 快速入门教程](https://techzone.omnissa.com/resource/quick-start-tutorial-vmware-dynamic-environment-manager)。它大约有 130 页打印稿。

<a id="mandatory"></a>

### 本地配置文件

用户登录时，DEM 会将配置文件归档恢复到 Windows 配置文件之上，而该 Windows 配置文件通常就是本地配置文件。

如果您的 Horizon Agent 计算机是单用户、非持久性的，并且在注销时重新启动，那么本地配置文件会在注销时被删除。

如果您的 Horizon Agent 计算机是多用户计算机（例如 RDSH），不会每天重新启动，那么您可能需要一个在用户注销时删除本地配置文件的流程。以下是一些可选方案：

- 安排每日运行的 [delprof2.exe](https://helgeklein.com/free-tools/delprof2-user-profile-deletion-tool/) 脚本。
- 更高级的方案是将用户添加到本地 Guests 组，这会使其配置文件在注销时被删除。

<a id="uemconsole"></a>

### DEM Console 安装

在 Horizon 2006（即 8.0）中，所有 Horizon 版本均提供 DEM。DEM 有两个版本，各自拥有不同的下载包和不同的 DEM 功能。

- Horizon 8 (2006+) Enterprise Edition 和 Horizon 7.13 Enterprise Edition 有权使用 [DEM Enterprise Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1013-ENTERPRISE&productId=1538&rPId=118771)，它包含所有功能。
- Horizon 8 (2006+) Standard Edition 和 Horizon 8 Advanced Edition 有权使用 [DEM Standard Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1013-STANDARD&productId=1538&rPId=118770)，它主要限于个人化（Personalization）功能。如果您正在使用 FSLogix Profile Containers，则不需要 DEM Standard Edition。

[DEM 2503 (10.15)](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_dynamic_environment_manager/2503) 是最新版本。

1. DEM 2503 是一个 ESB 版本。
2. 下载 [DEM 2503 (10.15) Enterprise Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1015-ENTERPRISE&productId=1597&rPId=118963)。

   ![](img_002.webp)

3. 同时下载许可证文件。

   ![](img_003.webp)

4. 如果要升级，在所有 DEM Agent 升级完成之前，不要升级 DEM Console。
5. 在您的管理员计算机上，运行下载的 **Omnissa Dynamic Environment Manager 2503 10.15 x64.msi**。

   ![](img_004.webp)

6. 在 *Welcome to the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，勾选 **I accept** 旁边的复选框，然后单击 **Next**。

   ![](img_005.webp)

7. 在 *Destination Folder* 页面中，单击 **Next**。

   ![](img_006.webp)

8. 在 *Choose Setup Type* 页面中，单击 **Custom**。

   ![](img_007.webp)

9. 在 *Custom Setup* 页面中，更改选择项，使其仅选中控制台，然后单击 **Next**。

   ![](img_008.webp)

10. 在 *Ready to install Omnissa Dynamic Environment Manager Enterprise* 页面中，单击 **Install**。

    ![](img_009.webp)

11. 在 *Completed the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，单击 **Finish**。

    ![](img_010.webp)

<a id="configureuem"></a>

### 配置 Dynamic Environment Manager

以下是 Dynamic Environment Manager 主要功能的概要：

- **Personalization**（即导入/导出用户设置）– 将应用程序和 Windows 设置保存到文件共享。这是 Dynamic Environment Manager 的漫游配置文件功能。您可以配置需要保存的文件夹和注册表项。导入/导出可以发生在登录/注销时，或应用程序启动/退出期间。
  - **Pre-configure application settings** – 为特定应用程序配置文件与注册表项，以便用户无需自行配置。一些示例：禁用启动画面、默认保存文件夹位置、数据库服务器名称等。
  - **Self**–**support tool** – 用户可以使用此工具恢复其应用程序设置。
  - DEM Standard Edition 支持所有 Personalization 功能。
- **User Environment** – 配置 Windows 设置，如驱动器映射、资源管理器设置、打印机映射等。这类似于组策略，但提供了显著更多的条件筛选选项。Dynamic Environment Manager 可以配置 ADMX 文件中定义的任何注册表设置。
  - DEM Standard Edition 仅具有有限的 User Environment 设置（例如驱动器映射）。大多数 User Environment 功能需要 DEM Enterprise Edition。
  - DEM 中的大多数设置仅适用于用户，而不适用于计算机。DEM 2006（即 10.0）及更高版本支持 Computer Settings 的 ADMX 模板。在较旧的 DEM 中，请使用组策略配置 Computer Settings。
  - 最佳实践是不要混用 Dynamic Environment Manager 和用户组策略。选择一种工具。如果同一设置在两个位置都进行了配置，则组策略会胜出。
  - UEM 9.6 及更高版本支持将 Windows Server 2019 作为 Operating System 条件。
- [Horizon Smart Policies](https://docs.vmware.com/en/VMware-Horizon/2212/linux-desktops-setup/GUID-9DBB80AF-C78E-45F6-BF41-A48BF8FA6F46.html) – 使用 Horizon 条件（例如客户端 IP）来控制设备映射（例如客户端打印）以及 PCoIP/Blast 带宽配置文件。
- [Privilege Elevation](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2212/com.vmware.dynamic.environment.manager-adminguide/GUID-0B33E3DF-8906-4B75-B262-C598FB660E9E.html)（UEM 9.2 及更高版本）– 允许应用程序以管理员身份运行，即使该用户不是管理员。安装程序也可以被提升权限。

链接：

- [Dynamic Environment Manager (DEM) 文档](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/AboutInstallingandConfiguringDynamicEnvironmentManager.html)可在 Omnissa Docs 中找到。
- Fabian Lenz [让我们排查 User Environment Manager (#UEM) 9.X：如何在安装过程中避免错误](http://vlenzker.net/2016/09/lets-troubleshoot-uem-9-x-how-to-avoid-errors-during-the-installation-and-configuration/)

#### 初始配置（Easy Start）

要执行 Dynamic Environment Manager 的初始配置，请执行以下操作：

1. 从开始菜单启动 DEM Management Console。

   ![](img_011.webp)

2. 输入 [DEMConfig 共享](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#filesharessummary)的路径，然后单击 **OK**。

   ![](img_012.webp)

3. 在功能区中，单击 **Configure**。这些 **Settings** 复选框定义了管理控制台中显示的内容。保持默认设置，然后单击 **OK**。

   ![](img_013.webp)

4. 在 **Personalization** 功能区的最右侧，单击 **Easy Start**。

   ![](img_014.webp)

5. 选择您的 Office 版本，然后单击 **OK**。Office 2019 和 Office 2016 基本相同。

   ![](img_015.webp)

6. 当提示配置项已成功安装时，单击 **OK**。

   ![](img_016.webp)

7. 检查预配置的设置以确保它们可以接受。例如，在名为 **User Environment** 的功能区中，**Shortcuts** 下，Dynamic Environment Manager 可能会创建一个 Wordpad 快捷方式，注明 **(created by VMware UEM)**。您可以选择**禁用**此项或将其删除。

   ![](img_017.webp)

  - [将现有快捷方式批量转换为 Dynamic Environment Manager](https://www.ivandemes.com/bulk-convert-shortcuts-to-dynamic-environment-manager/) – Ivan de Mes
8. 转到名为 **User** **Environment** 的功能区。在左侧展开 **Windows Settings**，然后单击 **Policy Settings**。在右侧，如果存在 **Remove Common Program Groups** 设置，则单击 **Edit**。

   ![](img_018.webp)

  1. 考虑添加一个条件，使其不应用于管理员。

     ![](img_019.webp)

<a id="licensing"></a>

#### DEM 许可

DEM 2203 及更高版本将 FlexEngine Agent 许可迁移到了 DEM Configuration Share 和 DEM Console。

1. 从下载 DEM 的同一位置下载 **Production License File**：[DEM 2312 (10.12) Enterprise Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-1012-ENTERPRISE&productId=1504&rPId=115490)，或 [DEM 2312 (10.12) Standard Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-1012-STANDARD&productId=1504&rPId=115489)。

   ![](img_020.webp)

2. 在 DEM 控制台中，单击左上角的星形图标，然后单击 **License**。

   ![](img_021.webp)

3. 单击 **Manage**。

   ![](img_022.webp)

4. 选择 **License File**，然后选择下载的 **Omnissa-DEM-10.14.0-GA.lic** 文件。

   ![](img_023.webp)

5. 单击 **OK**。

   ![](img_024.webp)

DEM Console 会将许可信息存放在 DEM Configuration Share 文件中 **\general\FlexRepository\AgentConfiguration** 下。

![](img_025.webp)

#### 常用配置

1. DEM 2303 (10.9) 及更高版本具有 **Search** 按钮，可帮助您查找配置文件。

   ![](img_026.webp)

2. 要在 Windows 10 1703 及更高版本中漫游开始菜单：
  1. 转到名为 **Personalization** 的功能区，单击一个文件夹，然后单击 **Create Config File**。

     ![](img_027.webp)

  2. 选择 **Use a Windows Common Setting**，然后单击 **Next**。

     ![](img_028.webp)

  3. 选择 **Windows 10 Start Menu – Windows 10 Version 1703** 及更高版本。此选项仅在较新版本的 DEM 中可用。它应该适用于 Windows Server 2019，但不适用于 Windows Server 2016（其实际版本为 1607）。

     ![](img_029.webp)

  4. 输入文件名。DEM 将为每位用户创建一个使用此名称的 .zip 文件。完成后单击 **Finish**。

     ![](img_030.webp)

3. 您可以在会话重新连接、工作站解锁时或按计划运行 **Triggered Tasks**（DEM 2306 及更高版本）。这对于重新评估 Smart Policies 很有用，详见下文。

   ![](img_031.webp)

  - DEM 2111 及更高版本有一个名为 **App Volumes logon-time apps delivered** 的触发器。它由较旧的 **All AppStacks Attached** 触发器重命名而来。之所以重命名，是因为 App Volumes 2111 支持按需应用程序。

    ![](img_032.webp)

    ![](img_033.webp)

  - DEM 2306 (10.10) 及更高版本具有 Schedule 触发器。

    ![](img_034.webp)

    ![](img_035.webp)

  - 您可以选择预定义的**操作（Actions）**之一，或选择 **Run custom command** 来运行脚本。某些脚本可能需要在 **Privilege Elevation** 下进行额外配置。

    ![](img_036.webp)

4. UEM 9.3 及更高版本有一个设置，可将 Outlook OST 文件存储在 App Volumes 可写卷上。转到名为 **User Environment** 的功能区。右键单击 **App Volumes** 并创建设置。勾选 **Store Offline Outlook Data File (.ost) on writable volume** 旁边的复选框。根据需要配置其他字段。注意：此设置仅适用于新的 Outlook 配置文件。

   ![](img_037.webp)

链接：

- Nigel Hickey [利用 VMware UEM 减少 Microsoft GPO 使用](http://nigelhickey.com/leveraging-vmware-uem-reduce-microsoft-gpo-usage/)：在 UEM 中配置 ADMX 设置。

  ![](img_038.webp)

<a id="versionhistory"></a>

#### 版本历史

DEM 2412 及更高版本具有 **Version History** 功能。

1. 在任意功能区中，单击 **Configure**。

   ![](img_039.webp)

2. 在 **Version History** 选项卡上启用该功能。此功能会覆盖 Configuration Changelog 写入磁盘的日志记录。单击 **OK** 关闭 **Settings** 窗口。

   ![](img_040.webp)

3. DEM 控制台中的每个配置项都有一个 **Version History** 选项卡。您可以单击较旧的版本，然后单击 **Restore** 来还原更改。

   ![](img_041.webp)

<a id="horizonsmartpolicies"></a>

#### Horizon Smart Policies

Horizon Smart Policies 允许您针对外部用户或其他条件控制（例如禁用）Horizon 功能。

1. 在 UEM 9.0 及更高版本中，转到 **User Environment** > **Horizon Smart Policies**，并创建策略。

   ![](img_042.webp)

2. DEM 9.11 拥有扩展的设置列表，可使用 Horizon Smart Policies 进行配置。

   ![](img_043.webp)

3. DEM 2309 (10.11) 及更高版本可以控制 **FIDO2** 和 **Storage drive**。

   ![](img_044.webp)

4. DEM 2306 (10.10) 及更高版本可以控制 **Browser** 内容重定向。

   ![](img_045.webp)

5. UEM 9.8 及更高版本拥有许多 Horizon Smart Policy 设置，包括 **Drag and drop**。

   ![](img_046.webp)

6. 在 **Conditions** 选项卡上，您可以使用任何可用的条件，包括 **Horizon Client Property** 条件。

   ![](img_047.webp)

  - 要检测外部用户，请选择 **Horizon Client Property** > **Client Location** = **External**。UAG 和 Security Server 会将会话的位置设置为 External。

    ![](img_048.webp)

7. 您还可以输入与 **ViewClient_** 注册表项相对应的 Horizon Client Property 条件。在 **Property** 字段中，键入属性名（从属性名中移除 **ViewClient_**）。请参阅 VMware 博客文章 [Enhancing Your VMware Horizon 7 Implementation with Smart Policies](https://blogs.vmware.com/euc/2016/05/vmware-horizon-7-implementation-with-smart-policies.html)。

   ![](img_049.webp)

   ![](img_050.webp)

8. 还有 **Endpoint Platform** 作为策略条件。创建策略，转到 **Conditions** 选项卡，然后选择 **Endpoint Platform** 条件。

   ![](img_051.webp)

9. 某些条件具有 **Matches Regex**。例如 **Endpoint name** 和 Horizon Client Property > **Pool name**。

   ![](img_052.webp)

   ![](img_053.webp)

10. 要在用户重新连接到现有会话时重新应用 Horizon 策略，请转到 **User Environment > Triggered Tasks**，然后单击 **Create**。或者您可以编辑现有的 **Triggered Tasks** 设置之一。

    ![](img_054.webp)

  1. 将 **Trigger** 更改为 **Session Reconnected**。
  2. 将 **Action** 更改为 **User Environment refresh**。选择 **Horizon Smart Policies**，然后单击 **Save**。

     ![](img_055.webp)

<a id="applicationblocking"></a>

#### 应用程序阻止

1. UEM 9.0 新增了 Application Blocking 功能。要启用它，请转到 **User Environment > Application Blocking**，然后单击 **Global Configuration** 按钮。

   ![](img_056.webp)

2. 勾选 **Enable Application Blocking** 复选框。指定条件：当条件为真时，启用 App Blocking。这些条件与其他策略和设置中可用的条件相同。单击 **OK**。

   ![](img_057.webp)

3. 然后，您可以创建 **Application Blocking** 设置，用于指定用户可从中运行可执行文件的文件夹，或允许哪些文件哈希。

   ![](img_058.webp)

4. 您可以添加允许或阻止应用程序的文件夹。这些路径中的任何可执行文件都将被允许或阻止。默认情况下，**Windows** 和 **Program Files**（包括 x86）中的可执行文件是被允许的。

   ![](img_059.webp)

5. UEM 9.1 及更高版本除了文件路径外，还允许使用 **File Hashes**。将 **Type** 设置为 **Hash-based**，单击 **Add**，浏览到一个可执行文件，UEM 将计算哈希并将其添加到列表中。

   ![](img_060.webp)

6. UEM 9.2 及更高版本支持**基于发布者（Publisher-based）**的允许。将 **Type** 设置为 **Publisher-based**，单击 **Add**，浏览到一个可执行文件，UEM 将读取证书并将其添加到列表中。注意：基于哈希和基于发布者的规则的一个挑战是，每当应用程序更新时，策略可能都必须更新。

   ![](img_061.webp)

<a id="privilegeelevation"></a>

#### 权限提升

1. UEM 9.2 新增了 **Privilege Elevation** 功能，该功能允许可执行文件以管理员身份运行，即使使用者不是管理员。要启用它，请转到 **User Environment > Privilege Elevation**，然后单击 **Global Configuration** 按钮。

   ![](img_062.webp)

2. 勾选 **Enable Privilege Elevation** 复选框。指定条件：当条件为真时，启用 Privilege Elevation。这些条件与其他策略和设置中可用的条件相同。
3. 如果您允许安装程序被提升权限，并且也要提升安装程序的子进程，请勾选复选框。此复选框仅适用于安装程序。提升应用程序的子进程是在创建 **Privilege Elevation** 配置设置时启用的。
4. 当应用程序被提升权限时，可能会要求用户允许。此提示旨在告知用户该应用程序具有超出其应有的权限，因此请小心使用该应用程序。单击 **OK**。

   ![](img_063.webp)

5. 然后，您可以创建 **Privilege Elevation** 设置，用于指定应被提升权限的应用程序。应用程序可以通过路径、哈希或发布者证书来指定。这些选项本质上与 Application Blocking 相同。

   ![](img_064.webp)

6. **Path-based user-installed application** 允许您提升安装程序的权限。其他三个选项提升应用程序，但不提升安装程序。
7. **child processes** 复选框适用于应用程序。

   ![](img_065.webp)

8. UEM 9.4 新增了 **Argument-based elevated application**，允许您提升特定的脚本和/或控制面板小程序。

   ![](img_066.webp)

9. 可以启用 [DEM 组策略设置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)，将 Application Blocking 和 Privilege Elevation 都记录到事件查看器

<a id="computersettings"></a>

#### 计算机设置

DEM Enterprise Edition 2006 及更高版本可以部署基于计算机的 ADMX 设置。

- **Domain Computers** 必须对 DEM Config 文件共享具有 **Read** 权限。

必须配置 DEM 2006 及更高版本的 Agent（FlexEngine）以启用计算机设置。您可以在每台 DEM Agent 计算机上配置注册表设置，或者在 DEM Agent 2103 及更高版本中，可以使用安装程序命令行开关。这两者的详细说明均见 Omnissa Docs 中的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html)。

- [组策略首选项](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)可以将这些注册表项推送到 Horizon Agent 计算机。或者您可以手动修改主映像中的注册表。如果使用组策略，请确保该组策略应用于您的主映像。最低注册表值为 **Enabled** 和 **ConfigFilePath**，详见 Omnissa Docs 中的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html)。有关其他注册表值的列表，请参阅 Omnissa Docs 中的 [FlexEngine Configuration for Computer Environment Settings](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/FlexEngineConfigurationforComputerEnvironmentSettings.html)。

  ![](img_067.webp)

- 命令行安装看起来大致如下。命令行安装程序开关会设置与上面所示相同的 **ConfigFilePath** 和 **Enabled** 注册表值。msiexec /i "\\fs01\bin\Omnissa\DEM\Omnissa-DEM-Enterprise-2503-10.15\Omnissa Dynamic Environment Manager Enterprise 2503 10.15 x64.msi" /qn COMPENVCONFIGFILEPATH=\\fs01\DEMConfig\general

  ![](img_068.webp)

执行以下操作以在 DEM Console 中启用 Computer Environment 设置：

1. 在 DEM Management Console 中，在任意功能区的右侧，单击 **Configure**。

   ![](img_069.webp)

2. 在 **General** 选项卡的底部，勾选 **Computer Environment** 旁边的复选框。

   ![](img_070.webp)

3. 添加了一个新的 **Computer Environment** 功能区。DEM 2009 及更高版本具有 **Startup Tasks** 和 **Shutdown Tasks**。

   ![](img_071.webp)

4. 在左侧选中 **ADMX-based Settings** 的情况下，单击功能区中的 **Manage Templates**。

   ![](img_072.webp)

5. 在窗口底部，单击 **Add Folder**。

   ![](img_073.webp)

6. 如果您的 SYSVOL 中有 PolicyDefinitions，则浏览到那里。或者您可以将其指向 **C:\Windows\PolicyDefinitions**。单击 **OK**。

   ![](img_074.webp)

7. 导入成功后单击 **OK**。DEM 已将 .admx 文件复制到 DEM Config 共享中。您可以随时再次运行此操作以更新模板。

   ![](img_075.webp)

8. 在左侧选中 **ADMX-based Settings** 的情况下，单击功能区中的 **Create**。

   ![](img_076.webp)

9. 在底部，单击 **Select Categories**。

   ![](img_077.webp)

10. 选择您的设置所在的类别，然后单击 **OK**。

    ![](img_078.webp)

11. 在窗口顶部单击 **Edit Policies**。

    ![](img_079.webp)

12. 仅显示所选类别的设置。像在组策略中一样配置这些设置。然后关闭窗口。

    ![](img_080.webp)

13. DEM 显示已配置的设置。

    ![](img_081.webp)

14. 在 **Conditions** 选项卡上，您可以添加条件。显然，基于用户的条件不适用于基于计算机的设置。

    ![](img_082.webp)

<a id="templates"></a>

### 个性化与 DEM 模板

Omnissa 提供了一份 Personalization Templates 列表，以简化您的配置。

1. 要在注销时保存用户设置并在登录时恢复，您必须指定要保存的设置。**Easy Start** 在 **Personalization** 功能区上创建了一系列配置。注意：DEM 9.11 为此功能区添加了 **Search** 框。

   ![](img_083.webp)

2. 您可以查看这些设置保存了什么。在名为 **Import** / **Export** 的选项卡上，单击右上角的 **Manage**，然后单击 **Expand**。

   ![](img_084.webp)

  1. 单击 **Yes** 将其展开。

     ![](img_085.webp)

     ![](img_086.webp)

  2. 查看配置后，单击另一个 Personalization 设置，然后单击 **No** 以不保存您的更改。

     ![](img_087.webp)

3. 要在注销时保存更多配置文件设置，请在名为 **Personalization** 的功能区中，选择一个文件夹（或创建新文件夹），然后单击 **Create Config File**。

   ![](img_088.webp)

4. 将出现一个向导。您可以使用内置的 **Windows Common Setting** 或 **Application Templates** 之一。或者您可以创建自己的设置。

   ![](img_089.webp)

   ![](img_090.webp)

   ![](img_091.webp)

  - DEM 9.10 及更高版本具有一个名为 **Default applications – File type associations and protocols** 的 Windows Common Setting。有关详细信息，请参阅 Ivan de Mes 的文章 [Managing File Type Associations (FTA) natively using Dynamic Environment Manager](https://www.ivandemes.com/managing-file-type-associations-fta-natively-using-dynamic-environment-manager/)。

    ![](img_092.webp)

    - 同时启用 GPO 设置 **Do not show the ‘new application installed’ notification**，位于 **Computer Configuration** > Policies > Administrative Templates > **Windows Components** > **File Explorer**。

      ![](img_093.webp)

    - 为避免登录后应用 FTA 的延迟，Omnissa [83679](https://kb.omnissa.com/s/article/83679) 建议将 HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Serialize\**StartupDelayInMSec** (DWORD) = 0。

      ![](img_094.webp)

  - UEM 9.4 及更高版本具有适用于 **Windows 10 Start Menu – Windows 10 1703 and higher** 的 Windows Common Setting

    ![](img_095.webp)

5. 下载[模板](https://community.omnissa.com/forums/forum/258-dem-configuration-templates-migrated/)并导入。
  1. 在 DEM Console 中，在 **Personalization** 选项卡上，单击 **Configure** 按钮以定位您的 DEM Configuration 文件共享。

     ![](img_096.webp)

     ![](img_097.webp)

  2. 将下载的模板解压到 DEM Config Share 中的 **General\Applications** 文件夹。

     ![](img_098.webp)

     ![](img_099.webp)

  3. 下载的模板随后应显示在 **Personalization** 选项卡下的 **Applications** 文件夹中。如果没有看到，请单击 **Refresh Tree** 图标。

     ![](img_100.webp)

6. **DirectFlex** – 为了加快登录速度，请尽可能启用 DirectFlex。DirectFlex 不会在登录期间恢复文件从而延迟登录，而是在用户启动应用程序时按需恢复设置。大多数应用程序配置都可以启用 DirectFlex。但是，Windows 设置（例如开始菜单）应在登录期间加载，而不是在登录后按需加载。

   ![](img_101.webp)

<a id="additionalconfig"></a>

### 其他 DEM 配置

- VMware 博客文章 [VMware User Environment Manager, Part 2: Complementing Mandatory Profiles with VMware User Environment Manager](https://blogs.vmware.com/euc/2017/01/vmware-user-environment-manager-mandatory-profiles-part-2.html) 详细介绍了以下内容：
  - Personalization Settings（漫游哪些设置）
  - Predefined App Settings
  - User Environment Settings（快捷方式、驱动器映射等）
- **Active Directory 属性引用** – DEM 2009 及更高版本支持 Active Directory 属性引用，如 **%{AD$extensionAttribute8}%**\%username%\Archives。
- **ViewClient 属性引用** – DEM 2009 及更高版本支持 **%{ViewClient_propertyName}%** 格式的 ViewClient 属性引用。
- **文件类型关联** – Ivan de Mes [Export/Import File Type Associations (FTA) successfully using UEM](https://www.ivandemes.com/export-import-file-type-associations-fta-successfully-using-uem/) 使用 **GetUserFTA.exe** 和 **SetUserFTA.exe** 在注销和登录时备份并保存文件类型关联。

  ![](img_102.webp)

- **开始菜单** – [Customize Windows 10 Start Menu Layout via UEM and App Volumes](https://communities.vmware.com/thread/541280)。

  ![](img_103.webp)

- **预定义设置** – Fabian Lenz 有一系列关于 UEM 中预定义设置的文章：
  - [预定义设置（基本概念）](http://vlenzker.net/2016/12/vmware-uem-predefined-settings-basic-concepts/)解释了四种类型的预定义设置。

    ![](img_104.webp)

  - [预定义设置 – 深度操作指南（Internet Explorer）](http://vlenzker.net/2016/12/vmware-user-environment-manager-uem-predefined-settings-deep-howto-internet-explorer/)解释了如何使用 Application Profiler 或常规用户 DEM 配置文件归档来创建预定义设置。

    ![](img_105.webp)

  - [预定义设置 – 动态占位符](http://vlenzker.net/2016/12/vmware-user-environment-manager-uem-predefined-settings-dynamic-placeholder/)解释了如何在预定义设置中使用环境变量。

    ![](img_106.webp)

- **ThinApp** – 要将 ThinApp 与 UEM 集成，请配置 DEM 以保存应用程序的设置（例如 AppData、HKCU 注册表项）。您可以使用 Application Profiler 来识别这些设置位置。然后为这些位置配置使用 Merged Isolation Mode 的 ThinApp。同时启用 DirectFlex。

  ![](img_107.webp)

- **Run Once** – Omnissa 2146336 [Run Once 选项与本地用户配置文件结合使用时表现不同](https://kb.omnissa.com/s/article/2146336)：当使用本地用户配置文件时，针对 DEM 配置（例如快捷方式）的 Run Once 选项不起作用。因此，UEM 配置会在每次登录时运行。要解决此问题，请在 DEM XML 配置文件中设置 `RunOnceSpecial` 属性。

User Environment Manager 8.7 及更高版本具有 UEMResult 功能，可让您查看哪些设置已应用于用户。该 .xml 文件仅在注销时更新。要为特定用户启用，请转到用户的 Logs 文件夹并创建一个名为 **UEMResult** 的文件夹。注销时，DEM 将在此文件夹中放置一个 .xml 文件。更多信息请参阅 [Omnissa Docs](https://docs.omnissa.com/bundle/DEMAdminGuideV2406/page/GeneratingReportsAboutFlexConfigurationFilesandUserEnvironmentSettings.html)。

![](img_108.webp)

来自 Omnissa 2113514 [Enabling debug logging for a single user in Omnissa Dynamic Environment Manager](https://kb.omnissa.com/s/article/2113514)：要将 FlexEngine 配置为针对单个用户记录调试级别的日志，请在此用户标准日志文件所在的同一文件夹中创建一个空的 FlexDebug.txt 文件。这会触发 FlexEngine 针对该特定用户切换为调试日志记录。

<a id="appprofiler"></a>

### DEM Application Profiler

此工具不能安装在已安装 [FlexEngine（即 DEM Agent）](https://www.carlstalhood.com/vmware-horizon-7-master-virtual-desktop/#uem)的计算机上：

1. 需要 .NET Framework 3.5。
2. 在 Dynamic Environment Manager 文件中，进入 **Optional Components** 文件夹，运行 **Omnissa DEM Application Profiler 2412 10.14 x64.msi**。

   ![](img_109.webp)

3. 在 *Welcome to the Omnissa DEM Application Profiler Setup Wizard* 页面中，勾选 **I accept** 旁边的复选框，然后单击 **Next**。

   ![](img_110.webp)

4. 在 *Custom Setup* 页面中，单击 **Next**。

   ![](img_111.webp)

5. 在 *Ready to install Omnissa DEM Application Profiler* 页面中，单击 **Install**。

   ![](img_112.webp)

6. 在 *Completed the Omnissa DEM Application Profiler Setup Wizard* 页面中，单击 **Finish**。

   ![](img_113.webp)

您现在可以使用该工具确定应用程序将其设置存储在何处，并导出一个默认的应用程序配置，该配置可以通过 Dynamic Environment Manager 推送。

- 有关详细信息，请参阅 [Omnissa Docs](https://docs.omnissa.com/bundle/DEMApplicationProfilerV2406/page/IntroductiontoDynamicEnvironmentManagerApplicationProfiler.html)。
- vDelboy [VMware User Environment Manager Application Profiler](https://vdelboysview.com/2015/05/12/vmware-user-environment-manager-application-profiler/) 概述了该过程。
- VMware 博客 [Profiling Applications with VMware User Environment Manager](https://blogs.vmware.com/euc/2017/02/profiling-applications-with-vmware-user-environment-manager-part-1-introduction-to-application-profiler.html) 详细介绍了如何使用 Application Profiler 确定 Chrome 设置的存储位置，并将该配置上传到 Dynamic Environment Manager。

![](img_114.webp)

<a id="uemsupporttool"></a>

### DEM Support Tool

vDelboy – [VMware UEM Helpdesk Support Tool](https://vdelboysview.com/2015/04/28/vmware-uem-helpdesk-support-tool/)

执行以下操作以配置支持工具的环境：

1. 在 Dynamic Environment Manager Console 中，单击左上角的星形图标，然后在 **Helpdesk Support Tool** 下单击 **Configure**。

   ![](img_115.webp)

2. 单击 **Add**。

   ![](img_116.webp)

3. 在 *Profile archive path* 字段中，输入用户文件夹共享（与 Dynamic Environment Manager GPO 中配置的相同）。在路径末尾输入 **\[UserFolder]\Archives**。
4. 勾选另外两个复选框。路径应自动填充。确保它们与您在 [Dynamic Environment Manager 组策略对象](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)中配置的一致。单击 **OK**。

   ![](img_117.webp)

5. 单击 **Save**。

   ![](img_118.webp)

6. Omnissa 建议为 Support Tool 创建一个新的 GPO。此 GPO 应仅应用于支持人员。

   ![](img_119.webp)

   ![](img_120.webp)

7. 在 **Scope** 选项卡上，更改筛选，使其应用于 **DEM Support** 和 **DEM Admins**。如果此 GPO 应用于启用了组策略环回处理的计算机，则还要添加 **Domain Computers**。

   ![](img_121.webp)

8. 编辑该 GPO。

   ![](img_122.webp)

9. 转到 **User Configuration** | Policies | Administrative Templates | **Omnissa DEM | Helpdesk Support Tool**。
10. 双击设置 **DEM configuration share**。

    ![](img_123.webp)

11. 启用该设置并输入 DEMConfig 共享的路径。单击 **OK**。

    ![](img_124.webp)

12. 考虑启用其余的 GPO 设置。阅读说明文本或参阅文档。

    ![](img_125.webp)

执行以下操作以安装支持工具。

1. 某些支持工具功能要求帮助台计算机上安装 [FlexEngine（即 DEM Agent）](https://www.carlstalhood.com/vmware-horizon-8-master-virtual-desktop/#uem)。
2. 在解压后的 Dynamic Environment Manager 文件中有一个 **Optional Components** 文件夹。从该文件夹中运行 **Omnissa DEM Helpdesk Support Tool 2412 10.14 x64.msi**。

   ![](img_126.webp)

3. 在 *Welcome to the Omnissa DEM Helpdesk Support Tool Setup Wizard* 页面中，勾选 **I accept** 旁边的复选框，然后单击 **Next**。

   ![](img_127.webp)

4. 在 *Destination Folder* 页面中，单击 **Next**。

   ![](img_128.webp)

5. 在 *Ready to install Omnissa DEM Helpdesk Support Tool* 页面中，单击 **Install**。

   ![](img_129.webp)

6. 在 *Completed the Omnissa DEM Helpdesk Support Tool Setup Wizard* 页面中，单击 **Finish**。

   ![](img_130.webp)

安装 Helpdesk Support Tool 后，您可以从开始菜单启动它，搜索用户，然后对归档执行操作。

![](img_131.webp)

![](img_132.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
