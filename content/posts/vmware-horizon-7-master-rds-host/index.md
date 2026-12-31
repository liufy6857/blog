---
title: "VMware Horizon 7.13.3 – RDS 主宿主"
date: 2016-03-26T15:34:11
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "RDS", "RDSH", "黄金镜像", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 7
aliases:
---
使用本文构建一台 Windows Server 远程桌面会话主机（RDSH），它将作为源镜像，用于克隆出更多远程桌面会话主机。或者，你也可以按照本文详述的步骤，逐台手动构建每台远程桌面会话主机。[虚拟桌面](https://www.carlstalhood.com/vmware-horizon-7-master-virtual-desktop/)的构建方法另有专文介绍。

本文适用于所有 VMware Horizon 7 版本，包括 7.13.3（ESB）。

- 更新日志
- 硬件
  - 网卡热插拔 – 禁用
  - VMware Tools
- Windows
  - 禁用 Internet Explorer 增强的安全配置
  - Windows Update
  - Windows Server 2008 R2 修补程序
  - 本地管理员组
- 远程桌面会话主机
  - 角色和功能 – Windows Server 2012、Windows Server 2016 和 Windows Server 2019
  - Windows 角色 – Windows Server 2008 R2
  - 远程桌面用户
  - 远程桌面授权配置
  - C: 盘权限
- VMware 安装/升级
  - VMware Horizon Agent 7.x
  - Dynamic Environment Manager (DEM) Agent
- Horizon Agent 负载均衡脚本
- 防病毒软件
- 安装应用程序
- Microsoft FSLogix
  - 为什么选择 FSLogix？
  - FSLogix 安装
- VMware OS Optimization Tool
- 封装与快照
- 完整克隆后的任务

<a id="changelog"></a>

### 更新日志

- 2023 年 3 月 22 日 – 针对 [Horizon Agent 7.13.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了“安装 Horizon Agent”章节
  - 针对 [DEM 2212（即 10.8）](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-ENTERPRISE&productId=1065&rPId=53371) 更新了“安装 DEM Agent”章节
- 2022 年 3 月 11 日 – 针对 [Horizon Agent 7.13.2](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了“安装 Horizon Agent”章节
- 2021 年 7 月 16 日 – 针对 [DEM 2106（即 10.3）](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-103-ENTERPRISE&productId=1065&rPId=53371) 更新了“安装 DEM Agent”章节
- 2021 年 5 月 31 日 – 添加 FSLogix 章节
- 2021 年 5 月 29 日 – 应用程序 – 添加了特殊 VDI 安装程序列表
- 2021 年 5 月 27 日 – 针对 [Horizon Agent 7.13.1](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了“安装 Horizon Agent”章节
- 2020 年 10 月 24 日 – 更新了 [Horizon 7.10.3（ESB）](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_10) 的下载链接
- 2020 年 10 月 16 日 – 针对 [Horizon Agent 7.13](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了“安装 Horizon Agent”章节
  - 针对 [DEM 2009（即 10.1）](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=DEM-101-ENTERPRISE&productId=1065&rPId=53371) 更新了“安装 DEM Agent”章节
- 2020 年 7 月 2 日 – 安装 Horizon Agent – 添加了 VMware 78434 [使用 VMware VMTools 11.x 时 Horizon 7 的性能问题](https://kb.vmware.com/s/article/78434) 中的信息
- 2020 年 6 月 5 日 – 防病毒软件 – 添加了 [VMware Carbon Black 与 Horizon 的互操作性（79180）](https://kb.vmware.com/s/article/79180?lang=en_US) 的链接
- 2020 年 6 月 5 日 – 更新了 [Horizon 7.10.2（ESB）](https://my.vmware.com/group/vmware/info?slug=desktop_end_user_computing/vmware_horizon/7_10) 的下载链接
- 2020 年 4 月 3 日 – VMware OS Optimization Tool 更新至 [2020 年 4 月版](https://flings.vmware.com/vmware-os-optimization-tool#changelog)
- 2020 年 3 月 18 日 – 针对 [Horizon Agent 7.12](https://my.vmware.com/web/vmware/details?downloadGroup=VIEW-7120-STD&productId=967&rPId=43132) 更新了“安装 Horizon Agent”章节
  - 针对 [DEM 9.11](https://my.vmware.com/group/vmware/details?downloadGroup=DEM-9110&productId=967&rPId=43134) 更新了“安装 DEM Agent”章节

<a id="hardware"></a>

## 硬件

- 会话主机池将使用与主会话主机相同的硬件规格（例如 vCPU、内存大小、网络标签）。请视情况相应调整。
- Horizon Agent 7.7 及更高版本支持 Windows Server 2019。
- Horizon View Agent 7.0.3 及更高版本支持 Windows Server 2016。
- 对于 2012 R2 或更高版本，将 vCPU 设置为 8。对于 2008 R2，将 vCPU 设置为 4。最少为 2 个。有关更多信息，请参阅 [VMware 白皮书](https://communities.vmware.com/docs/DOC-28525)。
- 8 vCPU 会话主机的典型内存为 24 – 48 GB（例如 32 GB）。
- 对于**新建硬盘**，建议设置**精简置备**。并增大其容量，以便存储本地缓存的配置文件（C:\Users）。

  ![](img_001.webp)

- 会话主机应配置 VMXNET 3 网络适配器。

  ![](img_002.webp)

- 构建主会话主机时，你可能会从 ISO 启动。当你准备创建池（RDS 场）时，请确保 CD/DVD 驱动器指向**客户端设备**，且未处于已连接状态。关键是确保没有配置 ISO 文件。

  ![](img_003.webp)

- 不需要软驱，因此请将其移除。

  ![](img_004.webp)

- 如果有任何串行端口，请将其移除。

<a id="nichotplug"></a>

### 网卡热插拔 – 禁用

1. 用户可以通过系统托盘图标弹出以太网控制器。显然这样做很糟糕。

   ![](img_005.webp)

2. 要禁用此功能，请关闭虚拟机电源。
3. 关机后，右键单击虚拟机，然后单击**编辑****设置**。

   ![](img_006.webp)

4. 在**虚拟机选项**选项卡上，展开**高级**，然后单击**编辑配置**。

   ![](img_007.webp)

5. 单击**添加****行**。
6. 在左侧输入 **devices.****hotplug**。在右侧输入 **false**。
7. 然后多次单击**确定**关闭窗口。

   ![](img_008.webp)

8. 之后即可打开虚拟机电源。

<a id="vmwaretools"></a>

### VMware Tools

有关不同版本的 Horizon Agent 所支持的 VMware Tools 版本，请参阅 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&23=&139=)。

VMware Tools 包含共享文件夹功能，该功能会导致漫游配置文件无法被正确删除。安装 VMware Tools 时，请务必取消选择**共享文件夹**，使其不被安装。

安装 VMware Tools 后，打开*注册表编辑器*并转到 HKLM\SYSTEM\CurrentControlSet\Control\NetworkProvider\Order。查看右侧的 **ProviderOrder** 值，确保其中未列出 **vmhgfs**。如果有，请将其移除。

![](img_009.webp)

## Windows

<a id="ieesc"></a>

### 禁用 Internet Explorer 增强的安全配置

1. 在*服务器管理器*中，切换到**本地服务器**页面。
2. 在最右侧，单击 **IE 增强的安全配置**旁边的**启用**链接。

   ![](img_010.webp)

3. 分别针对*管理员*和*用户*单击**关闭**。单击**确定**。

   ![](img_011.webp)

<a id="windowsupdate"></a>

### Windows Update

每当从模板部署虚拟机且克隆过程中执行了 SysPrep 时，所有 Windows Update 设置都会被重置。你必须在每台新虚拟机上重新配置 Windows Update（或使用组策略）。

1. 在服务器管理器中，单击左侧的**本地服务器**。然后在右侧，单击**上次检查更新**的链接。

   ![](img_012.webp)

2. 在 Windows Server 2012 R2 中，单击左侧的**更改设置**。

   ![](img_013.webp)

3. 如果是 Windows Server 2016，单击**高级选项**。

   ![](img_014.webp)

4. 如果是 Windows Server 2012 R2，勾选**更新 Windows 时接收其他 Microsoft 产品的更新**旁边的复选框，然后单击**确定**。

   ![](img_015.webp)

5. 如果是 Windows Server 2016，勾选**更新 Windows 时接收其他 Microsoft 产品的更新**旁边的复选框，然后单击返回按钮。接着单击**检查更新**。

   ![](img_016.webp)

   ![](img_017.webp)

6. Windows Update 将自动开始检查更新。
7. 安装其推荐的所有更新。

<a id="windows2008hotfixes"></a>

### Windows Server 2008 R2 修补程序

- 2016 年 5 月 17 日，Microsoft 发布了适用于 Windows 2008 R2 和 Windows 7 的[便捷汇总](https://support.microsoft.com/en-us/help/3125574/convenience-rollup-update-for-windows-7-sp1-and-windows-server-2008-r2)。此汇总包含从 SP1 之后到 2016 年 4 月发布的几乎所有修复。有关排除的修补程序列表，请参阅该文章。

  ![](img_018.webp)

<a id="localadmins"></a>

### 本地管理员组

如果 Horizon 管理员与 **Domain Admins** 组的成员是同一批人，则无需更改。否则，请将你的 **Horizon Admins** 组添加到本地 Administrators 组中。

1. 在*服务器管理器*中，打开**工具**菜单，然后单击**计算机管理**。或者通过右键单击开始按钮来启动它。

   ![](img_019.webp)

2. 将 **Horizon Admins** 组添加到本地 **Administrators** 组。

   ![](img_020.webp)

## 远程桌面会话主机

<a id="rdsh2012"></a>

### 角色和功能 – Windows Server 2012 及更高版本

如果此会话主机是 Windows Server 2008 R2，则跳过至下一节。

Horizon Agent 7.10 及更高版本可以自动安装 RDSH 角色。

![](img_021.webp)

要手动安装 RDSH 角色（Horizon Agent 7.9 及更早版本需要此操作）：

1. 在服务器管理器中，打开**管理**菜单，然后单击**添加角色和功能**。

   ![](img_022.webp)

2. 在*安装类型*页面，保持设置为**基于角色或基于功能的安装**。

   ![](img_023.webp)

3. 单击**下一步**，直到进入*服务器角色*页面。
4. 勾选**远程桌面服务**旁边的复选框，然后单击**下一步**。

   ![](img_024.webp)

5. 如果是 Windows Server 2012 R2，展开**用户界面和基础结构**，并勾选**桌面体验**旁边的复选框。这会添加主题、Windows Media Player、Flash 等大量功能。此功能在 Windows Server 2016 中已默认安装。

   ![](img_025.webp)

6. 要验证远程桌面服务授权，请在**功能**页面中展开**远程服务器管理工具** > **角色管理工具** >，展开**远程桌面服务****工具**，并勾选**远程桌面授权诊断程序工具**旁边的复选框。完成后单击**下一步**。

   ![](img_026.webp)

7. 在*选择角色服务*页面，勾选**远程桌面会话主机**旁边的复选框，然后单击**下一步**。

   ![](img_027.webp)

8. 然后单击**安装**。需要重新启动。

   ![](img_028.webp)

<a id="rdsh2008"></a>

### Windows 角色 – Windows Server 2008 R2

如果此会话主机运行的是 Windows 2008 R2，则说明略有不同。

1. 在服务器管理器中，右键单击**角色**，然后单击**添加****角色**。

   ![](img_029.webp)

2. 在*开始之前*页面，单击**下一步**。
3. 在*选择服务器角色*页面，勾选**远程桌面服务**旁边的复选框，然后单击**下一步**。

   ![](img_030.webp)

4. 在*远程桌面服务简介*页面，单击**下一步**。
5. 在*选择角色服务*页面，勾选**远程桌面会话主机**旁边的复选框，然后单击**下一步**。

   ![](img_031.webp)

6. 在*卸载并重新安装应用程序以保持兼容性*页面，单击**下一步**。
7. 在*为远程桌面会话主机指定身份验证方法*页面，选择**不需要网络级别身份验证**，然后单击**下一步**。

   ![](img_032.webp)

8. 在*指定授权模式*页面，选择**每用户**，然后单击**下一步**。

   ![](img_033.webp)

9. 在*选择允许访问此 RD 会话主机服务器的用户组*页面，单击**添加**。浏览查找（本地计算机上的）**Authenticated Users**，然后单击**下一步**。

   ![](img_034.webp)

10. 在*配置客户端体验*页面，勾选**音频和视频播放**和**桌面组合**的复选框。这会安装桌面体验。单击**下一步**。

    ![](img_035.webp)

11. 在*确认安装选择*页面，单击**安装**。
12. 在*安装结果*页面，单击**关闭**。
13. 当系统提示立即重新启动时，单击**是**。
14. 登录服务器。然后单击**关闭**。

<a id="rdusers"></a>

### 远程桌面用户

在**计算机管理**（compmgmt.msc）中，转到**本地用户和组** > **组**，编辑**Remote Desktop Users** 并添加一个组，如 **Domain Users**。除非用户是该本地组的成员，否则无法登录 RDSH。除了在每台父镜像上手动配置此组之外，你还可以使用[组策略](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#rdsusers)来进行配置。

![](img_036.webp)

<a id="rdlicensing"></a>

### 远程桌面授权配置

在 Windows Server 2012 及更高版本中，配置远程桌面授权的唯一方法是使用组策略（本地组策略或域组策略）。这在 Windows Server 2008 R2 中同样适用。

1. 对于本地组策略，请运行 **gpedit.****msc**。

   ![](img_037.webp)

2. 转到**计算机配置** > **管理模板** > **Windows 组件** > **远程桌面服务** > **远程桌面会话主机** > **授权**。

   ![](img_038.webp)

3. 双击**使用指定的远程桌面许可证服务器**。将其更改为**已启用**，并输入[远程桌面授权服务器](https://www.carlstalhood.com/delivery-controller-7-15-ltsr-and-licensing/#rdlicensing)的名称。单击**确定**。

   ![](img_039.webp)

4. 双击**设置远程桌面授权模式**。将其更改为**已启用**，并选择**每用户**。单击**确定**。

   ![](img_040.webp)

5. 在服务器管理器中，打开**工具**菜单，展开**终端服务**（或远程桌面服务），然后单击**RD 授权诊断程序**。

   ![](img_041.webp)

6. 诊断程序应能找到许可证服务器并指示授权模式。即使远程桌面许可证服务器上未安装任何许可证也没关系。

   ![](img_042.webp)

<a id="cdrive"></a>

### C: 盘权限

默认权限允许用户将文件存储在 C: 盘上除其配置文件之外的其它位置。

1. 打开 **C:\** 的*属性*对话框。

   ![](img_043.webp)

2. 在**安全**选项卡上，单击**高级**。

   ![](img_044.webp)

3. 突出显示包含**用户**且具有**创建文件夹**权限的行，然后单击**删除**。

   ![](img_045.webp)

4. 突出显示包含**用户**且具有**创建文件**权限的行，然后单击**删除**。
5. 单击**确定**关闭**高级安全设置**窗口。

   ![](img_046.webp)

6. 单击**是**确认权限更改。

   ![](img_047.webp)

7. 如果看到任何这些*应用安全设置时出错*窗口，请单击**继续**。

   ![](img_048.webp)

8. 单击**确定**关闭 **C:** 驱动器属性。

## 安装

<a id="horizonagent"></a>

### 安装/升级 VMware Horizon Agent

View Agent for RDS Hosted Apps Desktops 缺少一些功能。（来源 = 2150305 [Horizon Agent 功能支持矩阵](https://kb.vmware.com/s/article/2150305)）

- 只有 Windows 2016 支持通用 USB 重定向。2012 R2 上支持 USB 闪存盘和硬盘。
- Horizon Agent 7.6 及更高版本提供串行端口重定向
- 没有 Persona。请改用 VMware [Dynamic Environment Manager](https://www.carlstalhood.com/vmware-user-environment-manager/)（仅 Horizon Enterprise）、Microsoft 的漫游配置文件或 Microsoft FSLogix Profile Container。
- RDSH 的即时克隆是在 Horizon Agent 7.1 中添加的。
- Windows 2016 RDS 主机支持实时音频视频。VMware 2148202 [Windows Server 2016 上远程桌面和应用的实时音频视频限制](https://kb.vmware.com/s/article/2148202)。

要在远程桌面服务上安装 View Agent，请执行以下操作：

1. **Windows Server 2019** 在 Horizon 7.7 及更高版本中受支持。
2. **vSphere 7.0** 在 Horizon 7.12 及更高版本中[受支持](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&1=&569=)。
3. **VMware vSphere 6.7 U1** 和 **VMware vSAN 6.7 Update 1** 在 Horizon 7.7 及更高版本中受支持。
4. **VMware Tools** – 仅在安装 VMware Tools 后才安装 Horizon Agent。
  1. 如果需要更新 VMware Tools，请卸载 Horizon Agent，升级 VMware Tools，然后重新安装 Horizon Agent。
  2. 有关不同版本的 Horizon Agent 所支持的 VMware Tools 版本，请参阅 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&23=&139=)。
  3. 如果是 VMware Tools 11.x，VMware 建议运行以下内容：（来源 = VMware 78434 [使用 VMware VMTools 11.x 时 Horizon 7 的性能问题](https://kb.vmware.com/s/article/78434)）
5. 下载 [Horizon 7.13.3 Agent](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=85538)。

   ![](img_049.webp)

6. 运行下载的 **VMware-Horizon-Agent-x86_64-7.13.3.exe**。

   ![](img_050.webp)

7. 如果需要 URL 内容重定向功能，则必须使用以下开关运行 Agent 安装程序：`/v URL_FILTERING_ENABLED=1`

   ![](img_051.webp)

8. 在*欢迎使用 VMware Horizon Agent 安装向导*页面，单击**下一步**。

   ![](img_052.webp)

9. 在*许可协议*页面，选择**我接受条款**，然后单击**下一步**。

   ![](img_053.webp)

  - 在 Horizon Agent 7.10 及更高版本中，如果未安装 RDSH，则 Horizon Agent 安装程序可以为你安装它。

    ![](img_054.webp)

    ![](img_055.webp)

    ![](img_056.webp)

  - 在较旧版本中，如果看到关于**桌面操作系统配置**的消息，则需要取消安装程序，并安装远程桌面会话主机角色。

    ![](img_057.webp)

10. 在*网络协议配置*页面，选择 **IPv4**，然后单击**下一步**。

    ![](img_058.webp)

11. 在*自定义安装*页面，若干功能默认处于禁用状态。可按需启用它们。
  1. **USB 重定向**是一个选项。

     ![](img_059.webp)

  2. 在 Horizon Agent 7.1 及更高版本中，**VMware Horizon Instant Clone Agent** 是一个选项。你可以启用 **Instant Clone Agent** 或 **Composer Agent**，但不能同时启用两者。或者，你可以两者都不选择，以便将机器添加到**手动 RDS 场**。除非取消选择这两个选项，否则无法将此 RDS 主机添加到**手动** RDS 场。

     ![](img_060.webp)

  3. Horizon 7.2 及更高版本提供 **VMware Virtualization Pack for Skype for Business** 选项。有关详细信息，请参阅 VMware Docs 中的[配置 Skype for Business](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-remote-desktop-features/GUID-ABE8ACEE-02DE-4F1C-99D8-6B589E1762E9.html)。

     ![](img_061.webp)

  4. **扫描仪重定向**是一个选项。注意：扫描仪重定向会影响主机密度。

     ![](img_062.webp)

  5. 在 Horizon 7.6 及更高版本中，**串行端口重定向**是 RDS 的一个选项。这需要 Horizon Client 4.9。

     ![](img_063.webp)

  6. Horizon 7.3 到 Horizon 7.9 提供 **HTML5 多媒体重定向**。在 Horizon 7.10 及更高版本中，**HTML5 浏览器重定向**似乎是自动安装的（不是可选组件）。要启用和配置这些功能，请参阅 Horizon 组策略中的 [HTML5 重定向](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#html5redirection)。

     ![](img_064.webp)

  7. Horizon 7.6 及更高版本有一个**地理位置重定向**选项。该功能需要 Internet Explorer 11 的插件和 Horizon Client 4.9。不支持其他浏览器。请参阅 VMware Docs 中的[配置地理位置重定向](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-remote-desktop-features/GUID-86245ACF-69EE-4EB1-B14F-6D4C873EC7CE.html)。

     ![](img_065.webp)

  8. Horizon 7.5 及更高版本有一个 **Horizon Performance Tracker** 选项，它会在 Agent 中添加一个程序，用于显示远程会话的用户性能。你可以发布该 Tracker。

     ![](img_066.webp)

     ![](img_067.webp)

  9. Horizon 7.7 及更高版本有 **Hybrid Logon** 选项。

     ![](img_068.webp)

  10. Horizon 7.7 及更高版本有 **VMware Integrated Printing** 或 **VMware Advanced Printing** 选项，它取代了较旧的 ThinPrint 技术。VMware Advanced Printing 需要 Horizon Client 4.10 或更高版本。

      ![](img_069.webp)

  11. 如果启用 **VMware Integrated Printing**，则必须禁用列表中位置更高的 **Virtual Printing**。

      ![](img_070.webp)

      ![](img_071.webp)

12. 完成选择后单击**下一步**。
13. 单击**确定**确认 USB 重定向消息。

    ![](img_072.webp)

14. 如果看到*向 Horizon 7 Connection Server 注册*页面，请输入 Horizon Connection Server 的名称，然后单击**下一步**。只有在取消了 **View Composer Agent** 和 **Instant Clone Agent** 两个功能时才会看到此页面。

    ![](img_073.webp)

15. 在*准备安装程序*页面，单击**安装**。

    ![](img_074.webp)

16. 在*安装程序已完成*页面，单击**完成**。

    ![](img_075.webp)

17. 单击**是**重新启动服务器。

    ![](img_076.webp)

18. Horizon Agent 7.13 及更高版本允许你**修改**安装期间选择的功能。在较旧版本中，必须卸载 Horizon Agent 并重新安装。
  - 如果从**应用和功能**（或**程序和功能**）单击**修改**，它会提示你打开提升的命令提示符并运行窗口中显示的命令。

    ![](img_077.webp)

  - 使用此方法无法从手动切换为即时克隆，也无法反向切换。

    ![](img_078.webp)

19. 如果想了解安装期间选择了哪些功能，请查看 **HKLM\Software\VMware, Inc.\Installer\Features_HorizonAgent**。或查看安装日志文件，详见 Paul Grevink 的 [View Agent，安装了什么？](https://paulgrevink.wordpress.com/2016/07/16/view-agent-what-is-installed/)

    ![](img_079.webp)

  - 要向现有的 Horizon Agent 安装添加功能，请使用 Terence Luk 详述的命令行：[向现有的 VMware Horizon View 7.x Agent 安装添加功能](http://terenceluk.blogspot.com/2018/03/add-features-to-existing-vmware-horizon.html)。

    ![](img_080.webp)

20. 要验证 URL 内容重定向功能是否已安装，请检查是否存在 **C:\Program Files\VMware\VMware View\Agent\bin\UrlRedirection**。

    ![](img_081.webp)

21. 还有一个新的 IE 加载项。

    ![](img_082.webp)

22. [URL 内容重定向通过组策略进行配置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#urlredirection)。

<a id="flexengine"></a>

### 安装/升级 Dynamic Environment Manager (DEM) Agent

Dynamic Environment Manager (DEM) 是 User Environment Manager (UEM) 的新名称。

如果你拥有 Dynamic Environment Manager（Horizon Enterprise Edition）的许可，请安装 Dynamic Environment Manager (DEM) Enterprise Agent。

- DEM Enterprise 拥有 Horizon Enterprise 一直包含的相同或更多功能。DEM Standard 是面向 Horizon 8 Standard Edition 的精简功能版本。
- 注意：UEM 9.1 及更高版本也可以在没有 Active Directory（组策略）的情况下工作；有关详细信息，请参阅 VMware 2148324 [在 NoAD 模式下配置高级 UEM 设置](https://kb.vmware.com/s/article/2148324)。

DEM 2006 及更高版本的 Agent（FlexEngine）需要额外配置才能启用 DEM Computer Settings。你可以在每台 DEM Agent 机器上配置注册表设置，或者在 DEM Agent 2103 及更新版本中，可以使用安装程序命令行开关。两者都在 VMware Docs 的[执行支持计算机环境设置的安装](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-B2EC9E13-CFE6-46AE-8271-76AF7F6C3411.html)中有详细说明。

- [组策略首选项](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#uempolicy)可以将这些注册表项推送到 Horizon Agent 机器。或者，你可以在主镜像中手动修改注册表。最低要求的注册表值为 **Enabled** 和 **ConfigFilePath**，详见 VMware Docs 的[执行支持计算机环境设置的安装](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-B2EC9E13-CFE6-46AE-8271-76AF7F6C3411.html)。有关其他注册表值的列表，请参阅 VMware Docs 的[计算机环境设置的 FlexEngine 配置](https://docs.vmware.com/en/VMware-Dynamic-Environment-Manager/2106/com.vmware.dynamic.environment.manager-install-config/GUID-9843478C-9B1D-42DA-9966-0EF79D7109D1.html)。

  ![](img_083.webp)

- 命令行安装大致如下。命令行安装程序开关会设置与上面所示相同的 **ConfigFilePath** 和 **Enabled** 注册表值。msiexec /i "\\fs01\bin\VMware\DEM\VMware-DEM-Enterprise-2212-10.8-GA\VMware Dynamic Environment Manager Enterprise 2106 10.3 x64.msi" /qn COMPENVCONFIGFILEPATH=\\fs01\DEMConfig\general

  ![](img_084.webp)

UEM 9.6 及更高版本在 Windows Server 2019 上受支持。

要安装 DEM Enterprise Agent：

1. 确保任何 GPO 中都未启用**阻止访问注册表编辑工具**。此设置会阻止 FlexEngine 正常运行。
2. 根据你的授权，下载 [DEM 2212 (10.8) Enterprise Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-ENTERPRISE&productId=1392&rPId=99632) 或 [DEM 2212 (10.8) Standard Edition](https://customerconnect.vmware.com/downloads/details?downloadGroup=DEM-108-STANDARD&productId=1392&rPId=99631)。

   ![](img_085.webp)

   ![](img_086.webp)

3. 运行解压后的 **VMware Dynamic Environment Manager Enterprise 2212 10.8 x64.msi**。

   ![](img_087.webp)

4. 在*欢迎使用 VMware Dynamic Environment Manager Enterprise 安装向导*页面，单击**下一步**。

   ![](img_088.webp)

5. 在*最终用户许可协议*页面，勾选**我接受条款**旁边的复选框，然后单击**下一步**。

   ![](img_089.webp)

6. 在*目标文件夹*页面，单击**下一步**。

   ![](img_090.webp)

7. 出现*选择安装类型*页面。默认情况下，安装程序仅安装引擎。你可以单击**自定义或完整**来同时安装 Management Console。Management Console 通常安装在管理员工作站上，而不是主镜像上。

   ![](img_091.webp)

   ![](img_092.webp)

8. 在*选择许可证文件*页面，如果是在 Horizon Agent 上安装，则不需要许可证文件。单击**下一步**。

   ![](img_093.webp)

9. 在*准备安装 VMware Dynamic Environment Manager Enterprise*页面，单击**安装**。

   ![](img_094.webp)

10. 在*已完成 VMware Dynamic Environment Manager Enterprise 安装向导*页面，单击**完成**。

    ![](img_095.webp)

11. 如果你有映射 USB 设备（例如 USB 驱动器）的 PCoIP 零客户端，则可能需要设置以下注册表值：（来源 = VMware 2151440 [将 User Environment Manager 与零客户端一起使用时智能卡 SSO 失败](https://kb.vmware.com/s/article/2151440)）
  - HKLM\Software\VMware, Inc.\VMware VDM\Agent\USB
    - UemFlags (DWORD) = 1
<a id="lbscript"></a>

## Horizon Agent 负载均衡脚本

如果单个 RDS 场中有多台相同的远程桌面服务主机，默认情况下，VMware Horizon 使用最少连接数的负载均衡算法。

在 Horizon 7.8 及更高版本中，你可以直接在 Horizon Administrator 中编辑负载均衡规则。目前还无法在 Horizon Console 中配置这些设置。对于现有的 RDS 场，编辑该 RDS 场即可看到新设置。或者在创建新 RDS 场时，会有一个新页面要求你提供这些设置。

![](img_096.webp)

在 Horizon 7.7 及更早版本中，可以通过在每台 RDS 主机上配置脚本，将负载均衡算法更改为基于性能的算法。请参阅 VMware Docs 中的[为 RDS 主机配置负载均衡](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-6EDE18E6-9603-4585-9CFC-5544DBA09198.html)。

负载只有三个级别：HIGH、MED 和 LOW。在同一负载级别内，Horizon 会随机选择一台 RDS 服务器。

执行以下操作来配置负载均衡脚本：

1. 脚本必须放在每台 RDS 主机上的 **C:\Program Files\VMware\VMware View\Agent\scripts**。VMware 提供了几个示例脚本供你使用。一个脚本仅检查 CPU，另一个脚本仅检查内存。如果编写自己的脚本，请确保它存在于 RDS 场中每台 RDS 主机的此文件夹中。

   ![](img_097.webp)

2. 打开“服务”，将 **VMware Horizon View Script Host** 服务配置为自动运行。

   ![](img_098.webp)

   ![](img_099.webp)

3. 然后启动该服务。

   ![](img_100.webp)

4. 在 regedit 中，转到 **HKLM\Software\VMware, Inc.\VMware VDM\ScriptEvents\RdshLoad**。
5. 新建一个字符串值。名称任意，但建议使用脚本名称。
6. 修改该字符串值，输入 **cscript.****exe “PathToScript”**。例如：`cscript.exe "C:\Program Files\VMware\VMware View\Agent\scripts\cpuutilisation.vbs"`

   ![](img_101.webp)

7. 设置注册表值后，重新启动 **VMware Horizon View Agent** 服务。

   ![](img_102.webp)

8. 之后在 Horizon Administrator 中将此 RDS 主机添加到 RDS 场后，单击**Dashboard**视图。
9. 展开 **RDS Farms**，展开该场，然后单击该 RDS 主机。

   ![](img_103.webp)

10. 确保报告了服务器负载。

    ![](img_104.webp)

<a id="antivirus"></a>

## 防病毒软件

VMware 技术白皮书 [VMware Horizon 7 的防病毒注意事项](https://www.vmware.com/techpapers/2016/antivirus-considerations-for-vmware-horizon-7-10532.html)：Horizon View、App Volumes、User Environment Manager、ThinApp 的排除项

按常规流程安装防病毒软件。不同防病毒产品的说明有所不同。

Microsoft 的病毒扫描建议（例如排除组策略文件）– [http://support.microsoft.com/kb/822158](https://support.microsoft.com/en-us/help/822158/virus-scanning-recommendations-for-enterprise-computers-that-are-runni)。

### Carbon Black

[VMware Carbon Black 与 Horizon 的互操作性（79180）](https://kb.vmware.com/s/article/79180?lang=en_US)

#### Symantec

**Symantec 链接**：

- Symantec TECH91070 [Citrix 和终端服务器的 Endpoint Protection 最佳实践](https://support.symantec.com/en_US/article.TECH91070.html)。
- Symantec TECH197344 [Endpoint Protection 12.1.x 和 SEP 14.x 的虚拟化最佳实践](https://support.symantec.com/en_US/article.TECH197344.html)
- Symantec TECH180229 [Endpoint Protection – 非持久性虚拟化最佳实践](https://support.symantec.com/en_US/article.TECH180229.html)
- Symantec TECH123419 [如何为 Citrix Provisioning Server 准备虚拟磁盘上的 Symantec Endpoint Protection 客户端](https://support.symantec.com/en_US/article.TECH123419.html) 包含一个脚本，可自动更改在 Symantec 中注册的 MAC 地址。
- Citrix 博客文章 [如何为 Symantec Endpoint Protection 准备 Citrix Provisioning Services 目标设备](https://www.citrix.com/blogs/2012/06/04/how-to-prepare-a-citrix-provisioning-services-target-device-for-symantec-endpoint-protection/)
- 如果在注销时删除配置文件，请将 Symantec 注册表值 **CloseUserLogFile** 设置为 1。Symantec TECH210170 [注销期间 Citrix 用户会话被 ccSvcHst.exe 挂起保持打开](https://support.symantec.com/en_US/article.tech210170.html)

#### Trend Micro

Trend Micro [安装 OfficeScan (OSCE) 后 Citrix 环境登录缓慢](https://success.trendmicro.com/solution/1095115-slow-login-on-citrix-environment-after-installing-officescan-osce)：可以使用以下注册表项来排查此问题。这些注册表项将允许延迟 OSCE 的启动过程，直到系统成功启动。这可以避免登录期间出现死锁情况。

Citrix CTX136680 – [安装 Trend Micro 后服务器性能缓慢](https://support.citrix.com/article/CTX136680)。Citrix 会话主机响应缓慢，用户尝试登录服务器时性能问题更为明显。在某个时刻，服务器性能会受到影响，导致用户登录出现问题并需要重新启动服务器。此问题在中大型会话主机基础架构中更为明显。

Trend Micro 为此类问题提供了注册表修复方法。在所有受影响的服务器上创建以下注册表项。添加新的 DWORD 值：

[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\TmFilterParameters] “DisableCtProcCheck”=dword:00000001

Trend Micro 链接：

- Trend Micro Docs – [Trend Micro 虚拟桌面支持](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/osceag/osceag-clients/virtual_desktop_support.htm#XREF_70521_Trend_Micro)
- Trend Micro Docs – [VDI 预扫描模板生成工具](http://docs.trendmicro.com/all/ent/officescan/v10.5/en-us/osce_10.5_olhsrv/start.htm#osceag/osceag-clients/template_generation_tool.htm)
- Trend Micro 1056314 – [配置 OfficeScan (OSCE) 虚拟桌面基础架构 (VDI) 客户端/代理](https://success.trendmicro.com/solution/1056314-configuring-the-officescan-osce-virtual-desktop-infrastructure-vdi-client-agent-kAJU00000004CVJOA2)
- Trend Micro 1055260 – [在 OfficeScan 中设置虚拟桌面基础架构 (VDI) 的最佳实践](https://success.trendmicro.com/solution/1055260)
- Trend Micro 1056376 – [OfficeScan 中虚拟桌面基础架构支持的常见问题解答 (FAQ)](https://success.trendmicro.com/solution/1056376)

<a id="sophos"></a>

#### Sophos

CTX238012 [启用 Citrix UPM 时 VDA 的登录过程极其缓慢](https://support.citrix.com/article/CTX238012)。设置以下注册表项：

- HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Sophos\SavService\Application
  - **DisableAsyncScans** (DWORD) = 1

[Sophos Endpoint Security and Control：在虚拟系统上运行 Sophos 的最佳实践](https://community.sophos.com/kb/en-us/110507)：我们汇总了以下实用信息，介绍如何优化我们的软件以配合此技术使用。

[Sophos Endpoint Security and Control：在远程桌面服务服务器上安装和配置 Sophos Anti-Virus 的注意事项](https://community.sophos.com/kb/en-us/28587)：可能需要禁用 Sophos AutoUpdate 盾牌图标

[Sophos Endpoint Security and Control：如何在磁盘镜像中包含当前版本的 Sophos 以用于克隆虚拟机](https://community.sophos.com/kb/en-us/12561)：此过程将确保生成的目标/克隆计算机：

- 在 Enterprise Console 中获得其独立身份，之后可在其下进行管理。
- 已在创建的镜像上安装并配置所需版本的 Sophos Anti-Virus。

#### Palo Alto Traps

- [安装适用于 Windows 的 Traps Agent](https://docs.paloaltonetworks.com/cortex/cortex-xdr/6-1/cortex-xdr-agent-admin/traps-agent-for-windows/install-the-traps-agent-for-windows.html)：
  - 虚拟桌面基础架构 (VDI) 安装——适用于从已安装 Traps 的黄金镜像复制（也称为派生）的非持久性端点。
  - 临时会话——适用于反复还原到未安装 Traps 的快照（或镜像）的物理或虚拟端点（例如远程桌面服务器）。

#### Windows Defender Antivirus

[为非持久性 VDI 计算机配置 Microsoft Defender Antivirus](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/configuring-microsoft-defender-antivirus-for-non-persistent-vdi/ba-p/1489633) – Microsoft 博客

[虚拟桌面基础架构 (VDI) 环境中 Windows Defender Antivirus 的部署指南](https://docs.microsoft.com/en-us/windows/security/threat-protection/windows-defender-antivirus/deployment-vdi-windows-defender-antivirus) – Microsoft Docs

![](img_105.webp)

[使用 Microsoft Defender ATP 为非持久性 VDI 计算机进行载入和服务](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/onboarding-and-servicing-non-persistent-vdi-machines-with/ba-p/1360721)

![](img_106.webp)

<a id="cylance"></a>

#### Cylance

CTX232722 [启用 Cylance Memory Protection 时无法启动应用程序](https://support.citrix.com/article/CTX232722)。Cylance 必须运行在兼容模式下，以便 VDA 和 Cylance 能在同一台机器上运行。有关详细说明，请参阅该文章。

<a id="applications"></a>

## 安装应用程序

安装将在这些机器上执行的应用程序。

- 选择安装到 **C:\Program Files** 而不是 **%appdata%** 的安装程序。搜索以下应用程序的 **VDI** 或 **Enterprise** 版本。这些 VDI 版本不会自动更新，因此你必须手动更新它们。
  - Google Chrome – [Chrome Enterprise](https://chromeenterprise.google/browser/download/)
  - Microsoft Edge – [Edge for Business](https://www.microsoft.com/en-us/edge/business/download)
  - Microsoft Teams – [Teams for VDI](https://docs.microsoft.com/en-us/microsoftteams/teams-for-vdi#install-or-update-the-teams-desktop-app-on-vdi)
  - Microsoft OneDrive – [按计算机安装同步应用](https://docs.microsoft.com/en-us/onedrive/per-machine-installation)
  - Zoom – [Zoom VDI](https://support.zoom.us/hc/en-us/articles/360031096531-Getting-Started-with-VDI)
  - WebEx – [WebEx VDI](https://www.webex.com/downloads/teams-vdi.html)
  - Cisco Jabber – [Jabber VDI](https://www.webex.com/downloads/jabber/jabber-vdi.html)
  - 等等。

VMware 技术白皮书 [在 VMware Horizon 7 中使用已发布应用程序交付 Microsoft Office 365 的最佳实践](https://techzone.vmware.com/resource/best-practices-delivering-microsoft-office-365-vmware-horizon-7-0) 介绍了如何使用共享计算机激活来安装 Office365 ProPlus 即点即用版。

<a id="fslogix"></a>

## Microsoft FSLogix

<a id="fslogixoverview"></a>

### 为什么选择 FSLogix？

[Microsoft FSLogix](https://docs.microsoft.com/en-us/fslogix/install-ht) 有两个主要功能：

- **Profile Container** 是 VMware DEM Personalization 的替代方案。
- **App Masking** 是 VMware App Volumes 的替代方案。

DEM 有三类功能：**Personalization**、**User Settings** 和 **Computer Settings**。FSLogix Profile Container 仅取代 Personalization 功能集。通常，你会使用 FSLogix Profile Container 处理配置文件，并使用 DEM 处理 User Settings 和 Computer Settings。以下是 DEM Profile Container 相比 DEM Personalization 的一些优势：

- FSLogix Profile Container 会保存整个配置文件，而 DEM Personalization 要求你指定每个要保存的设置位置。FSLogix 是“一劳永逸”的，而 DEM Personalization 需要针对每个应用程序进行微调。
- 登录时，DEM Personalization 必须下载并解压每个应用程序的配置文件设置，这很耗时。FSLogix 只是挂载用户的配置文件磁盘，比 DEM Personalization 更快。
- FSLogix Profile Container 对 Microsoft Office 产品（例如 Outlook .ost 文件）生成的漫游缓存和搜索索引提供特殊支持。
- FSLogix 由 Microsoft 拥有、开发和支持。

与 DEM Personalization 相比，FSLogix 也有一些挑战：

- FSLogix 配置文件磁盘会占用大量磁盘空间。FSLogix 配置文件磁盘的默认最大大小为每用户 30 GB。
- FSLogix 配置文件磁盘文件共享的高可用性颇具挑战。文件服务器的高可用性能力必须能够处理始终打开的 .vhdx 文件。DFS 复制不是可接受的高可用性解决方案。一种选择是 Microsoft Scale Out File Server (SOFS) 群集。另一种选择是 Nutanix Files。

VMware App Volumes 有一些缺点，包括：

- 必须构建、维护和排查完全独立的基础架构。
- 在挂载 AppStack 时会在登录期间引入延迟。
- AppStack 有时会与基础镜像或其他 AppStack 冲突。

另一种方法是将所有应用安装在基础镜像上，并使用 **[FSLogix App Masking](https://docs.microsoft.com/en-us/fslogix/application-masking-rules-ht)** 对未授权用户隐藏未授权的应用。登录时没有延迟。

对于所有 Microsoft RDS CAL、Microsoft 虚拟桌面访问每用户 CAL 以及所有 Microsoft Enterprise E3/E5 每用户许可证，Microsoft FSLogix 都是免费的。请注意，按设备许可证不在其中。请参阅 Microsoft Docs 中的[许可要求](https://docs.microsoft.com/en-us/fslogix/overview#requirements)。

<a id="fslogixinstall"></a>

### FSLogix 安装

执行以下操作在 Horizon Agent 机器上安装 Microsoft FSLogix：

1. 转到 [https://docs.microsoft.com/en-us/fslogix/install-ht](https://docs.microsoft.com/en-us/fslogix/install-ht) 并单击**下载**链接。

   ![](img_107.webp)

2. 解压下载的 .zip 文件。
3. 在 FSLogix 的 **\x64\Release** 文件夹中，运行 **FSLogixAppsSetup.exe**。

   ![](img_108.webp)

4. 勾选**我同意许可条款和条件**旁边的复选框，然后单击**安装**。

   ![](img_109.webp)

5. 在**安装成功**页面，单击**重新启动**。

   ![](img_110.webp)

6. 确保 **Windows Search** 服务设置为**自动**且处于**正在运行**状态。

   ![](img_111.webp)

7. 如果 Office 已安装，则在安装并启动 Windows Search 服务后修复 Office 安装。

   ![](img_112.webp)

FSLogix 通过[组策略](https://www.carlstalhood.com/group-policy-objects-vda-computer-settings/#fslogix)或通过在每台 FSLogix Agent 机器上[编辑注册表值](https://docs.microsoft.com/en-us/fslogix/configure-profile-container-tutorial)进行配置。

<a id="optimizeos"></a>

## VMware OS Optimization Tool

1. 有关此工具的详细信息，请参阅 [VMware Windows 操作系统优化工具指南](https://techzone.vmware.com/resource/vmware-operating-system-optimization-tool-guide)。
2. 下载 [VMware OS Optimization Tool](https://labs.vmware.com/flings/vmware-os-optimization-tool) VMware fling。

   ![](img_113.webp)

3. 运行解压后的 **VMwareOSOptimizationTool.exe**。

   ![](img_114.webp)

4. 在**优化**选项卡上，选择一个模板。
5. 然后单击窗口底部的**分析**。

   ![](img_115.webp)

6. 在**优化**选项卡上，查看优化项，并按需进行更改。然后在左下角单击**优化**。

   ![](img_116.webp)

7. **历史记录**选项卡允许你回滚优化项。

   ![](img_117.webp)

<a id="seal"></a>

## 封装与快照

1. 转到 C: 驱动器的属性，并运行**磁盘清理**。

   ![](img_118.webp)

2. 在**工具**选项卡上，单击**优化**以对驱动器进行碎片整理。

   ![](img_119.webp)

3. 运行 **slmgr.****vbs /dlv**，并确保它已通过 KMS 授权，且至少还剩一次重新激活计数。
4. 运行 **Delprof2** 清理本地配置文件。可从 [http://helgeklein.com/download/](https://helgeklein.com/download/) 获取。
5. 确保主会话主机配置为使用 DHCP。

   ![](img_120.webp)

6. 会话主机通常有 DHCP 预留。

   ![](img_121.webp)

   ![](img_122.webp)

7. 运行防病毒封装任务：
  1. Symantec：运行完整扫描，然后运行 Virtual Image Exception 工具 – [http://www.symantec.com/business/support/index?page=content&id=TECH173650](https://support.symantec.com/en_US/article.TECH173650.html)
  2. Symantec：运行 ClientSideClonePrepTool – [http://www.symantec.com/business/support/index?page=content&id=HOWTO54706](https://support.symantec.com/en_US/article.HOWTO54706.html)
8. [Base Image Script Framework (BIS-F)](https://eucweb.com/download-bis-f) 可自动执行许多镜像封装任务。该脚本可使用组策略进行配置。
   ![](img_123.webp)![](img_124.webp)
9. 关闭主会话主机。

   ![](img_125.webp)

10. 编辑主虚拟机的设置，并断开 CD-ROM。确保虚拟机中没有配置 ISO。

    ![](img_126.webp)

11. 为主会话主机拍摄快照。View Composer 和即时克隆都需要快照。

    ![](img_127.webp)

    ![](img_128.webp)

12. 你现在可以使用 Horizon View Administrator 来[创建 RDS 场](https://www.carlstalhood.com/vmware-horizon-7-rds-farmspools/)。

<a id="clone"></a>

## 完整克隆后的任务

如果你使用 vCenter 而不是 Horizon Composer 克隆机器，则在机器克隆完成后，请在克隆的机器上执行以下操作：

1. **静态 IP** – 配置静态 IP 地址（或 DHCP 预留）。
2. **Windows Update** – 运行 Windows Update。SysPrep 总是禁用 Windows Update，因此你必须至少运行一次以重新启用它。
3. **加入域** – 如果 SysPrep 没有为你执行，请将机器加入域。
4. **Active Directory OU** – 将 Active Directory 计算机对象移动到正确的 OU。
5. **Horizon Agent** – 卸载 Horizon Agent 并重新安装，以便它向 Horizon Connection Server 注册。
6. **防病毒软件** – 重新配置防病毒软件。每个产品的说明有所不同。请转到防病毒供应商的网站并搜索克隆过程。
7. **防火墙规则** – 将新机器添加到 Horizon Security Server 与 Horizon Agent 之间的任何防火墙规则（PCoIP、Blast）中。
8. **View Administrator** – 在 View Administrator 中，将新机器添加到远程桌面服务场。

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
