---
title: "Horizon Cloud Service（HCS）的 Dynamic Environment Manager（DEM）配置步骤"
date: 2026-11-09T11:08:26
lastmod: 2026-11-09T11:08:28
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "DEM", "动态环境管理", "配置"]
---

<strong>Horizon Cloud Service（HCS）的动态环境管理器（DEM）配置步骤</strong>

Omnissa Dynamic Environment Manager（DEM）提供对用户个性化和应用程序设置的集中管理，确保跨虚拟桌面会话的一致用户体验。

本博客提供了一份分步指南，介绍<strong>在 Horizon Cloud Service（HCS）Next-Gen 中使用 NoAD 方法配置 DEM</strong>。内容涵盖文件共享准备、在 Horizon Cloud Universal Console 中配置 DEM、设置 DEM Management Console，以及验证用户配置文件数据。

<strong>1. 创建并配置文件共享</strong>

<strong>1.1</strong> 创建一个可从 Horizon Cloud 桌面计算机访问的文件共享。

<strong>1.2</strong> 在文件共享中创建两个文件夹：

- <strong>General</strong> – 用于存储 DEM 配置文件。
- <strong>Profiles</strong> – 用于存储用户特定的 DEM 配置文件数据。

![图片](img_001.webp)

<strong>1.3</strong> 为两个文件夹配置所需的 <strong>SMB 共享和 NTFS 权限</strong>，以允许 DEM 读取配置文件并存储用户配置文件数据。请参阅 [omnissa 产品文档](https://techzone.omnissa.com/resource/dynamic-environment-manager-configuration#creating-smb-shares)。

<strong>2. 配置 NoAD.xml 文件</strong>

<strong>2.1</strong> 在 <strong>General</strong> 文件夹中，创建以下目录结构：

Y:\General\FlexRepository\NoAD

![图片](img_002.webp)

<strong>2.2</strong> 将提供的示例 <strong>NoAD.xml</strong> 文件复制到 NoAD 文件夹中。

```
<?xml version="1.0" encoding="utf-8"?>

<userEnvironmentSettings>

<setting type="noAD"

ProfileArchivePath="\\DC-NEXT01\hcs-dem-noad\Profiles\%username%\Archives"

ProfileArchiveBackupPath="\\DC-NEXT01\hcs-dem-noad\Profiles\%username%\Backups"

LogFileName="\\DC-NEXT01\hcs-dem-noad\Profiles\%username%\Logs\FlexEngine.log"

LogLevel="1"

ConfigPathMissingAction="0"

ArchivePathMissingAction="1"

AppBlockingEventLog="1"

EventLog="1"

EventLogAsync="1"

EventLogDirectFlexRefresh="1"

EventLogUEMRefresh="1"

/>

</userEnvironmentSettings>
```

![图片](img_003.webp)

<strong>2.3</strong> 更新 NoAD.xml 中的路径和设置，使其与您的文件共享和文件夹结构相匹配。

<strong>3. 在 Horizon Cloud Universal Console 中配置 DEM</strong>

<strong>3.1</strong> 登录 <strong>Horizon Cloud Universal Console</strong>。

<strong>3.2</strong> 导航到 Settings 下的 Dynamic Environment Manager

<strong>3.3</strong> 使用适当的文件共享路径和设置配置 DEM。

![图片](img_004.webp)

<strong>4. 使用 DEM 安装 Horizon Agent Installer（HAI）</strong>

<strong>4.1</strong> 在黄金映像中安装启用了 DEM 组件的 <strong>Horizon Agent Installer（HAI）</strong>。

<strong>4.2</strong> 确保 DEM 组件已安装并在桌面池计算机上可用。

<strong>5. 在桌面池中启用 DEM</strong>

<strong>5.1</strong> 在 Horizon Cloud Universal Console 中导航到桌面池配置。

<strong>5.2</strong> 为目标桌面池启用 <strong>DEM</strong>。

<strong>5.3</strong> 保存并应用配置。

<strong>6. 安装并配置 DEM Management Console</strong>

<strong>6.1</strong> 在可网络访问 DEM 配置文件共享的计算机上安装 <strong>DEM Management Console</strong>。

<strong>6.2</strong> 启动 DEM Management Console。

<strong>6.3</strong> 指定 DEM 配置共享和所需设置，完成初始配置。

<strong>6.4</strong> 验证控制台可以访问和管理 DEM 配置文件。

<strong>7. 验证 DEM 配置</strong>

<strong>7.1</strong> 使用测试用户账户登录 <strong>Horizon Cloud Service（HCS）桌面</strong>。

<strong>7.2</strong> 确认 DEM 在用户登录过程中成功初始化。

<strong>7.3</strong> 导航到文件共享中的 <strong>Profiles</strong> 文件夹。

<strong>7.4</strong> 验证用户特定的 DEM 配置文件目录和数据已按预期创建。

![图片](img_005.webp)

<strong>7.5</strong> 注销后重新登录，确认 DEM 正确捕获并恢复用户的环境设置。
