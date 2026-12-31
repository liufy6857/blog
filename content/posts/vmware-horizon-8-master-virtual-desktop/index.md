---
title: "Omnissa Horizon 2503：主虚拟桌面"
date: 2020-08-13T10:53:04
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "黄金镜像", "桌面模板", "VDI", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 3
aliases:
---
使用本文构建一台虚拟桌面，用作其他虚拟桌面的父映像（又称源映像、主映像、黄金镜像）。[RDS 会话主机](https://www.carlstalhood.com/vmware-horizon-8-master-rds-host/)另有单独的文章介绍。

本文适用于所有 Horizon 2006（即 8.0）及更高版本。

- 变更日志
- 虚拟硬件
- Windows
  - 准备工作
  - 电源选项
  - 系统设置
- 安装应用程序
- 防病毒
- Horizon Agent
  - Horizon Agent 安装/升级
  - Dynamic Environment Manager (DEM) Agent 安装/升级
  - 登录监控
  - ClonePrep – 重新武装（Rearm）
- Microsoft FSLogix
  - 为什么选择 FSLogix？
  - FSLogix 安装
- Windows OS Optimization Tool
  - 附加优化
- 快照

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2025 年 4 月 17 日 – Horizon Agent – 针对 [Horizon 2503 (8.15)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)、[DEM 2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1015-ENTERPRISE&productId=1597&rPId=118963) 和 [OS Optimization Tool 2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=CART_OSOT_1_2_HZN_2503&productId=1604&rPId=118992) 进行了更新。
- 2023 年 7 月 7 日 – 添加了指向 VMware 93158 [Information about changes in logon timing data format in Horizon form Horizon 8 2111 and Later](https://kb.vmware.com/s/article/93158?lang=en_US) 的链接。
- 2022 年 11 月 29 日 – 添加了指向 Tristan Tyson [On-boarding VMware Horizon View Instant-Clone VDI Pools into Microsoft Defender Advanced Threat Protection](https://modernenduser.wordpress.com/2020/01/29/on-boarding-vmware-horizon-view-instant-clone-vdi-pools-into-microsoft-defender-advanced-threat-protection/) 的链接。

<a id="hardware"></a>

## 虚拟硬件

Omnissa Tech Zone [Manually Creating Optimized Windows Images for Horizon VMs](https://techzone.omnissa.com/resource/manually-creating-optimized-windows-images-horizon-vms#tested-operating-systems)

1. 虚拟桌面池将使用在主虚拟桌面上指定的相同硬件规格（例如 vCPU、内存大小、网络标签）。请相应调整。
   - 当使用 Microsoft Teams 配合实时音视频（RTAV）时，Omnissa 建议虚拟桌面至少配备 **4vCPU** 和 **4 GB RAM**。参见 Omnissa Docs 中的 [System Requirements for Real-Time Audio-Video](https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesVmulti/page/SystemRequirementsforReal-TimeAudio-Video.html)。
2. 对于新建硬盘，考虑设置 **Thin provision**（精简置备）。

   ![](img_001.webp)

3. 确保虚拟桌面使用 SCSI 控制器。

   ![](img_002.webp)

4. 主虚拟桌面应配置 VMXNET 3 网络适配器。

   ![](img_003.webp)

5. 构建主虚拟桌面时，你可能会从 ISO 启动。
6. 在使用 Horizon Console 基于此主映像创建桌面池之前，确保 CD/DVD 驱动器指向 **Client Device** 且未处于 Connected 状态。关键的是要确保未配置 ISO 文件。

   ![](img_004.webp)

7. 不需要软盘驱动器，因此将其移除。
8. 如果有任何串行端口，将其移除。

## Windows

Omnissa TechZone [Manually Creating Optimized Windows Images for Horizon VMs](https://techzone.omnissa.com/resource/manually-creating-optimized-windows-images-horizon-vms)

<a id="windowsprep"></a>

### 准备工作

- **Windows 11 版本** – Horizon 2111 (8.4) 及更高版本支持 Windows 11。
  - Horizon Agent 2209 (8.7) 和 DEM Agent 2209 (10.7) 及更高版本支持 Windows 11 22H2。
  - Omnissa 表示不要在黄金镜像中添加 vTPM。而是在创建 Instant Clone 池或 Full Clone 池时再添加 vTPM。有多种方法可以在不使用 vTPM 的情况下安装 Windows 11。参见 Omnissa KB 文章 85960 [Omnissa Horizon and Horizon Cloud readiness for Microsoft Windows 11](https://kb.omnissa.com/s/article/85960)。

    ![](img_005.webp)

  - vTPM 需要 Key Provider。vSphere 7 及更高版本有 Native Key Provider，不需要任何额外的服务器或许可证。
    1. 在 vSphere Client 的 **Inventory** 中，单击 vCenter 对象。在右侧的 **Configure** 选项卡上，向下滚动到 **Key Providers** 并添加一个 **Native Key Provider**。

       ![](img_006.webp)

    2. 添加后，选中它，然后单击 **Back-up** 以将其激活。

       ![](img_007.webp)

       ![](img_008.webp)

- **Windows 10 版本**
  - Omnissa 51663 [Windows 10 Guest OS support FAQ for Horizon 7.13](https://kb.omnissa.com/s/article/51663)。
  - Microsoft 365 Apps 在 LTSC 上不受支持。参见 [Changes to Office and Windows servicing and support](https://techcommunity.microsoft.com/t5/Windows-IT-Pro-Blog/Changes-to-Office-and-Windows-servicing-and-support/ba-p/151509)。
  - Visual Studio 2017 及更高版本在 LTSC 上不受支持。参见 [Visual Studio 2019 Product Family System Requirements](https://docs.microsoft.com/en-us/visualstudio/releases/2019/system-requirements)。
- **VMware Tools。** 在安装 Horizon Agent 之前，先安装最新版本的 VMware Tools 和 Guest Introspection（原名 vShield Endpoint）Driver。
  - 参见 [Omnissa Product Interoperability Matrices](https://interopmatrix.omnissa.com/Interoperability)，了解不同 Horizon Agent 版本所支持的 VMware Tools 版本。
- 对于 **AppVolumes Agent** 和 **Imprivata OneSign agent**（如适用），在安装 Horizon Agent 之前不要安装它们。

<a id="power"></a>

### 电源选项

1. 运行 **Power Options**。右键单击开始菜单以访问 **Power Options**。

   ![](img_009.webp)

2. 单击 **Additional power settings**。

   ![](img_010.webp)

3. 选择 **Ultimate Performance**，或单击箭头显示更多计划，然后选择 **High performance**。

   ![](img_011.webp)

4. 在电源计划旁边，单击 **Change plan settings**。

   ![](img_012.webp)

5. 将 **Turn off the display** 的选择更改为 **Never**，然后单击 **Save changes**。

   ![](img_013.webp)

6. 你也可以使用组策略配置这些设置。

   ![](img_014.webp)

<a id="system"></a>

### 系统设置

1. **域加入。** 使用 **sysdm.cpl** 将计算机加入域。另请参见 Omnissa 2150495 [Computer-based Global Policy Objects (GPOs) that require reboot are not applied on instant clones](https://kb.omnissa.com/s/article/2150495)。

   ![](img_015.webp)

2. 在 **System** 控制面板小程序（**sysdm.cpl**）的 **Remote** 选项卡上，启用 **Remote Desktop**。

   ![](img_016.webp)

3. 如果尚未激活，请使用 KMS 许可证激活 Windows。注意：Instant Clone 仅支持 KMS。

<a id="apps"></a>

## 安装应用程序

**在本地安装应用程序**，如果你希望它们在此主虚拟桌面创建的所有虚拟桌面上都可用。

- 选择安装到 **C:\Program Files** 而不是 **%appdata%** 的安装程序。搜索以下应用程序的 **VDI** 或 **Enterprise** 版本。这些 VDI 版本不会自动更新，因此你需要手动更新它们。
  - Google Chrome – [Chrome Enterprise](https://chromeenterprise.google/browser/download/)
  - Microsoft Edge – [Edge for Business](https://www.microsoft.com/en-us/edge/business/download)
  - Microsoft Teams – [Teams for VDI](https://learn.microsoft.com/en-us/microsoftteams/new-teams-vdi-requirements-deploy)
  - Microsoft OneDrive – [Install the sync app per machine](https://docs.microsoft.com/en-us/onedrive/per-machine-installation)
  - Zoom – [Zoom VDI](https://support.zoom.us/hc/en-us/articles/360031096531-Getting-Started-with-VDI)
  - WebEx – [WebEx VDI](https://help.webex.com/en-us/article/ntp1us7/Webex-App-%7C-VDI-release-notes#_ff8dd002-55da-4c64-a481-32a465c09fc1)
  - Cisco Jabber – [Jabber VDI](https://www.webex.com/downloads/jabber/jabber-vdi.html)
  - 等等。

或者你可以使用 **分层（Layering）** 产品（例如 Omnissa App Volumes、Microsoft MSI-X App Attach、Liquidware FlexApp）或应用 **流式（Streaming）** 产品（例如 ThinApp、Microsoft App-V）。注意：如果应用程序安装在主映像中，登录速度最快。所有应用分层/流式技术都会引入登录延迟。你可以使用 [Microsoft FSLogix App Masking](https://learn.microsoft.com/en-us/fslogix/tutorial-application-rule-sets) 隐藏不应让用户看到的应用程序和开始菜单快捷方式。

<a id="antivirus"></a>

## 防病毒

Omnissa Tech Zone [Antivirus Considerations in a Horizon Environment](https://techzone.omnissa.com/resource/antivirus-considerations-horizon-environment) 包含针对 Horizon、App Volumes、Dynamic Environment Manager、ThinApp 等的排除项。

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

### Carbon Black

[Interoperability of VMware Carbon Black and Horizon (79180)](https://kb.omnissa.com/s/article/79180?lang=en_US)

#### Windows Defender Antivirus

[Configuring Microsoft Defender Antivirus for non-persistent VDI machines](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/configuring-microsoft-defender-antivirus-for-non-persistent-vdi/ba-p/1489633) – Microsoft 博客

[Deployment guide for Windows Defender Antivirus in a virtual desktop infrastructure (VDI) environment](https://docs.microsoft.com/en-us/windows/security/threat-protection/windows-defender-antivirus/deployment-vdi-windows-defender-antivirus) – Microsoft Docs

![](img_017.webp)

[Onboarding and servicing non-persistent VDI machines with Microsoft Defender ATP](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/onboarding-and-servicing-non-persistent-vdi-machines-with/ba-p/1360721)

![](img_018.webp)

对于 Instant Clone，Defender ATP 的 onboard 脚本应作为 ClonePrep post-sync 脚本运行。参见 Tristan Tyson [On-boarding VMware Horizon View Instant-Clone VDI Pools into Microsoft Defender Advanced Threat Protection](https://modernenduser.wordpress.com/2020/01/29/on-boarding-vmware-horizon-view-instant-clone-vdi-pools-into-microsoft-defender-advanced-threat-protection/)。

## Horizon Agent

<a id="agent"></a>

### Horizon Agent 安装/升级

在主虚拟桌面上安装 Horizon Agent。升级采用就地升级方式。

1. **延迟** – 在 Horizon 2111 (8.4) 及更高版本中，Horizon Agent 机器与 Connection Server 之间的最大延迟为 120ms。较旧版本的 Horizon 最大延迟更低。
2. **组策略** – 在将 Horizon 组策略设置重新配置到 **Omnissa** 节点下（而不是 **VMware** 节点下）之前，不要将 Horizon Agent 升级到 2412 或更高版本。
3. **VMware Tools** – 仅在安装 VMware Tools 之后再安装 Horizon Agent。
  1. 最新版本的 VMware Tools 修复了[安全漏洞](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23678)。
  2. 如果需要更新 VMware Tools，请卸载 Horizon Agent，升级 VMware Tools，然后重新安装 Horizon Agent。
  3. 参见 [Omnissa Product Interoperability Matrices](https://interopmatrix.omnissa.com/Interoperability)，了解不同 Horizon Agent 版本所支持的 VMware Tools 版本。
4. Horizon 2503 (8.15) 是一个[扩展服务分支（Extended Service Branch）](https://kb.omnissa.com/s/article/86477)，自其 2024 年 1 月发布日期起支持三年。
5. 下载 [Horizon Agent 2503 (8.15)](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)。

   ![](img_019.webp)

6. 运行下载的 **Omnissa-Horizon-Agent-x86_64-2503-8.15.0.exe**。

   ![](img_020.webp)

7. 如果你需要 URL Content Redirection 功能，则必须使用以下开关运行 Agent 安装程序：`/v URL_FILTERING_ENABLED=1`
8. 如果你需要 8.7 及更高版本中的 UNC Path Redirection 功能，则必须使用以下开关运行 Agent 安装程序：`/v ENABLE_UNC_REDIRECTION=1`。你可以组合使用这两个开关。

   ![](img_021.webp)

9. 在 *Welcome to the Installation Wizard for Omnissa Horizon Agent* 页面中，单击 **Next**。

   ![](img_022.webp)

10. 在 *Network protocol configuration* 页面中，选择 **IPv4**，然后单击 **Next**。

    ![](img_023.webp)

11. 在 *Custom Setup* 页面中，有几个默认未启用的功能。Dynamic Environment Manager (DEM) 中的 [Horizon Smart Policies](https://www.carlstalhood.com/vmware-user-environment-manager/#horizonsmartpolicies) 可以控制其中一些功能，但前提是这些功能已安装。
  1. 如果你需要 **USB Redirection**，则启用该功能。

     ![](img_024.webp)

  2. Horizon Agent 2006 (8.0) 及更高版本不包含 **Persona**。
  3. 如果你需要 **Scanner Redirection**，则启用该功能。注意：Scanner Redirection 会影响主机密度。

     ![](img_025.webp)

  4. **Horizon Performance Tracker** 会向 Agent 添加一个程序，用于向用户显示远程会话的性能。你可以发布 Tracker。

     ![](img_026.webp)

     ![](img_027.webp)

  5. 在 Horizon 2206 及更高版本中，**Storage Drive Redirection** 提供比 **Client Drive Redirection** 更快的性能。

     ![](img_028.webp)

12. 完成选择后单击 **Next**。
13. 如果你看到 *Remote Desktop Protocol Configuration* 屏幕，则选择 **Enable** 并单击 **Next**。

    ![](img_029.webp)

14. 在 *Ready to Install the Program* 页面中，Horizon Agent 2306 及更高版本有一个选项 **Automatically restart system on successful completion**。单击 **Install**。

    ![](img_030.webp)

15. 在 *Installer Completed* 页面中，单击 **Finish**。

    ![](img_031.webp)

16. 提示重启时单击 **Yes**。

    ![](img_032.webp)

17. 如果你想知道安装期间选择了哪些功能，请查看 **HKLM\Software\Omnissa\Horizon\Installer\Features_HorizonAgent**（或 **HKLM\Software\VMware, Inc.\Installer\Features_HorizonAgent**）。或者查看安装日志文件，详见 Paul Grevink [View Agent, what is installed?](https://paulgrevink.wordpress.com/2016/07/16/view-agent-what-is-installed/)

    ![](img_033.webp)

  - 要向现有 Horizon Agent 安装添加功能，请使用命令行，详见 Terence Luk 的 [Add features to an existing VMware Horizon View 7.x Agent install](http://terenceluk.blogspot.com/2018/03/add-features-to-existing-vmware-horizon.html)。

    ![](img_034.webp)

18. 要验证 URL Content Redirection 功能是否已安装，检查是否存在 **C:\Program Files\Omnissa\Horizon\Agent\bin\UrlRedirection**（或 **C:\Program Files\VMware\VMware View\Agent\bin\UrlRedirection**）。

    ![](img_035.webp)

19. [URL Content Redirection 使用组策略进行配置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#urlredirection)。
20. 要验证 UNC Content Redirection 功能是否已安装，检查是否存在 **C:\Program Files\Omnissa\Horizon\Agent\bin\UncRedirection**（或 **C:\Program Files\VMware\VMware View\Agent\bin\UncRedirection**）。

    ![](img_036.webp)

<a id="uem"></a>

### 安装/升级 Dynamic Environment Manager (DEM) Agent

Horizon 2006 (8.0) 及更高版本的所有版本都有权使用 Dynamic Environment Management (DEM)。

- Horizon Standard Edition 和 Horizon Advanced Edition 有权使用 **DEM Standard Edition**，它只包含替代 Persona 的个性化功能。如果你使用 FSLogix Profile Container 管理配置文件，那么你可能不需要 DEM Standard Edition。
- Horizon Enterprise Edition 有权使用 **DEM Enterprise Edition**，它包含所有 DEM 功能，包括 Smart Policies、Privilege Elevation 等。

DEM 2006 及更新的 Agent（FlexEngine）需要额外配置才能启用 DEM Computer Settings。你可以在每台 DEM Agent 机器上配置注册表设置，也可以在 DEM Agent 2103 及更高版本中使用安装程序命令行开关。两者都在 Omnissa Docs 的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html) 中有详细说明。

- [Group Policy Preferences](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy) 可以将这些注册表项推送到 Horizon Agent 机器。你也可以在主映像中手动修改注册表。最低要求的注册表值为 **Enabled** 和 **ConfigFilePath**，详见 Omnissa Docs 的 [Perform Installation with Computer Environment Settings Support](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/PerformInstallationwithComputerEnvironmentSettingsSupport.html)。有关其他注册表值的列表，请参见 Omnissa Docs 的 [FlexEngine Configuration for Computer Environment Settings](https://docs.omnissa.com/bundle/DEMInstallConfigGuideV2406/page/FlexEngineConfigurationforComputerEnvironmentSettings.html)。

  ![](img_037.webp)

- 命令行安装大致如下。命令行安装程序开关设置与上面所示相同的 **ConfigFilePath** 和 **Enabled** 注册表值。msiexec /i "\\fs01\bin\Omnissa\DEM\Omnissa-DEM-Enterprise-2503-10.15\Omnissa Dynamic Environment Manager Enterprise 2503 10.15 x64.msi" /qn COMPENVCONFIGFILEPATH=\\fs01\DEMConfig\general

  ![](img_038.webp)

要安装 DEM Agent：

1. **Windows 10 兼容性** – 参见 Omnissa 57386 [Omnissa Dynamic Environment Manager and Windows 10 Versions Support Matrix](https://kb.omnissa.com/s/article/57386)
2. 确保任何 GPO 中都未启用 **Prevent access to registry editing tools**，因为此设置会阻止 FlexEngine 正常运行。
3. DEM 2503 (10.15) 是一个 ESB 版本。
4. 根据你的授权，下载 [DEM 2503 (10.15) Enterprise Edition](https://customerconnect.omnissa.com/downloads/details?downloadGroup=DEM-1015-ENTERPRISE&productId=1597&rPId=118963)。对于 ESB Horizon，请下载与你的 [ESB 版本 Horizon](https://customerconnect.vmware.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon/2312) 捆绑的 DEM 版本。

   ![](img_039.webp)

5. 运行解压后的 **Omnissa Dynamic Environment Manager Enterprise 2503 10.15 x64.msi**。

   ![](img_040.webp)

6. 在 *Welcome to the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，勾选 **I accept** 旁边的复选框并单击 **Next**。

   ![](img_041.webp)

7. 在 *Destination Folder* 页面中，单击 **Next**。

   ![](img_042.webp)

8. 在 *Choose Setup Type* 页面中，单击 **Custom**。

   ![](img_043.webp)

9. 在 *Custom Setup* 页面中，单击 **Next**。注意：DEM Management Console 通常安装在管理员的机器上。

   ![](img_044.webp)

10. 在 *Ready to install Omnissa Dynamic Environment Manager Enterprise* 页面中，单击 **Install**。

    ![](img_045.webp)

11. 在 *Completed the Omnissa Dynamic Environment Manager Enterprise Setup Wizard* 页面中，单击 **Finish**。

    ![](img_046.webp)

12. 如果你有映射 USB 设备（例如 USB 驱动器）的 PCoIP Zero Client，则可能需要设置以下注册表值：
  - HKLM\Software\Omnissa\Omnissa VDM\Agent\USB
    - **UemFlags** (DWORD) = 1
13. DEM 使用[组策略](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)启用，并使用 [DEM Management Console](https://www.carlstalhood.com/vmware-user-environment-manager/) 配置。
  - DEM 也可以在没有 Active Directory（组策略）的情况下启用；详情请参见 Omnissa 文章 2148324 [Configuring advanced UEM settings in NoAD mode](https://kb.omnissa.com/s/article/2148324)。

<a id="logonmonitor"></a>

### 登录监控

参见 Omnissa 93158 [Information about changes in logon timing data format in Horizon form Horizon 8 2111 and Later](https://kb.omnissa.com/s/article/93158?lang=en_US)。

默认情况下，在 **services.msc** 中，**Omnissa Horizon Logon Monitor** 服务（或 **VMware Horizon View Logon Monitor** 服务）未在运行。将其设置为 **Automatic** 并启动它。

![](img_047.webp)

登录日志存储在每个 Horizon Agent 上的 **C:\programdata\VMware\VMware Logon Monitor\Logs** 中。

![](img_048.webp)

每个会话日志文件内部都有登录时间统计信息。

![](img_049.webp)

<a id="rearm"></a>

### ClonePrep – 重新武装（Rearm）

默认情况下，当 Horizon 创建 Instant Clone 时，ClonePrep 执行的任务之一就是重新武装许可证。你可以通过设置以下注册表项来阻止重新武装：

- HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\services\**omn-instantclone-ga**（或 **vmware-viewcomposer-ga**）
  - **SkipLicenseActivation** (DWORD) = 0x1

<a id="fslogix"></a>

## Microsoft FSLogix

<a id="fslogixoverview"></a>

### 为什么选择 FSLogix？

[Microsoft FSLogix](https://learn.microsoft.com/en-us/fslogix/how-to-install-fslogix) 有两个主要功能：

- **Profile Container** 是 DEM Personalization 的替代方案。
- **App Masking** 是 App Volumes 的替代方案。

DEM 有三类功能：**Personalization**、**User Settings** 和 **Computer Settings**。FSLogix Profile Container 只替代 Personalization 功能集。通常你会用 FSLogix Profile Container 管理配置文件，并使用 DEM 管理 User Settings 和 Computer Settings。以下是 FSLogix Profile Container 相对于 DEM Personalization 的一些优势：

- FSLogix Profile Container 保存整个配置文件，而 DEM Personalization 需要你指定要保存的每个设置位置。FSLogix 是“一劳永逸”的，而 DEM Personalization 需要针对每个应用程序进行调整。
- 在登录时，DEM Personalization 必须下载并解压每个应用程序的配置文件设置，这会耗费时间。FSLogix 只是挂载用户的配置文件磁盘，比 DEM Personalization 更快。
- FSLogix Profile Container 对 Microsoft Office 产品生成的漫游缓存和搜索索引（例如 Outlook .ost 文件）有专门的支持。
- FSLogix 由 Microsoft 拥有、开发和提供支持。

与 DEM Personalization 相比，FSLogix 也有一些挑战：

- FSLogix 配置文件磁盘消耗大量磁盘空间。FSLogix 配置文件磁盘的默认最大大小为每个用户 30 GB。
- FSLogix 配置文件磁盘文件共享的高可用性具有挑战性。文件服务器的高可用性能力必须能够处理始终处于打开状态的 .vhdx 文件。DFS Replication 不是可接受的 HA 解决方案。一种选择是 Microsoft Scale Out File Server (SOFS) 集群。另一种选择是 Nutanix Files。

Omnissa App Volumes 有一些缺点，包括以下内容：

- 必须构建、维护和排错的完全独立的基础设施。
- 挂载 AppStack 时会在登录期间引入延迟。
- AppStack 有时会与基础映像或其他 AppStack 发生冲突。

另一种方法是在基础映像上安装所有应用程序，并使用 **[FSLogix App Masking](https://docs.microsoft.com/en-us/fslogix/application-masking-rules-ht)** 向未授权用户隐藏未授权的应用程序。登录期间无延迟。

Microsoft FSLogix 对所有 Microsoft RDS CAL、Microsoft Virtual Desktop Access 每用户 CAL 以及所有 Microsoft Enterprise E3/E5 每用户许可证都是免费的。请注意，按设备许可证不包括在内。参见 Microsoft Docs 中的 [Eligibility Requirements](https://learn.microsoft.com/en-us/fslogix/overview#eligibility-requirements)。

<a id="fslogixinstall"></a>

### FSLogix 安装

执行以下操作以在 Horizon Agent 机器上安装 Microsoft FSLogix：

1. 转到 [https://docs.microsoft.com/en-us/fslogix/install-ht](https://learn.microsoft.com/en-us/fslogix/how-to-install-fslogix#download-fslogix) 并单击 **download** 链接。

   ![](img_050.webp)

2. 解压下载的 .zip 文件。
3. 在 FSLogix **\x64\Release** 文件夹中，运行 **FSLogixAppsSetup.exe**。

   ![](img_051.webp)

4. 勾选 **I agree to the license terms and conditions** 旁边的复选框并单击 **Install**。

   ![](img_052.webp)

5. 在 **Setup Successful** 页面中，单击 **Restart**。

   ![](img_053.webp)

6. 确保 **Windows Search** 服务设置为 **Automatic** 并且正在 **Running**。

   ![](img_054.webp)

7. 如果 Office 已经安装，则在安装并启动 Windows Search Service 之后修复 Office 安装。

   ![](img_055.webp)

FSLogix 通过[组策略](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#fslogix)或[在每台 FSLogix Agent 机器上编辑注册表值](https://learn.microsoft.com/en-us/fslogix/tutorial-configure-profile-containers)来配置。

<a id="optimize"></a>

## Windows OS Optimization Tool

1. 参见 Omnissa Tech Zone 中的 [Windows OS Optimization Tool for Horizon Guide](https://techzone.omnissa.com/resource/windows-os-optimization-tool-horizon-guide)，了解此工具的详细信息。
2. 下载 [Windows OS Optimization Tool](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/os_optimization_tool/2503)。版本 2503 支持 Horizon 2503。

   ![](img_056.webp)

3. 运行 **VMwareOSOptimizationTool-x86_64.exe**。

   ![](img_057.webp)

4. 在 **Optimize** 选项卡上，单击窗口底部的 **Analyze**。

   ![](img_058.webp)

5. 在窗口顶部附近单击 **Common Options** 按钮，并在每个页面上进行选择。完成后单击 **OK**。

   ![](img_059.webp)

   ![](img_060.webp)

6. 右上角名为 **Analysis Summary** 的框中显示尚未应用的优化数量。

   ![](img_061.webp)

7. 查看各项优化并根据需要进行更改。然后在右下角单击 **Optimize**。

   ![](img_062.webp)

8. **History** 选项卡允许你回滚优化。

   ![](img_063.webp)

9. **Finalize** 选项卡包含每次封装父映像时都应运行的任务。

   ![](img_064.webp)

10. **Update** 选项卡允许你重新启用 Windows Update，以便更新父映像。

    ![](img_065.webp)

<a id="additionaloptimizations"></a>

#### 附加优化

**额外的 Windows 10 优化**

- James Rankin [Improving Windows 10 logon time](https://4sysops.com/archives/improving-windows-10-logon-time/)：
  - 使用 **Remove-AppXProvisionedPackage** 移除现代应用。有关要移除的应用列表，请参阅该文章。另请参见 James Rankin [Everything you wanted to know about virtualizing, optimizing and managing Windows 10…but were afraid to ask – part #3: MODERN APPS](http://appsensebigot.blogspot.com/2016/09/everything-you-wanted-to-know-about_12.html)
  - 导入标准的 **Start Tiles layout**（Export-StartLayout）
  - 创建模板用户配置文件
- Carl Luberti（Microsoft）[Windows 10 VDI Optimization Script](https://github.com/cluberti/VDI)

<a id="snapshot"></a>

## 快照

1. 确保主虚拟桌面配置为使用 DHCP。

   ![](img_066.webp)

2. 如果连接到控制台，请运行 **ipconfig /release**。

   ![](img_067.webp)

3. 运行防病毒封装任务。例如：
  - Symantec：运行完整扫描，然后运行 Virtual Image Exception tool – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)
  - Symantec：运行 ClientSideClonePrepTool –[http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)
4. [Base Image Script Framework (BIS-F)](https://eucweb.com/download-bis-f) 可自动执行许多映像封装任务。该脚本可使用组策略进行配置。

   ![](img_068.webp)

   ![](img_069.webp)

5. 关闭主虚拟桌面。

   ![](img_070.webp)

6. 编辑主虚拟机的设置并断开 CD-ROM。确保虚拟机中未配置任何 ISO。

   ![](img_071.webp)

7. 为主虚拟桌面创建快照。Instant Clone 需要快照。

   ![](img_072.webp)

   ![](img_073.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
