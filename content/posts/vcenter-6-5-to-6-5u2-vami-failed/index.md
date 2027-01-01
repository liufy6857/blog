---
title: "无法通过 VAMI 将 vCenter Server Appliance 从 6.5 升级到 6.5 U2"
date: 2019-03-06T19:37:13+00:00
lastmod: 2019-12-19T21:27:13+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "vCenter", "VCSA", "VAMI", "升级", "排错"]
---

已经有一段时间了，vCenter 6.7 已经发布，这也是我在家庭实验室中“主要”使用的版本，同时还使用其他兼容版本的 VMware 产品。随着 NSX-T v2.4 的发布及其特定版本互操作性，我的注意力转向了更新家庭实验室中的 vSphere 环境。

要了解有关准备的更多信息，请访问以下链接：
[为 NSX-T v2.4 安装/升级准备 vSphere 基础设施](https://shuttletitan.com/nsx-t/preparing-the-vsphere-infrastructure-for-nsx-t-24-install-upgrade/)

从 6.7 升级到 6.7 U1“易如反掌”，即只需将 6.7 U1d 补丁 iso 连接到 vCenter 虚拟机并通过 VAMI 升级即可。不过，我确实遇到了登录 vCenter 6.7 的 VAMI 时的问题，因为我的 root 密码已过期——但通过遵循 VMware [KB2147144](https://kb.vmware.com/s/article/2147144) 很容易就解决了，这拯救了我的一天。

接下来，我以为将 vCenter v6.5 更新到 6.5 U2 也会很快，但不幸的是它并没有我想象的那么顺利。这篇博客文章是关于 vCenter v6.5 的“update status”消息“<strong><em>Latest updates already installed on vCSA, nothing to stage/install</em></strong>”。

<strong>在继续之前，请检查以下内容：</strong>

1. 请参阅 VMware [KB2147289](https://kb.vmware.com/s/article/2147289) 了解 vSphere v6.5 及其兼容 VMware 产品的更新顺序，以免陷入不支持的版本互操作状态。
2. 请参阅 [VMware Product Interoperability Matrices](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php)，在更新/升级之前检查环境中其他 VMware 产品版本的兼容性。
3. 酌情备份你的 vCenter Server 和 Platform Services Controller。

<strong>背景：我用来将 vCSA v6.5 更新到 v6.5 U2e 的步骤：</strong>

1. 登录到运行 vCSA 虚拟机的 ESXi，将 ISO 连接到虚拟机： 
   如下面截图所示，内部版本号 11347054 即为 v6.5 U2e。

![图片](img_001.webp)

1. 通过 https://<FQDN or IP>:5480 登录到 vCSA v6.5 VAMI，从左侧窗格选择“Update”，然后单击“Check Updates” -> “Check CDROM”，如下面的截图所示：

![图片](img_002.webp)

1. 之后，我收到以下“Update Status”消息： 
   “<strong><em>Latest updates already installed on vCSA, nothing to stage/install</em></strong>”

![图片](img_003.webp)

1. 在 vCSA 设备上直接运行命令 <em>software-packages stage</em> –iso 也显示了相同的消息：

![图片](img_004.webp)

我用 v6.5 U2d 补丁 ISO 尝试了相同的过程，但没有成功。然而，v6.5 U1g ISO 可以工作，这是我在此阶段继续推进的解决方案，请参阅下面的步骤和截图：

1. 登录到运行 vCSA 虚拟机的 ESXi，将 iSO 连接到虚拟机： 
   如下面截图所示，内部版本号 8024368 即为 v6.5 U1g

![图片](img_005.webp)

1. 接下来，通过 https://<FQDN or IP>:5480 登录到 vCSA v6.5 VAMI，从左侧窗格选择“Update”，然后单击“Check Updates” -> “Check CDROM”，如下面的截图所示：

![图片](img_006.webp)

1. 接受 EULA 并单击 Install：

![图片](img_007.webp)

1. 现在将开始安装更新：

![图片](img_008.webp)

1. 升级成功完成后单击 ok：

![图片](img_009.webp)

1. 从左侧窗格单击“Summary”，然后单击“Reboot”以重启设备：

![图片](img_010.webp)

1. 如果你像我一样有外部的“Platform Services Controller”，请按照相同的过程将 vCenter Server 升级到 v6.5 U1g，并在继续之前测试登录 vCenter UI/Flash client。
2. 满意后，将 vCenter v6.5 U2e 补丁 ISO 连接到 vCSA 虚拟机，登录 VAMI 并检查 CD ROM 中的更新，如前几步所述。你现在将看到“Updates are available”消息：

![图片](img_011.webp)

就是这样，现在重复步骤 2 到 6，即可升级到 v6.5 U2e。
