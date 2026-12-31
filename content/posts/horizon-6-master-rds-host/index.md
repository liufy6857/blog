---
title: "VMware Horizon 6 – 主 RDS 主机"
date: 2015-09-07T14:05:21
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "RDS", "RDSH", "黄金镜像", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 7
aliases:
---
使用本文来构建一台 Windows Server 远程桌面会话主机，它将用作克隆其他远程桌面会话主机的源镜像。或者，你也可以按照本文详述的步骤手动构建每一台远程桌面会话主机。

- 硬件
  - 网卡热插拔 – 禁用
  - VMware Tools
- Windows
  - 禁用 Internet Explorer 增强的安全配置
  - 用户账户控制与 SmartScreen
  - Windows Update
  - Windows Server 2008 R2 修补程序
  - 文件共享
  - Windows 防火墙 – 远程管理
  - 本地管理员组
- 远程桌面会话主机
  - 角色与功能 – Windows Server 2012
  - Windows 角色 – Windows Server 2008 R2
  - 远程桌面许可配置
  - C: 盘权限
- 安装
  - VMware Horizon 6 Agent 6.2.2
  - User Environment Manager Engine
- Horizon Agent 负载均衡脚本
- 防病毒软件
- 安装应用程序
- VMware OS Optimization Tool
- 封装与快照
- 完整克隆后的任务

<a id="hardware"></a>

## 硬件

- 会话主机池将使用与主会话主机相同的硬件规格（例如 vCPU、内存大小、网络标签）。请相应调整。
- 对于 2012 R2，将 vCPU 设置为 8。对于 2008 R2，将 vCPU 设置为 4。两个是下限。更多信息请参阅 [VMware 白皮书](https://communities.vmware.com/docs/DOC-28525)。
- 一台 8 vCPU 会话主机的典型内存为 24 – 48 GB（例如 32 GB）。
- 对于**新硬盘**，考虑设置为**精简置备**（Thin provision）。并增大其容量，以便能够存储本地缓存的配置文件（C:\Users）。

  ![](img_001.webp)

- 会话主机应配置 VMXNET 3 网络适配器。

  ![](img_002.webp)

- 构建主会话主机时，你可能会从 ISO 引导。当你准备创建主机池（RDS 场）时，确保 CD/DVD 驱动器指向**客户端设备**（Client Device）且未连接。关键是要确保没有配置 ISO 文件。

  ![](img_003.webp)

- 不需要软盘驱动器，因此将其移除。

  ![](img_004.webp)

- 如果有任何串行端口，将其移除。

<a id="nichotplug"></a>

### 网卡热插拔 – 禁用

1. 用户可以通过系统托盘图标弹出以太网控制器（Eject the Ethernet Controller）。显然这很糟糕。

   ![](img_005.webp)

2. 要禁用此功能，请关闭虚拟机的电源。
3. 关机后，右键单击虚拟机并单击**编辑设置**（Edit Settings）。

   ![](img_006.webp)

4. 在**虚拟机选项**（VM Options）选项卡上，展开**高级**（Advanced），然后单击**编辑配置**（Edit Configuration）。

   ![](img_007.webp)

5. 单击**添加行**（Add Row）。
6. 在左侧输入 **devices.hotplug**。在右侧输入 **false**。
7. 然后单击几次**确定**（OK）关闭窗口。

   ![](img_008.webp)

8. 之后即可打开虚拟机电源。

<a id="vmwaretools"></a>

### VMware Tools

VMware Tools 包含共享文件夹（Shared Folders）功能，该功能会妨碍漫游配置文件被正确删除。安装 VMware Tools 时，确保取消勾选**共享文件夹**（Shared Folders）以便不安装它。

安装 VMware Tools 后，打开*注册表编辑器*（Registry Editor），转到 HKLM\SYSTEM\CurrentControlSet\Control\NetworkProvider\Order。查看右侧的 ProviderOrder 值，确保其中没有列出 **vmhgfs**。如果有，将其删除。

![](img_009.webp)

## Windows

<a id="ieesc"></a>

### 禁用 Internet Explorer 增强的安全配置

1. 在*服务器管理器*（Server Manager）中，切换到**本地服务器**（Local Server）页面。
2. 在最右侧，单击**IE 增强的安全配置**（IE Enhanced Security Configuration）旁边的**启用**（On）链接。

   ![](img_010.webp)

3. 对*管理员*（Administrators）和*用户*（Users）都单击**关闭**（Off）。单击**确定**（OK）。

   ![](img_011.webp)

<a id="uac"></a>

### 用户账户控制与 SmartScreen

本节为可选操作。

1. 右键单击时钟旁的旗帜图标，然后单击**打开操作中心**（Open Action Center）。或者从开始菜单启动它。

   ![](img_012.webp)

2. 在左侧单击**更改用户账户控制设置**（Change User Account Control settings）。

   ![](img_013.webp)

3. 要禁用 UAC，将滑块拖到**从不通知**（Never Notify）并单击**确定**（OK）。或者，如果你的安全标准要求，也可以保持启用。

   ![](img_014.webp)

4. 回到操作中心，在左侧单击**更改 Windows SmartScreen 设置**（Change Windows SmartScreen settings）。

   ![](img_015.webp)

5. 根据你的选择设置 SmartScreen，然后单击**确定**（OK）。

   ![](img_016.webp)

<a id="windowsupdate"></a>

### Windows Update

每当你从模板部署虚拟机并且在克隆过程中执行 SysPrep 时，所有 Windows Update 设置都会被重置。你必须在每台新虚拟机上重新配置 Windows Update（或使用组策略）。

1. 在服务器管理器中，单击左侧的**本地服务器**（Local Server）。然后在右侧单击**上次检查更新**（Last checked for updates）链接。
2. 在左侧单击**更改设置**（Change settings）。

   ![](img_017.webp)

3. 勾选**更新 Windows 时给我提供其他 Microsoft 产品的更新**（Give me updates for other Microsoft products when I update Windows）旁边的复选框，然后单击**确定**（OK）。

   ![](img_018.webp)

4. Windows Update 将自动开始检查更新。
5. 安装它推荐的任何更新。

<a id="windows2008hotfixes"></a>

### Windows Server 2008 R2 修补程序

如果这是一台 Windows Server 2008 R2 会话主机，至少应请求并安装 Citrix CTX129229 [Recommended Hotfixes for XenApp 6.x on Windows Server 2008 R2](https://support.citrix.com/article/CTX129229) 中列出的 Windows 修补程序。向下滚动到 **Microsoft Hotfixes** 部分。

Microsoft 2483177 [You cannot play back an H.264 video file or an AAC audio file on a computer that is running Windows Server 2008 R2 with the Desktop Experience feature enabled](https://support.microsoft.com/en-us/help/2483177/fix-you-cannot-play-back-an-h-264-video-file-or-an-aac-audio-file-on-a)。根据[修补程序说明](https://support.microsoft.com/en-us/help/2483177/fix-you-cannot-play-back-an-h-264-video-file-or-an-aac-audio-file-on-a)：Windows Server 2008 R2 中的桌面体验（Desktop Experience）功能不包含 H.264 和 AAC 格式的解码器。

以下文件可从 Microsoft 下载中心下载：

[Download the Desktop Experience Decoder Update for Windows Server 2008 R2 package now.](http://www.microsoft.com/en-us/download/details.aspx?id=13283)

<a id="filesharing"></a>

### 文件共享

在 Windows 2012 上默认情况下，如果启用了 Windows 防火墙，则所有文件共享都会被阻止。你甚至无法从另一台机器连接到 C$。为便于远程管理，请考虑启用文件共享。

1. 要启用共享，在时钟旁右键单击网络图标，然后单击**打开网络和共享中心**（Open Network and Sharing Center）。

   ![](img_019.webp)

2. 在左侧单击**更改高级共享设置**（Change advanced sharing settings）。

   ![](img_020.webp)

3. 选择**启用文件和打印机共享**（Turn on file and printer sharing）。
4. 选择**启用网络发现**（Turn on network discovery）。

   ![](img_021.webp)

<a id="firewall"></a>

### Windows 防火墙 – 远程管理

默认情况下，Windows Server 2012 会阻止远程管理工具。例如，你无法使用服务器 1 上的事件查看器访问服务器 2 上的事件日志。

1. 运行**高级安全 Windows 防火墙**（Windows Firewall with Advanced Security）。
2. 在左侧单击**入站规则**（Inbound Rules）。
3. 在右侧右键单击 **COM+ 网络访问 (DCOM-In)**（COM+ Network Access (DCOM-In)），然后单击**启用规则**（Enable Rule）。

   ![](img_022.webp)

4. 选中全部三条 **Remove Event Log** 规则，右键单击，然后单击**启用规则**（Enable Rule）。

   ![](img_023.webp)

<a id="localadmins"></a>

### 本地管理员组

如果 Horizon 管理员与 **Domain Admins** 组成员是同一批人，则无需更改。否则，将你的 **Horizon Admins** 组添加到本地 Administrators 组。

1. 在*服务器管理器*中，打开**工具**（Tools）菜单并单击**计算机管理**（Computer Management）。或者通过右键单击开始按钮来启动它。
2. 将 **Horizon Admins** 组添加到本地 **Administrators** 组。

   ![](img_024.webp)

## 远程桌面会话主机

<a id="rdsh2012"></a>

### 角色与功能 – Windows Server 2012

如果此会话主机是 Windows Server 2008 R2，请跳到下一节。

1. 在服务器管理器中，打开**管理**（Manage）菜单并单击**添加角色和功能**（Add Roles and Features）。

   ![](img_025.webp)

2. 单击**下一步**（Next）直到进入*服务器角色*（Server Roles）页面。
3. 勾选**远程桌面服务**（Remote Desktop Services）旁边的复选框，然后单击**下一步**（Next）。

   ![](img_026.webp)

4. 勾选**组策略管理**（Group Policy Management）旁边的复选框并向下滚动。

   ![](img_027.webp)

5. 展开**用户界面和基础结构**（User Interfaces and Infrastructure），勾选**桌面体验**（Desktop Experience）旁边的复选框。这会添加许多功能，如主题、Windows Media Player、Flash 等。

   ![](img_028.webp)

6. 勾选 **Telnet 客户端**（Telnet Client）旁边的复选框并向上滚动。
7. 展开**远程服务器管理工具**（Remote Server Administration Tools）> **角色管理工具**（Role Administration Tools）> **AD 交付服务与 AD LDS 工具**（AD Delivery Services and AD LDS Tools）> **AD DS 工具**（AD DS Tools）。勾选 **Active Directory 管理中心**（Active Directory Administrative Center）旁边的复选框。
8. 要验证远程桌面服务许可，展开**远程桌面服务工具**（Remote Desktop Services Tools），勾选**远程桌面授权诊断程序工具**（Remote Desktop Licensing Diagnoser Tool）旁边的复选框。完成后单击**下一步**（Next）。

   ![](img_029.webp)

9. 在*选择角色服务*（Select role services）页面中，勾选**远程桌面会话主机**（Remote Desktop Session Host）旁边的复选框，然后单击**下一步**（Next）。

   ![](img_030.webp)

10. 如果需要，勾选重启复选框，然后单击**安装**（Install）。需要重启。

    ![](img_031.webp)

<a id="rdsh2008"></a>

### Windows 角色 – Windows Server 2008 R2

如果此会话主机运行的是 Windows 2008 R2，则说明略有不同。

1. 在服务器管理器中，右键单击**角色**（Roles）并单击**添加角色**（Add Roles）。

   ![](img_032.webp)

2. 在*开始之前*（Before You Begin）页面中，单击**下一步**（Next）。
3. 在*选择服务器角色*（Select Server Roles）页面中，勾选**远程桌面服务**（Remote Desktop Services）旁边的复选框，然后单击**下一步**（Next）。

   ![](img_033.webp)

4. 在*远程桌面服务简介*（Introduction to Remote Desktop Services）页面中，单击**下一步**（Next）。
5. 在*选择角色服务*（Select Role Services）页面中，勾选**远程桌面会话主机**（Remote Desktop Session Host）旁边的复选框，然后单击**下一步**（Next）。

   ![](img_034.webp)

6. 在*卸载并重新安装应用程序以兼容*（Uninstall and Reinstall Applications for Compatibility）页面中，单击**下一步**（Next）。
7. 在*为远程桌面会话主机指定身份验证方法*（Specify Authentication Method for Remote Desktop Session Host）页面中，选择**不需要网络级别身份验证**（Do not require Network Level Authentication），然后单击**下一步**（Next）。

   ![](img_035.webp)

8. 在*指定授权模式*（Specify Licensing Mode）页面中，选择**每用户**（Per User）并单击**下一步**（Next）。

   ![](img_036.webp)

9. 在*选择允许访问此 RD 会话主机服务器的用户组*（Select User Groups Allowed Access to this RD Session Host Server）页面中，单击**添加**（Add）。浏览并选择**经过身份验证的用户**（Authenticated Users，位于本地计算机上），然后单击**下一步**（Next）。

   ![](img_037.webp)

10. 在*配置客户端体验*（Configure Client Experience）页面中，勾选**音频和视频播放**（Audio and video playback）和**桌面组合**（Desktop composition）的复选框。这会导致安装桌面体验。单击**下一步**（Next）。

    ![](img_038.webp)

11. 在*确认安装选择*（Confirm Installation Selections）页面中，单击**安装**（Install）。
12. 在*安装结果*（Installation Results）页面中，单击**关闭**（Close）。
13. 当提示立即重新启动时，单击**是**（Yes）。
14. 登录到服务器。然后单击**关闭**（Close）。

<a id="rdlicensing"></a>

### 远程桌面许可配置

在 Windows Server 2012 中配置远程桌面许可的唯一方法是使用组策略（本地或域）。这也适用于 Windows Server 2008 R2。

1. 对于本地组策略，运行 **gpedit.msc**。

   ![](img_039.webp)

2. 转到**计算机配置**（Computer Configuration）> **管理模板**（Administrative Templates）> **Windows 组件**（Windows Components）> **远程桌面服务**（Remote Desktop Services）> **远程桌面会话主机**（Remote Desktop Session Host）> **授权**（Licensing）。

   ![](img_040.webp)

3. 双击**使用指定的远程桌面许可证服务器**（Use the specified Remote Desktop license servers）。将其更改为**已启用**（Enabled）并输入 RD 授权服务器的名称。单击**确定**（OK）。

   ![](img_041.webp)

4. 双击**设置远程桌面授权模式**（Set the Remote Desktop licensing mode）。将其更改为**已启用**（Enabled）并选择**每用户**（Per User）。单击**确定**（OK）。

   ![](img_042.webp)

5. 在服务器管理器中，打开**工具**（Tools）菜单，展开**终端服务**（Terminal Services）并单击 **RD 授权诊断程序**（RD Licensing Diagnoser）。
6. 诊断程序应能找到许可证服务器并指示授权模式。即使远程桌面许可证服务器上未安装任何许可证也没关系。

   ![](img_043.webp)

<a id="cdrive"></a>

### C: 盘权限

默认权限允许用户将文件存储到 C: 盘上除其配置文件之外的任意位置。

1. 打开 **C:\** 的*属性*（Properties）对话框。
2. 在**安全**（Security）选项卡上，单击**高级**（Advanced）。

   ![](img_044.webp)

3. 选中包含 **Users** 和 **Create Folders** 的行，然后单击**删除**（Remove）。

   ![](img_045.webp)

4. 选中包含 **Users** 和 **Special** 的行，然后单击**删除**（Remove）。单击**确定**
   ![](img_046.webp)
5. 单击**是**（Yes）确认权限更改。
6. 如果看到任何*应用安全设置错误*（Error Applying Security）窗口，请单击**继续**（Continue）。

   ![](img_047.webp)

7. 单击**确定**（OK）关闭 **C:** 驱动器属性。

## 安装

<a id="horizonagent"></a>

### VMware Horizon 6 Agent 6.2.2

View Agent for RDS Hosted Apps Desktops 缺少一些功能：

- 无通用 USB 重定向（Generic USB Redirection）。支持 USB 闪存驱动器和硬盘。
- 无实时音视频（Real-Time Audio Video）
- 无串行端口重定向
- 无 Persona。请改用 VMware User Environment Manager（Horizon Enterprise）或 Microsoft 的漫游配置文件

要在远程桌面服务上安装 View Agent，请执行以下操作：

1. 转到已下载的 [Horizon 6 Agent x64 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD) 并运行 **VMware-viewagent-x86_64-6.2.2.exe**。

   ![](img_048.webp)

2. 在*欢迎使用 VMware Horizon 6 Agent 安装向导*（Welcome to the Installation Wizard for VMware Horizon 6 Agent）页面中，单击**下一步**（Next）。

   ![](img_049.webp)

3. 在*许可协议*（License Agreement）页面中，选择**我接受这些条款**（I accept the terms）并单击**下一步**（Next）。

   ![](img_050.webp)

4. 如果看到关于 **Desktop OS Configuration** 的消息，则需要取消安装程序并安装远程桌面会话主机角色。

   ![](img_051.webp)

5. 在*网络协议配置*（Network protocol configuration）页面中，选择 **IPv4** 并单击**下一步**（Next）。

   ![](img_052.webp)

6. 在*自定义安装*（Custom Setup）页面中，根据需要启用**扫描仪重定向**（Scanner Redirection）。**USB 重定向**（USB Redirection）同样如此。
7. **客户端驱动器重定向**（Client Drive Redirection）是 Horizon 6 Agent 6.1 中的新功能。其说明指出文件传输未加密。
8. **VMware Horizon View Composer Agent** 是 Horizon 6 Agent 6.2 的新功能。如果你要构建远程桌面会话主机池，则安装此功能。注意：如果你不是在构建链接克隆，请不要选择此选项，否则你将无法在 View Administrator 中的手动 RDS 场里选择该计算机。
9. 完成选择后单击**下一步**（Next）。

   ![](img_053.webp)

10. 单击**确定**（OK）确认 USB 重定向消息。
11. 如果看到*注册到 Horizon 6 连接服务器*（Register with Horizon 6 Connection Server）页面，请输入 Horizon 6 Connection Server 的名称并单击**下一步**（Next）。仅当未安装 View Composer Agent 时才会看到此页面。

    ![](img_054.webp)

12. 在*准备安装程序*（Ready to Install the Program）页面中，单击**安装**（Install）。

    ![](img_055.webp)

13. 在*安装程序已完成*（Installer Completed）页面中，单击**完成**（Finish）。

    ![](img_056.webp)

14. 单击**是**（Yes）重新启动服务器。

    ![](img_057.webp)

<a id="flexengine"></a>

### User Environment Manager Engine

如果你拥有 User Environment Manager（Horizon Enterprise Edition）的许可，请安装 User Environment Manager Engine。

1. 确保未在任何 GPO 中启用**阻止访问注册表编辑工具**（Prevent access to registry editing tools）。此设置会阻止 FlexEngine 正常运行。
2. 在服务器管理器中，打开**管理**（Manage）菜单并单击**添加角色和功能**（Add Roles and Features）。
3. 在*功能*（Features）页面中，选择 **.NET Framework 3.5** 并单击**下一步**（Next）。

   ![](img_058.webp)

4. 在*确认*（Confirmation）页面中，单击**指定备用源路径**（Specify an alternate source path）。

   ![](img_059.webp)

5. 挂载或解压 Windows Server 2012 R2 ISO。
6. 输入 Windows Server 2012 R2 ISO 上 **sources** 文件夹的路径，然后单击**确定**（OK）。然后单击**安装**（Install）。

   ![](img_060.webp)

7. 转到已解压的 [User Environment Manager 9.0 文件](https://my.vmware.com/web/vmware/details?downloadGroup=UEM-90-GA&productId=576&rPId=10306) 并运行 **VMware User Environment Manager 9.0 x64.msi**。

   ![](img_061.webp)

8. 在*欢迎使用 VMware User Environment Manager 安装向导*（Welcome to the VMware User Environment Manager Setup Wizard）页面中，单击**下一步**（Next）。

   ![](img_062.webp)

9. 在*最终用户许可协议*（End-User License Agreement）页面中，勾选**我接受这些条款**（I accept the terms）旁边的复选框，然后单击**下一步**（Next）。

   ![](img_063.webp)

10. 在*目标文件夹*（Destination Folder）页面中，单击**下一步**（Next）。

    ![](img_064.webp)

11. 出现*选择安装类型*（Choose Setup Type）页面。默认情况下，安装程序只安装引擎。你可以单击**自定义**（Custom）或**完整**（Complete）来同时安装控制台。

    ![](img_065.webp)

    ![](img_066.webp)

12. 在*选择许可文件*（Choose License File）页面中，如果要在 View Agent 上安装，则不需要许可文件。单击**下一步**（Next）。

    ![](img_067.webp)

13. 否则，**浏览**（Browse）到许可文件，然后单击**下一步**（Next）。

    ![](img_068.webp)

14. 在*准备安装 VMware User Environment Manager*（Ready to install VMware User Environment Manager）页面中，单击**安装**（Install）。

    ![](img_069.webp)

15. 在*完成 VMware User Environment Manager 安装向导*（Completed the VMware User Environment Manager Setup Wizard）页面中，单击**完成**（Finish）。

    ![](img_070.webp)

<a id="lbscript"></a>

## Horizon Agent 负载均衡脚本

如果单个 RDS 场中有多台相同的远程桌面服务主机，默认情况下，VMware Horizon 使用最小连接数（least connections）负载均衡算法。你可以通过在每个 RDS 主机上配置脚本，将其改为基于性能的负载均衡。请参阅 pubs.vmware.com 上的 [Configuring Load Balancing for RDS Hosts](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.administration.doc/GUID-6EDE18E6-9603-4585-9CFC-5544DBA09198.html)。

负载只有三个级别：HIGH、MED 和 LOW。在同一负载级别内，Horizon 随机选择一台 RDS 服务器。

执行以下操作配置负载均衡脚本：

1. 脚本必须位于每台 RDS 主机上的 **C:\Program Files\VMware\VMware View\Agent\scripts**。VMware 提供了几个你可以使用的示例脚本。一个脚本只检查 CPU，另一个脚本只检查内存。如果你编写自己的脚本，请确保它存在于 RDS 场中每台 RDS 主机的此文件夹中。

   ![](img_071.webp)

2. 打开服务，将 **VMware Horizon View Script Host** 服务配置为自动运行。

   ![](img_072.webp)

   ![](img_073.webp)

3. 然后启动该服务。

   ![](img_074.webp)

4. 在 regedit 中，转到 **HKLM\Software\VMware, Inc.\VMware VDM\ScriptEvents\RdshLoad**。
5. 新建一个字符串值。名称无关紧要，但建议使用脚本名称。
6. 修改该字符串值并输入 **cscript.exe “PathToScript”**。例如：`cscript.exe "C:\Program Files\VMware\VMware View\Agent\scripts\cpuutilisation.vbs"`

   ![](img_075.webp)

7. 设置注册表值后，重新启动 **VMware Horizon View Agent** 服务。

   ![](img_076.webp)

8. 稍后将此 RDS 主机添加到场后，在 View Administrator 中单击 **Dashboard** 视图。
9. 展开 **RDS Farms**，展开该场并单击 RDS 主机。

   ![](img_077.webp)

10. 确保已报告服务器负载（Server load）。

    ![](img_078.webp)

<a id="antivirus"></a>

## 防病毒软件

按照你的常规流程安装防病毒软件。各防病毒产品的说明有所不同。

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

### Symantec

Symantec 有一份文档，位于 [http://www.symantec.com/business/support/index?page=content&id=TECH91070](https://support.symantec.com/en_US/article.TECH91070.html)，详细介绍了将会话主机部署 Symantec Endpoint Protection 时的最佳实践。

*Best practices for virtualization with Symantec Endpoint Protection 12.1, 12.1 RU1, and 12.1 RU1 MP1* – [http://www.symantec.com/docs/TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)

<a id="applications"></a>

## 安装应用程序

安装将在这些机器上执行的应用程序。

<a id="optimizeos"></a>

## VMware OS Optimization Tool

1. 下载 [VMware OS Optimization Tool](https://labs.vmware.com/flings/vmware-os-optimization-tool) VMware fling。

   ![](img_079.webp)

2. 运行已下载的 **VMwareOSOptimizationTool_1050.msi**。

   ![](img_080.webp)

3. 在**分析**（Analyze）选项卡上，单击左下角的**分析**（Analyze）。

   ![](img_081.webp)

4. 勾选两个复选框并单击**继续分析**（Continue to Analyze）。

   ![](img_082.webp)

5. 查看优化项并根据需要进行更改。然后在左下角单击**优化**（Optimize）。

   ![](img_083.webp)

6. 单击 FAILED 链接以获取更多信息。

   ![](img_084.webp)

7. **历史**（History）选项卡允许你回滚优化。

   ![](img_085.webp)

8. **模板**（Templates）选项卡允许你编辑优化项。你可以创建自己的模板或编辑现有模板。

   ![](img_086.webp)

Citrix 发布了一份文档，其中包含若干据称可提高服务器性能的注册表修改。你可以在 [http://support.citrix.com/article/CTX131577](https://support.citrix.com/article/CTX131577) 访问它。

另一份优化列表可在 [http://www.citrixtools.net/Resources/Articles/articleType/ArticleView/articleId/5610/Windows-2008-R2-Remote-Desktop-and-XenApp-6-Tuning-Tips-Update.aspx](http://www.citrixtools.net/articles/article/windows-2008-r2-remote-desktop-and-xenapp-6-tuning-tips-update) 找到。

<a id="seal"></a>

## 封装与快照

1. 转到 C: 驱动器的属性并运行**磁盘清理**（Disk Cleanup）。

   ![](img_087.webp)

2. 在**工具**（Tools）选项卡上，单击**优化**（Optimize）对驱动器进行碎片整理。

   ![](img_088.webp)

3. 运行 **slmgr.vbs /dlv**，确保它已通过 KMS 获得许可且至少还有一次重新激活（rearm）剩余。
4. 运行 **Delprof2** 清理本地配置文件。可从 [http://helgeklein.com/download/](https://helgeklein.com/download/) 获取。
5. 确保主会话主机已配置为 DHCP。

   ![](img_089.webp)

6. 会话主机通常有 DHCP 保留。

   ![](img_090.webp)

   ![](img_091.webp)

7. 运行防病毒软件的封装任务：
  1. Symantec：运行完整扫描，然后运行 Virtual Image Exception 工具 – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)
  2. Symantec：运行 ClientSideClonePrepTool – [http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)
8. 关闭主会话主机。

   ![](img_092.webp)

9. 编辑主虚拟机的设置并断开 CD-ROM 连接。确保虚拟机中未配置任何 ISO。

   ![](img_093.webp)

10. 为主会话主机拍摄快照。View Composer 需要快照。

    ![](img_094.webp)

    ![](img_095.webp)

11. 现在你可以使用 Horizon View Administrator [创建 RDS 场](https://www.carlstalhood.com/horizon-6-rds-farmspools/)。

<a id="clone"></a>

## 完整克隆后的任务

如果你使用 vCenter 而不是 Horizon 6 Composer 克隆机器，则在机器克隆完成后，在克隆的机器上执行以下操作：

1. **静态 IP** – 配置静态 IP 地址（或 DHCP 保留）。
2. **Windows Update** – 运行 Windows Update。SysPrep 总是禁用 Windows Update，因此你必须至少运行一次以重新启用它。
3. **加入域** – 如果 SysPrep 未替你完成，请将机器加入域。
4. **Active Directory OU** – 将 Active Directory 计算机对象移动到正确的 OU。
5. **Horizon 6 Agent** – 卸载 Horizon 6 Agent 并重新安装，以便它注册到 Horizon 6 Connection Server。
6. **防病毒软件** – 重新配置防病毒软件。各产品的说明有所不同。请访问防病毒软件供应商的网站并搜索克隆流程。
7. **防火墙规则** – 将新机器添加到 Horizon 6 Security Server 与 Horizon 6 Agents 之间的任何防火墙规则（PCoIP、Blast）中。
8. **View Administrator** – 在 View Administrator 中，将新机器添加到远程桌面服务场。
