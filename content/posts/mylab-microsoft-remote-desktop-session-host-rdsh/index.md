---
title: "MyLab：Microsoft 远程桌面会话主机 (RDSH)"
date: 2023-06-01T15:13:22Z
lastmod: 2023-06-01T15:13:22Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "RDSH"]
---

## 概述

我选择安装 Microsoft 远程桌面会话主机（Remote Desktop Session Host）服务器来托管发布的应用程序。我将使用自动化场（automated farm），这意味着将有一个虚拟机作为单一“黄金镜像”（golden image），并将其复制到多台虚拟机中。这简化了安装新应用程序以及更新先前已安装应用程序时的管理工作。

## 安装远程桌面服务角色

当提示选择角色时，请选择 <strong>Remote Desktop Services</strong>（远程桌面服务）角色。由于使用的是 Windows Server 2022，因此无需单独安装“桌面体验”（Desktop Experience）。在最初安装操作系统时，我选择了 <strong>Server with Desktop Experience</strong>，所以该组件在此版本中已经集成。在 Windows Server 2012 中，这曾是一个必须单独安装的附加功能。

![图片](img_001.webp)

选择 <strong>Remote Desktop Licensing</strong>（远程桌面授权）和 <strong>Remote Desktop Session Host</strong>（远程桌面会话主机）角色服务。

![图片](img_002.webp)

在收到提示时重新启动服务器。

![图片](img_003.webp)

## 配置远程桌面服务许可证

打开 <strong>Remote Desktop Licensing Manager</strong>（远程桌面授权管理器）。

![图片](img_004.webp)

展开左侧的服务器树，右键单击要激活的服务器，然后选择 <strong>Activate Server</strong>（激活服务器）。

![图片](img_005.webp)

<strong>Activate Server Wizard</strong>（激活服务器向导）打开。

![图片](img_006.webp)

保留默认选项，然后单击 <strong>Next</strong>（下一步）。

![图片](img_007.webp)

填写 <strong>Company Information</strong>（公司信息）。

![图片](img_008.webp)

![图片](img_009.webp)

保留勾选复选框以 <strong>Start Install Licenses Wizard now</strong>（立即启动安装许可证向导）。

![图片](img_010.webp)

### 安装许可证向导

<strong>Install Licenses Wizard</strong>（安装许可证向导）打开。单击 <strong>Next</strong>（下一步）。

![图片](img_011.webp)

在这里我保留默认选择，但您应选择最适合您情况的许可证计划（License program）。

![图片](img_012.webp)

在此处添加许可证代码。

![图片](img_013.webp)

许可证服务器会连接 Microsoft 并安装许可证。完成后，向导会显示成功窗口。单击 <strong>Finish</strong>（完成）。

![图片](img_014.webp)

我添加了用户 CAL（User Cals），但尚未将 RDSH 服务器移至正确的安全组中。这就是显示黄色图标的原因。

![图片](img_015.webp)

右键单击服务器并选择“Review Configuration”（查看配置）。

![图片](img_016.webp)

配置打开并显示更多信息。点击<strong>Add to Group</strong>。

![图片](img_017.webp)

在弹出窗口中点击<strong>Continue</strong>。

![图片](img_018.webp)

在弹出窗口中点击<strong>OK</strong>，该窗口通知计算机账户已添加到 Terminal Server License Servers（注意对话框中的拼写错误 :-)）组。

![图片](img_019.webp)

注意配置现在显示为绿色勾选标记。

![图片](img_020.webp)

## 配置许可模式

https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-license-session-hosts

![图片](img_021.webp)

由于此服务器仅包含远程桌面会话角色（Remote Desktop Session Role）和远程桌面许可角色（Remote Desktop Licensing Role），因此必须使用组策略（Group Policy）进行配置。我将更改本地组策略（Local Group Policy），但中央组策略同样适用。

计算机配置（Computer Configuration）> 管理模板（Administrative Templates）> Windows 组件（Windows Components）> 远程桌面服务（Remote Desktop Services）> 远程桌面会话主机（Remote Desktop Session Host）> 授权（Licensing）

![图片](img_022.webp)

<strong>使用指定的远程桌面许可证服务器（Use the specified Remote Desktop license servers）</strong>策略。指定此主机，因为它本身也是许可证服务器。

![图片](img_023.webp)

<strong>设置远程桌面授权模式（Set the Remote Desktop licensing mode）</strong>策略。对于 VMware Horizon 应用程序，选择“每设备”（Per Device）。

![图片](img_024.webp)

你可以通过打开<strong>远程桌面授权诊断程序（Remote Desktop Licensing Diagnoser）</strong>来检查所有授权和组策略是否设置正确。

![图片](img_025.webp)

## 将用户限制为单个会话

打开<strong>本地组策略编辑器（Local Group Policy Editor）</strong> (gpedit.msc) 并导航到以下路径：

计算机配置（Computer Configuration）> 管理模板（Administrative Templates）> Windows 组件（Windows Components）> 远程桌面服务（Remote Desktop Services）> 远程桌面会话主机（Remote Desktop Session Host）> 连接（Connections）

启用<strong>将远程桌面服务用户限制到单独的远程桌面服务会话（Restrict Remote Desktop Services users to a Single Remote Desktop Services session）</strong>策略。

![图片](img_026.webp)

## 安装 VMware Horizon Agent

<strong>先决条件</strong>：在安装 Horizon Agent 之前，请确保已安装 Horizon Connection Server。届时将需要用到 Horizon Connection Server 的地址。

双击安装程序文件。

![图片](img_027.webp)

接受许可协议。

![图片](img_028.webp)

我主要使用 IPv4，因此在这里保持默认设置。

![图片](img_029.webp)

如有需要，请选择自定义选项，然后点击<strong>Next</strong>。

![图片](img_030.webp)

添加 VMware Horizon Connection Server 的完全限定域名（FQDN）并选择身份验证类型。如果您以相同用户身份登录，使用默认设置即可。点击 <strong>Next</strong>。

![图片](img_031.webp)

看到此界面时，点击 <strong>Install</strong>。

![图片](img_032.webp)

安装程序完成后，点击 <strong>Finish</strong>。

![图片](img_033.webp)

根据提示重启服务器。

## 安装应用程序

像在任何 Windows Server 或 Windows 10/11 客户机上一样，在此服务器上安装应用程序。该服务器是用于创建资源池的“黄金镜像（Golden Image）”，因此应用程序只需安装一次，即可在池中的所有服务器上可用。

出于演示目的，我将安装 Visual Studio Code。以下屏幕截图显示该软件已安装完成。

![图片](img_034.webp)

## 添加场（Farm）

登录到 VMware Horizon Admin Console 并导航至 <strong>Inventory > Farms</strong>。

![图片](img_035.webp)

点击 <strong>Add</strong>。
