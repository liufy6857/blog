---
title: "安装和配置 App Volumes 4.X Manager"
date: 2021-04-10T00:00:00Z
lastmod: 2021-04-10T00:00:00Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "App Volumes"]
---

在本演练中，我将安装 App Volumes 4 build 2103。我将使用 Windows Server 2019 和 SQL Server 2019。

## 安装 App Volumes Manager 4.X

1. 在 App Volumes Manager 服务器上挂载从 VMware 下载的 .ISO 镜像

![图片](img_001.webp)

1. 打开名为“Installation”的文件夹

![图片](img_002.webp)

1. 运行“Setup.msi”

![图片](img_003.webp)

1. 在欢迎界面点击下一步并接受许可协议。

![图片](img_004.webp)

![图片](img_005.webp)

1. 选择“Install App Volume Manager”并点击安装。

> 注意：App Volumes Tools 是在 2103 版本中引入的。在用于命令行捕获的 Windows 10 计算机上安装时，管理员可以选择“App Volumes Tools”。新的 appcapture.exe 命令可用于在不使用 App Volumes Manager 控制台的情况下对应用程序进行打包。

![图片](img_006.webp)

1. 在 App Volumes Manager 安装向导欢迎界面点击下一步

![图片](img_007.webp)

1. 选择“Connect to an existing SQL Server Database”（您可以安装 SQL Server Express，在本次演示中我们将使用现有的 SQL Server）。

![图片](img_008.webp)

1. 在 Database Server 页面配置以下内容：

- 本地/远程数据库服务器（Local/Remote Database Server）
- 连接方式：使用 Windows 集成身份验证/服务器身份验证（Connect using Windows Integrated Authentication/Server Authentication）
- 数据库名称（Name of database）

![图片](img_009.webp)

1. 选择网络端口和安全选项（建议保留默认设置）。

![图片](img_010.webp)

1. 配置安装路径并点击下一步

![图片](img_011.webp)

1. 点击安装以开始安装过程

![图片](img_012.webp)

1. 安装完成后，验证 App Volume Manager 服务是否正在运行。

![图片](img_013.webp)

![图片](img_014.webp)

1. App Volume Manager 已成功安装。

## 配置 App Volume Manager

### 在 App Volumes Manager 中配置 CA 证书

> 如果您的环境中没有证书颁发机构（CA），可以跳过此步骤。但是，如果您希望安全连接到 Active Directory，则必须配置根域 CA 证书。

> 在本演示中，我将使用 Windows 证书颁发机构 (CA)

1. 打开 Web 浏览器
2. 访问 https:///certsrv，如果提示输入凭据，请登录。
3. 单击“下载 CA 证书、证书链或 CRL (Download a CA certificate, certificate chain, or CRL)”

![图片](img_015.webp)

1. 选择 CA 证书，编码方法应为“Base 64”。
2. 单击“下载 CA 证书 (Download CA certificate)”

![图片](img_016.webp)

1. 使用文件资源管理器浏览到保存 .cer 文件的目录
2. 将文件名和文件扩展名从 certnew.cer 重命名为 adCA.pem（注意区分大小写！）

> 注意：如果要从其他编码方法转换 CA 证书，可能需要使用 openssl。

![图片](img_017.webp)

1. 在每台 App Volumes Manager 服务器上，将 adCA.pem 文件复制到 App Volumes Manager 安装目录下的 /config 目录中。

![图片](img_018.webp)

1. 复制 adCA.pem 后，重启 App Volumes Manager 服务。

![图片](img_019.webp)

> 注意：您必须在环境中的所有 App Volume Manager 服务器上重复此过程。

### 配置自定义 vCenter Server 角色

1. 创建一个新的 vCenter Server 角色
2. 为新角色分配以下权限

![图片](img_020.webp)

1. 将新角色分配给用户或组

![图片](img_021.webp)

有关自定义 vCenter Server 角色的更多信息，请参阅此 [VMware 文档](https://docs.vmware.com/en/VMware-App-Volumes/2103/app-volumes-admin-guide/GUID-8C79E140-A8DA-4A1F-B09D-DE9A332114E2.html)。

### 配置 App Volume 初始设置 (Start Config)

1. 打开 Web 浏览器并转到 App Volume Manager 服务器的 https://FQDN。系统将显示初始配置页面。点击“开始 (Get Started)”以开始配置。

![图片](img_022.webp)

1. 在“许可证 (License)”选项卡中点击“编辑 (edit)”并浏览到您的 App Volume 许可证文件。上传许可证文件后，点击“下一步 (next)”继续。

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

1. 在“AD 域 (AD Domains)”选项卡中注册您的 Active Directory 域。配置以下内容：

- Active Directory 域名 (Active Directory Domain Name)
  - 您域的 FQDN。（例如 Contoso.com）
- 域控制器主机 (Domain Controller Hosts)
  - 环境中域控制器的 FQDN 或 IP 地址。
- LDAP 根基准 (LDAP Base)
  - 配置 LDAP 根基准。您可以限制 App Volume Manager 在 Active Directory 中的搜索范围。如果您希望 App Volume Manager 查询整个 Active Directory 环境，可以将此设置留空。
- 用户名/密码 (Username/Password)
  - 能够查询 Active Directory 的账户
- 安全性 (Security)
  - 安全 LDAPS (Secure LDAPS)
  - 基于 TLS 的安全连接 (Secure over TLS)
  - LDAPS（不安全）(LDAPS (Insecure))
- 禁用证书验证（不安全）(Disable certificate validation (Insecure))
  - 如果您不希望 App Volume Manager 针对 LDAPS 验证证书，可以启用此选项。
- 端口 (Port)
  - 389 或 636

> 注意：如果未配置 adCA.pem，则在使用 LDAPS 时需要启用“禁用证书验证 (Disable certificate validation)”。

1. 完成 Active Directory 域的配置后，点击“注册 (register)”。

![图片](img_026.webp)

![图片](img_027.webp)

1. 在“管理员角色 (Admin Roles)”选项卡中配置管理员角色。我将添加一个安全组。该安全组中的任何用户账户都将被授予 App Volume Manager 中的管理员角色。准备好继续时，点击“分配 (assign)”。

![图片](img_028.webp)

![图片](img_029.webp)

1. 在 Machine Managers（计算机管理器）选项卡上，我们将注册一台 vCenter Server。配置以下内容：

- Type（类型）
  - 选择“vCenter Server”
- Hostname（主机名）
  - vCenter Server 的主机名。
- Username/Password（用户名/密码）
  - vCenter 将使用此账户在 vCenter 内注册并执行任务。在页面底部，您会看到“Required vCenter Permissions”（所需的 vCenter 权限）。展开此部分，以便在您的 vCenter 环境中创建角色。对于此演示，我已在 vCenter 中创建了该角色和 vsphere.local 用户账户。（您也可以使用域账户）。
- VMware Cloud
  - vCenter 位于 AWS 中
- Mount ESXi（挂载 ESXi）
  - 建议启用此项。不过，这需要提供所有 ESXi 主机的用户名/密码。
- Mount Local（本地挂载）
  - 如果虚拟机的 Datastore（数据存储）具有卷的本地副本，并且您希望挂载这些本地副本，请选择此选项。
- Mount Queue（挂载队列）
  - 选择此选项可将向虚拟机主机发送的请求放入队列。这会减少与 vCenter Server 和 ESXi 的活动连接数，从而提高性能并减轻 vCenter Server 的负载。
- Mount Async（异步挂载）
  - 在后台等待挂载请求完成。这可以提高 App Volumes Manager 服务器的吞吐量。需要选中“Mount Queue”选项。
- Mount Throttle（挂载节流）
  - 限制正在处于处理状态的挂载请求数量。这可以降低 vCenter Server 或 ESXi 服务器的负载。需要选中“Mount Queue”选项。

![图片](img_030.webp)

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

1. 在 Storage（存储）选项卡上，我们将配置 AppStacks 和 Writable Volumes（可写卷）的位置。配置存储位置后，单击“Next”（下一步）继续。

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

1. 将预打包的卷上传到已配置的存储位置。选择以下内容：

- AppStacks
  - 选择 AppStacks 的存储位置
  - 选择“apps_templates/template_workstation.vmdk”
  - 单击“Upload”（上传）

![图片](img_037.webp)

1. 在设置页面上检查各项设置，然后单击“Save”（保存）完成 App Volumes Manager 的初始配置。

![图片](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

> 注意：在设置页面底部，您将看到“Advanced Settings”（高级设置）。展开此部分将显示以下设置：
>
> - Disable Agent Session Cookie（禁用 Agent 会话 Cookie）
>   - 切换滑块以启用或禁用 Agent Session Cookie。App Volumes 使用会话 Cookie 来优化 App Volumes Manager 与 App Volumes Agent 之间的通信。如果您遇到 Agent 会话问题，可以使用此设置来禁用会话 Cookie。
> - Disable Volume Cache（禁用卷缓存）
>   - 切换滑块以启用或禁用卷缓存。App Volumes 会缓存 AppStack 或应用程序对象以提高性能。但是，如果遇到内存使用量增加的情况，请考虑禁用卷缓存。
> - Disable Token AD query（禁用令牌 AD 查询）
>   - 切换滑块以启用或禁用令牌 AD 查询。App Volumes 使用缓存的对象 SID 查询 Active Directory 组成员资格。以前版本的 App Volumes 会直接以递归方式针对 Active Directory 域执行组成员资格查询。禁用令牌 AD 查询可还原为之前的实现方式。
> - Enable Volumes (2.x)（启用卷 (2.x)）
>   - 切换滑块以启用或禁用“VOLUMES (2.X)”选项卡。“VOLUMES (2.X)”选项卡用于结合 App Volumes Agent 2.x 来处理 AppStacks 和 Writable Volumes。对于升级后的部署，在完全迁移 AppStacks 和 Writable Volumes 之后，可以禁用此设置。

有关详细信息，请访问此 [VMware 文档](https://docs.vmware.com/en/VMware-App-Volumes/4/com.vmware.appvolumes.admin.doc/GUID-4979E93C-A7BA-49D1-B3F4-E388C3A89BF8.html)。
