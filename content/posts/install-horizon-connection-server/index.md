---
title: "安装 Horizon Connection Server"
date: 2022-11-14T18:46:45Z
lastmod: 2022-11-14T18:46:45Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

在此步骤中，您需要满足一些先决条件才能安装 Connection Server。如果您已经拥有 Active Directory 或 SQL Server，则可以跳过安装新的服务器。虽然消除单点故障是一项设计原则，但由于这是实验环境，且我们缺乏搭建完整高可用 Horizon 环境所需的资源，因此目前暂不考虑这一点。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [<strong>安装 Horizon Connection Server</strong>](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## 要求

- 至少一台 VMware ESXi 主机和一个 VMware vCenter Server 实例
- Active Directory、DNS 和 DHCP
- SQL Server：用作 Horizon 服务器的事件数据库
- Horizon Connection Server

对于上述基础架构，您至少需要三台虚拟机和一个 VMware 环境。我假设您已经拥有一个 vCenter Server 和一个 ESXi 主机集群（集群中至少有一台 ESXi 主机），因此这三台虚拟机分别负责以下任务：

- 一台虚拟机同时用作 Active Directory、DNS 和 DHCP（如果您已拥有，可跳过）
- 一台虚拟机用于 SQL Server（如果您已拥有，可跳过）
- 一台虚拟机用于 Horizon Connection Server

请使用以下规格创建这些虚拟机，然后执行以下任务以使虚拟机就绪并承担相应角色

1. 硬件规格：
  - <strong>客户机操作系统 (Guest OS)</strong> – Microsoft Windows Server 2019
  - <strong>CPU</strong> – 4
  - <strong>内存 (Memory)</strong> – 4 GB
  - <strong>新硬盘 (New Hard Disk)</strong> – 40 GB
  - <strong>新 SCSI 控制器 (New SCSI Controller)</strong> – LSI Logic SAS
  - <strong>网络适配器类型 (Network Adapter Type)</strong> – VMXNET3
2. 安装 Windows Server 2019
3. 安装 VMware Tools 部分
4. 安装 .NET Framework 3.5 部分
5. 更新 Windows 部分
6. 配置 IP 设置
7. 加入域

## 安装

1- 从 [下载 VMware Horizon](https://customerconnect.vmware.com/de/downloads/info/slug/desktop_end_user_computing/vmware_horizon/2209) 页面下载安装程序，并将其复制到充当 Horizon Connection Server 的服务器上。

2- 使用具有管理权限的帐户登录 Horizon Connection Server，并运行安装程序以启动安装向导。

3- 按照提示进入 <strong>Installation Options</strong>（安装选项）页面，保留默认值并单击 <strong>Next</strong>（下一步）。

> 只有在首次安装 <strong>Horizon Standard Server</strong> 之后，您才能选择其他类型的连接服务器。默认情况下，已启用 <strong>HTML access</strong>，该功能允许用户通过浏览器访问虚拟桌面和应用程序，而无需安装客户端应用程序。

![图片](img_001.webp)

4- 此时系统会提示您输入用于数据恢复的密码，输入复杂密码并单击 <strong>Next</strong>（下一步）。

> 从备份恢复 Horizon LDAP 配置时需要此密码。

5- 接受自动配置 Windows 防火墙的默认设置，然后单击 <strong>Next</strong>（下一步）。

6- 指定负责管理 Horizon 的域组或域用户，然后单击 <strong>Next</strong>（下一步）。

![图片](img_002.webp)

7- 接受默认设置，然后单击 <strong>Next</strong>（下一步）。

8- 保留默认设置，然后单击 <strong>Install</strong>（安装）。

> <strong>常规 (General)</strong>表示您是在本地 (on-premise) 安装 Connection Server，

9- 安装完成后，打开浏览器并输入以下 URL：

https://Connection 服务器 FQDN/admin/

此时会显示安全警告，这是因为使用了默认的自签名安全证书；接受该警告并继续。

![图片](img_003.webp)

> Horizon 服务器随附了一个可用于测试的自签名证书。对于生产环境，应将该自签名证书替换为由证书颁发机构签名的合规证书。

9- 使用之前在安装步骤 6 中指定的用户帐户登录 Horizon Web Console。

![图片](img_004.webp)

登录后，您会注意到控制面板 (Dashboard) 中提示了一些需要配置的问题，以便 Horizon 连接能够正常工作。在下一篇文章中，我们将详细介绍初始配置过程。

如果您觉得这篇文章有价值，欢迎分享。如有任何疑问，请随时通过 LinkedIn、电子邮件或在此处评论与我联系。
