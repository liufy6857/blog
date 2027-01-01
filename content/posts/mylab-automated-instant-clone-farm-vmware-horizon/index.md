---
title: "MyLab：自动化即时克隆场 (VMware Horizon)"
date: 2023-11-02T13:21:15Z
lastmod: 2023-11-02T13:21:15Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

## 简介

本文将探讨用于 VMware Horizon 的自动化即时克隆服务器场（Automated Instant-Clone Farm）的初始安装与配置。我将使用该服务器场来发布应用程序并将其接入 Workspace ONE Access (WS1 Access)。该技术<em>并非强制要求</em>配备 Workspace ONE Access，但可以对其进行利用。在本示例中，我还将使用 VMware App Volumes，而不是直接在服务器上安装应用程序。

基本上，在安装远程桌面服务（Remote Desktop Services）角色之后，我们将通过本地组策略限制用户只能使用单个会话，安装 VMware Horizon Agent、安装 VMware App Volumes Agent，最后运行 VMware 操作系统优化工具（OSOT）。完成后，即可关闭该虚拟机并创建快照，随后在 VMware Horizon Console 中创建服务器场。

## 开始之前

首先，该技术需要使用 Windows Server 以及远程桌面会话主机（RDSH）角色。我<em>不会</em>详细介绍在 vSphere Client 中部署 Windows Server 的过程。我默认 Windows Server 已经部署完毕、已加入域且所有许可均已就绪。如果您需要配置 RDSH 的参考资料，请参阅这篇[文章](https://www.aaronrombaut.com/mylab-microsoft-remote-desktop-session-host-rdsh/)。

---

## 在黄金镜像中禁用 Windows 休眠

打开一个<em>提升权限的</em><strong>命令提示符</strong> (cmd.exe) 窗口并输入以下内容以禁用 Windows 休眠功能。

```
powercfg.exe /hibernate off
```

![图片](img_001.webp)

关闭命令提示符。

---

## 安装远程桌面服务角色（简要）

这里不是安装 RDS 角色的详尽操作指南，而是一个简要概述。若要查看更深入的文章，请参阅该[文章](https://www.aaronrombaut.com/mylab-microsoft-remote-desktop-session-host-rdsh/)。

<strong>Server Manager</strong> > <strong>Add roles and features</strong>

![图片](img_002.webp)

选择 <strong>Remote Desktop Services</strong>。

![图片](img_003.webp)

选择 <strong>Remote Desktop Session Host</strong>。

![图片](img_004.webp)

安装完成后，<strong>重启</strong>服务器。

---

## 限制用户仅使用单个会话

打开本地组策略编辑器（gpedit.msc）并导航至：

<strong>计算机配置 > 管理模板 > Windows 组件 > 远程桌面服务 > 远程桌面会话主机 > 连接</strong> > 限制远程桌面服务用户只能使用一个远程桌面服务会话（已启用）

![图片](img_005.webp)

---

## 安装 Horizon Agent

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

启用 <strong>3D RDSH</strong>、<strong>VMware Horizon Instant Clone Agent</strong> 和 <strong>Horizon Performance Tracker</strong>。

![图片](img_009.webp)

选择 <strong>Automatically restart system on successful completion</strong>。

![图片](img_010.webp)

等待安装完成并且服务器自动重启。“应用和功能”(Apps & features) 将显示已安装的 VMware Horizon Agent。

![图片](img_011.webp)

---

## 安装 App Volumes Agent

挂载 App Volumes ISO。

![图片](img_012.webp)

打开 <strong>Installation</strong> 文件夹并双击 <strong>setup.exe</strong>。

![图片](img_013.webp)

选择 <strong>I accept the terms in the License Agreement</strong>（我接受许可协议中的条款）。

![图片](img_014.webp)

选择 <strong>Install App Volumes Agent</strong>。

![图片](img_015.webp)

App Volumes Agent 安装程序随即打开（任务栏上可能会出现一个闪烁的图标）。

![图片](img_016.webp)

输入 <strong>App Volumes Manager Address</strong>，可以输入单台服务器地址，后续再通过修改注册表添加其他 App Volumes Manager，或者直接输入负载均衡地址。

确保 <em>取消勾选</em> <strong>Disable certificate validation with App Volumes Manager</strong>！

![图片](img_017.webp)

点击 <strong>Install</strong>。

![图片](img_018.webp)

安装程序完成后点击 <strong>Finish</strong>。

![图片](img_019.webp)

点击 <strong>Yes</strong> 重启服务器。

![图片](img_020.webp)

---

## 在与 App Volumes Manager 连接失败时缩短登录时间

打开 <strong>注册表编辑器</strong> (regedit.msc) 并导航至 HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\svservice\Parameters。

添加以下新的 DWORD (32-bit) 值：

<strong>数值</strong><strong>名称</strong>：RetryStartupRequestFrequency
<strong>数值数据</strong>：0

![图片](img_021.webp)

![图片](img_022.webp)

---

## 运行 VMware Horizon OS Optimization Tool (OSOT)

在运行 VMware 操作系统优化工具 (OSOT) 之前，请确保将来自 [Sysinternals Suite](https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite) 的 <strong>sdelete64.exe</strong> 添加到该可执行文件所在的同一目录下。

![图片](img_023.webp)

双击 <strong>VMwareHorizon…exe</strong> 应用程序图标。

选择 <strong>I accept the terms of the agreement</strong>（我接受协议中的条款）。

![图片](img_024.webp)

初次加载时，您应该会停留在 <strong>Optimize</strong> 选项卡上。单击 <strong>Analyze</strong> 开始。

![图片](img_025.webp)

单击 <strong>Common Options</strong>。

在这台机器上，由于它将用于自动化即时克隆场（Automated Instant-Clone Farm）来托管发布的应用程序，我想保留 Windows 应用商店应用程序。在 <strong>Store Apps</strong> 菜单项上，选择 <strong>Keep all Windows Store Applications</strong>。

![图片](img_026.webp)

由于这不是用于为用户托管桌面的黄金映像（Golden Image），因此我不会更改<em>任何其他</em>配置项。在 <strong>Common Options</strong> 窗口上单击 <strong>OK</strong>。

返回主窗口，单击 <strong>Optimize</strong>。

![图片](img_027.webp)

优化完成后，您将停留在 <strong>Result</strong> 选项卡上。

![图片](img_028.webp)

单击 <strong>Finalize</strong> 选项卡并单击 <strong>Finalize</strong>。首次运行时，该过程耗时较长。后续运行时间应该会短得多。

![图片](img_029.webp)

流程完成后，将显示一个 <strong>Information</strong> 弹出窗口。

![图片](img_030.webp)

---

## 关闭并拍摄黄金映像快照

关闭虚拟机并拍摄快照。这将作为 VMware Horizon Console 中自动化即时克隆场（Automated Instant-Clone Farm）的黄金映像（Golden Image）。

![图片](img_031.webp)

---

## 添加自动化场

打开 <strong>VMware Horizon Console</strong>。导航至 <strong>Settings</strong> > <strong>Farms</strong>。

![图片](img_032.webp)

单击 <strong>Add</strong>。

选择 <strong>Automated Farm</strong>。

![图片](img_033.webp)

选择 <strong>Instant Clone</strong> 以及 <strong>vCenter Server</strong>。

![图片](img_034.webp)

根据您的环境，选择 <strong>Storage Policy Management</strong>。

![图片](img_035.webp)

为池提供一个 <strong>ID</strong> 和可选的 <strong>Description</strong>。根据需要修改其他设置。我更改或验证的几个设置包括：

<strong>Default Display Protocol</strong>：VMware Blast
<strong>Allow Users to Choose Protocol</strong>：No
<strong>Logoff Disconnected Sessions</strong>：After 15 minutes

![图片](img_036.webp)

![图片](img_037.webp)

我通常不会更改 <strong>Load Balancing Settings</strong> 选项卡上的任何设置。

![图片](img_038.webp)

提供一个 <strong>Naming Pattern</strong> 并适当设置 <strong>Farm Sizing</strong>。

![图片](img_039.webp)

选择已创建的 <strong>vCenter 中的 Golden 映像 (Golden Image in vCenter)</strong>。请确保已拍摄快照！

![图片](img_040.webp)

浏览并选择 <strong>快照 (Snapshot)</strong>。

![图片](img_041.webp)

提供 <strong>虚拟机文件夹位置 (VM Folder Location)</strong>。这是场中的计算机会存储在 vCenter 中的位置。

![图片](img_042.webp)

提供将用于该场的 <strong>群集 (Cluster)</strong> 资源。

![图片](img_043.webp)

提供将使用的 <strong>资源池 (Resource Pool)</strong>。

![图片](img_044.webp)

选择将使用的 <strong>数据存储 (Datastore)</strong>。

![图片](img_045.webp)

对于其余设置，我保留默认的 <strong>网络 (Network)</strong> 和 <strong>虚拟机计算配置文件设置 (VM Compute Profile Settings)</strong>。

![图片](img_046.webp)

从 <strong>域 (Domain)</strong> 下拉列表中选择适当的 <strong>域 (Domain)</strong> 用户帐户。

![图片](img_047.webp)

选择适当的 <strong>AD 容器 (AD Container)</strong>，即即时克隆域管理员帐户（上面选择的帐户）能够在 Active Directory 中添加和移除计算机对象的容器。

![图片](img_048.webp)

如果站点已有标签，您还可以从下拉列表中选择 <strong>站点名称 (Site Name)</strong>。无需配置其他设置。

![图片](img_049.webp)

检查 <strong>即将完成 (Ready to Complete)</strong> 页面，然后单击 <strong>提交 (Submit)</strong>。

![图片](img_050.webp)

您可以通过单击场 ID 来监控即时克隆的进度。

![图片](img_051.webp)

页面打开后，右侧会有一个刷新按钮。

![图片](img_052.webp)

向下滚动页面时，您将看到一个进度条。页面<em>不会<strong></strong>自动刷新</em>。请单击我上面提到的刷新图标。

![图片](img_053.webp)

该过程完成后，页面将显示 <strong>已发布 (Published)</strong>。

![图片](img_054.webp)

---

## 将 VMware App Volumes Manager 添加到 Horizon Console

在 Horizon Console 中，选择<strong>设置 (Settings)</strong> > <strong>服务器 (Servers)</strong>。

单击 <strong>App Volumes Managers</strong> 选项卡。

![图片](img_055.webp)

单击<strong>添加 (Add)</strong>。

添加 App Volumes Manager 的 FQDN 或 IP 地址、端口以及用户名和密码。您可以指定负载均衡器 IP 地址。

![图片](img_056.webp)

点击 <strong>OK</strong>。系统会验证 App Volumes Manager 证书。我使用的是来自企业 CA 的受信任证书，因此不会收到验证提示。

![图片](img_057.webp)

---

## 将 App Volumes Manager 关联至服务器场

<strong>注意</strong>：在添加服务器场（Farm）并 100% 完成以及添加 App Volumes Manager 之前，<em>无法完成此步骤</em>！如果需要添加或配置其中任一项，请参阅前面的两个部分。

在 <strong>Horizon Console</strong> 中，导航至 <strong>清单 (Inventory)</strong> > <strong>场 (Farms)</strong>。选择要关联的服务器场。

![图片](img_058.webp)

展开 <strong>更多命令 (More Commands)</strong> 并选择 <strong>关联 App Volumes Manager (Associate App Volumes Manager)</strong>。

![图片](img_059.webp)

选择要关联的 <strong>App Volumes Manager</strong>。

![图片](img_060.webp)

---
