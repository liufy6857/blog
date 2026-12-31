---
title: "VMware Horizon 6 – 主虚拟桌面"
date: 2015-09-12T09:25:44
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "黄金镜像", "桌面模板", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 5
aliases:
---
使用本文构建一台虚拟桌面，将其作为后续其他虚拟桌面的父映像（parent image）或源映像（source image）。

💡 = 最近更新

<a id="hardware"></a>

## 硬件

1. 虚拟桌面池将使用与主虚拟桌面相同的硬件规格（例如 vCPU、内存大小、网络标签）。请按需调整。
2. 根据需要设置内存。
3. 对于新硬盘，考虑设置为 **Thin provision**（精简置备）。

   ![](img_001.webp)

4. 确保虚拟桌面使用 SCSI 控制器。

   ![](img_002.webp)

5. 主虚拟桌面应配置 VMXNET 3 网络适配器。

   ![](img_003.webp)

6. 构建主虚拟桌面时，你可能会从 ISO 引导启动。
7. 在使用 View Administrator 创建桌面池之前，确保 CD/DVD 驱动器指向 Client Device 且未处于 Connected 状态。关键在于确保没有配置 ISO 文件。

   ![](img_004.webp)

8. 不需要软驱（Floppy drive），将其移除。

   ![](img_005.webp)

9. 如果存在任何串口（Serial port），将其移除。
10. 安装 VMware Tools 后，在设备管理器中确认显卡驱动为 VMware SVGA 3D。

    ![](img_006.webp)

11. 如果不是，可以使用位于 **C:\Program Files\Common Files\VMware\Drivers\video_wddm** 的驱动。

## Windows

<a id="os"></a>

### 操作系统选择

从 Horizon 6.2 开始支持 Windows 10。但不支持 Multimedia Redirection（多媒体重定向）。

<a id="windowsprep"></a>

### 准备工作

- **分区对齐。** 对于 Windows XP，确保分区已对齐。你需要提前在另一台虚拟机上创建磁盘并分区，并设置分区偏移量：**create partition primary align=1024**。Windows 7 不存在此问题。
- **VMware Tools。** 在安装 Horizon 6 Agent 之前，安装最新版本的 VMware Tools 以及 Guest Introspection（原 vShield Endpoint）驱动。
- **Teradici Audio Driver –** [https://techsupport.teradici.com/link/portal/15134/15164/Article/1434/Teradici-Virtual-Audio-Driver-1-2-0-Release-Details-15134-1434](https://help.teradici.com/s/article/kbmigration)
- 对于 **AppVolumes Agent** 和 **Imprivata OneSign agent**（如适用），在安装 Horizon 6 Agent 之前不要安装它们。

<a id="win7hotfix"></a>

### Windows 7 网络修补程序

1. 确保 vSphere 网络端口组允许足够数量的虚拟机连接。
2. 确保已安装 Windows 7 Service Pack 1。
3. 从 [http://support.microsoft.com/kb/2550978](https://support.microsoft.com/en-us/help/2550978/0x0000007b-stop-error-after-you-replace-an-identical-iscsi-network-ada) 下载修补程序 2550978。

   ![](img_007.webp)

4. 运行 **Windows6-1-KB2550978.msu**。

   ![](img_008.webp)

5. 在提示安装修补程序时单击 **Yes**。
6. 单击 **Restart Now**。

按照 [http://support.microsoft.com/kb/315539](https://support.microsoft.com/en-us/help/315539/device-manager-does-not-display-devices-that-are-not-connected) 删除幽灵网卡（ghost NICs）。

对于使用 VMXnet3 网卡的桌面虚拟机，只需将以下注册表设置设为 Microsoft 推荐的值，即可显著提升 View 桌面的峰值视频播放性能：

将 **HKLM\System\CurrentControlSet\Services\Afd\Parameters\FastSendDatagramThreshold** 设置为 **1500**

[如 Microsoft KB 文章 [http://support.microsoft.com/kb/235257](https://support.microsoft.com/en-us/help/235257) 所述]

<a id="blackscreen"></a>

### 黑屏修补程序

VMware 2073945 – *[使用 PCoIP 重新连接到 VDI 桌面时显示黑屏](https://kb.vmware.com/s/article/2073945)*：请求并安装 Microsoft 修补程序 2578159：[*登录过程在 Windows 中停止响应*](https://support.microsoft.com/en-us/help/2578159/the-logon-process-stops-responding-in-windows-server-2008-r2-or-in-win)。

<a id="power"></a>

### 电源选项

1. 运行 **Power Options**。在 Windows 8 及更高版本中，右键单击开始菜单以访问 Power Options。

   ![](img_009.webp)

2. 单击箭头显示更多电源计划，然后选择 **High performance**。

   ![](img_010.webp)

3. 在 **High performance** 旁边单击 **Change plan settings**。

   ![](img_011.webp)

4. 将 **Turn off the display** 的选项改为 **Never**，然后单击 **Save changes**。

   ![](img_012.webp)

<a id="system"></a>

### 系统设置

1. **加入域（Domain Join）。** 对于链接克隆，将计算机加入域。

   ![](img_013.webp)

2. 在 **System** 控制面板小程序中（右键单击开始菜单 > System），单击 **Remote settings**。

   ![](img_014.webp)

3. 启用 **Remote Desktop**。

   ![](img_015.webp)

4. 如果 Windows 尚未激活，请使用 KMS 许可证激活。注意：View Composer 仅支持 KMS。

<a id="profilever"></a>

### Windows 配置文件 v3/v4 修补程序

漫游用户配置文件与操作系统版本绑定，因此基于 Windows 8.1、Windows 10 或 Windows Server 2012 R2 计算机的配置文件与早期 Windows 版本中的漫游用户配置文件不兼容。

配置文件仅在以下客户端与服务器操作系统配对之间兼容：

- Windows 10 与 Windows Server 2016
- Windows 8.1 与 Windows Server 2012 R2
- Windows 8 与 Windows Server 2012
- Windows 7 与 Windows Server 2008 R2
- Windows Vista 与 Windows Server 2008

如果是 Windows 8，请安装修补程序 [http://support.microsoft.com/kb/2887239](https://support.microsoft.com/en-us/help/2887239/incompatibility-between-windows-8-roaming-user-profiles-and-roaming-pr)。

如果是 Windows 8.1，确保已安装更新汇总 2887595。[http://support.microsoft.com/kb/2890783](https://support.microsoft.com/en-us/help/2890783/incompatibility-between-windows-8-1-roaming-user-profiles-and-those-in)

应用此更新后，必须在重启计算机之前创建注册表项。

1. 运行 **regedit**。
2. 定位并点击以下注册表子项：
   HKEY_LOCAL_MACHINE\System\CurrentControlset\Services\ProfSvc\Parameters
3. 在 **Edit** 菜单上指向 **New**，然后单击 **DWORD Value**。
4. 键入 **UseProfilePathExtensionVersion**。
5. 按下并按住（或右键单击）**UseProfilePathExtensionVersion**，然后单击 **Modify**。
6. 在 Value data 框中键入 **1**，然后单击 **OK**。
7. 退出注册表编辑器。

配置 **UseProfilePathExtensionVersion** 注册表项后，必须重启计算机。随后，Windows 8.1 会创建用户配置文件，并在配置文件文件夹名称后追加后缀 “.v4”，以区别于 Windows 7 中的版本 2 配置文件和 Windows 8 中的版本 3 配置文件。之后，安装了更新汇总 2887595 并配置了 UseProfilePathExtensionVersion 注册表项的 Windows 8.1 计算机会使用版本 4 配置文件。

Windows 8 会创建用户配置文件的新副本，并在配置文件文件夹名称后追加后缀 “.v3”，以区别于 Windows 7 的原始版本 2 配置文件。此后，安装了此修补程序并配置了 UseProfilePathExtensionVersion 注册表项的 Windows 8 计算机会为用户使用版本 3 配置文件。

<a id="apps"></a>

## 安装应用程序

如果你希望基于该主虚拟桌面创建的所有虚拟桌面都可用某些应用程序，请在本地**安装这些应用程序**。

或者，你也可以使用分层产品（例如 VMware App Volumes、Unidesk）或应用流式传输（例如 ThinApp、Microsoft App-V）。

<a id="antivirus"></a>

## 防病毒

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

*Anti-Virus Practices for VMware View* – [http://www.vmware.com/files/pdf/VMware-View-AntiVirusPractices-TN-EN.pdf](https://techzone.vmware.com/resource/antivirus-considerations-vmware-horizon-7-environment)

### Sophos

*Best Practice for running Sophos on virtual systems* – [http://www.sophos.com/en-us/support/knowledgebase/110507.aspx](https://community.sophos.com/kb/en-us/110507) 以及 *Sophos Anti-Virus for Windows 2000+: incorporating current versions in a disk image, including for use with cloned virtual machines* – [http://www.sophos.com/en-us/support/knowledgebase/12561.aspx](https://community.sophos.com/kb/en-us/12561)

### Symantec

*Best practices for virtualization with Symantec Endpoint Protection 12.1, 12.1 RU1, and 12.1 RU1 MP1* – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)

*Symantec Endpoint Protection 12.1 – Non-persistent Virtualization Best Practices* – [http://www.symantec.com/business/support/index?page=content&id=TECH180229](https://support.symantec.com/en_US/article.TECH180229.html)

*How to prepare a Symantec Endpoint Protection 12.1 client for cloning* – [http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)

**非持久桌面：**

安装 Symantec Endpoint Protection 客户端并禁用 Tamper Protection 后，在基础映像上打开注册表编辑器。

1. 导航到 HKEY_LOCAL_MACHINE\SOFTWARE\Symantec\Symantec Endpoint Protection\SMC\。
2. 新建一个名为 **Virtualization** 的项。
3. 在 **Virtualization** 下创建一个类型为 DWORD、名为 **IsNPVDIClient** 的项，并将其值设为 1。

为离线非持久 VDI 客户端配置清除间隔：

1. 在 Symantec Endpoint Protection Manager 控制台的 **Admin** 页面上，单击 **Domains**。
2. 在 **Domains** 树中，单击所需域。
3. 在 **Tasks** 下，单击 **Edit Domain Properties**。
4. 在 **Edit Domain Properties > General** 选项卡上，勾选 **Delete non-persistent VDI clients that have not connected for specified time** 复选框，并将天数改为所需数值。必须勾选 Delete clients that have not connected for specified time 选项，才能访问离线非持久 VDI 客户端的选项。
5. 单击 **OK**。

对 Communications Settings 策略进行以下更改：

1. 将客户端配置为以 Pull 模式下载策略和内容
2. 禁用 Learn applications that run on the client computers 选项
3. 将 Heartbeat Interval 设置为不少于一小时
4. 启用 Download Randomization，将 Randomization window 设置为 4 小时

对 Virus and Spyware Protection 策略进行以下更改：

1. 禁用所有计划扫描
2. 禁用 “Allow startup scans to run when users log on” 选项（默认情况下已禁用）
3. 禁用 “Run an ActiveScan when new definitions Arrive” 选项

避免使用诸如应用学习（application learning）之类的功能，这类功能会向 SEPM 发送信息并依赖客户端状态来优化流量。

**链接克隆：**

配置 Symantec Endpoint Protection 使用 Virtual Image Exception 绕过对基础映像文件的扫描：

1. 在控制台上，打开相应的 Virus and Spyware Protection 策略。
2. 在 **Advanced Options** 下，单击 **Miscellaneous**。
3. 在 **Virtual Images** 选项卡上，勾选你想要启用的选项。
4. **单击 OK**

### Trend Micro

[Trend Micro Virtual Desktop Support](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/start.htm#osceag/osceag-clients/template_generation_tool.htm)

[VDI Pre-Scan Template Generation Tool](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/start.htm#osceag/osceag-clients/template_generation_tool.htm)

[Best practice for setting up Virtual Desktop Infrastructure (VDI) in OfficeScan](https://success.trendmicro.com/solution/1055260)

[Frequently Asked Questions (FAQs) about Virtual Desktop Infrastructure/Support In OfficeScan](https://success.trendmicro.com/solution/1056376)

## Horizon 6 Agent 6.2.2

<a id="agent"></a>

### Horizon 6 Agent 安装

在主虚拟桌面上安装 Horizon 6 Agent：

1. 只有在安装 VMware Tools 之后才能安装 Horizon 6 Agent。如果需要更新 VMware Tools，请先卸载 Horizon 6 Agent，升级 VMware Tools，然后重新安装 Horizon 6 Agent。
2. 检查显卡驱动，确保其为 **VMware SVGA 3D**。
3. 转到已下载的 [Horizon 6 Agent 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD)，运行 **VMware-viewagent-6.2.2.exe**。

   ![](img_016.webp)

4. 在 *Welcome to the Installation Wizard for VMware Horizon View Agent* 页面中，单击 **Next**。

   ![](img_017.webp)

5. 在 *License Agreement* 页面中，选择 **I accept the terms**，然后单击 **Next**。
6. 在 *Network protocol configuration* 页面中，选择 **IPv4**，然后单击 **Next**。
7. 在 *Custom Setup* 页面中，如需 **Scanner Redirection**，则启用该功能。**USB Redirection** 同理。注意：Scanner Redirection 会影响主机密度。完成选择后单击 **Next**。

   ![](img_018.webp)

8. 单击 **OK** 确认有关 USB 重定向安全性的消息。
9. 在 *Ready to Install the Program* 页面中，单击 **Install**。
10. 在 *Installer Completed* 页面中，单击 **Finish**。
11. 在提示重启时单击 **Yes**。

<a id="uem"></a>

### User Environment Manager 引擎

如果你拥有 User Environment Manager（Horizon Enterprise Edition）的许可证，请安装 User Environment Manager 引擎。

1. 确保任何 GPO 中都未启用 **Prevent access to registry editing tools**。此设置会导致 FlexEngine 无法正常运行。
2. 在 Windows 8 及更高版本中，打开 **Programs and Features**（右键单击开始菜单），然后单击 **Turn Windows features on or off**。

   ![](img_019.webp)

3. 选择 **.NET Framework 3.5**，然后单击 **OK**。

   ![](img_020.webp)

4. 单击 **Download files from Windows Update**。

   ![](img_021.webp)

5. 转到解压后的 [User Environment Manager 9.0](https://my.vmware.com/web/vmware/details?downloadGroup=UEM-90-GA&productId=576&rPId=10306) 文件夹，运行 **VMware User Environment Manager 9.0 x64.msi**。

   ![](img_022.webp)

6. 在 *Welcome to the VMware User Environment Manager Setup Wizard* 页面中，单击 **Next**。

   ![](img_023.webp)

7. 在 *End-User License Agreement* 页面中，勾选 **I accept the terms** 旁边的复选框，然后单击 **Next**。
8. 在 *Destination Folder* 页面中，单击 **Next**。
9. 出现 *Choose Setup Type* 页面。默认情况下，安装程序仅安装引擎。你可以单击 **Custom** 或 **Complete** 以同时安装控制台。

   ![](img_024.webp)

   ![](img_025.webp)

10. 在 *Choose License File* 页面中，如果是在 View Agent 上安装，则不需要许可证文件。

    ![](img_026.webp)

11. 否则，**Browse** 到许可证文件，然后单击 **Next**。

    ![](img_027.webp)

12. 在 *Ready to install VMware User Environment Manager* 页面中，单击 **Install**。
13. 在 *Completed the VMware User Environment Manager Setup Wizard* 页面中，单击 **Finish**。

<a id="unity"></a>

### Unity Touch

借助 Unity Touch 功能，平板电脑和智能手机用户可以从 Unity Touch 侧边栏快速导航到 Horizon View 桌面应用程序或文件。尽管最终用户可以指定侧边栏中显示的收藏应用程序，但为方便起见，管理员可以配置默认的收藏应用程序列表。

在 Unity Touch 侧边栏中，用户指定的收藏应用程序和收藏文件存储在用户配置文件中。对于非持久桌面池，请启用漫游配置文件（Roaming Profiles）。

设置默认的收藏应用程序列表：

1. 导航到 HKLM\Software\Wow6432Node\VMware, Inc.\VMware Unity
2. 创建一个名为 **FavAppList** 的字符串值。
3. 使用以下格式指定默认收藏应用程序：`path-to-app-1|path-to-app-2|path-to-app-3|…`。例如：

```
Programs/Accessories/Accessibility/Speech Recognition.lnk|Programs/VMware/VMware vSphere Client.lnk|Programs/Microsoft Office/Microsoft Office 2010 Tools/Microsoft Office 2010 Language Preferences.lnk
```

可以通过将 HKEY_LOCAL_MACHINE\Software\VMware,Inc.\VMware Unity\enabled 设置为 **0** 来禁用 Unity Touch。

有关更多信息，请参阅 Feature Pack Installation and Administration 指南：[http://www.vmware.com/support/pubs/view_pubs.html](https://www.vmware.com/support/pubs/view_pubs.html)。

<a id="direct"></a>

### Direct-Connection 插件

如果你希望允许直接连接到 Horizon 6 Agent，请安装 Direct-Connection 插件。这并非典型配置，因为它允许用户绕过 Horizon 6 Connection Server，但在需要将 Horizon 6 Agent 限制为仅一个 Horizon Client 时非常有用。

1. 运行已下载的 [Direct-Connection 插件](https://my.vmware.com/web/vmware/details?downloadGroup=VIEW-620-ENT-GA&productId=529&rPId=8920)（**VMware-viewagent-direct-connection-6.2-xxx-exe**）。

   ![](img_028.webp)

2. 在 *Welcome to the Installation Wizard for View Agent Direct-Connection Plugin* 页面中，单击 **Next**。

   ![](img_029.webp)

3. 在 *End-User License Agreement* 页面中，选择 **I accept the terms**，然后单击 **Next**。
4. 在 *Configuration Information* 页面中，单击 **Next**。

   ![](img_030.webp)

5. 在 *Ready to install View Agent Direct-Connection Plugin* 页面中，单击 **Install**。
6. 在 *Completed the View Agent Direct-Connection Plugin Setup Wizard* 页面中，单击 **Finish**。
7. 运行 Horizon Client 时，输入 Horizon 6 Agent（虚拟桌面）的 FQDN 或 IP 地址。

<a id="rearm"></a>

### Composer – 重新授权（Rearm）

默认情况下，当 View Composer 创建链接克隆并运行 QuikPrep 时，其中一项任务是重新授权（rearm licensing）。你可以通过设置以下注册表项来阻止此操作：

HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\services\vmware-viewcomposer-ga

**SkipLicenseActivation** DWORD 0x1

<a id="dynamic"></a>

### 动态 PCoIP 策略

如果你想根据用户的连接方式更改 PCoIP 策略（例如剪贴板重定向、客户端打印机等），请参阅 VMware 博客文章 [VMware Horizon View Secret Weapon](https://blogs.vmware.com/consulting/2015/10/vmware-horizon-view-secret-weapon.html)。该文章介绍了如何配置 **VMware Horizon View Script Host** 服务来运行脚本，从而根据用户连接的 Connection Server 更改 PCoIP 配置。文章中包含了完整脚本。

![](img_031.webp)

<a id="optimize"></a>

## VMware OS Optimization Tool

1. 下载 [VMware OS Optimization Tool](https://labs.vmware.com/flings/vmware-os-optimization-tool) 这个 VMware fling。

   ![](img_032.webp)

2. 运行已下载的 **VMwareOSOptimizationTool_1050.msi**。

   ![](img_033.webp)

3. 在 **Analyze** 选项卡左下方，单击 **Analyze**。

   ![](img_034.webp)

4. 勾选两个复选框，然后单击 **Continue to Analyze**。

   ![](img_035.webp)

5. 查看优化项并按需修改。然后在左下方单击 **Optimize**。

   ![](img_036.webp)

6. 单击 FAILED 链接以获取更多信息。

   ![](img_037.webp)

7. **History** 选项卡可用于回滚优化项。

   ![](img_038.webp)

8. **Templates** 选项卡可用于编辑优化项。你可以创建自己的模板或编辑现有模板。

   ![](img_039.webp)

9. 另请参阅 VMware 2100337 [Improving log in time for floating desktops on DaaS and Horizon View](https://kb.vmware.com/s/article/2100337)，了解如何删除会拖慢首次登录的 ActiveSetup 注册表项。这些优化似乎并未包含在 VMware 的 OS 优化工具中。💡

<a id="snapshot"></a>

## 快照

1. 确保主虚拟桌面配置为使用 DHCP。

   ![](img_040.webp)

2. 如果已连接到控制台，运行 **ipconfig /release**。

   ![](img_041.webp)

3. 运行防病毒封装（sealing）任务：
   - Symantec：运行完整扫描，然后运行 Virtual Image Exception 工具 – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)
   - Symantec：运行 ClientSideClonePrepTool – [http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)
4. 关闭主虚拟桌面。

   ![](img_042.webp)

5. 编辑主虚拟机的设置并断开 CD-ROM。确保虚拟机中没有配置 ISO。

   ![](img_043.webp)

6. 为主虚拟桌面拍摄快照。View Composer 需要快照。

   ![](img_044.webp)

   ![](img_045.webp)

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
