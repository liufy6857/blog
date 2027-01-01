---
title: "扩展 vSAN ESA 集群容量"
date: 2023-06-09T00:42:14Z
lastmod: 2023-06-09T00:42:14Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "vSAN ESA"]
---

如果您的 vSAN ESA 群集存储容量不足，或者您正在考虑扩充群集容量，您会很高兴地发现，随着其全新架构 (ESA) 的引入，这一过程变得更加精简和便捷。

在传统的 vSAN 架构或 OSA（Original Storage Architecture，原始存储架构）中，扩充群集的存储容量涉及向现有磁盘组添加更多存储设备或创建新的磁盘组。然而，添加新磁盘组需要闪存设备作为缓存设备，因为如果在没有缓存设备的情况下增加容量，性能会受到影响。或者，您可以添加带有磁盘组的更多主机，以便在向群集添加新主机后保持相同的性能水平。

幸运的是，vSAN ESA（Express Storage Architecture，快速存储架构）显著简化了该过程。扩充 vSAN 群集现在容易得多，可以通过向现有主机的存储池中添加闪存设备（NVMe 设备），也可以通过添加新主机来实现。只需这些操作即可！在本文中，我将逐步指导您完成这两种方法的操作过程，并演示它们的工作原理。

在添加新主机之前，让我们先查看一下 vSAN 群集的当前容量。如下图所示，现有的 vSAN 群集包含三台主机，容量约为 900GB。在第一步中，我向 vSAN 群集添加一台新主机。然后，我继续向群集中的每台主机添加一块新磁盘，从而扩充 vSAN 群集的容量。

![图片](img_001.webp)

### 向 vSAN Cluster ESA 添加主机

强烈建议在 vSAN 群集中创建硬件配置一致的主机。因此，我添加了一台硬件配置与现有主机完全相同的新主机。在继续添加新主机之前，检查 vSAN 群集的运行状况以确保其运行正常且无任何错误非常重要。

![图片](img_002.webp)

在 vSphere Client 中，导航到 vSAN 群集并单击 <strong>Configure</strong>（配置）选项卡，然后在 <strong>Configuration</strong>（配置）下选择 <strong>Quickstart</strong>（快速启动）。在 Add hosts（添加主机）部分，单击“<strong>Add</strong>”（添加）以打开 Add hosts 向导。

![图片](img_003.webp)

输入新主机的信息或从清单中列出的现有主机中选择。由于我已经将该主机添加到 vCenter 中，我将从现有主机中选择并单击“<strong>Next</strong>”（下一步）。在 Host summary（主机摘要）页面上，验证主机设置并单击“<strong>Next</strong>”（下一步）。在 Import Image（导入映像）页面上，您可以选择是否导入新映像。由于我的群集目前通过 <strong>使用 Lifecycle Manager 的单一映像进行管理</strong>（如上图所示），我将不导入任何新映像。在 Review（复查）页面上，验证设置并单击“<strong>Finish</strong>”（完成）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="550" role="img" aria-label="图片"><source src="img_004.mp4" type="video/mp4"></video>

正如您在下面的动图中所见，新主机已成功添加，现在可以配置此新主机了。选择“<strong>Configure</strong>”（配置），将打开一个新向导，在窗口顶部会显示实际容量 (900GB)。选择新主机上的磁盘以加入存储池。与 vSAN OSA 不同，由于引入了全新的 <strong>[存储池 (storage pool)](https://blog.yahyazahedi.com/2023/02/27/an-introduction-to-how-vsan-stores-and-reads-data-in-osa-and-esa/)</strong> 概念，这里没有选择缓存或容量盘的选项。

在 Create fault domains（创建故障域）页面上，您可以为可能同时发生故障的主机定义故障域。由于我没有此需求，因此将跳过此步骤。在 Review（复查）页面上，请验证群集设置，然后单击“<strong>Finish</strong>”（完成）以结束该流程。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="496" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

现在，如果我返回 vSAN 数据存储并检查容量，就会发现群集容量已成功扩充。

![图片](img_006.webp)

### 向 vSAN Cluster ESA 添加存储设备 (NVMe)

但你并不总是想向 vSAN 集群添加新主机。在某些情况下，你的物理服务器中可能有可用插槽，并希望向这些服务器添加兼容的新存储设备（NVMe）。然后，你可以将它们提供给 ESXi，并将其用作 vSAN 集群的磁盘。与前面的场景类似，强烈建议向每个 ESXi 主机添加规格统一的存储设备，以保持配置一致性。我已为每个 ESXi 主机添加了一块新的 NVMe 磁盘。

导航至 vSAN 集群并单击 <strong>Configure</strong>（配置）选项卡。在 <strong>vSAN</strong> 下，选择 <strong>Disk Management</strong>（磁盘管理）以手动声明磁盘。如你所见，两块磁盘中目前只有一块在使用中，而我想将每个主机的第二块磁盘添加到 vSAN 集群；因此请单击“<strong>CLAIM UNUSED DISKS</strong>”（声明未使用的磁盘）。

![图片](img_007.webp)

如果你想要自动声明磁盘，请单击“<strong>CHANGE DISK CLAIM MODE</strong>”（更改磁盘声明模式）并切换 <strong>vSAN managed disk claim</strong>（vSAN 托管磁盘声明）开关。请注意，只有主机上兼容的磁盘才会被自动声明。由于我的磁盘处于嵌套虚拟化环境中而不兼容，因此我必须手动执行该任务。

![图片](img_008.webp)

单击 <strong>CLAIM UNUSED DISKS</strong> 后，将打开一个新向导，在其中选择要声明的磁盘并单击“<strong>Create</strong>”（创建）。正如你在下面的动图中看到的，每个主机都有一块磁盘，我已选择所有这些磁盘进行声明。单击“<strong>Create</strong>”后，vSAN 会声明选定的磁盘并将其组织到存储池中。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="624" role="img" aria-label="图片"><source src="img_009.mp4" type="video/mp4"></video>

如果我返回到 vSAN 数据存储，会发现集群已成功完成扩容。

![图片](img_010.webp)

我还检查了 vSAN 的运行状况，一切看起来都很正常！

![图片](img_011.webp)

扩容 vSAN ESA 是多么简单！它比 vSAN OSA 容易得多。如果你错过了 vSAN ESA 的介绍，请查看以下链接。

> [vSAN 在 OSA 和 ESA 中如何存储和读取数据的介绍](https://blog.yahyazahedi.com/2023/02/27/an-introduction-to-how-vsan-stores-and-reads-data-in-osa-and-esa/)

希望本文能对你有所帮助！
