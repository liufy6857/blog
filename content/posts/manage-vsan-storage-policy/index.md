---
title: "管理 vSAN 存储策略"
date: 2023-08-23T20:57:32Z
lastmod: 2023-08-23T20:57:32Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "存储策略"]
---

这是 VMware vSAN 指南系列文章的一部分。通过使用以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多目标内容。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在之前的两篇文章中，我探讨了 vSAN 策略以及 vSAN 为虚拟机对象配置策略所提供的各种自定义选项。在这篇博文中，我将首先引导您根据特定需求创建新的 vSAN 策略。随后，我将向您演示如何通过添加新选项来更新该策略，以便您能亲眼观察其运行行为和具体功能。

### 创建并分配新的 vSAN 策略

我想创建一个满足以下要求的新 vSAN 策略：

- <strong>站点容灾能力（Site disaster tolerance）：</strong>无 - 标准集群（None (standard cluster)）
- <strong>允许的故障数（Failures to tolerate）：</strong>1 次故障 – RAID-1（镜像）
- <strong>加密服务（Encryption Services）：</strong>静态数据加密（Data-At-Rest encryption）
- <strong>空间利用效率（Space Efficiency）：</strong>仅压缩（Compression only）
- <strong>存储层（Storage Tier）：</strong>全闪存（All Flash）
- <strong>每个对象的磁盘条带数（Number of disk stripes per object）：</strong>2
- <strong>对象空间预留（Object space reservation）：</strong>精简置备（Thin provisioning）

1- 导航至 <strong>Policies and Profiles</strong>（策略和配置文件）部分，并选择 <strong>VM Storage Policies</strong>（虚拟机存储策略）。在此处，您可以创建和管理 vSAN 存储策略。点击 <strong>Create a new VM storage policy</strong>（创建虚拟机存储策略）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="574" role="img" aria-label="图片"><source src="img_001.mp4" type="video/mp4"></video>

2- 为此存储策略输入名称和描述，然后点击 <strong>Next</strong>（下一步）。

![图片](img_002.webp)

3- 选择 <strong>Enable rules for “vSAN” storage</strong>（为“vSAN”存储启用规则），然后点击 <strong>Next</strong>（下一步）。

![图片](img_003.webp)

4- 在我之前的文章中，已经对所有这些选项进行了详细说明。现在，根据指定的 vSAN 策略要求，我将按 GIF 动图所示继续进行选择，然后点击 Next（下一步）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="614" role="img" aria-label="图片"><source src="img_004.mp4" type="video/mp4"></video>

5- 您会看到与此策略匹配的数据存储列表，点击 <strong>Next</strong>（下一步）。

![图片](img_005.webp)

6- 检查策略设置，然后点击 <strong>Finish</strong>（完成）。

![图片](img_006.webp)

7- 成功创建自定义策略后，现在是时候将其分配给需要使用它的虚拟机了。选择要应用该策略的虚拟机，在 <strong>Configure</strong>（配置）选项卡下的 <strong>VM Storage Policies</strong>（虚拟机存储策略）部分中，点击 <strong>Edit VM Storage Policies</strong>（编辑虚拟机存储策略）。

8- 从可用策略列表中选择刚刚创建的自定义策略，然后点击 <strong>OK</strong>。您会注意到几秒钟后，虚拟机存储策略将更改为新策略。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="466" role="img" aria-label="图片"><source src="img_007.mp4" type="video/mp4"></video>

9- 随后，如果您在 <strong>vSAN monitor</strong>（vSAN 监控）选项卡中查看虚拟对象的放置情况，会发现性能分支（performance leg）采用 RAID 1，容量分支（capacity leg）也采用 RAID 1。正如前面的文章所提到的，性能分支始终使用 RAID 1，而容量分支则取决于所使用的 vSAN 策略。

![图片](img_008.webp)

### 修改并重新应用 vSAN 策略

1- 现在我们对该策略进行一些配置更改，并再次将其应用到虚拟机。重新导航回 <strong>Policies and Profiles</strong>（策略和配置文件）部分，并选择 <strong>VM Storage Policies</strong>（虚拟机存储策略）。我选择之前创建的 vSAN 策略，然后点击 <strong>Edit</strong>（编辑）以根据新需求修改设置。

![图片](img_009.webp)

新需求：

- <strong>名称（Name）：</strong>vSAN ESA- RAID5
- <strong>描述（Description）：</strong>vSAN ESA Policy – RAID 5 – No Compression
- <strong>允许的故障数（Failures to tolerate）：</strong>1 次故障 – RAID-5（纠删码）
- <strong>空间利用效率（Space Efficiency）：</strong>禁用压缩（Compression disabled）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="610" role="img" aria-label="图片"><source src="img_010.mp4" type="video/mp4"></video>

2- 您可以在编辑后立即应用新的 vSAN 策略设置，也可以选择稍后再应用。在本场景中，我立即将其重新应用到了虚拟机（此例中指单个虚拟机）。完成后，您就可以在 Storage Policies（存储策略）卡片下看到新的 vSAN 策略。

![图片](img_011.webp)

3- 现在，在检查虚拟对象的放置情况时，您会发现性能分支（Performance leg）仍然像之前一样采用 RAID 1，而容量分支（Capacity leg）则采用 RAID 5（新的 RAID 5 设置）。

![图片](img_012.webp)

我尝试涵盖了 vSAN 策略的各个方面，希望能帮助您全面了解这一主题。希望这些信息对您有所帮助。
