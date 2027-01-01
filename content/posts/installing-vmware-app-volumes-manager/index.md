---
title: "安装 VMware App Volumes Manager"
date: 2021-03-17T19:55:38Z
lastmod: 2021-03-17T19:55:38Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "App Volumes"]
---

## 证书要求

每台 App Volumes Manager 服务器都需要一个计算机证书。如果前面部署了负载均衡器，请将负载均衡的完全限定域名（FQDN）添加到证书的公用名（Common Name，CN）属性中，并将每台服务器的完全限定域名添加到使用者备用名称（Subject Alternative Name，SAN）属性中。

## Microsoft SQL Server 数据库要求

确保 Microsoft SQL Server 使用传输层安全性协议（TLS）证书进行安全保护。请参阅此页面：[使用传输层安全性协议 (TLS) 证书保护 Microsoft SQL Server 的安全。](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/securing-microsoft-sql-server/)

确保为 App Volumes Manager 指定了专用数据库。请参阅此页面：[创建 App Volumes Manager 数据库](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/creating-an-app-volumes-database/)。

确保将每台 App Volumes Manager 服务器的计算机帐户添加到 Microsoft SQL Server 中，并为 App Volumes 数据库分配 <strong>db_owner</strong> 角色。请参阅此页面：[将 Active Directory 计算机帐户添加到 Microsoft SQL Server](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/adding-active-directory-computer-accounts-to-microsoft-sql-server/)。

## 安装 App Volumes Manager

从 [downloads.vmware.com](https://my.vmware.com/web/vmware/downloads/info/slug/desktop_end_user_computing/vmware_app_volumes/4_x) 下载 VMware App Volumes 介质。

装载 App Volumes 介质。右键单击下载的文件，然后单击 <strong>装载 (Mount)</strong>。

![图片](img_001.webp)

此时将打开 App Volumes 软件介质位置。

![图片](img_002.webp)

双击 <strong>Installation</strong> 文件夹。

以管理员用户身份右键单击 <strong>setup.msi</strong> 并选择 <strong>安装 (Install)</strong>。

<strong>注意</strong>：如果您未以管理员用户身份登录，请打开提升权限的命令提示符或 PowerShell 窗口。

![图片](img_003.webp)

此时将打开 App Volumes 安装程序设置向导。

![图片](img_004.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

查看最终用户许可协议。

勾选 <strong>我接受许可协议中的条款 (I accept the terms in the License Agreement)</strong> 复选框。

![图片](img_005.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

选中 <strong>安装 App Volumes Manager (Install App Volumes Manager)</strong> 单选按钮。

![图片](img_006.webp)

单击 <strong>安装 (Install)</strong> 按钮。

响应可能出现的“用户账户控制”（User Account Control）窗口。

此时将打开“App Volumes Manager 安装”（App Volumes Manager Setup）窗口。

![图片](img_007.webp)

点击 <strong>Next</strong> 按钮。

选择 <strong>Connect to an existing SQL Server Database</strong> 单选按钮。

![图片](img_008.webp)

点击 <strong>Next</strong> 按钮。

在 <strong>Choose local or remote database server to use:</strong> 文本框中输入 Microsoft SQL Server 或可用性组侦听器（Availability Group Listener）的完全限定域名（FQDN）。

![图片](img_009.webp)

确保已选中 <strong>Windows Integrated Authentication</strong> 单选按钮。

![图片](img_010.webp)

点击 <strong>Browse…</strong> 按钮。

![图片](img_011.webp)

选择目标数据库。

![图片](img_012.webp)

点击 <strong>OK</strong> 按钮。

<strong>Name of database catalog to use or create:</strong> 文本框中将自动填入所选的数据库。

<strong>警告</strong>：除非您打算彻底从头开始，否则<em>切勿勾选</em> <strong>Overwrite existing database (if any)</strong> 复选框。勾选此项将覆盖当前数据库，并导致现有数据永久丢失。如果要安装额外的 App Volumes Manager，也请保持此复选框处于未勾选状态。言尽于此，请务必谨慎……

确保勾选了 <strong>Enable SQL Server certificate validation</strong> 复选框。

![图片](img_013.webp)

点击 <strong>Next</strong> 按钮。

确认 <strong>HTTPS Port:</strong> 设置为 443。

确认<strong>未勾选</strong> <strong>Allow connections over HTTP (insecure)</strong> 复选框。

![图片](img_014.webp)

点击 <strong>Next</strong> 按钮。

更改 <strong>Location:</strong> 或保留默认设置。

![图片](img_015.webp)

点击 <strong>Next</strong> 按钮。

![图片](img_016.webp)

点击 <strong>Install</strong> 按钮。

​可选：勾选复选框以<strong>显示 Windows Installer 日志 (Show the Windows Installer log)</strong>。

![图片](img_017.webp)

点击 <strong>完成 (Finish)</strong> 按钮。

## 安装错误与故障排除

![图片](img_018.webp)

如果发生安装错误，且在向导中使用了默认路径，请查看位于 <strong>C:\Program Files (x86)\CloudVolumes\Manager\log</strong> 的安装日志。

一个常见原因是 Microsoft SQL Server 的私钥不可用，或者未为服务帐户设置权限。有关保护 Microsoft SQL Server 的帮助，请参阅以下页面：[使用传输层安全性 (TLS) 证书保护 Microsoft SQL Server (Securing Microsoft SQL Server with Transport Layer Security (TLS) Certificates)](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/securing-microsoft-sql-server/)

## 参考资料

​<strong>VMware App Volumes 文档</strong>
https://docs.vmware.com/en/VMware-App-Volumes/index.html
