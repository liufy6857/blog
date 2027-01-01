---
title: "安装和配置 Horizon 8 Connection Server"
date: 2021-04-07T00:00:00Z
lastmod: 2021-04-07T00:00:00Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

## 概述

我将详细介绍如何安装和配置 Horizon 8 Connection Server。内容包括安装 Connection Server、为 Horizon View 授予许可、配置事件数据库以及替换自签名证书。

演示环境运行的是 Horizon 8 2103、Windows Server 2019 和 SQL Server 2019。

我们开始吧！

## 系统要求

点击[此处](https://docs.vmware.com/en/VMware-Horizon/2103/horizon-installation/GUID-858D1E0E-C566-4813-9D53-975AF4432195.html)查看系统要求与选型规格。

## 安装 Connection Server

1. 在您的 Connection Server 上以管理员身份运行 “VMware-Horizon-Connection-Server-x86_64-X.X.X.exe”。

![图片](img_001.webp)

1. 在欢迎界面点击下一步（Next）并接受许可协议。

![图片](img_002.webp)

![图片](img_003.webp)

3. 指定安装路径

![图片](img_004.webp)

1. 在安装选项界面选择 Horizon 7 Standard Server 以及您的 IP 协议。

> 注意：如果您计划使用 HTML 访问功能，请勾选“Install HTML Access”（安装 HTML 访问）。否则，请取消勾选以禁用此功能。

![图片](img_005.webp)

1. 在数据恢复（Data Recovery）界面创建一个密码。从备份恢复时需要此密码。请务必牢记该密码！

![图片](img_006.webp)

1. 在防火墙配置界面选择“Configure Windows Firewall automatically”（自动配置 Windows 防火墙）。

![图片](img_007.webp)

1. 在初始 Horizon 7 管理员（Initial Horizon 7 Administrators）页面，选择“Authorize the local Administrators group”（授权本地管理员组）或“Authorize a specific domain user or domain group”（授权特定域用户或域组）。这将配置管理控制台的管理员权限。

![图片](img_008.webp)

1. 在客户体验改善计划界面，您可以选择是否加入 VMware 的 CEIP 计划。

![图片](img_009.webp)

1. 在“Operational Data Collection”（运行数据收集）界面点击下一步（Next）。

![图片](img_010.webp)

1. 在点击安装之前，请确认您要在其上安装 Horizon 的平台。如果是在本地（on-premise）安装 Horizon，请选择“General”。否则请点击下拉菜单选择您的平台。

![图片](img_011.webp)

1. 安装完成后点击“Finish”（完成）。

![图片](img_012.webp)

1. 安装完成后，在 Connection Server 上验证各项服务。

- VMware Horizon View Blast Secure Gateway
- VMware Horizon View Connection Server
- VMware Horizon View Framework Component
- VMware Horizon View Message Bus Component
- VMware Horizon View PCoIP Secure Gateway
- VMware Horizon View Script Host（启动类型默认应为禁用）
- VMware Horizon View Security Gateway Component
- VMware Horizon View Web Component
- VMwareVDMDS

![图片](img_013.webp)

1. 验证 Web 界面是否可访问（HTTPS://连接服务器的 FQDN）

![图片](img_014.webp)

## 许可 Horizon View

1. 打开 Web 浏览器并连接到连接服务器的管理界面（HTTPS://连接服务器的 FQDN/admin）并登录。

![图片](img_015.webp)

1. 登录后，将显示“许可和使用情况”（Licensing and Usage）页面

![图片](img_016.webp)

1. 单击“编辑许可证”（Edit License）并添加许可证。

![图片](img_017.webp)

![图片](img_018.webp)

## 配置事件数据库

1. 转到“设置”（settings）下的“事件配置”（Event Configuration）

![图片](img_019.webp)

1. 在“事件数据库”（Event Database）上单击编辑

![图片](img_020.webp)

1. 此时应显示“编辑事件数据库”（Edit Event Database）窗口。请提供以下信息：

- 数据库服务器（Database Server）
  - 数据库服务器的主机名/FQDN
- 数据库类型（Database Type）
  - Microsoft SQL Server / Oracle / PostgreSQL
- 数据库（Database）
  - 事件数据库的名称（例如“ViewEvents”）
- 用户名（User Name）
  - 用于在数据库服务器与连接服务器之间建立连接的账户名称。
  - 对该用户使用 SQL Server 身份验证。请勿使用 Windows 集成身份验证安全模型方法。
- 密码/确认密码（Password/Confirm Password）
  - 用于连接到 SQL Server 的用户账户密码

1. 按“确定”（OK）以配置事件数据库。

![图片](img_021.webp)

### 添加 Syslog 服务器

1. 转到“设置”（settings）下的“事件配置”（Event Configuration）

![图片](img_019.webp)

1. 单击“Syslog”下的添加

![图片](img_022.webp)

1. 配置 syslog 服务器地址和端口，然后按“确定”（OK）。

![图片](img_023.webp)

### 替换自签名证书

在连接/副本服务器上替换自签名证书的先决条件是您的环境中必须具有证书颁发机构（CA）。如果您环境中尚无 CA，[请参阅我的关于如何安装 Active Directory 证书服务的指南。](https://vjonathan.com/2018/12/22/installing-active-directory-certificate-services/)

## 创建证书模板

1. 打开证书模板管理控制台（Certificate Templates）。

![图片](img_024.webp)

1. 右键点击“Web Server”，然后选择“Duplicate Template”（复制模板）。

![图片](img_025.webp)

模板设置：

- Compatibility（兼容性）
  - Certificate Authority（证书颁发机构）：Windows Server 2008 R2
  - Certificate recipient（证书接收者）：Windows 7/ Server 2008 R2

![图片](img_026.webp)

- General（常规）（这些设置应基于环境需求。目前我提供的是实验环境设置。）
  - Template Display name（模板显示名称）：Horizon View
  - Validity period（有效期）：2 年
  - Renewal Period（续订期）：6 周

![图片](img_027.webp)

- Request Handling（申请处理）
  - Allow Private Key to be exported（允许导出私钥）。

![图片](img_028.webp)

- Extension（扩展）
  - Edit Applications Policies（编辑应用程序策略）
    - 点击 Add 并选择“Client Authentication”（客户端身份验证）

![图片](img_029.webp)

![图片](img_030.webp)

![图片](img_031.webp)

- Security（安全性）
  - 添加 Computer Object（计算机对象）或 Security group（安全组）
  - 勾选允许“Read”（读取）和“Enroll”（注册）权限。

> 注意：建议创建一个安全组，并将连接服务器（Connection Server）和副本服务器（Replica Server）嵌套在该安全组中。然后将该安全组添加到安全选项卡中，赋予读取和注册权限。

> 补充说明：将计算机帐户添加到安全组时，您可能需要重置计算机（本地系统）上的整个 Kerberos 票证缓存，以更新计算机成员资格。有关此内容的详细信息，请参见页面底部。

![图片](img_032.webp)

模板创建完成后，我们需要通过证书颁发机构管理控制台颁发该证书模板。

1. 再次打开证书颁发机构管理控制台。右键点击“Certificate Templates”（证书模板），依次选择“New”（新建），然后选择“Certificate Template to Issue”（要颁发的证书模板）。

![图片](img_033.webp)

1. 选择“Horizon View”模板并点击“OK”。

![图片](img_034.webp)

## 快速补充说明…

将计算机帐户添加到安全组时，您可能需要重置计算机（本地系统）上的整个 Kerberos 票证缓存，以更新计算机成员资格。否则，注册流程可能会失败。您可以通过运行 klist 或重启计算机来重置计算机上的整个 Kerberos 票证缓存。无论哪种方法都可以重置计算机上的 Kerberos 缓存。

若要使用 klist 方法，请执行以下操作：

- 以管理员身份运行命令提示符
- 输入以下命令
  - klist -lh 0 -li 0x3e7 purge
- 运行 klist 命令后，运行组策略更新
  - gpupdate /force
- 运行 klist 命令后，运行 gpresult 进行验证。
  - gpresult /r /scope computer
- 查看“The computer is a part of the following security groups.”（计算机是以下安全组的一部分）下方的内容，验证计算机现在是否已属于新的安全组。

![图片](img_035.webp)

![图片](img_036.webp)

### 替换连接/副本自签名证书

1. 在连接服务器上打开 Microsoft 管理控制台（mmc.exe）
2. 点击“文件”并选择“添加/删除管理单元”（Add/Remove Snap-in）

![图片](img_037.webp)

1. 选择证书管理单元（Certificate snap-in）并点击“添加”

![图片](img_038.webp)

1. 选择“计算机帐户”（Computer account）并点击“下一步”。

![图片](img_039.webp)

1. 选择本地计算机并完成 (Select local computer and finish)

![图片](img_040.webp)

1. 在“添加或删除管理单元 (Add or Remove Snap-ins)”中点击确定 (OK)

![图片](img_041.webp)

1. 在证书管理控制台中，导航至“个人 (Personal)”下的“证书 (Certificates)”文件夹。

![图片](img_042.webp)

1. 查找友好名称 (Friendly name) 为“vdm”的证书

![图片](img_043.webp)

1. 右键点击“vdm”证书并选择“属性 (Properties)”

![图片](img_044.webp)

1. 在属性页面中，将友好名称从“vdm”更改为“vdm-old”，然后点击确定 (OK)。

![图片](img_045.webp)

1. 右键点击证书文件夹，在“所有任务 (All Tasks)”下选择“申请新证书 (Request New Certificate)”。

![图片](img_046.webp)

1. 将出现“证书注册 (Certificate Enrollment)”向导。点击下一步 (Next)，选择“Active Directory 注册策略 (Active Directory Enrollment Policy)”，然后再次点击下一步。

![图片](img_047.webp)

1. 选择 Horizon View 模板并展开详细信息 (Details)。展开详细信息后，点击“属性 (Properties)”。

![图片](img_048.webp)

在使用者 (Subject) 选项卡下配置以下内容：

- 使用者名称 (Subject Name)
  - 类型 (Type)：公用名 (Common Name)
  - Connection/Replica Server 的 FQDN
- 备用名称 (Alternative Name)：
  - 类型 (Type)：DNS
    - 主机名 (Hostname)
    - FQDN

> 注意：如果您计划使用负载均衡器或别名，请确保在备用名称的 DNS 类型中包含 CNAME FQDN 和主机名。

![图片](img_049.webp)

1. 在常规 (General) 选项卡下的友好名称 (Friendly name) 区域添加“vdm”。

![图片](img_050.webp)

1. 完成使用者 (Subject) 和常规 (General) 选项卡的配置后，点击确定 (OK)，然后点击注册 (Enroll)。此时注册应该已完成。
2. 打开服务 (Services) 并重启 VMware Horizon View Connection Server 服务

![图片](img_051.webp)

1. VMware Horizon Connection Server 服务重启后，登录 Horizon 管理控制台，验证所有问题是否均已清除。

![图片](img_052.webp)
