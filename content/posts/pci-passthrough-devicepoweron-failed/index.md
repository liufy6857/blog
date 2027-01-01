---
title: "PCI 直通报错“Module 'DevicePowerOn' power on failed”"
date: 2019-04-30T18:06:15+00:00
lastmod: 2019-04-30T18:56:34+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "ESXi", "PCI 直通", "虚拟机", "排错"]
---

稍微偏离一下 NSX 的主题，我觉得应该分享这个解决方案，以帮助更广泛的社区。

<strong>使用场景：</strong>

- 在我的案例中，PCI 设备是一块 NVIDIA GTX 1080 TI 显卡。
- ESXi 6.7 U2

在 ESXi 主机上配置 PCI 设备直通并将设备添加到虚拟机后。虚拟机将无法开机，卡在 80%，然后出现错误“<strong>模块 'DevicePowerOn' 开机失败”</strong>（截图如下）：

![图片](img_001.webp)

虚拟机的事件详情显示以下描述：

<strong>“由于硬件或软件支持不可用，无法为 3:0.0 注册 pciPassthru0”。</strong>

![图片](img_002.webp)

此问题与“I/O MMU”功能有关，该功能随 vSphere 6.7 引入，在“Virtual Machine Hardware Version 14”上可用于 Windows 10 部署。

I/O MMU 可以通过两种方式启用：

1. 在虚拟机的 CPU 选项中显式选择它：

![图片](img_003.webp)

1. 在部署虚拟机期间选择“Virtualization Based Security”：

![图片](img_004.webp)

或者在部署后编辑设置，在“VM Options”选项卡中操作：

![图片](img_005.webp)

如果你未在客户机操作系统中使用 Virtualization Based Security（VBS），可以取消勾选此选项，虚拟机将成功开机。

<strong>注意：</strong>

1. 如果你启用了 VBS，则无法禁用 I/O MMU 功能
2. 如果你在启用 VBS 后又将其禁用，则需要显式返回虚拟机设置并手动禁用“I/O MMU”。此操作要求虚拟机处于关机状态。

有关 Windows 10 的 Virtualization Based Security（VBS）功能的更多信息，请访问此 Microsoft 链接[此处](https://docs.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-vbs)
