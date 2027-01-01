---
title: "NetApp ONTAP 9.7 模拟器升级指南"
date: 2020-09-10T20:40:49Z
lastmod: 2020-09-10T20:40:49Z
categories:
  - "storage"
tags: ["存储", "NetApp", "ONTAP"]
---

本文旨在跟进一系列专门介绍 [NetApp ONTAP](https://domalab.com/tag/netapp-ontap/) 的文章，特别是 Simulator（模拟器）版本，它非常适合在家庭实验室（homelab）中进行测试。在之前的几篇文章中，我们从安装 ONTAP Sim 9.4 开始，随后升级到 9.5。经过几篇文章的介绍和 NetApp 的版本迭代，现在可以将安装升级到最新的 NetApp ONTAP 9.7 版本。没错，这同样适用于常用于[家庭实验室环境](https://domalab.com/build-homelab-setup-idea/)中进行测试和演示的 Simulator 版本。

在撰写本文时，NetApp 支持网站上可用的最新版本是 [ONTAP 9.7p7](https://mysupport.netapp.com/site/products/all/details/ontap9/downloads-tab/download/62286/9.7P7)（需要免费订阅账号才能访问下载区域）。虽然可以下载现有的模拟器镜像，但并非所有版本都可用，而且其中某些版本特定于特定的 Hypervisor（例如 VMware Workstation 与 VMware vSphere）。这些细微差异可能会导致 OVA 文件无法成功部署。另一个升级的原因是测试特定补丁版本以模拟生产环境。升级过程本身非常简单，只需执行几个准备步骤以容纳更新镜像的文件大小即可——根据版本的不同，文件大小可能达到数 GB。通常，最新版本的文件更大，因为它们包含更多补丁和功能。另一个需要考虑的点是，该方法允许在不触及生产环境的情况下测试新功能。升级有两种类型。本文介绍的方法基本上是上传新的镜像文件，将其设置为运行镜像，并在 NetApp 节点下次重启时生效。

需要强调的是，这种升级方法将以中断模式（disruptive-mode）运行，这意味着所有现有的系统配置都将被清除。因此，建议从一个干净的 ONTAP Sim 镜像开始，然后按照以下步骤操作。在撰写本文时，ONTAP 9.5 patch6 是与 VMware vSphere 环境兼容的最新版本（其他版本也与 VMware Workstation、Fusion 和 Player 兼容）。本文将展示升级到 NetApp ONTAP 9.7 patch3 的步骤。同样的方法也适用于更高版本。对于仍在使用 Simulator 9.4 及更低版本的用户，建议先执行这些步骤将版本升级到 9.5 patch 3 或更高版本，然后再直接升到 9.7。原因是存在一个与证书相关的错误，会导致升级过程无法成功完成。先在家庭实验室中运行系统确实能学到很多东西！

## 如何升级 NetApp ONTAP 模拟器

在继续升级 NetApp ONTAP 9.7 之前，最好先检查当前运行的版本。直接在 OnCommand System Manager 控制台中查看“关于”（About）部分即可轻松完成。当然，控制台中也存在等效的命令行。对于 9.4 之前的任何版本，最佳方法是先升级到 9.5 patch 3 或更高版本，然后再升级到 9.7。这是由于证书兼容性问题导致的，该问题已在更高版本中解决。

![domalab.com NetApp ONTAP 9.7 upgrade](img_001.webp)

## 准备 NetApp ONTAP 节点

在检查当前的 NetApp ONTAP 版本之后，根据当前安装中的可用空间，可能需要添加存储空间以供上传最新的镜像更新文件。对于最新版本，这些文件往往更大。好消息是最新补丁也是累积性的。这意味着只要不存在特定功能的兼容性问题，就可以直接升级到最新版本。在这种情况下，如前一篇文章中所述，第一步是增加[聚合（aggregate）](https://domalab.com/netapp-ontap-disk-aggregates/)的磁盘存储空间，以留出足够的空间来上传和解压补丁文件。

![图片](img_002.webp)

选择默认的磁盘聚合（Disk Aggregate）后，下一步是添加容量。

![domalab.com NetApp ONTAP 9.7 upgrade](img_003.webp)

此时将打开一个新向导，在其中可以添加磁盘类型和数量。NetApp 模拟器随附了预定义数量的磁盘，最多可支持分布在 4 个机架（shelf）上的 56 块磁盘。有关此内容的详细信息以及如何从头重新创建它们，请参阅这篇[文章](https://domalab.com/netapp-ontap-disk/)。

![图片](img_004.webp)

添加新磁盘后，新容量会自动更新。这还可以让你根据上传文件的大小来判断容量是否充足。

![图片](img_005.webp)

此时，下一步是切换到控制台，列出当前卷大小，增加卷大小，然后重新引导节点以使更改生效。因此，理想的命令列表如下：

- volume show
- vol size -vserver “NetApp Node Name” -volume “vol number” -new-size “接近前一个屏幕中显示数字的所需大小”
- volume show（确认新大小）
- reboot -node “NetApp Node Name”

![domalab.com NetApp ONTAP 9.7 upgrade](img_006.webp)

最后输入 Y 确认重新引导操作。

![图片](img_007.webp)

## 上传 NetApp ONTAP 映像更新

在 NetApp 节点重新引导期间，引导实用程序会提示按 Ctrl-C 命令以中断标准引导过程。这将在引导前提供新的选项。

![domalab.com NetApp ONTAP 9.7 upgrade](img_008.webp)

在引导菜单中，下一步是选择选项 7 以先安装新软件（install new software first）。

![domalab.com NetApp ONTAP 9.7 upgrade](img_009.webp)

接下来将出现一条警告，指出不支持对 HA 对（HA pair）进行无中断升级。在本例中，该过程是在模拟器上的单节点集群上运行的。只需运行类似的步骤即可了解最终用户的体验，这非常棒。当然，选择 yes 继续。

![图片](img_010.webp)

NetApp ONTAP 需要一个网络接口来下载新软件，默认情况下是 e0c 网络接口。通常引导脚本会首先选取 e0c 和 e0a 网卡。因此，务必确保所选网络接口已连接到 VMware VCSA 端口组（Port Group）。

![图片](img_011.webp)

引导脚本将要求确认重新引导节点，并会立即要求为 NetApp ONTAP 模拟器上选定的网络接口配置 IP 地址。

![图片](img_012.webp)

至此，所有准备工作均已就绪，可以指定所选网络接口用于下载软件映像的 IP 地址。

![图片](img_013.webp)

## 获取更新映像

一切现已准备就绪，可以上传映像文件了。在运行此升级时，NetApp 下载网站上可用的最新版本为 9.7 patch 3。目前为 [9.7 patch 7](https://mysupport.netapp.com/site/products/all/details/ontap9/downloads-tab/download/62286/9.7P7)。操作流程非常相似。应优先选择名称中包含“q”和“nodar”的映像文件。前者表示该映像文件也与安装在虚拟环境中的 NetApp ONTAP 软件版本兼容；而后者则提供未加密的映像文件。对于某些国家/地区，加密是一项强制要求，因此更新以这两种格式提供。

理想的情况是将映像文件上传到 HTTP 服务器。如果无法使用 HTTP 服务器，推荐一个小巧好用的工具——[HTTP File Server](https://www.rejetto.com/hfs/?f=intro) (HFS)，它提供了一种非常快捷简便的方法来通过 HTTP 协议提供内容。只需将 NetApp 映像文件拖到窗口中即可将其“上传”到 HFS 服务器。这将自动生成 HTTP URL 地址，以便直接将文件上传到 NetApp ONTAP 模拟器。

![domalab.com NetApp ONTAP 9.7 upgrade](img_014.webp)

现在切回 NetApp 模拟器，只需输入完整的 URL 地址并按 Enter 键接受默认值即可。

![图片](img_015.webp)

如果成功，NetApp ONTAP 将开始上传更新文件。

![domalab.com NetApp ONTAP 9.7 upgrade](img_016.webp)

同时，也可以直接从 HFS 服务器监视进度。

![图片](img_017.webp)

## 确认映像更新

上传步骤一完成，更新进程就会验证镜像文件、检查可用空间、设置当前镜像和备用镜像，并准备刷入备用镜像。

![图片](img_018.webp)

该过程耗时并不长，只需几分钟，同时还会显示更新状态。此时需要指定在开机引导时是否默认加载新镜像。这是测试新镜像并在需要时恢复到原始镜像的绝佳方式。软件镜像体积并不大，在不再需要或被其他更新取代之前，将其保留下来可能是一个好主意。

![图片](img_019.webp)

最后会询问是否重启并进入 NetApp ONTAP 9.7 的全新升级镜像。

![图片](img_020.webp)

重启后重新点击“关于”（About）按钮，可以看到 simulator 上的版本已直接更新为 NetApp ONTAP 9.7。该镜像运行非常良好且稳定，在与 NetApp Virtual Storage Console (VSC) 配合使用时也是如此，这一点在另一篇文章中有详细介绍。

![domalab.com NetApp ONTAP 9.7 upgrade](img_021.webp)
