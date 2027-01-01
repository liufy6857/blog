---
title: "MyLab：VMware Dynamic Environment Manager (DEM)"
date: 2023-05-30T12:48:16Z
lastmod: 2023-05-30T12:48:16Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "DEM"]
---

## 概述

我选择安装 VMware Dynamic Environment Manager (DEM) 来快速对用户配置文件执行任务并保存配置文件数据。相比 Active Directory，使用 DEM 管理基于用户的组策略更加容易，而且（我认为）更具可预测性。

## 设置共享文件夹

Dynamic Environment Manager (DEM) 至少需要两个文件夹。一个用于存放配置数据，另一个用于存放用户配置文件数据。如果您不确定该如何操作或尚未完成此操作，可以参阅我撰写的题为《MyLab: The Files》的文章，其中介绍了安装 Windows 角色和设置共享的过程。本文接下来的部分将介绍共享权限、NTFS 权限、安装 DEM 管理控制台（Management Console），以及最后在黄金镜像（Golden Image）上安装 DEM Agent。

### Dynamic Environment Manager 配置文件夹

登录到 Windows 文件服务器，并导航到用于存储配置文件的共享文件夹。右键单击并选择 <strong>Properties</strong>（属性）。

![图片](img_001.webp)

将 Everyone 的共享权限（Share Permission）设置为允许“更改”（Allow Change）。

![图片](img_002.webp)

添加 <strong>DEM Admins</strong> 安全组，并在 <strong>This folder, subfolders and files</strong>（此文件夹、子文件夹和文件）上授予其 <strong>Full Control</strong>（完全控制）权限。

![图片](img_003.webp)

添加 <strong>Domain Users</strong> 安全组，并在 <strong>This folder, subfolders and files</strong>（此文件夹、子文件夹和文件）上授予其 <strong>Read & execute</strong>（读取和执行）权限。

![图片](img_004.webp)

### Dynamic Environment Manager 配置文件归档文件夹

登录到 Windows 文件服务器，并导航到用于存储配置文件归档文件的共享文件夹。右键单击并选择 <strong>Properties</strong>（属性）。

![图片](img_005.webp)

将 Everyone 的共享权限（Share Permission）设置为允许“更改”（Allow Change）。

![图片](img_006.webp)

添加 <strong>DEM Admins</strong> 安全组，并在 <strong>This folder, subfolders and files</strong>（此文件夹、子文件夹和文件）上授予其 <strong>Full Control</strong>（完全控制）权限。

![图片](img_007.webp)

添加 <strong>Domain Users</strong> 安全组，并在 <strong>This folder only</strong>（仅限此文件夹）上授予其 <strong>Create folders / append data</strong>（创建文件夹/附加数据）权限。

![图片](img_008.webp)

## 安装 Dynamic Environment Manager 管理控制台

您可以将管理控制台（Management Console）安装在管理员计算机上，但我更喜欢同时也将其安装在文件服务器本身上。

请确保已下载安装程序文件。

![图片](img_009.webp)

解压该文件夹。

![图片](img_010.webp)

双击适用于您系统架构的 VMware Dynamic Environment Manager 安装包。

![图片](img_011.webp)

勾选 <strong>I accept the terms in the License Agreement</strong>（我接受许可协议中的条款）复选框。

![图片](img_012.webp)

接受默认安装位置并点击 Next。

![图片](img_013.webp)

在此处点击 <strong>Custom</strong>。

![图片](img_014.webp)

禁用 <strong>VMware DEM FlexEngine</strong> 安装，并启用 <strong>VMware DEM Management Console</strong>。

![图片](img_015.webp)

点击 <strong>Install</strong> 开始安装。

![图片](img_016.webp)

安装程序完成后，点击 <strong>Finish</strong>。

![图片](img_017.webp)

## Management Console 的初始配置

打开开始菜单并找到 Management Console。

![图片](img_018.webp)

我没有使用 Workspace ONE UEM，因此在此处点击 <strong>No</strong>，因为我不需要该集成。

![图片](img_019.webp)

提供完全限定域名（FQDN）服务器名称以及用于存放配置文件的主机共享名称。

![图片](img_020.webp)

验证 Management Console 能否打开。若能打开，则表明共享和 NTFS 权限设置正确。

![图片](img_021.webp)

---

## 我常用的自定义配置

### 修改注销体验 – 移除并阻止访问关机按钮

<strong>注意</strong>：这是一项组策略设置（Group Policy Setting），因此需要先添加适用于对应 Windows 桌面的 ADMX 模板。

我喜欢这个设置，因为它要求用户注销会话，从而释放即时克隆（Instant Clone），以便构建其他虚拟机并提供更多可用会话。当这些按钮消失后，用户将不得不依赖 Horizon Client 的电源选项，而不是操作系统的关机选项。

```
<?xml version="1.0" encoding="utf-8"?><userEnvironmentSettings><setting type="Gpo" label="Remove and prevent access to the Shutdown, Restart, Sleep, and Hibernate commands" p="CzDUgxZCi8UGNibbzmWCKD5pDSF0GUDEbMZgYmzVbaTkydWa/rExz/J8z/pyeEAlk6TLfSVdfa9ZzB2sKINKB46d+y8x/ShMR0L8/6ya/VjbrBzYjBqbbOBwoaD4iiIKzcL5nMc3k4/Cm/n5M1qeQqiVrQYOVtCVhKjW9LFj0yp05oQaDcLwWbi313zlL6TrKonY9PYMGcS1GBKCjbfELN1YPiURK/gYfzDq7JLtNJeSjcyKg5Hj7uNIawiBul+AdrwxYBWJUXlDr99UHIHKOEurtNaTvw4nRcjDQF4cwKCbar3JtiwYQ73eCq3BjM+ew9rysMbvlXQaIzcvS/pIIk1t+i3nM5Xbzj2xhd8ACfSDHfp1v+vKfg1JPCuFzOJ9rUjKxcOyvfpj5/KMpKPKdaURzK8VvSEqf0LAMxJHnXBJFGn/+eRgOe7n/XuK5uGyUQwmdIYkkdazmwv8QbHPwz/kmFr0Xa8dcC/fiWaAZn9w6BaSaxvNICmtB4Br+BoFAt7q+xSrXtCup5m9QH2AmtNshMgNe1QTSU5QQy37HNQsRSaa59M3IGIUvaM="></setting></userEnvironmentSettings>
```

---

### 为 Windows 默认开启 NumLock

```
[HKEY_CURRENT_USER\Control Panel\Keyboard]
"InitialKeyboardIndicators"="2"
```

---

### 自定义 Windows 桌面背景图片

<strong>注意</strong>：这是一项组策略设置（Group Policy Setting），因此需要先添加适用于对应 Windows 桌面的 ADMX 模板。

<stub>

---

### 配置文件夹重定向

<stub>

---

### 导入 TLS 证书

这可以通过组策略对象（GPO）在计算机级别完成，也可以在此处作为 DEM 策略来完成。

```
<?xml version="1.0" encoding="utf-8"?><userEnvironmentSettings><setting type="importTask" command="certutil.exe -addstore -user &quot;My&quot; &quot;\\fully-qualified-domain-name\file-share\TLS Certificates\chain.pem&quot;" label="Application X is using a self-signed certificate" async="1" /></userEnvironmentSettings>
```

---

### 切换 Windows 自动托盘 (Auto Tray)

这是 Windows 10 桌面时钟旁的系统托盘。我更喜欢让它始终保持展开状态。

```
[HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer]
"EnableAutoTray"=dword:00000000
```

---

### 配置启动延迟（毫秒）

```
[HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Serialize]
"StartupDelayInMSec"=dword:00000000
```

---

### 配置 Firefox 策略

https://support.mozilla.org/en-US/kb/customizing-firefox-using-group-policy-windows

---

### 配置 Google Chrome 策略

https://support.google.com/chrome/a/answer/187202?hl=en#zippy=%2Cwindows
