---
title: "PCI 直通报错“Module 'DevicePowerOn' power on failed……Device x:y.z is already in use”"
date: 2020-10-08T16:23:30+00:00
lastmod: 2020-10-08T16:36:30+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "ESXi", "PCI 直通", "虚拟机", "排错"]
---

在 ESXi 主机上运行的虚拟机无法开机，会卡在 88%，直到报错并显示消息“<strong><em>模块 'DevicePowerOn' 开机失败</em>”</strong>：

![图片](img_001.webp)

这是一篇简短的博客，旨在帮助任何遇到类似 <em>PCI Passthrough（Passthru）</em> 问题的人，这个问题是我最近在将 ESXi 主机从 v7 升级到 v7U1 后遇到的。

<strong>使用场景：</strong>

- 在我的案例中，PCI 设备是一块 NVIDIA GTX 1080 TI 显卡。
- 虚拟机监控程序 – ESXi v7 Update 1。

查看虚拟机的“Event details”，会显示以下错误描述：

<strong><em>“模块 'DevicePowerOn' 开机失败。无法启动虚拟机。设备 x:y.z 已被占用”。</em></strong>

其中“x”是 Bus，“y”是 slot，“z”是 Function。

我收到的错误显示设备为 3:0.0：

![图片](img_002.webp)

![图片](img_003.webp)

这个问题的原因是该 PCI 设备，即 <em>GPU NVIDIA 1080Ti</em>，被分配给了不止一台虚拟机。不知何故，ESXi 主机 v6.7 和 v7 对于 GPU 被分配给多台虚拟机并不介意，并且仍然可以开启这台虚拟机（如果其他虚拟机已关机），但在升级到 ESXi v7 Update 1 之后——它开始“调皮”了！

要找出可能连接/使用此设备的其他虚拟机——请转到 <em>vCenter console -> ESXi Host -> Configure -> Hardware -> PCI Devices</em>，找出与 bus、slot 和 function 匹配的设备，并选中它以显示“General information”：

![图片](img_004.webp)

如上面的截图所示，该 PCI 设备被分配给了三台虚拟机（<em>在我的案例中</em>）。

<strong>解决方案：</strong>

1. 从所有虚拟机中移除该 PCI 设备。
2. 将 PCI 设备添加到你要直通的目标虚拟机。
3. 重启 ESXi 主机并开启虚拟机。

我不得不执行第三步，因为在 ESXi 主机重启之前，虚拟机无法开机。

如果你看到下面的错误，请查看我的另一篇博客[此处](https://shuttletitan.com/vsphere/pci-passthrough-module-devicepoweron-power-on-failed/)：

<strong><em>“由于硬件或软件支持不可用，无法为 3:0.0 注册 pciPassthru0”。</em></strong>

希望这能有所帮助……
