---
title: "MyLab：VMware Horizon Connection Server"
date: 2023-05-30T12:46:00Z
lastmod: 2023-05-30T12:46:00Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

## 概述

我打算在 Windows Server 2022 上安装 VMware Horizon Connection Server 2303（撰写本文时的最新版本）。<strong>对硬件唯一的修改是</strong><strong>将内存增加到 12 GB</strong>。这将为 Connection Server 的操作系统以及 VMware Horizon Connection Server 应用程序提供充足的内存。

## 安装传输层安全性 (TLS) 证书

这可以在安装前或安装后完成，但我更喜欢先做，这样以后就少了一项需要配置的内容。请确保安装的证书友好名称为全小写的 <strong>vdm</strong>。

![图片](img_001.webp)

## 联邦信息处理标准 (FIPS) 140-2 注意事项

在我的实验环境中，我不会启用 FIPS 进行安装，但希望在此记录以供日后参考。如果使用 FIPS，则<em>每个组件</em>都需要启用 FIPS。如果您在安装 VMware Horizon Connection Server 时没有 FIPS 选项，请检查并确保已在 Windows Server 上启用了 FIPS，重启服务器，然后重新尝试安装。

下图显示了禁用 FIPS 的安装情况。

![图片](img_002.webp)

要启用 FIPS，请打开<strong>本地安全策略 (Local Security Policy)</strong> (secpol.msc)，并在“本地策略”>“安全选项”下启用名为<strong>系统加密: 将 FIPS 兼容算法用于加密、哈希和签名 (System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing)</strong>的策略。

![图片](img_003.webp)

![图片](img_004.webp)

重启服务器以使策略生效，然后再次尝试安装。这一次，安装程序将显示 FIPS 部分。

![图片](img_005.webp)

## 安装 VMware Horizon Connection Server

双击安装程序文件。

![图片](img_006.webp)

接受许可协议。

![图片](img_007.webp)

保留默认安装位置。

![图片](img_008.webp)

在这里我保留默认配置。我确实计划在域中配置智能卡登录，届时 HTML Access 将不再适用，但出于测试目的，我暂时保留它。

![图片](img_009.webp)

默认情况下，配置会定期备份。请设置一个密码，以便将来需要时用于恢复数据。

![图片](img_010.webp)

防火墙配置保留默认值。

![图片](img_011.webp)

这里我保留默认设置，并在安装好 Connection Server 后再配置安全组 (Security Group)。

![图片](img_012.webp)

对于我的实验环境，我不想向 VMware 发送任何信息，因此取消勾选该复选框。

![图片](img_013.webp)

点击 Next。

![图片](img_014.webp)

我保留默认选中的 General，因为我是在本地实验环境中安装，没有使用任何云服务提供商。点击 <strong>Install</strong> 开始安装。

![图片](img_015.webp)

安装程序完成后，取消勾选 <strong>Show the documentation</strong> 复选框，然后点击 <strong>Finish</strong>。

![图片](img_016.webp)

用户通过 HTML Access 连接的 Web 界面地址为完全限定域名（FQDN）。管理员的 Web 界面地址也是该域名，但在末尾追加了 `/admin`。

用户：`https://hcs-92-16.aaronrombaut.com`

管理员：`https://hcs-92-16.aaronrombaut.com/admin`

## 首次配置 VMware Horizon Connection Server

导航到管理员界面以登录。请使用初始安装期间指定的同一账户。

### 配置 Horizon 许可证

初次登录时最先显示的内容就是许可证页面。点击 <strong>Edit License</strong>。如果您跳转到了其他页面，可以点击 Settings > <strong>Product Licensing and Usage</strong>。

![图片](img_017.webp)

添加相应的许可证信息，然后点击 <strong>OK</strong>。

![图片](img_018.webp)

<strong>Licensing and Usage</strong> 页面现在将显示您的许可证详细信息。

![图片](img_019.webp)

### 配置管理员

如果您一直按步骤操作，目前只有一个账户可以访问 Horizon 管理控制台。点击 Settings > <strong>Administrators</strong>，接下来我们使用安全组进行配置。请确保您当前用于登录的账户是该安全组的成员。

![图片](img_020.webp)

点击 <strong>Add</strong>。

点击 <strong>Add</strong>，并在 <strong>Name/User Name</strong> 文本框中输入安全组的名称。点击 <strong>Find</strong>。勾选您要设置的组旁边的复选框。点击 <strong>OK</strong>。

![图片](img_021.webp)

点击 <strong>Next</strong>。

![图片](img_022.webp)

选择 <strong>Administrators</strong> 角色，然后点击 <strong>Next</strong>。

![图片](img_023.webp)

勾选 <strong>Root(/)</strong> 访问组，然后点击 <strong>Finish</strong>。

![图片](img_024.webp)

我们可以验证安全组已成功添加，并看到它是 Administrators 角色的成员。建议移除个人用户账户，仅依赖安全组。

![图片](img_025.webp)

如果您移除了该用户账户，但尚未将其添加到安全组中，您将被立即注销；当您尝试重新登录时，将收到如下图所示的 <strong>Incorrect credentials were entered</strong> 消息。

![图片](img_026.webp)

将您的账户和其他必要的管理员添加到该安全组中，然后再次尝试登录。

### 配置事件数据库 (Event Database)

请确保您已为 VMware Horizon Events 配置好数据库和本地 SQL 用户。VMware Horizon 不使用 Windows 集成身份验证。

点击“Settings（设置）”>“Event Configuration（事件配置）”。

![图片](img_027.webp)

点击 <strong>Edit（编辑）</strong> 并根据您的设置配置详细信息。

![图片](img_028.webp)

此时将显示事件数据库配置。

![图片](img_029.webp)

### 配置 Active Directory 域

要配置 Active Directory 域，需要一个服务帐户，并且需要向特定的组织单位 (OU) 委派权限。

1. 在 Active Directory 中，于 Connection Server 所在的同一域或受信任域中创建一个用户帐户。
2. 在用于即时克隆计算机帐户的容器上，为该帐户添加“创建计算机对象 (Create Computer Objects)”、“删除计算机对象 (Delete Computer Objects)”和“写入所有属性 (Write All Properties)”权限。以下列表显示了该用户帐户所需的权限，包括默认分配的权限：
  - 列出内容 (List Contents)
  - 读取所有属性 (Read All Properties)
  - 写入所有属性 (Write All Properties)
  - 读取权限 (Read Permissions)
  - 重置密码 (Reset Password)
  - 创建计算机对象 (Create Computer Objects)
  - 删除计算机对象 (Delete Computer Objects)
   确保这些权限应用于正确的容器以及该容器的所有子对象。

![图片](img_030.webp)

点击“Settings（设置）”> <strong>Domains（域）</strong>，然后点击 <strong>Add（添加）</strong>。

![图片](img_031.webp)

我在 Active Directory 中将一个即时克隆帐户配置为服务帐户，然后在此处添加了该帐户。

![图片](img_032.webp)

Domain Accounts 表中已填充相关信息。

![图片](img_033.webp)

### 配置已注册的计算机

点击“Settings（设置）”> <strong>Registered machines（已注册的计算机）</strong>。

如果列表中未显示任何已注册的计算机，请确保已配置远程桌面会话主机 (RDSH) 并已安装 VMware Horizon Agent。请参阅我的博文《MyLab: Microsoft Remote Desktop Session Host (RDSH)》，查看如何安装 VMware Horizon Agent。务必注意指定 VMware Horizon Connection Server 地址的步骤。

如果已安装 VMware Horizon Agent 但此处仍未显示，请检查 RDSH 上的注册表中的服务器地址以确保准确无误。

`Computer > HKLM > SOFTWARE > VMware, Inc. > VMware VDM > Agent > Configuration > Broker`

![图片](img_034.webp)

## 具有即时克隆功能的 Horizon Administrator 角色所需的最低 vCenter Server 权限

| vCenter Server 上的权限组 | 要启用的权限 |
| --- | --- |
| 警报 (Alarms) | 禁用或启用实体上的警报 |
| 加密操作 (Cryptographic operations) | 如果将即时克隆虚拟机与可信平台模块 (vTPM) 设备配合使用，则需要以下权限。<br>克隆<br>解密<br>直接访问<br>加密<br>管理 KMS<br>迁移<br>注册主机 |
| 数据存储 (Datastore) | 分配空间<br>浏览数据存储 |
| 文件夹 (Folder) | 创建文件夹<br>删除文件夹 |
| 全局 (Global) | 充当 vCenter Server<br>禁用方法<br>启用方法<br>管理自定义属性<br>设置自定义属性 |
| 主机 (Host) | 在“配置”中<br>高级设置<br>在“清单”中<br>修改集群 |
| 网络 (Network) | 分配网络 |
| 基于配置文件驱动的存储 (Profile Driven Storage) | (全部 - 如果您使用的是 vSAN 数据存储或 Virtual Volumes) |
| 资源 (Resource) | 将虚拟机分配给资源池 |
| 存储视图 (Storage views) | 不需要 |
| 虚拟机 (Virtual machine) | <strong>在“更改配置”中：</strong>(全部)<br>获取磁盘租约<br>添加现有磁盘<br>添加新磁盘<br>添加或移除设备<br>高级配置<br>更改 CPU 计数<br>更改内存<br>更改资源<br>更改设置<br>更改交换文件位置<br>配置主机 USB 设备<br>配置 managedBy<br>配置裸设备<br>显示连接设置<br>扩展虚拟磁盘<br>修改设备设置<br>查询 Fault Tolerance 兼容性<br>查询无主文件<br>从路径重新加载<br>移除磁盘<br>重命名<br>重置客户机信息<br>设置注释<br>切换磁盘更改跟踪<br>切换派生父项<br>升级虚拟机兼容性<br><strong>在“编辑清单”中：</strong><br>从现有项创建<br>新建<br>移动<br>注册<br>移除<br>取消注册<br><strong>在“交互”中：</strong><br>连接设备<br>执行擦除或缩减操作<br>关闭电源<br>开启电源<br>重置<br>挂起<br><strong>在“置备”中：</strong><br>允许磁盘访问<br>克隆模板<br>克隆虚拟机<br>自定义<br>部署模板<br>读取自定义规范<br><strong>在“快照管理”</strong>中：<br>创建快照<br>移除快照<br>重命名快照<br>恢复快照 |

---
