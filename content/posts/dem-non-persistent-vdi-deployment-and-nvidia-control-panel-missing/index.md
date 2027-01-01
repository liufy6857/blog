---
title: "DEM：非持久性 VDI 部署中未找到 NVIDIA 控制面板"
date: 2023-02-19T00:00:00Z
lastmod: 2023-02-19T00:00:00Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "DEM", "NVIDIA"]
---

## 概述

几周前，我们将其中一个 VDI 环境升级到了 Horizon 8 2212 和 NVIDIA GRID 15。我们使用包含新 Agent 和 NVIDIA 客户机操作系统（Guest OS）驱动程序的新镜像更新了非持久性（Non-Persistent）vGPU 桌面池。推送带有 NVIDIA GRID 15.1 的新镜像后，最终用户开始收到弹出通知，提示“找不到 NVIDIA 控制面板（NVIDIA Control Panel is not found）”。

![图片](img_001.webp)

经过排查，[我发现 NVIDIA 在 GRID 15 中已将客户机操作系统驱动程序从标准驱动模型迁移到了 DCH（Declarative Componentized Hardware，声明性组件化硬件）驱动模型。](https://docs.nvidia.com/grid/15.0/whats-new-vgpu/index.html) 采用 DCH 驱动模型后，NVIDIA 控制面板现在变为了一个 UWP（通用 Windows 平台）应用。当最终用户在登录期间置备配置文件（Profile）时，NVIDIA 控制面板将被注册。我注意到，我们用来安装 15.1 NVIDIA 客户机操作系统驱动程序的账户上已经安装了 NVIDIA 控制面板。然而，当我使用自己的域账户登录桌面池时，却收到了“找不到 NVIDIA 控制面板”的弹出通知。

作为测试，我重置了自己的 DEM 配置文件归档（profile archive）并重新登录到桌面池。在使用新的 DEM 配置文件归档重新登录到桌面池后，我发现 UWP NVIDIA 控制面板已正确注册。即使在使用新的 DEM 配置文件归档多次注销并重新登录后，NVIDIA 控制面板仍然保持注册状态并正常工作。[几年前我写过一篇博文，解释了当时的 UEM/DEM 如何在非持久桌面池中处理 UWP 应用。](https://www.vjonathan.com/post/uem-non-persistent-vdi-deployment-and-windows-10-uwp-apps-missing/) 我找到了一种使用 DEM 登录任务（logon task）的权宜方案，该方案无需修改以前的 DEM 配置文件归档。此方案允许登录任务在登录期间注册 NVIDIA 控制面板。

有关 NVIDIA 标准驱动模型与 DCH 驱动模型的更多信息，请参阅[此处](https://nvidia.custhelp.com/app/answers/detail/a_id/4777/~/nvidia-dch%2Fstandard-display-drivers-for-windows-10-faq)。

## 创建 DEM 登录任务

### 验证 NVIDIA 控制面板 Appx 程序包

如果登录安装了 NVIDIA 驱动程序的账户，你应该能看到已安装的 NVIDIA 控制面板。打开 PowerShell 并运行“get-appxpackage -name <em>NVIDIA</em>”，你应该能看到当前已安装的 NVIDIA 控制面板。记下“InstallLocation”中的值，在文件资源管理器中打开该路径以验证 NVIDIA 控制面板是否已正确安装。

> 注意：我认为随着时间推移，NVIDIA 控制面板会更新到新的内部版本号（build number），将来需要使用当时安装的当前版本来更新该登录任务。

![图片](img_002.webp)

![图片](img_003.webp)

### 登录任务配置

1. 打开 Dynamic Environment Manager 管理控制台
2. 在“User Environment”（用户环境）选项卡下创建登录任务。

![图片](img_004.webp)

1. 使用以下命令配置登录任务：

> Powershell.exe -windowstyle hidden -command “Add-AppxPackage -Register ‘C:\Program Files\WindowsApps\NVIDIACorp.NVIDIAControlPanel_8.1.963.0_x64_56jbvy8sckqj\AppxManifest.xml’ -DisableDevelopmentMode”

![图片](img_005.webp)

1. 保存登录任务。

![图片](img_006.webp)

1. 登录到桌面池，此时 NVIDIA 控制面板应已注册并正常运行。

## Horizon 环境配置

部署了 NVIDIA GRID 15.1 和登录任务的环境配置如下：

- vSphere 7 U3 和 vSphere 8，搭载 NVIDIA 15.1 主机驱动程序
- Windows 10/11
- VMware Tools 12.1.5
- NVIDIA 客户机操作系统驱动程序 528.24
- Horizon 8 2212
  - Horizon Agent 2212
  - Horizon Direct-Connection 插件 2212
- DEM 2212
- App Volumes 2212
- FSLogix - Office 容器
- 浮动（Floating）- 即时克隆（Instant Clone）桌面池

### 参考资料

[NVIDIA GRID 15 发行说明](https://docs.nvidia.com/grid/15.0/whats-new-vgpu/index.html) [适用于 Windows 的 NVIDIA DCH/标准显示驱动程序](https://nvidia.custhelp.com/app/answers/detail/a_id/4777/~/nvidia-dch%2Fstandard-display-drivers-for-windows-10-faq)
