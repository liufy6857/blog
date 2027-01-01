---
title: "PCI 直通显卡在 Windows 客户机中报错 Code 43"
date: 2019-04-30T18:19:26+00:00
lastmod: 2019-04-30T19:06:20+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "ESXi", "PCI 直通", "GPU", "显卡", "Windows", "虚拟机", "排错"]
---

正如标题所述，这篇博客是关于启用了直通的 PCI 显卡在“Windows OS”客户机虚拟机中报告问题的。

<strong>使用场景：</strong>

- 在我的案例中，PCI 设备是一块“NVIDIA GTX 1080 TI”显卡。
- 虚拟机监控程序：ESXi 6.7 U2
- 客户机操作系统：Windows 10

在“Device Manager”中检查显卡属性会显示以下错误：

<strong><em>Windows 已停止此设备，因为它报告了问题。（代码 43）</em></strong>

![图片](img_001.webp)

这是因为客户机操作系统知道它作为虚拟机运行。向虚拟机添加以下参数将向客户机操作系统模拟物理硬件系统。

<strong><em>hypervisor.cpuid.v0 = “False</em>”</strong>

上述参数在实验室中被广泛用于构建嵌套虚拟化 ESXi 虚拟机监控程序，在此情况下也可以使用。

你可以将上述行添加到虚拟机的 .vmx 文件中，或者通过 GUI 按如下方式添加：

1. 关闭虚拟机
2. 右键单击虚拟机并单击“Edit settings”。
3. 单击“VM Options” -> Advanced -> EDIT CONFIGURATION

![图片](img_002.webp)

1. 单击“ADD CONFIGURATION PARAMS”：

![图片](img_003.webp)

1. 添加如下截图所示的文本并单击“OK”：

![图片](img_004.webp)

开启虚拟机，现在它应该能成功检测到显卡。
