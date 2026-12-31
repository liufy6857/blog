---
title: "VMware Horizon 7.13.3 – 主虚拟桌面"
date: 2016-03-26T08:21:53
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "黄金镜像", "桌面模板", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 5
aliases:
---
使用本文构建一个虚拟桌面，用作其他虚拟桌面的父镜像或源镜像。有关 [RDS 会话主机](https://www.carlstalhood.com/vmware-horizon-7-master-rds-host/) 另有单独的文章。

本文适用于所有 VMware Horizon 7 版本，包括 7.13.3（ESB）。

- 变更日志
- 虚拟硬件
- Windows
  - 准备工作
  - Windows 7 网络热修复
  - Windows 7 黑屏热修复
  - Windows 7 SHA2 热修复
  - 适用于 AppVolumes 的 Windows 7 热修复
  - 电源选项
  - 系统设置
  - Windows 配置文件 v3/v4 热修复
- 安装应用程序
- 防病毒软件
- Horizon 7 Agent
  - Horizon 7 Agent 安装/升级
  - Dynamic Environment Manager (DEM) Agent 安装/升级
  - Unity Touch
  - Composer – Rearm
  - 动态 PCoIP 策略
- Microsoft FSLogix
  - 为什么选择 FSLogix？
  - FSLogix 安装
- VMware OS Optimization Tool
  - 其他优化
- 快照

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2023 年 3 月 21 日 – 更新了 [Horizon Agent 7.13.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 的安装 Horizon Agent 章节
  - 针对 [DEM 2212（即 10.8）](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-ENTERPRISE&productId=1065&rPId=53371) 更新了安装 DEM Agent 章节
- 2022 年 3 月 11 日 – 针对 [Horizon Agent 7.13.2](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装 Horizon Agent 章节
- 2021 年 7 月 16 日 – 针对 [DEM 2106（即 10.3）](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-103-ENTERPRISE&productId=1065&rPId=53371) 更新了安装 DEM Agent 章节
- 2021 年 5 月 31 日 – 新增 FSLogix 章节
- 2021 年 5 月 29 日 – 应用程序 – 新增适用于 VDI 的特殊安装程序列表
- 2021 年 5 月 27 日 – 针对 [Horizon Agent 7.13.1](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装 Horizon Agent 章节
- 2020 年 10 月 24 日 – 更新了 [Horizon 7.10.3 (ESB)](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_10) 的下载链接
- 2020 年 10 月 16 日 – 针对 [Horizon Agent 7.13](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装 Horizon Agent 章节
  - 针对 [DEM 2009（即 10.1）](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-101-ENTERPRISE&productId=1065&rPId=53371) 更新了安装 DEM Agent 章节
- 2020 年 7 月 2 日 – 安装 Horizon Agent – 新增来自 VMware 78434 [使用 VMware VMTools 11.x 时 Horizon 7 的性能问题](https://kb.vmware.com/s/article/78434) 的信息
- 2020 年 6 月 5 日 – 防病毒软件 – 新增指向 [VMware Carbon Black 与 Horizon 的互操作性 (79180)](https://kb.vmware.com/s/article/79180?lang=en_US) 的链接
- 2020 年 6 月 5 日 – 更新了 [Horizon 7.10.2 (ESB)](https://my.vmware.com/group/vmware/info?slug=desktop_end_user_computing/vmware_horizon/7_10) 的下载链接
- 2020 年 4 月 3 日 – VMware OS Optimization Tool 于 [2020 年 4 月](https://flings.vmware.com/vmware-os-optimization-tool#changelog) 更新
- 2020 年 3 月 18 日 – 针对 [Horizon Agent 7.12](https://my.vmware.com/web/vmware/details?downloadGroup=VIEW-7120-STD&productId=967&rPId=43132) 更新了安装 Horizon Agent 章节
  - 针对 [DEM 9.11](https://my.vmware.com/group/vmware/details?downloadGroup=DEM-9110&productId=967&rPId=43134) 更新了安装 DEM Agent 章节

<a id="hardware"></a>

## 虚拟硬件

Lieven D’hoore 提供了一份桌面虚拟机构建检查清单：[VMware Horizon View – Windows 10 黄金镜像创建](https://www.ituda.com/vmware-horizon-view-windows-10-golden-image-creation/)

1. 虚拟桌面池将使用主虚拟桌面上指定的相同硬件规格（例如 vCPU、内存大小、网络标签）。请相应调整。
   - 使用 Microsoft Teams 与实时音视频 (RTAV) 时，VMware 建议虚拟桌面至少具备 **4vCPU** 和 **4 GB RAM**。有关详情，请参阅 VMware Docs 上的 [实时音视频的系统要求](https://docs.vmware.com/en/VMware-Horizon-7/7.10/horizon-remote-desktop-features/GUID-0F38262E-9265-4273-9641-206FAF401CA4.html)。
2. 对于新硬盘，考虑设置为**精简置备 (Thin provision)**。

   ![](img_001.webp)

3. 确保虚拟桌面使用 SCSI 控制器。

   ![](img_002.webp)

4. 主虚拟桌面应配置 VMXNET 3 网络适配器。

   ![](img_003.webp)

5. 构建主虚拟桌面时，您可能会从 ISO 启动。
6. 在使用 View Administrator 创建桌面池之前，请确保 CD/DVD 驱动器指向 Client Device 且处于未连接状态。关键的一点是确保没有配置 ISO 文件。

   ![](img_004.webp)

7. 不需要软盘驱动器，因此将其移除。

   ![](img_005.webp)

8. 如果有任何串行端口，请将其移除。
9. 在设备管理器中，安装 VMware Tools 后，确保视频驱动程序为 VMware SVGA 3D。

   ![](img_006.webp)

10. 如果不是，可以使用 **C:\Program Files\Common Files\VMware\Drivers\video_wddm** 中的驱动程序。

## Windows

VMware TechZone [为 VMware Horizon 虚拟桌面创建优化的 Windows 镜像](https://techzone.vmware.com/creating-optimized-windows-image-vmware-horizon-virtual-desktop)

<a id="windowsprep"></a>

### 准备工作

- **Windows 10 版本**
  - VMware 2149393 [Horizon Agent 支持的 Windows 10 版本，包括所有 VDI 克隆（Horizon 7 上的完整克隆、即时克隆和链接克隆）](https://kb.vmware.com/s/article/2149393)
  - VMware 51663 [Horizon 7.x 和 6.x 的 Windows 10 来宾操作系统支持常见问题](https://kb.vmware.com/s/article/51663)。
  - LTSC 上不支持 Office 365 ProPlus。请参阅 [Office 与 Windows 服务和支持的变更](https://techcommunity.microsoft.com/t5/Windows-IT-Pro-Blog/Changes-to-Office-and-Windows-servicing-and-support/ba-p/151509)。
  - LTSC 上不支持 Visual Studio 2017 及更高版本。请参阅 [Visual Studio 2019 产品系列系统要求](https://docs.microsoft.com/en-us/visualstudio/releases/2019/system-requirements)。
  - 仅支持 Windows 10 企业版和专业版。
  - 仅支持 Horizon Agent 7.0.2 及更高版本。
- **VMware Tools。** 在安装 Horizon 7 Agent 之前，安装最新版本的 VMware Tools 和 Guest Introspection（曾称为 vShield Endpoint）驱动程序。
  - 有关不同版本 Horizon Agent 所支持的 VMware Tools 版本，请参阅 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&23=&139=)。
- **Teradici 音频驱动程序 –** [http://www.teradici.com/web-help/teradici_virtual_audio_driver/1.2.2/release_notes/](http://www.teradici.com/web-help/teradici_virtual_audio_driver/1.2.2/release_notes/)
- 对于 **AppVolumes Agent** 和 **Imprivata OneSign agent**（如适用），请在安装 Horizon 7 Agent 之后再安装它们。

<a id="win7hotfix"></a>

### Windows 7 VMXNET 3 网络热修复

对于 Windows 7 机器：

1. 确保 vSphere 网络端口组允许足够数量的已连接虚拟机。
2. 确保已安装 Windows 7 Service Pack 1。
3. 用于解决 VMXNET 3 问题的推荐热修复是 3125574 [便利汇总 (Convenience Rollup)](https://support.microsoft.com/en-us/help/3125574/convenience-rollup-update-for-windows-7-sp1-and-windows-server-2008-r2)。

   ![](img_007.webp)

  1. 运行 **windows6.1-kb3125574-v4-x64.msi**。

     ![](img_008.webp)

4. 或者，最低要求的热修复是 2550978 [http://support.microsoft.com/kb/2550978](https://support.microsoft.com/en-us/help/2550978/0x0000007b-stop-error-after-you-replace-an-identical-iscsi-network-ada)。

   ![](img_009.webp)

  1. 运行 **Windows6-1-KB2550978.msu**。

     ![](img_010.webp)

5. 当询问是否安装热修复时，单击**是 (Yes)**。
6. 单击**立即重新启动 (Restart Now)**。
7. 安装任一热修复后，按照 [http://support.microsoft.com/kb/315539](https://support.microsoft.com/en-us/help/315539/device-manager-does-not-display-devices-that-are-not-connected) 删除幽灵网卡。

   ![](img_011.webp)

来自 Microsoft KB 文章 [http://support.microsoft.com/kb/235257](https://support.microsoft.com/en-us/help/235257)：对于使用 VMXnet3 网卡的桌面虚拟机，只需将以下注册表设置设为 Microsoft 推荐的值，即可显著提升 View 桌面的峰值视频播放性能：

- 将 **HKLM\System\CurrentControlSet\Services\Afd\Parameters\FastSendDatagramThreshold** 设为 **1500**

<a id="blackscreen"></a>

### Windows 7 黑屏热修复

对于 Windows 7 机器，请申请并安装 Microsoft 热修复 2578159：[登录过程在 Windows 中停止响应](https://support.microsoft.com/en-us/help/2578159/the-logon-process-stops-responding-in-windows-server-2008-r2-or-in-win)。更多信息请参阅 VMware 2073945 [使用 PCoIP 重新连接到 VDI 桌面时显示黑屏](https://kb.vmware.com/s/article/2073945)。

![](img_012.webp)

<a id="sha2hotfix"></a>

### Windows 7 SHA2 热修复

对于 Windows 7 机器，安装 [Microsoft 安全公告 3033929](https://docs.microsoft.com/en-us/security-updates/SecurityAdvisories/2015/3033929)，即 Windows 7 和 Windows Server 2008 R2 的 SHA-2 代码签名支持可用性更新。

![](img_013.webp)

<a id="appvolhotfix"></a>

### 适用于 AppVolumes 的 Windows 7 热修复

对于 Windows 7 机器，安装 Microsoft [mountmgr.sys 热修复](https://support.microsoft.com/en-us/help/2614892/a-computer-stops-responding-because-of-a-deadlock-situation-in-the-mou)。更多信息请参阅 VMware 2126775 [使用 VMware AppVolumes 时登录虚拟机失败或在欢迎屏幕处缓慢](https://kb.vmware.com/s/article/2126775)。

![](img_014.webp)

<a id="power"></a>

### 电源选项

1. 运行**电源选项 (Power Options)**。在 Windows 8 及更高版本中，右键单击开始菜单以访问电源选项。

   ![](img_015.webp)

2. 单击箭头显示更多计划，然后选择**高性能 (High performance)**。

   ![](img_016.webp)

3. 在**高性能**旁边，单击**更改计划设置 (Change plan settings)**。

   ![](img_017.webp)

4. 将**关闭显示器 (Turn off the display)**选项更改为**从不 (Never)**，然后单击**保存更改 (Save changes)**。

   ![](img_018.webp)

<a id="system"></a>

### 系统设置

1. **加入域 (Domain Join)**。对于链接克隆，将机器加入域。对于即时克隆，请参阅 VMware 2150495 [需要在即时克隆上重启的基于计算机的全局策略对象 (GPO) 未应用](https://kb.vmware.com/s/article/2150495)。

   ![](img_019.webp)

2. 在**系统 (System)**控制面板小程序中（右键单击开始菜单 > 系统），单击**远程设置 (Remote settings)**。

   ![](img_020.webp)

3. 启用**远程桌面 (Remote Desktop)**。

   ![](img_021.webp)

4. 如果尚未使用 KMS 许可证激活 Windows，请进行激活。注意：View Composer 仅支持 KMS。

<a id="profilever"></a>

### Windows 配置文件 v3/v4 热修复

漫游用户配置文件与操作系统版本绑定，因此基于 Windows 8.1、Windows 10 或 Windows Server 2012 R2 的计算机上的配置文件与早期版本 Windows 中的漫游用户配置文件不兼容。

配置文件仅在以下客户端与服务器操作系统配对之间兼容：

- v6 = Windows 10 1607 及更高版本、Windows Server 2016、Windows Server 2019
- v5 = Windows 10 1511 及更早版本
- v4 = Windows 8.1 和 Windows Server 2012 R2
- v3 = Windows 8 和 Windows Server 2012
- v2 = Windows 7 和 Windows Server 2008 R2

如果是 Windows 8，请安装热修复 [http://support.microsoft.com/kb/2887239](https://support.microsoft.com/en-us/help/2887239/incompatibility-between-windows-8-roaming-user-profiles-and-roaming-pr)。

如果是 Windows 8.1，请确保已安装更新汇总 2887595。[http://support.microsoft.com/kb/2890783](https://support.microsoft.com/en-us/help/2890783/incompatibility-between-windows-8-1-roaming-user-profiles-and-those-in)

应用此更新后，必须在重新启动计算机之前创建注册表项。

1. 运行 **regedit**。
2. 找到并点击以下注册表子项：
   HKEY_LOCAL_MACHINE\System\CurrentControlset\Services\ProfSvc\Parameters
3. 在**编辑 (Edit)**菜单上指向**新建 (New)**，然后单击 **DWORD 值 (DWORD Value)**。
4. 键入 **UseProfilePathExtensionVersion**。
5. 按住或右键单击 **UseProfilePathExtensionVersion**，然后单击**修改 (Modify)**。
6. 在“数值数据”框中键入 **1**，然后单击**确定 (OK)**。
7. 退出注册表编辑器。

配置 **UseProfilePathExtensionVersion** 注册表项后，必须重新启动计算机。然后，Windows 8.1 会创建用户配置文件，并在配置文件文件夹名称后追加后缀“.v4”，以区别于 Windows 7 中的版本 2 配置文件和 Windows 8 中的版本 3 配置文件。之后，已安装更新汇总 2887595 并配置了 UseProfilePathExtensionVersion 注册表项的基于 Windows 8.1 的计算机将使用版本 4 配置文件。

Windows 8 会创建用户配置文件的新副本，并在配置文件文件夹名称后追加后缀“.v3”，以区别于 Windows 7 的原始版本 2 配置文件。之后，已安装此热修复并配置了 UseProfilePathExtensionVersion 注册表项的基于 Windows 8 的计算机将为用户使用版本 3 配置文件。

<a id="apps"></a>

## 安装应用程序

如果您希望应用程序在基于此主虚拟桌面创建的所有虚拟桌面上均可用，请在本地**安装应用程序**。

- 选择安装到 **C:\Program Files** 而非 **%appdata%** 的安装程序。搜索以下应用程序的 **VDI** 或 **Enterprise** 版本。这些 VDI 版本不会自动更新，因此您必须手动更新它们。
  - Google Chrome – [Chrome Enterprise](https://chromeenterprise.google/browser/download/)
  - Microsoft Edge – [Edge for Business](https://www.microsoft.com/en-us/edge/business/download)
  - Microsoft Teams – [Teams for VDI](https://docs.microsoft.com/en-us/microsoftteams/teams-for-vdi#install-or-update-the-teams-desktop-app-on-vdi)
  - Microsoft OneDrive – [按计算机安装同步应用](https://docs.microsoft.com/en-us/onedrive/per-machine-installation)
  - Zoom – [Zoom VDI](https://support.zoom.us/hc/en-us/articles/360031096531-Getting-Started-with-VDI)
  - WebEx – [WebEx VDI](https://www.webex.com/downloads/teams-vdi.html)
  - Cisco Jabber – [Jabber VDI](https://www.webex.com/downloads/jabber/jabber-vdi.html)
  - 等等。

或者，您可以使用分层产品（例如 VMware App Volumes、Unidesk）或应用程序流式传输（例如 ThinApp、Microsoft App-V）。

<a id="antivirus"></a>

## 防病毒软件

VMware 技术白皮书 [VMware Horizon 7 的防病毒注意事项](https://www.vmware.com/techpapers/2016/antivirus-considerations-for-vmware-horizon-7-10532.html) 包含了 Horizon View、App Volumes、User Environment Manager、ThinApp 等的排除项。

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

### Carbon Black

[VMware Carbon Black 与 Horizon 的互操作性 (79180)](https://kb.vmware.com/s/article/79180?lang=en_US)

#### Symantec

**Symantec 链接**：

- Symantec TECH91070 [Citrix 和终端服务器的 Endpoint Protection 最佳实践](https://support.symantec.com/en_US/article.TECH91070.html)。
- Symantec TECH197344 [Endpoint Protection 12.1.x 和 SEP 14.x 的虚拟化最佳实践](https://support.symantec.com/en_US/article.TECH197344.html)
- Symantec TECH180229 [Endpoint Protection – 非持久性虚拟化最佳实践](https://support.symantec.com/en_US/article.TECH180229.html)
- 如果注销时删除配置文件，请将 Symantec 注册表值 **CloseUserLogFile** 设为 1。Symantec TECH210170 [Citrix 用户会话在注销期间被 ccSvcHst.exe 保持打开](https://support.symantec.com/en_US/article.tech210170.html)

#### Trend Micro

Trend Micro [安装 OfficeScan (OSCE) 后 Citrix 环境登录缓慢](https://success.trendmicro.com/solution/1095115-slow-login-on-citrix-environment-after-installing-officescan-osce)：以下注册表项可用于排查此问题。这些注册表项将允许延迟 OSCE 的启动过程，直到系统成功启动。这可以避免登录期间的死锁情况。

Citrix CTX136680 – [Trend Micro 安装后服务器性能缓慢](https://support.citrix.com/article/CTX136680)。Citrix 会话主机响应缓慢且性能问题在用户尝试登录服务器时更为明显。在某些时候，服务器的性能会受到影响，导致用户登录出现问题并需要重新启动服务器。此问题在中大型会话主机基础架构中更为明显。

Trend Micro 为此类问题提供了注册表修复。在所有受影响的服务器上创建以下注册表项。添加新的 DWORD 值：

[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TmFilterParameters] “DisableCtProcCheck”=dword:00000001

Trend Micro 链接：

- Trend Micro Docs – [Trend Micro 虚拟桌面支持](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/osceag/osceag-clients/virtual_desktop_support.htm#XREF_70521_Trend_Micro)
- Trend Micro Docs – [VDI 预扫描模板生成工具](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/start.htm#osceag/osceag-clients/template_generation_tool.htm)
- Trend Micro 1056314 – [配置 OfficeScan (OSCE) 虚拟桌面基础架构 (VDI) 客户端/代理](https://success.trendmicro.com/solution/1056314-configuring-the-officescan-osce-virtual-desktop-infrastructure-vdi-client-agent-kAJU00000004CVJOA2)
- Trend Micro 1055260 – [在 OfficeScan 中设置虚拟桌面基础架构 (VDI) 的最佳实践](https://success.trendmicro.com/solution/1055260)
- Trend Micro 1056376 – [关于 OfficeScan 中虚拟桌面基础架构/支持的常见问题 (FAQ)](https://success.trendmicro.com/solution/1056376)

<a id="sophos"></a>

#### Sophos

[Sophos Endpoint Security and Control：在虚拟系统上运行 Sophos 的最佳实践](https://community.sophos.com/kb/en-us/110507)：我们收集了以下关于如何优化我们的软件以配合此技术运行的实用信息。

[Sophos Endpoint Security and Control：在远程桌面服务服务器上安装和配置 Sophos Anti-Virus 的注意事项](https://community.sophos.com/kb/en-us/28587)：可能希望禁用 Sophos AutoUpdate 盾牌图标。

[Sophos Endpoint Security and Control：如何将当前版本的 Sophos 包含在用于克隆虚拟机的磁盘镜像中](https://community.sophos.com/kb/en-us/12561)：此过程将确保生成的目标/克隆计算机：

- 在 Enterprise Console 中获得其唯一标识，之后可在其下进行管理。
- 已在创建的镜像上安装并配置所需的 Sophos Anti-Virus 版本。

#### Palo Alto Traps

- [为 Windows 安装 Traps Agent](https://docs.paloaltonetworks.com/cortex/cortex-xdr/6-1/cortex-xdr-agent-admin/traps-agent-for-windows/install-the-traps-agent-for-windows.html)：
  - 虚拟桌面基础架构 (VDI) 安装 — 适用于从已安装 Traps 的黄金镜像复制（也称为生成）的非持久性端点。
  - 临时会话 — 适用于反复恢复到未安装 Traps 的快照（或镜像）的物理或虚拟端点（例如远程桌面服务器）。

#### Windows Defender Antivirus

[为非持久性 VDI 机器配置 Microsoft Defender Antivirus](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/configuring-microsoft-defender-antivirus-for-non-persistent-vdi/ba-p/1489633) – Microsoft Blog

[虚拟桌面基础架构 (VDI) 环境中 Windows Defender Antivirus 的部署指南](https://docs.microsoft.com/en-us/windows/security/threat-protection/windows-defender-antivirus/deployment-vdi-windows-defender-antivirus) – Microsoft Docs

![](img_022.webp)

[使用 Microsoft Defender ATP 载入和维护非持久性 VDI 机器](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/onboarding-and-servicing-non-persistent-vdi-machines-with/ba-p/1360721)

![](img_023.webp)

<a id="cylance"></a>

#### Cylance

CTX232722 [启用 Cylance Memory Protection 时无法启动应用程序](https://support.citrix.com/article/CTX232722)。Cylance 必须以兼容模式运行，才能让 VDA 和 Cylance 在同一台机器上运行。有关详细说明，请参阅该文章。

## Horizon Agent

<a id="agent"></a>

### Horizon Agent 安装/升级

在主虚拟桌面上安装 Horizon Agent。升级采用原位升级方式。

1. 请参阅 VMware 2149393 [Horizon Agent 支持的 Windows 10 版本](https://kb.vmware.com/s/article/2149393)。
  1. Windows 10 版本 1903 由 Horizon Agent 7.8 及更高版本支持。
  2. Windows 10 版本 1809 由 Horizon Agents 7.5.1 及更高版本支持。
2. **VMware Tools** – 只有在安装 VMware Tools 之后才能安装 Horizon Agent。
  1. 如果您需要更新 VMware Tools，请卸载 Horizon Agent、升级 VMware Tools，然后重新安装 Horizon Agent。
  2. 有关不同版本 Horizon Agent 所支持的 VMware Tools 版本，请参阅 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&23=&139=)。
  3. 如果使用 VMware Tools 11.x，VMware 建议运行以下命令：（来源 = VMware 78434 [使用 VMware VMTools 11.x 时 Horizon 7 的性能问题](https://kb.vmware.com/s/article/78434)）C:\Program Files\VMware\VMware Tools\VMwareToolboxCmd.exe" config set appinfo disabled true
3. 检查视频驱动程序，确保其为 **VMware SVGA 3D**。

   ![](img_024.webp)

4. 下载 [Horizon 7.13.3 Agent](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=67367)。

   ![](img_025.webp)

5. 运行下载的 **VMware-Horizon-Agent-x86_64-7.13.3.exe**。

   ![](img_026.webp)

6. 如果您需要 URL Content Redirection 功能，则必须使用以下开关运行 Agent 安装程序：`/v URL_FILTERING_ENABLED=1`

   ![](img_027.webp)

7. 在 *Welcome to the Installation Wizard for VMware Horizon Agent* 页面中，单击**下一步 (Next)**。

   ![](img_028.webp)

8. 在 *License Agreement* 页面中，选择**我接受条款 (I accept the terms)**，然后单击**下一步 (Next)**。

   ![](img_029.webp)

9. 在 *Network protocol configuration* 页面中，选择 **IPv4**，然后单击**下一步 (Next)**。

   ![](img_030.webp)

10. 在 *Custom Setup* 页面中，有若干默认未启用的功能。您可自行启用它们。
  1. 如果您需要 USB 重定向，请启用该功能。

     ![](img_031.webp)

  2. Horizon 7.2 及更高版本具有 **VMware Virtualization Pack for Skype for Business**。有关详情，请参阅 VMware Docs 上的 [配置 Skype for Business](https://docs.vmware.com/en/VMware-Horizon-7/7.11/horizon-remote-desktop-features/GUID-ABE8ACEE-02DE-4F1C-99D8-6B589E1762E9.html)。

     ![](img_032.webp)

  3. 您可以安装 **Instant Clone Agent** 或 **View Composer Agent**，但不能两者都安装。

     ![](img_033.webp)

     ![](img_034.webp)

  4. 根据 VMware Docs 上的 [即时克隆桌面池](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-virtual-desktops/GUID-D7C0150E-18CE-4012-944D-4E9AF5B28347.html)，即时克隆不支持 Persona。

     ![](img_035.webp)

     ![](img_036.webp)

  5. 如果您需要**扫描仪重定向 (Scanner Redirection)**，请启用该功能。注意：扫描仪重定向会影响主机密度。

     ![](img_037.webp)

  6. Horizon 7.3 到 Horizon 7.9 具有 **HTML5 多媒体重定向 (HTML5 Multimedia Redirection)**。在 Horizon 7.10 及更高版本中，**HTML5 浏览器重定向 (HTML5 Browser Redirection)** 似乎会自动安装。要启用和配置这些功能，请参阅 Horizon 组策略中的 [HTML5 重定向](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#html5redirection)。

     ![](img_038.webp)

  7. Horizon 7.6 及更高版本提供了**地理位置重定向 (Geolocation Redirection)** 选项。该功能需要 Internet Explorer 11 的插件和 Horizon Client 4.9。不支持其他浏览器。请参阅 VMware Docs 上的 [配置地理位置重定向](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-remote-desktop-features/GUID-86245ACF-69EE-4EB1-B14F-6D4C873EC7CE.html)。

     ![](img_039.webp)

  8. Horizon 7.5 及更高版本具有 **Horizon Performance Tracker**，它在 Agent 中添加了一个程序，可以向用户显示远程会话的性能。您可以发布此 Tracker。

     ![](img_040.webp)

     ![](img_041.webp)

  9. Horizon 7.7 及更高版本具有 **VMware Integrated Printing** 或 **VMware Advanced Printing** 选项，它取代了较旧的 ThinPrint 技术。VMware Integrated Printing 需要 Horizon Client 4.10 或更高版本。

     ![](img_042.webp)

  10. 如果您启用 **VMware Integrated Printing**，则必须禁用列表中位置更靠上的**虚拟打印 (Virtual Printing)**。

      ![](img_043.webp)

      ![](img_044.webp)

11. 完成选择后，单击**下一步 (Next)**。
12. 在 *Ready to Install the Program* 页面中，单击**安装 (Install)**。

    ![](img_045.webp)

13. 在 *Installer Completed* 页面中，单击**完成 (Finish)**。

    ![](img_046.webp)

14. 当询问是否重新启动时，单击**是 (Yes)**。

    ![](img_047.webp)

15. Horizon Agent 7.13 及更高版本允许您**修改 (Modify)** 安装期间所选的功能。在较旧版本中，您必须卸载 Horizon Agent 并重新安装它。
  - 如果从**应用和功能 (Apps & features)**（或**程序和功能 (Programs and Features)**）中单击**修改 (Modify)**，它会提示您打开提升的命令提示符并运行窗口中显示的命令。

    ![](img_048.webp)

  - 您无法使用此方法在 Manual 与 Instant Clone 之间切换，也无法切换回来。

    ![](img_049.webp)

16. 如果您想了解安装期间选择了哪些功能，请查看 **HKLM\Software\VMware, Inc.\Installer\Features_HorizonAgent**。或者查看安装日志文件，详情请参阅 Paul Grevink [View Agent，安装了什么？](https://paulgrevink.wordpress.com/2016/07/16/view-agent-what-is-installed/)

    ![](img_050.webp)

  - 要向现有的 Horizon Agent 安装添加功能，请使用命令行，详情请参阅 Terence Luk 的 [向现有的 VMware Horizon View 7.x Agent 安装添加功能](http://terenceluk.blogspot.com/2018/03/add-features-to-existing-vmware-horizon.html)。

    ![](img_051.webp)

17. 对于 Horizon Persona（不适用于即时克隆），请启用 **Microsoft Software Shadow Copy Provider** 服务。请参阅 VMware Communities 上的 [Windows 10 与 Persona 管理不同步](https://communities.vmware.com/message/2598696#2598696)。

    ![](img_052.webp)

18. 如果是 Windows 10 版本 1709 配合 View Composer，您可能需要删除 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\BFE\Security`。请参阅 VMware 51518 [VMware Horizon 7.4、7.3.2 和 7.2 配合 Win 10 1709 半年度频道 (SAC) 来宾操作系统的生产支持](https://kb.vmware.com/s/article/51518?other.KM_Utility.getArticleLanguage=1&r=0&other.KM_Utility.getArticleData=1&other.KM_Utility.getArticle=1&other.KM_Utility.getUser=1&ui-comm-runtime-components-aura-components-siteforce-qb.Quarterback.validateRoute=1&other.KM_Utility.getGUser=1)

    ![](img_053.webp)

19. 要验证 URL Content Redirection 功能的安装，请检查是否存在 **C:\Program Files\VMware\VMware View\Agent\bin\UrlRedirection**。

    ![](img_054.webp)

20. 还有一个新的 IE 加载项。

    ![](img_055.webp)

21. [URL Content Redirection 通过组策略进行配置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#urlredirection)。

<a id="uem"></a>

### 安装/升级 Dynamic Environment Manager (DEM) Agent

Dynamic Environment Manager (DEM) 是 User Environment Manager (UEM) 的新名称。

如果您已获得 Dynamic Environment Manager 的许可（Horizon Enterprise Edition），请安装 Dynamic Environment Manager (DEM) Enterprise Agent。

- DEM Enterprise 拥有与 Horizon Enterprise 一直包含的相同或更多功能。DEM Standard 是面向 Horizon 8 Standard Edition 的精简功能版本。
- 注意：UEM 9.1 及更高版本也可以在没有 Active Directory（组策略）的情况下工作；有关详情，请参阅 VMware 2148324 [在 NoAD 模式下配置高级 UEM 设置](https://kb.vmware.com/s/article/2148324)。

DEM 2006 及更高版本的 Agent（FlexEngine）需要额外配置才能启用 DEM Computer Settings。您可以在每台 DEM Agent 机器上配置注册表设置，或者在 DEM Agent 2103 及更高版本中使用安装程序命令行开关。两者的详情均见于 VMware Docs 上的 [执行支持计算机环境设置的安装](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-B2EC9E13-CFE6-46AE-8271-76AF7F6C3411.html)。

- [组策略首选项 (Group Policy Preferences)](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy) 可以将这些注册表项推送到 Horizon Agent 机器。或者您也可以在主镜像中手动修改注册表。最低限度的注册表值为 **Enabled** 和 **ConfigFilePath**，详情见 VMware Docs 上的 [执行支持计算机环境设置的安装](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-B2EC9E13-CFE6-46AE-8271-76AF7F6C3411.html)。有关其他注册表值的列表，请参阅 VMware Docs 上的 [计算机环境设置的 FlexEngine 配置](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-9843478C-9B1D-42DA-9966-0EF79D7109D1.html)。

  ![](img_056.webp)

- 命令行安装大致如下。命令行安装程序开关会设置与上面显示的相同的 **ConfigFilePath** 和 **Enabled** 注册表值。msiexec /i "\fs01\bin\VMware\DEM\VMware-DEM-Enterprise-2212-10.8-GA\VMware Dynamic Environment Manager Enterprise 2106 10.3 x64.msi" /qn COMPENVCONFIGFILEPATH=\\fs01\DEMConfig\general

  ![](img_057.webp)

要安装 DEM Agent：

1. **Windows 10 兼容性** – 请参阅 VMware 57386 [VMware Dynamic Environment Manager 与 Windows 10 版本支持矩阵](https://kb.vmware.com/s/article/57386)
2. 确保任何 GPO 中都未启用**阻止访问注册表编辑工具**，因为此设置会阻止 FlexEngine 正常运行。
3. 根据您的授权，下载 [DEM 2212 (10.8) Enterprise Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-ENTERPRISE&productId=1392&rPId=99632) 或 [DEM 2212 (10.8) Standard Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-STANDARD&productId=1392&rPId=99631)。对于 ESB Horizon，请下载 [ESB 版本 Horizon](https://customerconnect.vmware.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon/2111) 随附的 DEM 版本。

   ![](img_058.webp)

   ![](img_059.webp)

4. 运行解压后的 **VMware Dynamic Environment Manager Enterprise 2212 10.8 x64.msi**。

   ![](img_060.webp)

5. 在 *Welcome to the VMware Dynamic Environment Manager Enterprise Setup Wizard* 页面中，单击**下一步 (Next)**。

   ![](img_061.webp)

6. 在 *End-User License Agreement* 页面中，勾选**我接受条款 (I accept the terms)** 旁边的复选框，然后单击**下一步 (Next)**。

   ![](img_062.webp)

7. 在 *Destination Folder* 页面中，单击**下一步 (Next)**。

   ![](img_063.webp)

8. 出现 *Choose Setup Type* 页面。默认情况下，安装程序仅安装引擎。您可以单击**自定义 (Custom)** 或**完整 (Complete)** 以同时安装 Management Console。Management Console 通常安装在管理员工作站上，而不是主镜像上。

   ![](img_064.webp)

   ![](img_065.webp)

9. 在 *Choose License File* 页面中，如果是在 Horizon Agent 上安装，则不需要许可证文件。单击**下一步 (Next)**。

   ![](img_066.webp)

10. 在 *Ready to install VMware Dynamic Environment Manager Enterprise* 页面中，单击**安装 (Install)**。

    ![](img_067.webp)

11. 在 *Completed the VMware Dynamic Environment Manager Enterprise Setup Wizard* 页面中，单击**完成 (Finish)**。

    ![](img_068.webp)

12. 如果您有映射 USB 设备（例如 USB 驱动器）的 PCoIP 零客户端，则可能需要设置以下注册表值。（来源 = VMware 2151440 [将 User Environment Manager 与零客户端配合使用时智能卡 SSO 失败](https://kb.vmware.com/s/article/2151440)）
  - HKLM\Software\VMware, Inc.\VMware VDM\Agent\USB
    - UemFlags (DWORD) = 1

<a id="unity"></a>

### Unity Touch

借助 Unity Touch 功能，平板电脑和智能手机用户可以从 Unity Touch 侧边栏快速导航到 Horizon View 桌面应用程序或文件。虽然最终用户可以指定哪些收藏应用程序显示在侧边栏中，但为了更加方便，管理员可以配置默认的收藏应用程序列表。

在 Unity Touch 侧边栏中，用户指定的收藏应用程序和收藏文件存储在用户的配置文件中。对于非持久性桌面池，请启用漫游配置文件。

要设置默认的收藏应用程序列表：

1. 导航到 HKLM\Software\Wow6432Node\VMware, Inc.\**VMware Unity**
2. 创建一个名为 **FavAppList** 的字符串值。
3. 使用格式指定默认收藏应用程序：`path-to-app-1|path-to-app-2|path-to-app-3|…`。例如：

```
Programs/Accessories/Accessibility/Speech Recognition.lnk|Programs/VMware/VMware vSphere Client.lnk|Programs/Microsoft Office/Microsoft Office 2010 Tools/Microsoft Office 2010 Language Preferences.lnk
```

可以通过将 HKEY_LOCAL_MACHINE\Software\VMware,Inc.\VMware Unity\enabled 设置为 **0** 来禁用 Unity Touch。

有关详细信息，请参阅 VMware Docs 上的 [配置 Unity Touch 显示的收藏应用程序](https://docs.vmware.com/en/VMware-Horizon-7/7.10/horizon-remote-desktop-features/GUID-0117FC59-5708-4F76-9B86-55FC363E3534.html)。

<a id="rearm"></a>

### Composer – Rearm

默认情况下，当 View Composer 创建链接克隆并运行 QuickPrep 时，任务之一就是重新武装 (rearm) 许可。您可以通过设置以下注册表项来阻止重新武装：

- HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\services\**vmware-viewcomposer-ga**
  - **SkipLicenseActivation** (DWORD) = 0x1

<a id="dynamic"></a>

### 动态 PCoIP 策略

如果您希望根据用户连接方式更改 PCoIP 策略（例如剪贴板重定向、客户端打印机等），请参阅 VMware 博客文章 [VMware Horizon View 的秘密武器](https://blogs.vmware.com/consulting/2015/10/vmware-horizon-view-secret-weapon.html)。该文章介绍了如何配置 **VMware Horizon View Script Host** 服务来运行脚本，根据用户所连接的 Connection Server 更改 PCoIP 配置。文章中包含了完整的脚本。

![](img_069.webp)

<a id="fslogix"></a>

## Microsoft FSLogix

<a id="fslogixoverview"></a>

### 为什么选择 FSLogix？

[Microsoft FSLogix](https://docs.microsoft.com/en-us/fslogix/install-ht) 有两个主要功能：

- **Profile Container** 是 VMware DEM Personalization 的替代方案。
- **App Masking** 是 VMware App Volumes 的替代方案。

DEM 有三类功能：**Personalization**、**User Settings** 和 **Computer Settings**。FSLogix Profile Container 仅替代 Personalization 功能集。通常，您会使用 FSLogix Profile Container 处理配置文件，并使用 DEM 处理 User Settings 和 Computer Settings。与 DEM Personalization 相比，FSLogix Profile Container 具有以下一些优势：

- FSLogix Profile Container 保存整个配置文件，而 DEM Personalization 要求您指定要保存的每个设置位置。FSLogix 是“设置后即可不管”，而 DEM Personalization 需要针对每个应用程序进行调整。
- 登录时，DEM Personalization 必须下载并解压每个应用程序的配置文件设置，这需要时间。FSLogix 只是挂载用户的配置文件磁盘，这比 DEM Personalization 更快。
- FSLogix Profile Container 对 Microsoft Office 产品生成的漫游缓存和搜索索引（例如 Outlook .ost 文件）提供特殊支持。
- FSLogix 由 Microsoft 拥有、开发和提供支持。

与 DEM Personalization 相比，FSLogix 存在以下一些挑战：

- FSLogix 配置文件磁盘会占用大量磁盘空间。FSLogix 配置文件磁盘的默认最大大小为每用户 30 GB。
- FSLogix 配置文件磁盘文件共享的高可用性具有挑战性。文件服务器的高可用性能力必须能够处理始终打开的 .vhdx 文件。DFS 复制不是可接受的高可用性解决方案。一种选择是 Microsoft 横向扩展文件服务器 (SOFS) 群集。另一种选择是 Nutanix Files。

VMware App Volumes 存在一些缺点，包括：

- 必须构建、维护和排查完全独立的基础架构。
- 随着 AppStacks 的挂载，登录期间会引入延迟。
- AppStacks 有时会与基础镜像或其他 AppStacks 发生冲突。

另一种方法是将所有应用程序安装在基础镜像上，并使用 **[FSLogix App Masking](https://docs.microsoft.com/en-us/fslogix/application-masking-rules-ht)** 向未授权用户隐藏未授权的应用程序。登录期间没有延迟。

Microsoft FSLogix 对所有 Microsoft RDS CAL、Microsoft Virtual Desktop Access 每用户 CAL 以及所有 Microsoft Enterprise E3/E5 每用户许可证免费。注意，每设备许可证除外。请参阅 Microsoft Docs 上的 [许可要求](https://docs.microsoft.com/en-us/fslogix/overview#requirements)。

<a id="fslogixinstall"></a>

### FSLogix 安装

按以下步骤在 Horizon Agent 机器上安装 Microsoft FSLogix：

1. 转到 [https://docs.microsoft.com/en-us/fslogix/install-ht](https://docs.microsoft.com/en-us/fslogix/install-ht) 并单击 **download** 链接。

   ![](img_070.webp)

2. 解压下载的 .zip 文件。
3. 在 FSLogix 的 **\x64\Release** 文件夹中，运行 **FSLogixAppsSetup.exe**。

   ![](img_071.webp)

4. 勾选**我同意许可条款和条件 (I agree to the license terms and conditions)** 旁边的复选框，然后单击**安装 (Install)**。

   ![](img_072.webp)

5. 在 **Setup Successful** 页面中，单击**重启 (Restart)**。

   ![](img_073.webp)

6. 确保 **Windows Search** 服务设置为**自动 (Automatic)** 且处于**正在运行 (Running)** 状态。

   ![](img_074.webp)

7. 如果 Office 已安装，请在安装并启动 Windows Search 服务后修复 Office 安装。

   ![](img_075.webp)

FSLogix 通过[组策略](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#fslogix)或[在每台 FSLogix Agent 机器上编辑注册表值](https://docs.microsoft.com/en-us/fslogix/configure-profile-container-tutorial)进行配置。

<a id="optimize"></a>

## VMware OS Optimization Tool

1. 有关此工具的详细信息，请参阅 [VMware Windows 操作系统优化工具指南](https://techzone.vmware.com/resource/vmware-operating-system-optimization-tool-guide)。
2. 下载 [VMware OS Optimization Tool](https://labs.vmware.com/flings/vmware-os-optimization-tool) VMware fling。

   ![](img_076.webp)

3. 运行解压后的 **VMwareOSOptimizationTool.exe**。

   ![](img_077.webp)

4. 在**优化 (Optimize)** 选项卡上，选择一个模板。
5. 然后单击窗口底部的**分析 (Analyze)**。

   ![](img_078.webp)

6. 在**优化 (Optimize)** 选项卡上，查看优化项并根据需要进行更改。然后在左下角单击**优化 (Optimize)**。

   ![](img_079.webp)

7. **历史记录 (History)** 选项卡允许您回滚优化。

   ![](img_080.webp)

8. **完成 (Finalize)** 选项卡包含每次封装主镜像时都应运行的任务。

   ![](img_081.webp)

<a id="additionaloptimizations"></a>

#### 其他优化

**其他 Windows 10 优化**

- James Rankin [改善 Windows 10 登录时间](https://4sysops.com/archives/improving-windows-10-logon-time/)：
  - 使用 **Remove-AppXProvisionedPackage** 删除现代应用。文章中列出了可删除的应用。另请参阅 James Rankin [关于虚拟化、优化和管理 Windows 10 您想知道的但不敢问的一切 – 第 3 部分：现代应用](http://appsensebigot.blogspot.com/2016/09/everything-you-wanted-to-know-about_12.html)
  - 导入标准**开始屏幕磁贴布局 (Start Tiles layout)**（Export-StartLayout）
  - 创建模板用户配置文件
- Carl Luberti (Microsoft) [Windows 10 VDI 优化脚本](https://github.com/cluberti/VDI)
- Microsoft 的 [Windows 8 VDI 优化脚本](https://blogs.technet.microsoft.com/jeff_stokes/2013/04/09/hot-off-the-presses-get-it-now-the-windows-8-vdi-optimization-script-courtesy-of-pfe/)。

**其他 Windows 7 优化**

Microsoft 已[汇总了一个包含各种优化指南链接的列表](https://social.technet.microsoft.com/wiki/contents/articles/4495.list-of-resources-on-windows-7-optimization-for-vdi.aspx)。

为了 VDI 用途而专门优化 Windows 7 虚拟机 (VM) 模板（或镜像）是一种常见做法。通常此类自定义包括以下内容。

- 最小化占用空间，例如禁用操作系统以“无状态”或“非持久性”方式使用时不需要的某些功能和服务。这对于磁盘密集型工作负载尤其重要，因为磁盘 I/O 是 VDI 部署的常见瓶颈。（特别是当多个 VM 具有相同且时间对齐的 I/O 模式时）。
- 锁定用户界面（例如针对特定任务工作人员进行优化）。

尽管如此，某些做法颇具争议，并且在实际部署之间各不相同。是否禁用某个特定组件的确切选择取决于客户要求和 VDI 使用模式。例如，在个性化虚拟桌面场景中，需要禁用的内容要少得多，因为机器并非完全“无状态”。一些客户严重依赖特定的 UI 功能，而其他客户则可以相对容易地牺牲这些功能以换取性能或标准化（从而增强可支持性并可能提高安全性）。这是 Microsoft 不正式发布任何“VDI 调优”指南的主要原因之一。

不过，社区或第三方已经发布了许多此类论文甚至工具。本 Wiki 页面旨在作为此类资源的统一且全面的列表。

Daniel Ruiz [XenDesktop Windows 7 优化与 GPO 设置](https://danielruiz.net/2013/02/26/xendesktop-windows-7-optimization-and-gpos-settings/)

Microsoft 白皮书 [Windows 7 桌面虚拟化的性能优化指南](https://blogs.technet.microsoft.com/yongrhee/2013/11/09/performance-optimization-guidelines-for-windows-7-desktop-virtualization/)

<a id="snapshot"></a>

## 快照

1. 确保主虚拟桌面已配置为使用 DHCP。

   ![](img_082.webp)

2. 如果连接到控制台，请运行 **ipconfig /release**。

   ![](img_083.webp)

3. 运行防病毒封装任务：
  - Symantec：运行完整扫描，然后运行 Virtual Image Exception 工具 – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)
  - Symantec：运行 ClientSideClonePrepTool –[http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)
4. [基础镜像脚本框架 (BIS-F)](https://eucweb.com/download-bis-f) 可自动执行许多镜像封装任务。该脚本可通过组策略进行配置。
   ![](img_084.webp)![](img_085.webp)
5. 关闭主虚拟桌面。

   ![](img_086.webp)

6. 编辑主虚拟机的设置并断开 CD-ROM。确保虚拟机中未配置任何 ISO。

   ![](img_087.webp)

7. 为主虚拟桌面创建快照。View Composer 需要快照。

   ![](img_088.webp)

   ![](img_089.webp)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
