---
title: "Omnissa Horizon 客户端 2503"
date: 2015-09-07T15:13:23
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon Client", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 5
aliases:
---
本文适用于所有版本的 Windows 版 Horizon Client。

- 更新日志
- Horizon Client 版本
- Windows 10 / Windows 11 支持
- 安装 – Horizon Client 手动安装
  - 安装 – Horizon Client 静默安装
  - 键盘记录器拦截
- 启动 Horizon Client
  - 快捷方式与收藏夹
  - 支持信息
- 证书验证
- 客户端设备重定向
  - 客户端驱动器重定向
  - 串行端口重定向
  - 扫描仪重定向
    - 扫描仪重定向注意事项
  - 客户端打印机
  - 文件类型关联
- 会话协作
- Performance Tracker
- HTML Blast
- 瘦客户端
- 再利用 PC
- Horizon Client GPO – 安全设置

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 更新日志

- 2025 年 4 月 18 日 – 安装 Horizon Client – 已针对 [Horizon Client 2503](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_horizon_clients/8) 更新
- 2024 年 8 月 6 日 – Horizon Client 2406 中的[文件夹](https://docs.omnissa.com/bundle/HorizonClient-WindowsGuideV2406/page/UseFolderstoOrganizeRemoteDesktopsandApplications.html)
- 2023 年 10 月 28 日 – 键盘记录器拦截
- 2023 年 7 月 8 日 – 证书验证 – Horizon 2306 (8.10) 及更高版本与 Horizon Client 2306 (8.10) 及更高版本配合使用，可在客户端强制实施证书检查。
- 2023 年 4 月 1 日 – 安装 Horizon Client – 已针对 [Horizon Client 2303](https://my.vmware.com/en/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8) 更新 – 有关新功能，请参阅 [Horizon 组策略](https://www.carlstalhood.com/horizon-group-policy-and-profiles/)

<a id="versions"></a>

## Horizon Client 版本

从 2020 年 8 月开始，客户端版本命名改为 YYMM 格式。[Horizon Client 2503](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_horizon_clients/8) 是最新版本。

- Horizon 8.x 不再支持 Horizon Client 5.x 及更早版本。
- ThinPrint 等功能已从 Horizon Client 2006 及更新版本中移除，因此请勿将 2xxx (8.x) 客户端与 Horizon 7.13 及更早版本配合使用。
- Microsoft Teams 优化功能取决于 Horizon Client 版本和 Horizon Agent 版本。请参阅 Omnissa 知识库文章 86475 [Horizon 7 和 Horizon 8 近期版本的 MS Teams 优化功能兼容性矩阵](https://kb.omnissa.com/s/article/86475)。
- Windows 21H2 和 Windows 11 需要 Horizon Client 2111 及更高版本支持。
- Horizon Client 2006 及更新版本不再支持 Windows 7、Windows 8.1 或 Windows 10 1809。

可以将 Connection Server 配置为[阻止旧版客户端连接](https://www.carlstalhood.com/vmware-horizon-8-configuration/#clientversionrestrictions)。该设置位于 Horizon Console 的 **Global Settings** 节点中。

![](img_001.webp)

![](img_002.webp)

<a id="windows10"></a>

## Windows 10 / Windows 11 支持

- Windows 11 24H2 需要 Horizon Client 2412 (8.14) 及更高版本支持。
- Windows 10 22H2 和 Windows 11 22H2 需要 Horizon Client 2209 (8.7) 及更高版本支持。
- Windows 10 21H2 和 Windows 11 需要 Horizon Client 2111 (8.4) 及更高版本支持。
- Windows 10 21H1 需要 Horizon Client 2103 (8.2) 及更高版本支持。
- Windows 10 20H2 需要 Horizon Client 2012 (8.1) 及更高版本支持。
- Windows 10 2004 需要 Horizon Client 2006 (8.0) 及更高版本支持
- Windows 10 1909 需要 Horizon Client 5.3 及更高版本支持
- Windows 10 1803 需要 Horizon Client 4.8 及更高版本支持

<a id="install"></a>

## 手动安装 Horizon Client

Horizon Client 可从 [https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8) 下载。

1. 以管理员身份登录客户端计算机。安装 Horizon Client 需要管理员权限。也可以按照下一节所述静默推送客户端。
2. 打开浏览器，在地址栏中输入 Horizon Connection Server 的名称（例如 **https://view.corp.local**）。请使用 https://。
3. 单击 **Install VMware Horizon Client** 链接。如果 Connection Server 上[已安装](https://www.carlstalhood.com/vmware-horizon-8-connection-server/#portal) Horizon Client，则客户端会立即开始下载。否则会跳转到 omnissa.com 下载客户端。

   ![](img_003.webp)

4. 如果重定向到客户端下载页面（[https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8)），请找到 **VMware Horizon Client for Windows**，然后单击 **Go to Downloads**。
5. 然后单击 **Download Now**。

   ![](img_004.webp)

6. 在客户端计算机上运行下载的 **VMware-Horizon-Client-2503-8.15.exe**。

   ![](img_005.webp)

  - 如果希望在 Horizon 7 及更高版本中使用 URL 内容重定向功能，请使用以下开关运行安装程序：`/v URL_FILTERING_ENABLED=1`。
  - 如果希望在 2209 (8.7) 及更高版本中使用 UNC 路径重定向功能，请使用以下开关运行客户端安装程序：`/v ENABLE_UNC_REDIRECTION=1`。可以将这两个开关组合使用。

    ![](img_006.webp)

7. 单击 **Agree & Install**。也可以单击 **Customize Installation**。Horizon Client 2203 及更高版本提供 **Enable Keylogger Blocking** 选项，但仅在 **Custom** 安装中提供。或者，Horizon Client 2309 及更高版本允许在 **Settings** 界面中启用 **Keylogger Blocking**。

   ![](img_007.webp)

  1. 如果选择了 **Customize Installation**，可以输入 **Default connection server**、安装 **USB Redirection** 等。
  2. Horizon Client 2203 及更高版本提供 **Enable Keylogger Blocking** 选项。
  3. 完成后单击 **Agree & Install**。

     ![](img_008.webp)

8. 在 *Success* 页面中，单击 **Finish**。

   ![](img_009.webp)

9. 系统提示重启时，单击 **Restart Now**。

   ![](img_010.webp)

10. 注意：Horizon Client 2412 及更高版本使用 Omnissa 品牌标识。

#### 验证 URL 重定向

1. 在 2412 及更高版本中，验证文件 **C:\Program Files\Omnissa\Omnissa Horizon Client\omnissa-url-protocol-launch-helper.exe** 是否存在。

   ![](img_011.webp)

  1. 在低于 2412 的版本中，要验证是否安装了 URL 内容重定向，请确认文件 **C:\Program Files\VMware\VMware Horizon View Client\vmware-url-protocol-launch-helper.exe** 是否存在。

     ![](img_012.webp)

2. 此外还有一个 IE 加载项。

   ![](img_013.webp)

3. [URL 内容重定向通过组策略进行配置](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#urlredirection)。

<a id="clientupdate"></a>

#### 软件更新

1. 在 Horizon Client 中，单击右上角的汉堡菜单图标，然后单击 **Software Updates**。如果有可用更新，该选项会显示为绿色。注意：Horizon Client 5.5 不会提供升级到 Horizon Client 2006 或更高版本的选项。

   ![](img_014.webp)

2. 有一个选项可以勾选 **Show pop-up message when there is an update**。

   ![](img_015.webp)

3. Horizon Client 的 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)包含用于控制弹出消息的 GPO 设置。这些设置为 **Update message pop-up** 和 **Allow user to skip Horizon Client update**。

   ![](img_016.webp)

<a id="silent"></a>

### 安装 – Horizon Client 静默安装

Omnissa Docs 上的[从命令行安装 Horizon Client](https://docs.omnissa.com/bundle/HorizonClient-WindowsGuideV2406/page/InstallHorizonClientFromtheCommandLine.html) 提供了静默安装 Horizon Client 的说明。静默安装客户端的常用方法包括：SCCM 和 Active Directory 组策略计算机启动脚本。

<a id="keylogger"></a>

### 键盘记录器拦截

如果在安装时未选择 **Keylogger Blocking**，Horizon Client 2309 及更高版本允许启用该功能。

1. 在 Horizon Client 中，打开服务器之前，单击 **Settings** 按钮。

   ![](img_017.webp)

2. 在 **Security** 页面上，将 **Keylogger Blocking** 设置为 **On**。然后重启 Horizon Client。

   ![](img_018.webp)

<a id="launch"></a>

## 启动 Horizon Client

要手动启动 View 桌面或应用程序：

1. 从开始菜单运行 **VMware Horizon Client**。

   ![](img_019.webp)

  1. Horizon Client 4.7 及更高版本有一个 GPO 设置，可防止客户端被启动多次。
  2. 如果尚未安装，请安装 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)。
  3. 创建或编辑链接到包含 Horizon Client 计算机的 OU 的 GPO。这些是最终用户的 PC，而不是虚拟桌面。
  4. **Block multiple Horizon Client instances per Windows session** 设置位于 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Client Configuration**。

     ![](img_020.webp)

     ![](img_021.webp)

2. 要更改 SSL 证书验证：
  - 在 Horizon Client 2106 及更高版本中，单击右上角的 **Settings** 按钮。切换到 **Security** 页面，然后进行选择。也可以使用组策略进行配置，详见下文“证书验证”。

    ![](img_022.webp)

    ![](img_023.webp)

    ![](img_024.webp)

3. 如果列表中没有服务器，请使用左上角的 **New Server** 按钮，或单击右上角的 **Add Server**。

   ![](img_025.webp)

4. 输入 Connection Server 的负载均衡 FQDN，然后单击 **Connect**。

   ![](img_026.webp)

5. 可以单击 **Options** 菜单来 **Hide the selector after launching an item**。

   ![](img_027.webp)

6. 如果要执行直通身份验证，请单击汉堡菜单图标，然后选择 **Log in as current user**。仅当安装时选择了该选项、客户端计算机已重启，且组策略未禁止该功能时，此选项才可用。此外，Connection Server 必须[允许](https://www.carlstalhood.com/vmware-horizon-8-configuration/#logoncurrentuser) Log on as current user。

   ![](img_028.webp)

   Horizon 7.2 及更高版本具有 **Recursive Unlock**，默认启用。请参阅 Omnissa Docs 上的[使用 Windows 版 Horizon Client 提供的“以当前用户身份登录”功能](https://docs.omnissa.com/bundle/HorizonOverviewDeployment/page/UsingtheLogInasCurrentUserFeatureAvailablewithWindows-BasedHorizonClient.html)。
7. 如果有发布给未认证用户的应用程序，请单击汉堡菜单图标，然后选择 **Unauthenticated access** 或 **Log in anonymously using Unauthenticated Access**。

   ![](img_029.webp)

   ![](img_030.webp)

8. 连接服务器之前，单击 **Settings**，然后切换到 **Horizon Blast** 页面。

   ![](img_031.webp)

9. 在 Horizon Client 4.8 及更高版本中，网络状况会自动确定，不再能在客户端中配置。
  1. 如果 Horizon Client 低于 4.8，请调整网络状况，然后单击 **OK**。这会影响 Blast 连接使用 TCP 还是 UDP。**Excellent** = 仅 TCP。**Typical** = 如果端口开放则使用 UDP。**Poor** = UDP 加数据包复制，最适合 20% 丢包率的网络。更多信息请参阅 Omnissa Tech Zone 的 [Horizon 中的 VMware Blast Extreme 显示协议](https://techzone.omnissa.com/resource/blast-extreme-display-protocol-vmware-horizon-7)。

     ![](img_032.webp)

10. 可以选择启用 **Allow High Color Accuracy**。

    ![](img_033.webp)

    ![](img_034.webp)

11. 在 Horizon Client 2106 和 Horizon Agent 2106 及更高版本中，**High Efficiency Video Decoding (HEVC)** 默认启用。

    ![](img_035.webp)

12. Horizon Client 5.2 及更高版本提供 **Allow Blast connections to use operating system proxy settings** 选项，默认未勾选。可以配置客户端组策略来启用代理，用户也可以手动启用。

    ![](img_036.webp)

13. 双击服务器。

    ![](img_037.webp)

14. 如果证书不受信任，请单击 **Show Certificate**，然后单击 **Continue**。要禁用此提示，请参阅下文“证书验证”。

    ![](img_038.webp)

15. 输入用户名和密码，然后单击 **Login**。

    ![](img_039.webp)

  - Horizon 7.8 及更高版本默认不再发送域列表，但可以在 Horizon Console 中启用。或者指导用户使用其 userPrincipalNames 登录。

    ![](img_040.webp)

16. 如果 **Domain** 列表中显示的域过多：
  1. 可以运行 `vdmadmin -N` 命令筛选它们。请参阅 Omnissa Docs 上的[使用 ‑N 选项配置域筛选器](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/ConfiguringDomainFiltersUsingthe-NOption.html)。
  2. Horizon 7.1 及更高版本有一个 **Hide domain list in client user interface** 选项。如果在 **Global Settings** 中启用它，则用户必须输入 UPN 或 Domain\Username。同一位置还可配置 Horizon 是否向客户端发送域列表。

     ![](img_041.webp)

     ![](img_042.webp)

17. 如果任何已发布的应用程序或桌面配置了 **Category Folder**，当询问是否在开始菜单或桌面中显示快捷方式时，请单击 **Yes**。

    ![](img_043.webp)

    ![](img_044.webp)

    ![](img_045.webp)

  - Horizon Client 5.1 及更高版本有一个有趣的命令行开关 **-installShortcutsThenQuit**，它会连接到 Connection Server，在开始菜单和桌面上创建快捷方式，然后退出。示例语法：vmware-view.exe -serverURL serverurl -loginAsCurrentUser true -installShortcutsThenQuit
18. 如果任何已发布应用程序图标启用了 **Pre-launch**，则会在托管该图标的某个 Horizon Agent 上启动会话。它只是创建一个会话；启用了 Pre-launch 的图标在用户双击该图标之前不会启动。当用户启动从该 Horizon Agent 发布的任何图标时，都会快速启动。

    ![](img_046.webp)

  - 用户关闭 Horizon Client 后，Pre-launch 会话将在 RDS Farm 中指定的时长内保持断开状态。

    ![](img_047.webp)

19. Horizon Client 2406 及更高版本允许用户将图标整理到文件夹中。

    ![](img_048.webp)

  - 在 Horizon Console 2406 及更高版本中，可以在 **Settings** > **Global Settings** 中禁用文件夹功能。该功能默认启用。

    ![](img_049.webp)

20. 如果图标很多，请单击其中一个图标，然后开始输入图标名称，它就会被高亮显示。

    ![](img_050.webp)

21. 如果池设置允许，可以右键单击图标，然后选择协议。推荐使用 VMware Blast 协议。

    ![](img_051.webp)

    ![](img_052.webp)

    ![](img_053.webp)

  1. 编辑池时，可以通过设置 **Allow Users to Choose Protocol = No** 强制用户使用特定协议。

     ![](img_054.webp)

  2. 在 Horizon Console 的 **Monitor** > **Sessions** 中，向右滚动即可查看客户端正在使用的协议。

     ![](img_055.webp)

22. 可以同步 num lock 和 caps lock 状态。
  1. 右键单击桌面图标，然后单击 **Settings**。

     ![](img_056.webp)

     ![](img_057.webp)

  2. 屏幕左侧显示所有已发布的桌面。在右侧启用 **Automatically synchronize the keypad, scroll, and cap lock keys** 选项。

     ![](img_058.webp)

     ![](img_059.webp)

  3. 也可以配置客户端组策略设置来自动启用此选项。

     ![](img_060.webp)

23. 双击图标，或右键单击图标，然后单击 **Launch**。

    ![](img_061.webp)

24. 连接时，系统可能会提示你允许访问本地文件。

    ![](img_062.webp)

  - 可以单击 **Settings** 按钮并切换到 **Data and Folder Sharing** 页面，更改文件共享选项。

    ![](img_063.webp)

25. 如果已连接到远程桌面，可以使用屏幕顶部的菜单，单击三个点，然后单击 **Settings**。一个有趣的选项是 **Autoconnect to this Desktop**。此设置存储在 Horizon Connection Server 的 LDAP 中，似乎无法自动启用。

    ![](img_064.webp)

    ![](img_065.webp)

26. 在 Horizon Client 4.4 及更高版本中，管理员可以启用桌面池设置，允许用户正常重启远程桌面。

    ![](img_066.webp)

    ![](img_067.webp)

27. Horizon 可以在远程桌面中显示客户端的电池状态。用户需要单击系统托盘中的向上箭头才能看到电池图标。在单用户虚拟桌面和多用户 RDS 桌面中都会显示电池图标。

    ![](img_068.webp)

28. 有客户端组策略设置可用于定义用于获取和释放输入焦点的热键组合。

    ![](img_069.webp)

29. Horizon Client 还提供任务栏跳转列表，显示最近启动的应用程序和桌面。

    ![](img_070.webp)

30. 可以使用 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)通过配置组策略来隐藏 Horizon Client 中的某些菜单项。

    ![](img_071.webp)

    ![](img_072.webp)

<a id="shortcuts"></a>

### 快捷方式与收藏夹

在 Horizon Client 中，连接到服务器后，可以右键单击图标，然后单击 **Create Shortcut to Desktop** 或 **Add to Start Menu**。

![](img_073.webp)

在 Horizon Client 中，每个桌面/应用程序图标都有一个星形图标可供单击，也可以右键单击图标并选择 **Mark as Favorite**。收藏夹存储在 Horizon Connection Server 上的 LDAP 数据库中。

![](img_074.webp)

1. 在 Horizon Client 右上角，可以切换到 **Favorite** 视图，这样只会显示选定为收藏夹的图标。

   ![](img_075.webp)

2. 或者取消选择 **Favorite** 按钮，切换回 **All View**。

   ![](img_076.webp)

<a id="supportinfo"></a>
### 支持信息

1. 在 Horizon Client 2106 及更高版本中，菜单中有 **About VMware Horizon Client**。

   ![](img_077.webp)

2. 用户可以单击此处查看客户端名称、客户端操作系统、Horizon Client 版本、Horizon Connection Server 名称以及已授权的桌面。

   ![](img_078.webp)

<a id="certvalidation"></a>

### 证书验证

连接到 Horizon Connection Server 时，如果证书不受信任或无效，系统会提示用户接受证书。对于任何可以通过组策略控制的客户端计算机，都可以禁用此提示。

![](img_079.webp)

1. 如果尚未复制，请将 [Horizon .admx 文件](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)复制到 **PolicyDefinitions**。
2. 创建链接到包含 Horizon Client 计算机的 OU 的 GPO。这些是最终用户的 PC，而不是虚拟桌面。
3. 编辑该 GPO。
4. 转到 **Computer Configuration** | Policies | Administrative Templates | **Omnissa Horizon Client Configuration | Scripting Definitions**。
5. 在右侧，双击 **Server URL**。

   ![](img_080.webp)

6. 将 URL 设置为 Horizon View URL，然后单击 **OK**。

   ![](img_081.webp)

7. 在左侧单击 **Security Settings**。在右侧打开 **Certificate verification mode** 设置。

   ![](img_082.webp)

8. 启用该设置并做出选择。**No Security** 将禁用证书提示。然后单击 **OK**。

   ![](img_083.webp)

Horizon 2306 (8.10) 及更高版本与 Horizon Client 2306 (8.10) 及更高版本配合使用，可在客户端强制实施证书检查。

1. 转到 **Settings** > **Global Settings** > **Client Desired Configuration**，然后单击 **Edit**。

   ![](img_084.webp)

2. 做出选择，然后单击 **OK**。

   ![](img_085.webp)

## 设备重定向

<a id="clientdrives"></a>

### 客户端驱动器重定向

1. 连接到启用了客户端驱动器重定向的 Horizon Agent 时，系统会提示你允许文件重定向。

   ![](img_086.webp)

2. 默认情况下，仅重定向用户的本地配置文件。

   ![](img_087.webp)

3. 可以打开 **Settings**，或单击 **Options** 菜单并单击 **Share Folders**，来重定向更多文件夹或驱动器。

   ![](img_088.webp)

4. 在 **Drive & Folder Sharing** 选项卡（或 **Sharing** 选项卡）的 **Global Sharing** 子选项卡中，添加驱动器或文件夹。

   ![](img_089.webp)

  - Horizon Client 2206 及更高版本与 Horizon Agent 2206 及更高版本配合使用，提供 **Exclusive Sharing** 选项卡，允许将客户端驱动器独占共享给远程桌面，以获得更快的文件传输性能。**Storage Drive Redirection** 功能在 Horizon Agent 2206 及更高版本上默认安装。

    ![](img_090.webp)

5. 添加的文件夹或驱动器现在在 Horizon 桌面的资源管理器中可见。

   ![](img_091.webp)

6. 客户端驱动器重定向在已发布的应用程序中同样有效。

   ![](img_092.webp)

7. Horizon Agent 7.7 及更高版本与 Horizon Client 4.10 及更高版本配合使用，可以将文件从本地计算机拖放到远程计算机。此操作仅支持拖放，不支持复制/粘贴。如果将文件拖放到远程应用程序上，该应用程序会打开该文件。

   ![](img_093.webp)

  1. 可以在应用于 Horizon Agent 的 GPO 中禁用和/或控制此功能。确保已安装 Horizon 7.7 或更高版本的 GPO 模板。在 GPO 的 Computer 部分，转到 Administrative Templates > **Omnissa Horizon Agent Configuration** > **Drag and Drop**，然后编辑 **Configure drag and drop direction** 设置。

     ![](img_094.webp)

8. 客户端驱动器重定向提示配置存储在 **%appdata%\VMware\VMware Horizon View Client\prefs.txt** 中。可以编辑此文件来禁用提示。

   ![](img_095.webp)

   ![](img_096.webp)

9. Horizon 有一些用于客户端驱动器重定向的 GPO 设置，可让你控制远程会话中客户端驱动器的盘符。如果尚未安装，请安装 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)。编辑应用于 Horizon Agent 的 GPO。然后在 **Omnissa Horizon Agent Configuration** > **Horizon Client Drive Redirection** 下找到相关设置。

   ![](img_097.webp)

<a id="serialports"></a>

### 串行端口重定向

1. 如果连接到启用了串行端口重定向的 Horizon Agent，系统托盘中会出现一个新图标。

   ![](img_098.webp)

2. 右键单击该图标，将远程 COM 端口映射到本地 COM 端口。

   ![](img_099.webp)

<a id="scanners"></a>

### 扫描仪重定向

摘自 VMware Blogs [Scanner Redirection in Horizon with View](https://blogs.vmware.com/euc/2015/01/vmware-horizon-view-virtual-desktop-scanner-redirection.html?utm_source=dlvr.it&utm_medium=twitter)：我们在 Horizon with View 中增加了扫描仪重定向功能，可用于 VDI 桌面以及 Remote Desktop Session Host (RDSH) 应用程序和桌面。View 中新的扫描仪重定向功能的工作原理是：在客户端通过扫描设备捕获整个图像，压缩图像，并将该压缩图像发送到数据中心的客户机，在那里由“虚拟扫描仪设备”将图像提供给请求图像捕获的应用程序。扫描仪重定向功能同时支持 TWAIN 和 WIA 扫描模式，并允许从扫描仪和其他成像设备（如网络摄像头）捕获图像。

扫描仪重定向功能需要 Horizon Agent 6.0.2 或更高版本，以及 Windows 版 Horizon Client 3.2 或更高版本。

安装 Horizon Agent 组件时，如果要使用扫描仪重定向功能，请务必选择该功能；该功能默认禁用。如果要将该功能安装到基于服务器的操作系统（Windows Server 2008 R2 或 Windows Server 2012 R2）上，用于 VDI 桌面或 RDSH 桌面或应用程序，请务必先在服务器操作系统上安装 Desktop Experience 功能（Microsoft 操作系统功能）。（这是在基于服务器的操作系统中安装扫描仪的先决条件。）

用户从兼容的 Windows 版 Horizon Client 连接到新的 Horizon Agent 后，会出现一个新的工具栏应用程序图标。用户单击该图标可显示可用于扫描的兼容图像采集设备。

![](img_100.webp)

不过，默认的操作模式是“无需手动干预即可正常工作”，无缝托管的应用程序应该能够获取图像而无需手动干预。如果客户端计算机连接了多个成像设备，而用户想要选择特定的扫描仪，或者用户想要调整扫描分辨率等，则可能需要调整首选项。

扫描仪重定向首选项可通过单击工具栏图标中的 Preferences 访问，允许进一步配置扫描过程，例如调整应用于扫描的默认压缩。这可以大大减少传输图像所需的带宽（压缩在客户端应用，然后再将图像传输到客户机），但当然，图像压缩得越多，图像质量就越低。此外，在 Scanner Redirection Preferences 中，还可以使用一些选项来调整默认图像采集设备（例如自动模式、上次使用的设备或指定设备）。

![](img_101.webp)

这些首选项也可以通过客户机操作系统中的组策略选项进行调整。新的 GPO 文件（在 Horizon GPO Bundle 中提供）允许进行此配置。有关更多信息，请参阅 [Setting Up Desktop and Application Pools in View](https://www.vmware.com/support/pubs/view_pubs.html) 中的 *Configuring Scanner Redirection*。

<a id="scannercaveats"></a>

#### 扫描仪重定向注意事项

摘自 VMware Communities：

- 扫描仪重定向不会在虚拟桌面上创建与实际扫描仪名称匹配的设备。它会在设备管理器中创建一个名为 VMWare Virtual WIA Scanner 的通用扫描仪（我猜 TWAIN 扫描仪则是 VMWare Virtual TWAIN Scanner）。对我们来说这很糟糕，因为我们客户使用的图像捕获软件（Jack Henry 的 Vertex）有一个预先填充的扫描仪列表可供选择。因此，如果我们插入 Canon-CR50 并在应用程序中选择 Canon CR50/80，它不会识别出该扫描仪已连接到虚拟桌面。
  1. 扫描仪首选项对话框中有个复选框选项，标题为“Use vendor defined names for TWAIN scanners”。这应该能解决你提到的问题，我们添加它正是为了涵盖你提到的这个棘手用例。
  2. 这仅适用于 TWAIN 扫描，WIA 不能使用供应商名称。
- 必须在瘦客户端上安装 TWAIN 或 WIA 驱动程序。如果找不到 TWAIN 或 WIA 驱动程序，那就没办法了。对于柜员支票图像扫描仪，我们发现 TellerScan TS-230、TS-240 或 Canon CR-55 都没有 TWAIN 或 WIA 驱动程序。我们找到了 Canon CR-50 的 TWAIN 驱动程序（竟然来自 Canon Europe 网站），但上述问题 #1 意味着我们还是没办法。

<a id="clientprinters"></a>

### 客户端打印机

Horizon 7.7 及更高版本与 Horizon Client 4.10 及更高版本配合使用，提供新的 **VMware Integrated Printing**（又名 VMware Advanced Printing）功能，它取代了较旧的 ThinPrint 技术。Horizon Agent 2006 及更高版本中不再提供 ThinPrint。

从应用程序打印时，如果高亮显示打印机并单击 **Preferences**，Layout 选项卡上的 VMware Horizon 图标会表明该打印机正在使用 VMware Integrated Printing。

![](img_102.webp)

如果以管理员身份打开客户端打印机的 **Properties**，在 **Advanced** 选项卡上会看到 **VMware Universal EMF Driver**。

![](img_103.webp)

如果使用的是较旧的 ThinPrint：

- 在虚拟桌面中，如果转到 **Devices and Printers**，看起来会有些奇怪。要查看所有客户端打印机，请右键单击 TP 打印机并使用可展开的菜单。

  ![](img_104.webp)

- 但从应用程序打印时，所有打印机都会正常显示。

  ![](img_105.webp)

<a id="fta"></a>

### 文件类型关联

某些已发布的应用程序可能关联了文件类型。双击具有已配置扩展名的文件时，系统可能会提示你使用远程应用程序打开该文件。

![](img_106.webp)

在 Horizon Client 中，如果右键单击图标并单击 **Settings**：

![](img_107.webp)

![](img_108.webp)

- 在 **Applications** 页面（或 **Sharing** 页面）中，可以禁用此功能。

  ![](img_109.webp)

  ![](img_110.webp)

也可以在客户端注册表中的 **HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node\VMware, Inc.\VMware VDM\Client** 位置进行配置，方法是创建一个名为 **AllowFileRedirection** 的字符串值并将其设置为 false。有关更多信息，请参阅 VMware Communities。

![](img_111.webp)

<a id="sessioncollaboration"></a>

## 会话协作

Horizon 7.4 及更高版本在 Pool Settings 和 RDS Farm Settings 中提供 **Allow Session Collaboration** 复选框。

![](img_112.webp)

![](img_113.webp)

此设置会在远程桌面的系统托盘中启用 **VMware Horizon Collaboration** 图标，可让你邀请用户进行协作。

![](img_114.webp)

![](img_115.webp)

邀请是一个 URL，可以在已安装 Horizon Client 4.7 或更高版本的协作者计算机上运行（或单击）。

![](img_116.webp)

要将控制权交给协作者，请双击绿色图标打开 Session Collaboration 窗口，或打开系统托盘中的图标。

![](img_117.webp)

![](img_118.webp)

<a id="performancetracker"></a>

## Performance Tracker

Horizon Agent 7.5 及更高版本有一个名为 Performance Tracker 的可选组件。

在[安装 Horizon Agent](https://www.carlstalhood.com/vmware-horizon-8-master-virtual-desktop/#agent) 时，最后一个选项是 **Horizon Performance Tracker**。该选项默认未勾选。

![](img_119.webp)

在 RDS 场中安装后，可以将 Performance Tracker 作为 Application Pool 发布

![](img_120.webp)

或者连接到桌面，并从桌面图标启动它。

![](img_121.webp)

它可以以图形或表格形式显示协议性能信息。概览 UI 还会显示 Horizon Agent 计算机的名称。

![](img_122.webp)

还有一个 Floating Bar 选项。

![](img_123.webp)

![](img_124.webp)

可以将 Performance Tracker 配置为自动启动：

1. 如果尚未安装，请安装 [Horizon GPO 模板](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)。
2. 编辑应用于 Horizon Agent 的 GPO。这些是 Computer 设置。

   ![](img_125.webp)

3. 转到 **Computer Configuration** | Policies | Administrative Templates | **VMware Horizon Performance Tracker**。
4. 在右侧，会看到两个用于自动启动 Performance Tracker 的选项。

   ![](img_126.webp)

5. 这两个设置都允许 **Show** 或 **Hide** **overview UI**。

   ![](img_127.webp)

6. 如果选择 Hide，用户可以从系统托盘图标打开 Tracker。

   ![](img_128.webp)

<a id="htmlblast"></a>

## HTML Blast

在 Horizon Connection Server 网页中，可以单击 **VMware Horizon View HTML Access** 链接，在浏览器中启动桌面或应用程序。虽然支持 Internet Explorer 9，但剪贴板和音频等某些功能仅在 Internet Explorer 10 及更高版本、Chrome 和 Firefox 中可用。

![](img_129.webp)

![](img_130.webp)

在 Horizon 6.2 及更高版本中，可以通过 HTML Blast 启动应用程序以及桌面。

![](img_131.webp)

如果单击星形图标，可以将该图标标记为收藏。收藏存储在 Horizon Connection Server 上的 LDAP 数据库中。

![](img_132.webp)

应用程序和桌面在浏览器窗口内启动。可以单击左侧的竖线切换到其他应用程序或桌面。

![](img_133.webp)

可以打开 Copy & Paste 面板，在本地计算机和远程计算机之间进行复制。

![](img_134.webp)

<a id="thinclients"></a>

## 瘦客户端

[Omnissa EUC Technology Partner Hub](https://techzone.omnissa.com/euc-technology-partner-hub) – 瘦客户端设备和型号信息。它显示了瘦客户端型号以及该型号支持的 Horizon 版本。

![](img_135.webp)

<a id="repurposed"></a>

## 再利用 PC

摘自 Chris Halstead [VMware Horizon View AutoConnection Utility](https://chrisdhalstead.net/2014/09/14/vmware-horizon-view-autoconnection-utility/)：我决定用 .NET 编写一个应用程序，它本质上是 View Client 的包装程序。它根据用户在 GUI 中的配置创建命令行变量，并自动连接到指定的桌面或应用程序池。所有用户配置的信息都存储在当前用户配置单元下的注册表中。

通过在启动文件夹中放置该程序，用户每次登录时，应用程序都会静默地自动连接到桌面或应用程序池。

![](img_136.webp)

测试连接后，就可以启用 AutoConnection 了。勾选“Enable AutoConnection”框即可启用 AutoConnection。一个常见的用例是将 .exe 放在 Windows 启动文件夹中，这样用户每次登录时都会自动连接到虚拟桌面。

![](img_137.webp)

这将以隐藏 GUI 的方式运行应用程序，并自动连接到指定的池。应用程序会最小化到系统托盘，并显示一个气泡来指示连接过程正在进行。

![](img_138.webp)

<a id="clientgpo"></a>

## Horizon Client 组策略 – 安全设置

Horizon GPO Bundle 包含 Horizon Client 的策略模板。请参阅 [https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates) 安装 ADMX 文件。

以下是 VMware 推荐的一些安全 GPO 设置（[VMware Horizon with View Security Hardening Overview](https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/techpaper/vmware-horizon-view-security-hardening-overview-white-paper.pdf)）：

| GPO 设置 |
| --- |
| Computer Config \| Policies \| Administrative Templates \| Omnissa Horizon Client Configuration \| Scripting definitions **Disable 3^rd-party Terminal Server plugins** = enabled |
| Computer Config \| Policies \| Administrative Templates \| Omnissa Horizon Client Configuration \| Security Settings **Allow command line credentials** = disabled **Certificate verification mode** = enabled, Full Security **Default value of the ‘Log in as current user’ checkbox** = disabled **Display option to Log in as current user** = disabled **Servers Trusted for Delegation**= enabled |
