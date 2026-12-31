---
title: "Omnissa Horizon 2503：Master RDS Host"
date: 2020-08-14T07:27:55
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "RDS", "RDSH", "黄金镜像", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 5
aliases:
---
本文用于构建一台 Windows Server 远程桌面会话主机（RDSH），它将被用作其他克隆的远程桌面会话主机的源镜像。或者，你也可以按照本文详述的步骤逐台手动构建远程桌面会话主机。[Virtual Desktop](https://www.carlstalhood.com/vmware-horizon-8-master-virtual-desktop/) 在另一篇文章中详细介绍。

本文适用于所有 Horizon 版本 2006（也称 8.0）及更高版本。

- Change Log
- Hardware
  - NIC Hotplug – Disable
  - VMware Tools
- Windows
  - Disable Internet Explorer Enhanced Security Config
  - Windows Update
  - Local Administrators Group
  - C: Drive Permissions
- Omnissa Installs/Upgrades
  - Omnissa Horizon Agent
  - Dynamic Environment Manager (DEM) Agent
  - Logon Monitoring
- Remote Desktop Session Host
  - Remote Desktop Users
  - Remote Desktop Licensing Configuration
- Antivirus
- Install Applications
- Microsoft FSLogix
  - Why FSLogix?
  - FSLogix Installation
- Windows OS Optimization Tool
- Seal and Snapshot
- Full Clone Post-Cloning Tasks

<a id="changelog"></a>

### Change Log

- 2025 April 17 – Horizon Agent – 针对 [Horizon 2503 (8.15)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)、[DEM 2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1015-ENTERPRISE&productId=1597&rPId=118963) 和 [OS Optimization Tool 2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=CART_OSOT_1_2_HZN_2503&productId=1604&rPId=118992) 进行了更新。
- 2023 July 7 – 添加了指向 Omnissa 93158 [Information about changes in logon timing data format in Horizon form Horizon 8 2111 and Later](https://kb.omnissa.com/s/article/93158?lang=en_US) 的链接。

<a id="hardware"></a>

## Hardware

- 会话主机池将使用与主会话主机上指定的相同的硬件规格（例如 vCPU、内存大小、网络标签）。请相应调整。
- 将 vCPU 设置为 8。最小为 2。
- 8 vCPU 会话主机的典型内存为 24 – 48 GB（例如 32 GB）。
- 对于 **New Hard disk**，考虑设置 **Thin provision**。并增大其大小，以便能够存储本地缓存的用户配置文件（C:\Users）。

  ![](img_001.webp)

- 会话主机应配置一块 VMXNET 3 网络适配器。

  ![](img_002.webp)

- 构建主会话主机时，你可能会从 ISO 启动。当你准备创建池（RDS 场）时，确保 CD/DVD 驱动器指向 **Client Device**，并且未勾选 Connected。重要的是确保未配置 ISO 文件。

  ![](img_003.webp)

- 不需要 Floppy 驱动器，所以将其移除。
- 如果有任何 Serial 端口，将其移除。

<a id="nichotplug"></a>

### NIC Hotplug – Disable

1. 用户可以使用 systray 图标来 Eject 以太网适配器。这显然很糟糕。

   ![](img_004.webp)

2. 要禁用此功能，请关闭虚拟机电源。
3. 关机后，右键单击该虚拟机，然后单击 **Edit** **Settings**。

   ![](img_005.webp)

4. 在 **VM Options** 选项卡上，展开 **Advanced**，然后单击 **Edit Configuration**。

   ![](img_006.webp)

5. 单击 **Add** **Configuration Params**。

   ![](img_007.webp)

6. 在左侧输入 **devices.****hotplug**。在右侧输入 **false**。
7. 然后多次单击 **OK** 以关闭窗口。

   ![](img_008.webp)

8. 之后即可打开虚拟机电源。

<a id="vmwaretools"></a>

### VMware Tools

请参阅 [Omnissa Product Interoperability Matrices](https://interopmatrix.omnissa.com/Interoperability?col=569,%26,&row=139,%26,)，了解不同 Horizon Agent 版本所支持的 VMware Tools 版本。

最新版本的 VMware Tools 修复了[安全漏洞](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23678)。

VMware Tools 包含 Shared Folders 功能，它会阻止漫游配置文件被正确删除。安装 VMware Tools 时，请确保取消勾选 **Shared Folders**，以便不安装该功能。

安装 VMware Tools 后，打开*Registry Editor* 并转到 HKLM\SYSTEM\CurrentControlSet\Control\NetworkProvider\Order。查看右侧的 **ProviderOrder** 值，确保其中未列出 **vmhgfs**。如果列出了，将其移除。

![](img_009.webp)

## Windows

<a id="ieesc"></a>

### Disable Internet Explorer Enhanced Security Config

1. 在 *Server Manager* 中，切换到 **Local Server** 页面。
2. 在最右侧，单击 **IE Enhanced Security Configuration** 旁边的 **On** 链接。

   ![](img_010.webp)

3. 为 *Administrators* 和 *Users* 都单击 **Off**。单击 **OK**。

   ![](img_011.webp)

<a id="windowsupdate"></a>

### Windows Update

每当你从模板部署虚拟机并在克隆过程中执行 SysPrep 时，所有 Windows Update 设置都会被重置。你必须在每台新虚拟机上重新配置 Windows Update（或使用组策略）。

1. 在 Server Manager 中，单击左侧的 **Local Server**。然后在右侧单击 **Last checked for updates** 链接。

   ![](img_012.webp)

2. 单击 **Advanced Options**。

   ![](img_013.webp)

3. 勾选 **Give me updates for other Microsoft products when I update Windows** 旁边的复选框，然后单击返回按钮。接着单击 **Check for Updates**。

   ![](img_014.webp)

   ![](img_015.webp)

4. Windows Update 将自动开始检查更新。
5. 安装它推荐的任何更新。

<a id="localadmins"></a>

### Local Administrators Group

将你的 **Horizon Admins** 组添加到本地 Administrators 组。

1. 在 *Server Manager* 中，打开 **Tools** 菜单，然后单击 **Computer Management**。或者通过右键单击开始按钮来启动它。

   ![](img_016.webp)

2. 将 **Horizon Admins** 组添加到本地 **Administrators** 组。

   ![](img_017.webp)

<a id="cdrive"></a>

### C: Drive Permissions

默认权限允许用户将文件存储在 C: 驱动器中除其配置文件之外的任意位置。

1. 打开 **C:\** 的 *Properties* 对话框。

   ![](img_018.webp)

2. 在 **Security** 选项卡上，单击 **Advanced**。

   ![](img_019.webp)

3. 突出显示包含具有 **Create Folders** 权限的 **Users** 的行，然后单击**Remove**。

   ![](img_020.webp)

4. 突出显示包含具有 **Create Files** 权限的 **Users** 的行，然后单击 **Remove**。
5. 单击 **OK** 关闭 **Advanced Security Settings** 窗口。

   ![](img_021.webp)

6. 单击 **Yes** 确认权限更改。

   ![](img_022.webp)

7. 如果看到任何此类 *Error Applying Security* 窗口，请单击 **Continue**。

   ![](img_023.webp)

8. 单击 **OK** 关闭 **C:** 驱动器属性。

## Installs

<a id="horizonagent"></a>

### Install/Upgrade Horizon Agent

要在远程桌面会话主机（RDSH）上安装 Horizon Agent，请执行以下操作：

1. **Latency** – 在 Horizon 2106 (8.3) 及更高版本中，Horizon Agent 机器与 Connection Server 之间的最大延迟为 120ms。较旧版本的 Horizon 最大延迟更低。
2. **Windows Server 2025** 在 Horizon 2503 (8.15) 及更高版本中受支持。
3. **VMware Tools** – 在安装 Horizon Agent 之前先安装 VMware Tools。
   1. 如果需要更新 VMware Tools，请卸载 Horizon Agent、升级 VMware Tools，然后重新安装 Horizon Agent。
   2. 请参阅 [Omnissa Product Interoperability Matrices](https://interopmatrix.omnissa.com/Interoperability?col=569,%26,&row=139,%26,)，了解不同 Horizon Agent 版本所支持的 VMware Tools 版本。
4. 下载 [Horizon Agent 2503 (8.15)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)

   ![](img_024.webp)

5. 运行下载的 **Omnissa-Horizon-Agent-x86_64-2503-8.15.0.exe**。

   ![](img_025.webp)

6. 如果需要 URL Content Redirection 功能，则必须使用以下开关运行 Agent 安装程序：`/v URL_FILTERING_ENABLED=1`。
7. 如果需要在 8.7 及更高版本中使用 UNC Path Redirection 功能，则必须使用以下开关运行 Agent 安装程序：`/v ENABLE_UNC_REDIRECTION=1`。你可以组合使用这两个开关。

   ![](img_026.webp)

8. 在 *Welcome to the Installation Wizard for Omnissa Horizon Agent* 页面中，单击 **Next**。

   ![](img_027.webp)

9. 在 *Desktop OS Configuration* 页面中，选择 **RDS Mode** 并单击 **Next**。

   ![](img_028.webp)

  1. 单击 **OK** 安装该角色。

     ![](img_029.webp)

  2. 重启机器。
  3. 重启并登录后，重新运行 Agent 安装程序。
10. 在 *Network protocol configuration* 页面中，选择 **IPv4**，然后单击 **Next**。

    ![](img_030.webp)

11. 在 *Custom Setup* 页面中，有几个功能默认处于禁用状态。Dynamic Environment Manager (DEM) 中的 [Horizon Smart Policies](https://www.carlstalhood.com/vmware-user-environment-manager/#horizonsmartpolicies) 可以控制其中一些功能，但前提是这些功能已安装。
  1. **USB Redirection** 是一个可选项。

     ![](img_031.webp)

  2. 如果此 RDS Host 将作为 Instant Clone 场的母版镜像，则安装 **Instant Clone Agent**。对于手动场，不要选择此功能。

     ![](img_032.webp)

  3. **Scanner Redirection** 是一个可选项。注意：Scanner Redirection 会影响主机密度。

     ![](img_033.webp)

  4. **Serial Port Redirection** 是一个可选项。

     ![](img_034.webp)

  5. 有一个 **Horizon Performance Tracker** 选项，它会向 Agent 机器添加一个程序，用于显示远程会话的用户性能。你可以发布 Tracker。

     ![](img_035.webp)

     ![](img_036.webp)

  6. 在 Horizon 2206 及更高版本中，**Storage Drive Redirection** 提供比 **Client Drive Redirection** 更快的性能。

     ![](img_037.webp)

12. 完成选择后单击 **Next**。
13. 单击 **OK** 确认 USB 重定向消息。

    ![](img_038.webp)

14. 如果看到 *Register with Horizon Connection Server* 页面，请输入 Horizon Connection Server 的名称，然后单击 **Next**。只有当你取消选择 **Instant Clone Agent** 功能时，才会看到此页面。对于手动 RDS 场（不使用 Instant Clone），注册是必需的。

    ![](img_039.webp)

15. 在 *Ready to Install the Program* 页面中，Horizon Agent 2306 及更高版本有一个 **Automatically restart system on successful completion** 选项。单击 **Install**。

    ![](img_040.webp)

16. 在 *Installer Completed* 页面中，单击 **Finish**。

    ![](img_041.webp)

17. 单击 **Yes** 重启服务器。

    ![](img_042.webp)

18. 如果想知道安装期间选择了哪些功能，请查看 **HKLM\Software\VMware, Inc.\Installer\Features_HorizonAgent**。或者查看安装日志文件，详见 Paul Grevink 的 [View Agent, what is installed?](https://paulgrevink.wordpress.com/2016/07/16/view-agent-what-is-installed/)

    ![](img_043.webp)

  - 要向现有的 Horizon Agent 安装添加功能，请使用命令行，详见 Terence Luk 的 [Add features to an existing VMware Horizon View 7.x Agent install](http://terenceluk.blogspot.com/2018/03/add-features-to-existing-vmware-horizon.html)。

    ![](img_044.webp)

19. 要验证 URL Content Redirection 功能的安装情况，请检查是否存在 **C:\Program Files\VMware\VMware View\Agent\bin\UrlRedirection**。

    ![](img_045.webp)

20. 还有一个 IE 加载项。

    ![](img_046.webp)

21. [URL Content Redirection 通过组策略进行配置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#urlredirection)。
22. 要验证 UNC Content Redirection 功能的安装情况，请检查是否存在 **C:\Program Files\VMware\VMware View\Agent\bin\UncRedirection**。

    ![](img_047.webp)

<a id="uem"></a>

### Install/Upgrade Dynamic Environment Manager (DEM) Agent

Horizon 2006 (8.0) 及更高版本的所有版本都有权使用 Dynamic Environment Management (DEM)。

- Horizon Standard Edition 和 Horizon Advanced Edition 有权使用 **DEM Standard Edition**，它仅具有取代 Persona 的个性化功能。如果你使用 FSLogix Profile Containers 来管理配置文件，那么可能不需要 DEM Standard Edition。
- Horizon Enterprise Edition 有权使用 **DEM Enterprise Edition**，它包含所有 DEM 功能，包括 Smart Policies、Privilege Elevation 等。

DEM 2006 及更高版本的 Agent (FlexEngine) 需要额外配置才能启用 DEM Computer Settings。你可以在每台 DEM Agent 机器上配置注册表设置，或者在 DEM Agent 2103 及更高版本中使用安装程序命令行开关。两者都在 Omnissa Docs 的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html) 中详细说明。

- [Group Policy Preferences](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy) 可以将这些注册表项推送到 Horizon Agent 机器。或者，你可以在母版镜像中手动修改注册表。最低注册表值为 **Enabled** 和 **ConfigFilePath**，详见 Omnissa Docs 的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html)。有关其他注册表值的列表，请参阅 Omnissa Docs 的 [FlexEngine Configuration for Computer Environment Settings](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/FlexEngineConfigurationforComputerEnvironmentSettings.html)。

  ![](img_048.webp)

- 命令行安装大致如下所示。命令行安装程序开关设置与上面显示的相同的 **ConfigFilePath** 和 **Enabled** 注册表值。msiexec /i "\\fs01\bin\Omnissa\DEM\Omnissa-DEM-Enterprise-2503-10.15\Omnissa Dynamic Environment Manager Enterprise 2503 10.15 x64.msi" /qn COMPENVCONFIGFILEPATH=\\fs01\DEMConfig\general

  ![](img_049.webp)

要安装 DEM Agent：

1. **Windows 10 Compatibility** – 请参阅 Omnissa 57386 [Omnissa Dynamic Environment Manager and Windows 10 Versions Support Matrix](https://kb.omnissa.com/s/article/57386)
2. 确保任何 GPO 中都未启用 **Prevent access to registry editing tools**，因为此设置会阻止 FlexEngine 正常运行。
3. DEM 2503 (10.15) 是一个 ESB 版本。
4. 根据你的授权，下载 [DEM 2503 (10.15) Enterprise Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1015-ENTERPRISE&productId=1597&rPId=118963)。对于 ESB Horizon，请下载 [ESB 版本 Horizon](https://customerconnect.vmware.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon/2312) 随附的 DEM 版本。

   ![](img_050.webp)

5. 运行解压后的 **Omnissa Dynamic Environment Manager Enterprise 2503 10.15 x64.msi**。

   ![](img_051.webp)

6. 在 *Welcome to the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，勾选 **I accept** 旁边的复选框，然后单击 **Next**。

   ![](img_052.webp)

7. 在 *Destination Folder* 页面中，单击 **Next**。

   ![](img_053.webp)

8. 在 *Choose Setup Type* 页面中，单击 **Custom**。

   ![](img_054.webp)

9. 在 *Custom Setup* 页面中，单击 **Next**。注意：DEM Management Console 通常安装在管理员机器上。

   ![](img_055.webp)

10. 在 *Ready to install Omnissa Dynamic Environment Manager Enterprise* 页面中，单击 **Install**。

    ![](img_056.webp)

11. 在 *Completed the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，单击 **Finish**。

    ![](img_057.webp)

12. 如果使用映射 USB 设备（例如 USB 驱动器）的 PCoIP Zero Clients，则可能需要设置以下注册表值：
  - HKLM\Software\Omnissa\Omnissa VDM\Agent\USB
    - **UemFlags** (DWORD) = 1
13. DEM 通过[组策略](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)启用，并通过 [DEM Management Console](https://www.carlstalhood.com/vmware-user-environment-manager/) 进行配置。
  - DEM 也可以在没有 Active Directory（组策略）的情况下启用；有关详细信息，请参阅 Omnissa 文章 2148324 [Configuring advanced UEM settings in NoAD mode](https://kb.omnissa.com/s/article/2148324)。

<a id="logonmonitor"></a>

### Logon Monitoring

请参阅 Omnissa 93158 [Information about changes in logon timing data format in Horizon form Horizon 8 2111 and Later](https://kb.omnissa.com/s/article/93158?lang=en_US)。

默认情况下，在 **services.msc** 中，**VMware Horizon View Logon Monitor** 服务未运行。将其设置为 **Automatic** 并启动它。

![](img_058.webp)

登录日志存储在每个 Horizon Agent 上的 **C:\programdata\VMware\VMware Logon Monitor\Logs** 中。

![](img_059.webp)

每个会话日志文件内部都有登录时间统计信息。

![](img_060.webp)

<a id="rdusers"></a>

### Remote Desktop Users

在 **Computer Management**（compmgmt.msc）中，依次进入 **Local Users and Groups** > **Groups**，编辑 **Remote Desktop Users** 并添加诸如 **Domain Users** 的组。除非用户是该本地组的成员，否则他们无法登录 RDSH。除了在每个父镜像上手动配置此组之外，你还可以使用[组策略](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#rdsusers)对其进行配置。

![](img_061.webp)

<a id="rdlicensing"></a>

### Remote Desktop Licensing Configuration

在 Windows Server 2012 及更高版本中，配置 Remote Desktop Licensing 的唯一方式是使用组策略（本地组策略或域组策略）。

1. 对于本地组策略，运行 **gpedit.****msc**。

   ![](img_062.webp)

2. 转到 **Computer Configuration**> **Administrative Templates** > **Windows Components**> **Remote Desktop Services**> **Remote Desktop Session Host**> **Licensing**。

   ![](img_063.webp)

3. 双击 **Use the specified Remote Desktop license servers**。将其更改为 **Enabled**，然后输入 [Remote Desktop Licensing Servers](https://www.carlstalhood.com/delivery-controller-2402-ltsr-and-licensing/#rdlicensing) 的名称。单击 **OK**。

   ![](img_064.webp)

4. 双击 **Set the Remote Desktop licensing mode**。将其更改为 **Enabled**，然后选择 **Per User**。单击 **OK**。

   ![](img_065.webp)

5. 在 Server Manager 中，打开 **Tools** 菜单，展开 **Remote Desktop Services**，然后单击 **RD Licensing Diagnoser**。如果没有看到此选项，则将其作为 RSAT 下的 Windows Feature 进行安装。

   ![](img_066.webp)

6. Diagnoser 应找到许可证服务器并指示许可模式。Remote Desktop License Server 上未安装任何许可证也是可以的。

   ![](img_067.webp)

<a id="antivirus"></a>

## Antivirus

Omnissa Tech Zone 的 [Antivirus Considerations in a Horizon Environment](https://techzone.omnissa.com/resource/antivirus-considerations-horizon-environment) 包含 Horizon、App Volumes、Dynamic Environment Manager、ThinApp 等的排除项。

按照你正常流程安装防病毒软件。每种防病毒产品的说明各不相同。

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

#### Windows Defender Antivirus

[Configuring Microsoft Defender Antivirus for non-persistent VDI machines](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/configuring-microsoft-defender-antivirus-for-non-persistent-vdi/ba-p/1489633) – Microsoft Blog

[Deployment guide for Windows Defender Antivirus in a virtual desktop infrastructure (VDI) environment](https://learn.microsoft.com/en-us/defender-endpoint/deployment-vdi-microsoft-defender-antivirus) – Microsoft Docs

![](img_068.webp)

[Onboarding and servicing non-persistent VDI machines with Microsoft Defender ATP](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/onboarding-and-servicing-non-persistent-vdi-machines-with/ba-p/1360721)

![](img_069.webp)

对于 Instant Clone，Defender ATP 载入脚本应作为 ClonePrep post-sync script 运行。请参阅 Tristan Tyson 的 [On-boarding VMware Horizon View Instant-Clone VDI Pools into Microsoft Defender Advanced Threat Protection](https://modernenduser.wordpress.com/2020/01/29/on-boarding-vmware-horizon-view-instant-clone-vdi-pools-into-microsoft-defender-advanced-threat-protection/)。

<a id="applications"></a>

## Install Applications

安装将在这些机器上执行的应用程序。

- 选择安装到 **C:\Program Files** 而不是 **%appdata%** 的安装程序。搜索以下应用程序的 **VDI** 或 **Enterprise** 版本。这些 VDI 版本不会自动更新，因此你需要手动更新它们。
  - Google Chrome – [Chrome Enterprise](https://chromeenterprise.google/browser/download/)
  - Microsoft Edge – [Edge for Business](https://www.microsoft.com/en-us/edge/business/download)
  - Microsoft Teams – [Teams for VDI](https://learn.microsoft.com/en-us/microsoftteams/new-teams-vdi-requirements-deploy)
  - Microsoft OneDrive – [Install the sync app per machine](https://docs.microsoft.com/en-us/onedrive/per-machine-installation)
  - Zoom – [Zoom VDI](https://support.zoom.us/hc/en-us/articles/360031096531-Getting-Started-with-VDI)
  - WebEx – [WebEx VDI](https://www.webex.com/downloads/teams-vdi.html)
  - Cisco Jabber – [Jabber VDI](https://www.webex.com/downloads/jabber/jabber-vdi.html)
  - 等等。

Omnissa Tech Zone 的 [Best Practices for Delivering Microsoft Office 365 In Horizon](https://techzone.omnissa.com/resource/best-practices-delivering-microsoft-office-365-vmware-horizon) 介绍了如何使用 Shared Computer Activation 安装 Office365 ProPlus Click-to-run。

<a id="fslogix"></a>

## Microsoft FSLogix

<a id="fslogixoverview"></a>

### Why FSLogix?

[Microsoft FSLogix](https://learn.microsoft.com/en-us/fslogix/how-to-install-fslogix) 有两大功能：

- **Profile Container** 是 DEM Personalization 的替代方案。
- **App Masking** 是 Omnissa App Volumes 的替代方案。

DEM 有三类功能：**Personalization**、**User Settings** 和 **Computer Setting**s。FSLogix Profile Container 仅取代 Personalization 功能集。你通常会使用 FSLogix Profile Container 来处理配置文件，并使用 DEM 处理 User Settings 和 Computer Settings。以下是 FSLogix Profile Container 相对于 DEM Personalization 的一些优势：

- FSLogix Profile Container 保存整个配置文件，而 DEM Personalization 要求你指定要保存的每个设置位置。FSLogix 是“设置后即忘”，而 DEM Personalization 则需要针对每个应用程序进行调整。
- 登录时，DEM Personalization 必须下载并解压每个应用程序的配置文件设置，这需要时间。FSLogix 只是挂载用户的配置文件磁盘，比 DEM Personalization 更快。
- FSLogix Profile Container 对 Microsoft Office 产品生成的漫游缓存和搜索索引（例如 Outlook .ost 文件）有特殊支持。
- FSLogix 由 Microsoft 拥有、开发和提供支持。

以下是 FSLogix 与 DEM Personalization 相比的一些挑战：

- FSLogix Profile 磁盘会占用大量磁盘空间。FSLogix 配置文件磁盘的默认最大大小为每个用户 30 GB。
- FSLogix Profile 磁盘文件共享的高可用性具有挑战性。文件服务器的高可用性能力必须能够处理始终打开的 .vhdx 文件。DFS Replication 不是可接受的 HA 解决方案。一种选择是 Microsoft Scale Out File Server (SOFS) 集群。另一种选择是 Nutanix Files。

Omnissa App Volumes 有一些缺点，包括以下内容：

- 完全独立的基础架构，必须构建、维护并排查故障。
- 在挂载 AppStacks 时会在登录过程中引入延迟。
- AppStacks 有时会与基础镜像或其他 AppStacks 冲突。

另一种方法是将所有应用安装在基础镜像上，并使用 **[FSLogix App Masking](https://learn.microsoft.com/en-us/fslogix/tutorial-application-rule-sets)** 向未授权用户隐藏未授权的应用。登录时无延迟。

对于所有 Microsoft RDS CAL、Microsoft Virtual Desktop Access 每用户 CAL 以及所有 Microsoft Enterprise E3/E5 每用户许可证，Microsoft FSLogix 都是免费的。请注意，每设备许可证不包括在内。请参阅 Microsoft Docs 中的 [Eligibility Requirements](https://learn.microsoft.com/en-us/fslogix/overview-prerequisites#eligibility)。

<a id="fslogixinstall"></a>

### FSLogix Installation

在 Horizon Agent 机器上安装 Microsoft FSLogix，请执行以下操作：

1. 转到 [https://learn.microsoft.com/en-us/fslogix/how-to-install-fslogix#download-fslogix](https://learn.microsoft.com/en-us/fslogix/how-to-install-fslogix#download-fslogix) 并单击 **download** 链接。

   ![](img_070.webp)

2. 解压下载的 .zip 文件。
3. 在 FSLogix **\x64\Release** 文件夹中，运行 **FSLogixAppsSetup.exe**。

   ![](img_071.webp)

4. 勾选 **I agree to the license terms and conditions** 旁边的复选框，然后单击 **Install**。

   ![](img_072.webp)

5. 在 **Setup Successful** 页面中，单击 **Restart**。

   ![](img_073.webp)

6. 确保 **Windows Search** 服务设置为 **Automatic** 和 **Running**。

   ![](img_074.webp)

7. 如果已安装 Office，则在安装并启动 Windows Search Service 后修复 Office 安装。

   ![](img_075.webp)

FSLogix 通过[组策略](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#fslogix)进行配置，或通过[在每台 FSLogix Agent 机器上编辑注册表值](https://learn.microsoft.com/en-us/fslogix/tutorial-configure-profile-containers)进行配置。

<a id="optimizeos"></a>

## Windows OS Optimization Tool

1. 有关此工具的详细信息，请参阅 Omnissa Tech Zone 的 [Windows Operating System Optimization Tool Guide](https://techzone.omnissa.com/resource/windows-os-optimization-tool-horizon-guide)。
2. 下载 [Windows OS Optimization Tool](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/os_optimization_tool/2503)。版本 2503 支持 Horizon 2503。

   ![](img_076.webp)

3. 运行 **VMwareOSOptimizationTool-x86_64.exe**。

   ![](img_077.webp)

4. 在 **Optimize** 选项卡上，单击窗口底部的 **Analyze**。

   ![](img_078.webp)

5. 在窗口中间附近，单击 **Common Options** 按钮，并在每个页面上进行选择。完成后单击 **OK**。

   ![](img_079.webp)

   ![](img_080.webp)

6. 右上角名为 **Analysis Summary** 的框显示尚未应用的优化数量。

   ![](img_081.webp)

7. 查看优化项并根据需要进行更改。然后在右下角单击 **Optimize**。

   ![](img_082.webp)

8. **History** 选项卡允许你回滚优化。

   ![](img_083.webp)

9. **Finalize** 选项卡包含每次封存父镜像时都应运行的任务。

   ![](img_084.webp)

10. **Update** 选项卡允许你重新启用 Windows Update，以便更新父镜像。

    ![](img_085.webp)

<a id="seal"></a>

## Seal and Snapshot

1. 确保父会话主机配置为 DHCP。

   ![](img_086.webp)

2. 会话主机通常配置有 DHCP 保留。

   ![](img_087.webp)

   ![](img_088.webp)

3. VMware OS Optimization Tool 有一个 **Finalize** 选项卡，其中包含每次封存父镜像时都应运行的任务。

   ![](img_089.webp)

4. 转到 C: 驱动器的属性，在 **Tools** 选项卡上单击 **Optimize** 以对驱动器进行碎片整理。

   ![](img_090.webp)

5. 运行 **Delprof2** 清理本地配置文件。可从 [http://helgeklein.com/download/](https://helgeklein.com/download/) 获取。
6. 运行防病毒封存任务。例如：
  1. Symantec：运行一次完整扫描，然后运行 [Virtual Image Exception tool](https://knowledge.broadcom.com/external/article/155238/about-the-symantec-virtual-image-excepti.html)
  2. Symantec：运行 [ClientSideClonePrepTool](https://knowledge.broadcom.com/external/article?legacyId=HOWTO54706)
7. [Base Image Script Framework (BIS-F)](https://eucweb.com/download-bis-f) 自动执行许多镜像封存任务。该脚本可通过组策略进行配置。
   ![](img_091.webp)![](img_092.webp)
8. 关闭父会话主机。

   ![](img_093.webp)

9. 编辑父虚拟机的 Settings 并断开 CD-ROM。确保虚拟机中未配置任何 ISO。

   ![](img_094.webp)

10. 如果是 Instant Clone，请对主会话主机拍摄快照。

    ![](img_095.webp)

    ![](img_096.webp)

11. 现在可以使用 Horizon Console [创建 RDS 场](https://www.carlstalhood.com/vmware-horizon-8-rds-farms-pools/)。

<a id="clone"></a>

## Full Clone Post-Cloning Tasks

如果你使用 vCenter 克隆机器而不是使用 Horizon Instant Clones，则在克隆机器后，请在克隆的机器上执行以下操作：

1. **Static IP** – 配置静态 IP 地址（或 DHCP 保留）。
2. **Windows Update** – 运行 Windows Update。SysPrep 会禁用 Windows Update，因此你必须至少运行一次以重新启用它。
3. **Join domain** – 如果 SysPrep 未自动完成，请将机器加入域。
4. **Active Directory OU** – 将 Active Directory 计算机对象移动到正确的 OU。
5. **Horizon Agent** – 对于手动场，卸载 Horizon Agent 并重新安装，以便它向 Horizon Connection Server 注册。
6. **Antivirus** – 重新配置防病毒软件。每种产品的说明各不相同。请转到防病毒供应商的网站并搜索克隆过程。
7. **Firewall rules** – 将新机器添加到 Horizon Security Server 和 Horizon Agents 之间的任何防火墙规则（PCoIP、Blast）中。
8. **Horizon Console** – 在 Horizon Console 中，将新机器添加到 Remote Desktop Services 场。

### Related Pages

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
