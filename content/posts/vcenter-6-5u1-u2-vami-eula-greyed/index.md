---
title: "通过 VAMI 将 vCenter 6.5 U1 升级到 6.5 U2：EULA“Accept”按钮置灰"
date: 2019-03-06T23:10:05+00:00
lastmod: 2019-03-08T15:47:46+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "vCenter", "VCSA", "VAMI", "EULA", "升级"]
---

在我之前的博客文章[此处](https://shuttletitan.com/vsphere/unable-to-update-vcenter-server-appliance-from-6-5-to-6-5u2-via-vami/)中，我分享了为了为 NSX-T v2.4 准备环境而将 vCenter v6.5 更新到 v6.5 U2 时遇到的挑战之一。

要了解有关准备的更多信息，请访问以下链接：
[为 NSX-T v2.4 安装/升级准备 vSphere 基础设施](https://shuttletitan.com/nsx-t/preparing-the-vsphere-infrastructure-for-nsx-t-24-install-upgrade/)

在通过 VAMI 将 vCenter 设备从 v6.5 U1g 更新到 v6.5 U2e 的过程中，我遇到了一个阻碍，即 EULA 的“Accept”按钮变灰——在这篇博客文章中，我们将了解这个问题的简单解决方案。

如下面的截图所示，当你登录 VAMI 时，vCSA 设备有可用的更新：

![图片](img_001.webp)

当我单击上图中的“Install Updates”按钮时，我收到了 EULA，但无法单击“Accept button”

![图片](img_002.webp)

然而，在下面的截图中，“Accept”按钮可用：

![图片](img_003.webp)

如果你仔细看这些截图，解决方案很简单——我把浏览器从 Chrome 换成了 Firefox 😊

<strong>我上面使用的浏览器版本如下：</strong>

- Chrome Version 72.0.3626.119
- Firefox Quantum 65.0.2
