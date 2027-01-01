---
title: "配置 Dynamic Environment Manager"
date: 2022-12-11T18:31:41Z
lastmod: 2022-12-11T18:31:41Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "DEM"]
---

用户配置文件（User Profile）是桌面环境的重要组成部分，在虚拟桌面基础架构（VDI）中应予以重点考虑。用户配置文件包含特定用户的个性化设置（桌面快捷方式、背景、应用程序设置），以便每位用户在登录桌面时都能获得自己熟悉的环境。

如果用户拥有多种类型的桌面（例如基于会话的桌面和基于个人桌面的桌面），这一点尤为重要，因为用户在每种桌面上都会获得一个全新的配置文件；而在使用浮动分配池（Floating Assignment Pool）的情况下，用户每次登录都会分配到一个全新的桌面，此时配置文件的作用也同样关键。

VMware 通过 Dynamic Environment Manager 提供了集成的用户配置文件管理功能。[VMware Dynamic Environment Manager](https://www.vmware.com/products/dynamic-environment-manager.html)（前称为 <em>User Environment Manager</em>）将应用程序和用户角色（Persona）设置的简便管理方式与跨任何虚拟、物理和基于云的 Windows 桌面环境为最终用户提供个性化桌面体验相结合。Dynamic Environment Manager (DEM) 的主要功能如下：

- 提供一致且个性化的桌面体验
- 简化配置文件管理
- 加快桌面和应用程序交付
- 缩短登录时间

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- <strong>[配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)</strong>
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

在这篇文章中，我将向大家演示 VMware Dynamic Environment Manager 的常规配置和部署任务。简而言之，此配置包含以下任务：

- 创建共享文件夹
- 安装 Dynamic Environment Manager Agent
- 安装 Dynamic Environment Manager Console
- 组策略设置
- Dynamic Environment Manager 配置
- 测试用户个性化设置

## 创建共享文件夹

DEM 使用两个共享文件夹来存储配置和用户数据。<strong>配置共享文件夹</strong>包含策略配置数据，并由管理员进行更新。<strong>配置文件归档共享</strong><strong>文件夹</strong>用于存储和维护自定义用户设置及日志文件，这些文件均为 ZIP 文件。当用户登录环境时，DEM 会从配置文件归档中读取用户的个人设置；当用户注销时，DEM 会写回修改后的设置。

为了缩短登录时间，建议将某些文件夹（如“文档”、“下载”和“桌面”）重定向到共享文件夹（<strong>文件夹重定向</strong>，Folder Redirection）。这样，当 DEM 从共享的配置文件归档中读取 ZIP 文件时，在用户登录其桌面时加载用户配置文件所花费的时间就会更少。因此，为此目的需要 <strong>3 个共享文件夹</strong>，且每个文件夹需配置以下 NTFS 和共享权限：

- <strong>配置共享</strong> (DEMConfig)
  - NTFS 权限
    - Horizon Admins = 完全控制 (Full Control)
    - Horizon Users = 读取 (Read)
    - Domain Computers = 读取 (Read)
  - 共享权限
    - Everyone = 完全控制 (Full Control)
- <strong>配置文件归档共享</strong> (DEMProfile)
  - NTFS 权限
    - Horizon Admins = 完全控制 (Full Control)
    - Horizon Users = 读取和执行，创建文件夹 – 仅限此文件夹 (Read/Execute, Create Folders – this folder only)
    - Creator Owner = 完全控制 (Full Control)
  - 共享权限
    - Everyone = 完全控制 (Full Control)
- <strong>文件夹重定向共享</strong> (FolderRedirection)
  - NTFS 权限
    - Admins = 完全控制 (Full Control)
    - Domain Users = 读取和执行，创建文件夹 – 仅限此文件夹 (Read/Execute, Create Folders – this folder only)
    - Creator Owner = 完全控制 (Full Control)
  - 共享权限
    - Everyone = 完全控制 (Full Control)

1- 在充当文件服务器（File Server）的服务器上，创建三个文件夹并分别命名为 <strong>DEMConfig</strong>、<strong>DEMProfile</strong> 和 <strong>FolderRedirection</strong>。

> 由于操作流程相同，我将只按步骤演示其中一个文件夹的配置过程，另外两个共享文件夹可以用相同的方式创建，只需设置不同的权限即可。

2- 右键单击文件夹 <strong>DEMConfig</strong> 并选择 <strong>Properties</strong>（属性）。

![图片](img_001.webp)

3- 在 <strong>Sharing</strong>（共享）选项卡下，选择 <strong>Advanced Sharing</strong>（高级共享），勾选“<strong>Share this folder</strong>”（共享此文件夹）复选框，然后单击 <strong>Permissions</strong>（权限）按钮。

![图片](img_002.webp)

4- 为 <strong>Everyone</strong> 赋予完全控制权限（Full Control），然后单击“OK”。

![图片](img_003.webp)

5- 在 <strong>Properties</strong>（属性）窗口的 <strong>Security</strong>（安全）选项卡上，单击 <strong>Advanced</strong>（高级）按钮以设置 NTFS 权限。默认情况下继承已启用，单击 <strong>Disable inheritance</strong>（禁用继承）将其禁用，然后移除不必要的权限。

![图片](img_004.webp)

6- 根据上述信息为该特定文件夹添加所需的权限。例如，Horizon 用户必须对 DEMConfig 具有读取权限。单击 <strong>Add</strong>（添加），然后单击 <strong>Select a principal</strong>（选择主体）以选择 Horizon 用户，设置所需权限（Read），然后单击 <strong>OK</strong>。

![图片](img_005.webp)

7- 对另外两个文件夹执行相同的步骤，最终你的文件服务器上应该会有这三个共享文件夹。

![图片](img_006.webp)

## 安装 DEM Agent

VMware Dynamic Environment Manager 提供 <strong>Standard</strong>（标准版）和 <strong>Enterprise</strong>（企业版）两种版本。<strong>Standard</strong> 版本仅提供 <strong>Enterprise</strong> 版本中一部分可用选项，且 <strong>Computing Environment</strong> 和 <strong>Application Migration</strong> 设置在 <strong>Standard</strong> 版本中不可用。DEM Enterprise Edition 是 VMware Dynamic Environment Manager 的全功能版本。在下图中，你可以看到 <strong>Standard</strong> 和 <strong>Enterprise</strong> 版本的 DEM 管理控制台。

![图片](img_007.webp)

如你所见，Standard Edition 中没有 <strong>Computer Environment</strong> 和 <strong>Application Migration</strong> 功能区，且与 Enterprise Edition 相比选项也有限。在本文中，我将安装 Enterprise 版本，让我们开始吧！

1- 从 [Download VMware Dynamic Enviroment Manager](https://customerconnect.vmware.com/downloads/info/slug/desktop_end_user_computing/vmware_dynamic_environment_manager/2209) 页面下载安装程序文件并解压该文件，然后 <strong>开启</strong>（power on）黄金镜像（虚拟机）。

![图片](img_008.webp)

2- 根据操作系统的架构，将 <strong>x86</strong> 或 <strong>x64</strong> 安装文件复制到你的黄金镜像中。我的黄金镜像为 Windows 11 64 位，因此我需要安装 VMware Dynamic Environment Manager 2209 10.7 <strong>x64</strong>.msi。

3- 运行安装程序并单击 <strong>Next</strong>。

4- 阅读并接受 <strong>End User License Agreement</strong>（最终用户许可协议），然后单击 <strong>Next</strong>。

5- 接受默认的目标文件夹，然后单击 <strong>Next</strong>。

![图片](img_009.webp)

6- 在 <strong>Choose Setup Type</strong>（选择安装类型）页面上，单击 <strong>Typical</strong>（典型）按钮，该类型包含 VMware Dynamic Environment <strong>Manager FlexEngine</strong>、<strong>Application Migration</strong> 和 <strong>Self-Support</strong> 工具。它包含除 <strong>Management Console</strong>（管理控制台）之外的所有功能，桌面用户不需要该控制台。

![图片](img_010.webp)

> Dynamic Environment Manager 代理（<strong>FlexEngine</strong>）会读取集中配置文件、应用设置，并保存允许最终用户控制的那些用户设置。

7- 单击 <strong>Install</strong>，安装完成后单击 <strong>Finish</strong>。

![图片](img_011.webp)

8- 关闭黄金镜像并为其创建 <strong>Snapshot</strong>（快照）。

9- 使用包含 DEM Agent 的新版本 Golden Image 更新桌面池。以下链接介绍了如何使用新快照更新桌面。

> [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)

## 安装 DEM Management Console

您可以使用 <strong>Management Console</strong> 来管理最终用户的个性化设置和应用程序配置设置。它可以安装在任何能够访问共享配置文件夹 (<strong>DEMConfig</strong>) 的受支持 Windows 桌面或服务器上。

1- 将安装文件 <strong>“VMware Dynamic Environment Manager 2209 10.7 x64.msi”</strong> 复制到用作管理端的目标服务器或桌面上。

2- 运行安装程序并单击 <strong>Next</strong>。

3- 阅读并接受 <strong>End User License Agreement</strong>（最终用户许可协议），然后单击 <strong>Next</strong>。

4- 接受默认的目标文件夹并单击 <strong>Next</strong>。

5- 在 <strong>Choose Setup Type</strong>（选择安装类型）页面上，单击 <strong>Custom</strong>（自定义）按钮。

![图片](img_012.webp)

6- 取消选择 <strong>VMware DEM FlexEngine</strong> 并选择安装 <strong>VMware DEM Management Console</strong>，然后单击 <strong>Next</strong>。

![图片](img_013.webp)

7- 单击 <strong>Install</strong>，安装完成后单击 <strong>Finish</strong>。

## 组策略设置

在桌面上安装 <strong>Dynamic Environment Manager agent (FlexEngine)</strong> 后，必须将其配置为在 Windows 登录和注销操作期间运行，并读取集中配置文件、应用设置以及保存用户设置。

<strong>FlexEngine</strong> 会在 Windows 登录期间运行，以获取客户端设备的所有设置并在用户登录后立即应用这些设置。在 Windows 注销期间，FlexEngine 会运行以将客户端设备的所有设置保存到配置文件归档共享中。现在让我们来配置该代理！

1- 我在上一安装 DEM Agent 和 Management Console 的步骤中解压了 <strong>Dynamic Environment Manager ZIP file</strong>。在同一文件夹下，有一个名为“<strong>Administrative Templates (ADMX)</strong>”的子文件夹，其中包含 DEM 的组策略模板。

![图片](img_008.webp)

2- 将 <strong>Administrative Templates (ADMX)</strong> 文件夹中的所有 ADMX 文件复制到 <strong>Domain Controller</strong>（域控制器）上的 Sysvol 共享中。路径为：“`\\`FQDN of Domain`\SYSVOL\<domain-name>\Policies\PolicyDefinitions`”。

![图片](img_014.webp)

如您所见，文件夹“`PolicyDefinitions`”并不存在，因为 Active Directory 默认不会创建 <strong>Group Policy Object (GPO) Central Store</strong>（组策略对象中央存储）。因此，如果您像我一样没有 <strong>Central Store</strong>，请将 ADMX 文件复制到域控制器上的以下位置：“<em>C:\Windows\PolicyDefinitions</em>”。

![图片](img_015.webp)

3- 之后，如果打开 <strong>GPO</strong>，您可以在 <strong>User Configuration</strong>（用户配置）下看到 <strong>VMware DEM</strong> 的新策略设置。

![图片](img_016.webp)

4- 创建一个新策略并配置相应的设置，以便 <strong>DEM Agents</strong> 可以检索并应用其设置。通过依次导航至 <strong>Start menu, Windows Administrative Tools</strong>（开始菜单、Windows 管理工具）打开组策略管理，然后选择 <strong>Group Policy Management</strong>（组策略管理）。

![图片](img_017.webp)

5- 右键单击所需的 OU，然后选择“<strong>Create a GPO in this domain, and Link it here</strong>”（在此域中创建 GPO 并在此处链接），以创建新的 GPO 并将其链接到此 OU。

> 建议至少为计算机设置创建一个 GPO，为用户设置创建一个 GPO。https://support.globalsign.com/application/files/5515/8313/5535/picture_2.jpg

![图片](img_018.webp)

6- 为新的 GPO 起一个有意义的名称，然后单击 <strong>OK</strong>。我将其分别命名为 <strong>DEM Computer Settings</strong> 和 <strong>DEM User Settings</strong>。

![图片](img_019.webp)

7- 现在您拥有了两个 GPO，可以分别应用计算机设置和用户设置。右键单击“<strong>DEM Computer Settings</strong>”，然后单击 <strong>Edit</strong>。

![图片](img_020.webp)

8- 导航至 <strong>计算机配置 (Computer Configuration) > 策略 (Policies) > 管理模板 (Administrative Templates) > 系统 (System) > 登录 (Logon)</strong>。配置以下策略设置，以确保 DEM Agent (FlexEngine) 在每次登录时都完整运行。其余配置均为用户配置，您可以关闭此策略。

![图片](img_021.webp)

9- 现在编辑“<strong><strong>DEM User Settings</strong></strong>”，并导航至 <strong><strong>用户配置 (User Configuration)</strong> > 策略 (Policies) > 管理模板 (Administrative Templates) > <strong>VMware DEM</strong> > <strong>FlexEngine</strong>。</strong>双击 <strong>Flex config files</strong>。输入为 <strong>DEM 配置</strong>创建的共享文件夹路径，并在路径末尾添加“<strong>\General</strong>”。在此示例中，路径为 `\\FS01.vmware.local\DEMConfig\General`。

![图片](img_022.webp)

10- 双击“<strong>Run FlexEngine at logon and logoff”</strong> 策略设置，并启用该策略以在登录和注销时运行 FlexEngine。

![图片](img_023.webp)

11- 双击“<strong><strong>FlexEngine logging</strong>”</strong> 策略设置，并启用该策略以收集日志。输入为 <strong>DEM 配置文件 (DEM profile)</strong> 创建的共享文件夹路径，并在路径末尾添加“<strong>%username%\Logs\FlexEngine.log</strong>”，以便为每个用户创建一个专属子文件夹，并在该用户配置文件文件夹内自动为每个用户创建一个日志文件夹。在此示例中，路径为 <em>\\fs01.vmware.local\DEMProfiles\%username%\Logs\FlexEngine.log</em>

对于日志级别，建议使用<strong>默认设置</strong>，除非您确实需要进行故障排除。

![图片](img_024.webp)

12- 双击“<strong><strong>Paths unavailable at logon</strong>”</strong> 策略设置，并配置该策略以确定当登录时配置文件或配置文件归档的路径不可用时 DEM 的行为。您可以输入发生此情况时要显示的自定义消息。

![图片](img_025.webp)

13- 双击“<strong><strong>Profile archive backups</strong>”</strong> 策略设置，并配置该策略以设置配置文件归档的备份位置。输入为 DEM 配置文件创建的共享文件夹路径，并在路径末尾添加“<strong>%username%\Backups</strong>”。系统会自动在每个用户的配置文件下为其创建一个备份文件夹。在此示例中，路径为 <em>\\fs01.vmware.local\DEMProfiles\%username%\Backups</em>

![图片](img_026.webp)

14- 双击“<strong><strong>Profile archive</strong>”</strong> 策略设置，输入为 DEM 配置文件创建的共享文件夹路径，并在路径末尾添加“<strong><strong>%username%\Archives</strong></strong>”，以便在每个用户的配置文件下自动创建 Archives 文件夹。在此示例中，路径为 <em>\\fs01.vmware.local\DEMProfiles\%username%\Archives</em>

![图片](img_027.webp)

这些是让 DEM Agent 正常运行所必需的配置，但您还可以根据自己的实际环境和设计规划自定义更多设置。

## Dynamic Environment Manager 配置

默认情况下，DEM 不管理 Windows 应用程序或环境设置。您必须对其进行初始化，以指定它应该管理哪些应用程序和设置。要执行 Dynamic Environment Manager 的初始配置，请执行以下操作：

1- 从“开始”菜单的 <strong>VMware DEM</strong> 文件夹中启动 <strong>Management Console</strong>。

![图片](img_028.webp)

2- 首次启动时，系统会提示您输入 DEM 配置共享文件夹的路径，输入后单击 <strong>OK</strong>。

![图片](img_029.webp)

3- 保持设置为默认值，然后单击 <strong>OK</strong>。

![图片](img_030.webp)

4- 在 <strong>Personalization</strong> 选项卡中，单击 <strong>Easy Start</strong> 并选择桌面池上安装的 Microsoft Office 版本。

![图片](img_031.webp)

5- 配置项成功安装后，点击 <strong>OK</strong>。

![图片](img_032.webp)

6- 在左侧窗格的 <strong>General</strong> 下，列出了可自定义设置的 <strong>Applications</strong>。检查默认设置并按需进行更改。

![图片](img_033.webp)

7- 导航到 <strong>User Environment</strong> 选项卡，右键点击 <strong>Folder Redirection</strong> 并选择唯一可用的选项！

![图片](img_034.webp)

8- 指定 <strong>Name</strong> 以及 <strong>Remote path</strong>（即为文件夹重定向创建的共享文件夹路径），并在路径末尾添加“\<strong>%username%</strong>”，以便为每个用户创建唯一的子文件夹。在本例中，路径为 <em>\\fs01.vmware.local\FolderRedirection\%username%</em>。选择要重定向到共享文件夹的文件夹，然后点击 <strong>Save</strong>。

![图片](img_035.webp)

> 出于性能考虑，不建议重定向 <strong>AppData</strong> 和 <strong>Programs Menu</strong> 等文件夹。

终端用户现在可以在不同设备或桌面之间切换，同时保留自定义应用程序设置和 Windows 个性化设置。当用户登录到桌面时，DEM 会读取该用户配置文件的档案文件，并根据该文件配置桌面，从而实现跨会话保留设置。

## 测试用户个性化

正如我在该[文章](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)中提到的，如果使用浮动桌面池（floating desktop pool），用户每次登录时都会分配到一台随机桌面，因此后续登录不会使用同一台虚拟桌面。在此练习中，我将登录到一台桌面，保存一些文件，更改部分应用程序设置，注销后再重新登录，以验证设置是否跨会话持久保留。

1- 使用 Horizon Client 以具有授权的用户身份登录 Horizon 桌面。

2- 创建一些文件并对桌面进行一些个性化更改，例如，我更改了桌面主题，并在桌面上创建了一个文件。如您所见，我登录到了虚拟机“<strong>WIN11-IC3</strong>”。

![图片](img_036.webp)

3- 我注销了该会话并再次连接到桌面。由于使用的是浮动桌面池，系统为我分配了一台新的虚拟机“<strong>WIN11-IC1</strong>”，但正如预期的那样，我的文件和更改都保留了下来。

![图片](img_037.webp)

希望这些内容对您有所帮助。如有任何疑问，请随时与我联系。
