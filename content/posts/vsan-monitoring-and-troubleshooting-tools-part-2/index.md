---
title: "vSAN 监控与故障排除工具 – 第 2 部分"
date: 2024-05-06T20:24:38Z
lastmod: 2024-05-06T20:24:38Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "监控", "排错"]
---

这是 VMware vSAN 指南系列文章的一部分。你可以通过以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

有多种工具可用于实现这一目的，熟悉这些工具对于加快故障排查至关重要。在上一篇文章中，我介绍了 <strong>vSAN Skyline Health</strong>，在本文中，我将深入探讨 vSAN 集群级监控。

- vSAN Skyline Health
- <strong>vSAN 集群级监控 (vSAN Cluster Level Monitoring)</strong>
- vSAN 主机监控 (vSAN Host Monitoring)
- vSAN 虚拟机监控 (vSAN VM Monitoring)

### vSAN 集群监控

除 Skyline Health 外，还有多种集群级监控与故障排查工具，可帮助你从不同角度识别和解决问题。这些工具包括：

- <strong>虚拟对象 (Virtual objects)</strong>
- <strong>重新同步对象 (Resyncing Objects)</strong>
- 主动测试 (Proactive Testing)
- 容量 (Capacity)
- 性能 (Performance)
- 性能诊断 (Performance Diagnostics)
- 支持 (Support)
- 数据迁移预检查 (Data Migration Pre-Check)

在本文中，我将先介绍其中的几项，其余项目将在后续文章中进行讲解。

### 虚拟对象 (Virtual objects)

在此处，你可以监控 vSAN 集群中每个对象的状态，包括对象的性能以及依据其策略的对象放置情况。在下面的屏幕截图中，你可以看到所有对象均处于正常（healthy）状态，这意味着所有对象都符合其各自的策略。展开父对象后，你可以查看其子对象及其各自的状态。

![图片](img_001.webp)

让我们点击 <strong>View Placement Details</strong> 打开 VM1 的 <strong>Physical Placement</strong> 窗口。在此处，你可以查看各个虚拟对象的放置情况。尽管我们针对该特定对象的 vSAN 策略是 RAID 5，但你可能会在下面的 GIF 中注意到，对象下方还有一个 RAID 1，这就是 <strong>Performance Leg</strong>（性能分流/性能分支）。这是 vSAN ESA 为了提升性能而自动创建的，属于新架构的一部分。如果你对 vSAN ESA 的 <strong>Performance Leg</strong> 还不熟悉，可以在[此处](https://blog.yahyazahedi.com/2023/08/14/vsan-storage-policy-part-2/)和[此处](https://blog.yahyazahedi.com/2023/02/27/an-introduction-to-how-vsan-stores-and-reads-data-in-osa-and-esa/)了解更多信息。

然而，正如我所预期的那样，<strong>Capacity leg</strong>（容量分流/容量分支）采用的是 RAID 5，它包含三个 RAID 0 组件，分别放置在不同主机上。你还可以对组件进行分组，以便更直观地查看。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="486" role="img" aria-label="图片"><source src="img_002.mp4" type="video/mp4"></video>

如果在 <strong>Virtual Objects</strong> 区域中选择一个对象并点击 <strong>View Performance</strong>，你可以监控特定对象或整台虚拟机的工作负载。选择时间范围并点击 <strong>Show Results</strong> 后，系统将根据你当前所在的标签页显示该对象或虚拟机的性能图表。这些性能图表包括 IOPS、吞吐量、延迟等，可帮助你识别 vSAN 内部的瓶颈和性能相关问题。由于这是家庭实验环境（home lab），我模拟了一些随机 IO 来产生 IOPS，以便在性能部分呈现一些有参考价值的数据。你可能已经注意到，硬盘 1 上出现了较高的延迟。

> 在此示例中，我在 CentOS 7 上使用 dd 命令生成 1 GB 的文件并写入 3000 次，以模拟读写操作。
>
> dd if=/dev/zero of=/tmp/vsantest bs=1G count=3000 oflag=dsync

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="522" role="img" aria-label="图片"><source src="img_003.mp4" type="video/mp4"></video>

当一台或多台主机无法与其他主机通信时，你会观察到某些对象的状态发生变化，例如变为不可访问（inaccessible）、异常（unhealthy）或可用性降低（reduced availability）等。同样，如果一个或多个物理磁盘出现问题，某些对象也可能会发生故障。

有关完整状态列表，请参考以下链接，现在我将尝试模拟其中的一些状态。

https://knowledge.broadcom.com/external/article?legacyId=2108319

我使用“<strong>Ensure Accessibility</strong>”（确保可访问性）选项将一台主机（esxi03）置于维护模式，看看 VM1 的虚拟对象会发生什么变化。如下方屏幕截图所示，对象状态变为了“<strong>Reduced availability with no rebuild – delay timer</strong>”（可用性降低且未重新构建 - 延迟计时器），这意味着对象遭遇了故障，但 vSAN 并未启动对象的任何重新保护操作，而是会等待 <strong>Object Repair Time</strong>（对象修复时间，默认值为 60 分钟）到期后才开始重新保护进程。

![图片](img_004.webp)

您可以在 vSAN 集群的 <strong>Configure</strong>（配置）选项卡下的“<strong>Object Repair Timer</strong>”（对象修复计时器）中对其进行更改，其中有一个 <strong>Advanced Options</strong>（高级选项）卡片，点击编辑即可根据您的需求进行调整。

![图片](img_005.webp)

我将其更改为 10 分钟以继续后续的模拟过程。现在计时器已到期，我预期 vSAN 会尝试重新保护。然而，由于我已经没有多余的主机，重新保护将无法成功。因此，对象状态应该会转变成其他状态。在此过程中，虚拟机始终可访问且正常工作。唯一的问题是该对象不符合其策略要求。

我又一次模拟了写入和读取操作，以验证虚拟机上的运行情况，结果显示运行完全正常！

![图片](img_006.webp)

现在我看到对象状态变成了 <strong>“Reduced availability with no rebuild”</strong>（可用性降低且未重新构建），它与之前的状态类似，但有一个区别：对象虽然仍处于故障状态，但这一次 vSAN 不会再启动重新保护进程。此时延迟计时器已过，因此原因不再与计时器有关。就我的情况而言，是因为集群中没有足够的资源。

![图片](img_007.webp)

我们再做一个模拟：我目前使用的是 RAID 5，根据 RAID 5 的特性，我预期单个故障应该不会对虚拟机产生影响；正如我所观察到的那样，这一预期确实得到了验证。现在，让我们使用“<strong>Ensure Accessibility</strong>”选项将另一台主机置于维护模式。

在查看可能发生的情况之前，让我们先思考一下该场景：一方面，在具有三个节点的 RAID 5 配置中，将三台主机中的两台置于维护模式是不可接受的。丢失两个节点时就会导致数据丢失。另一方面，选择“Ensure Accessibility”（确保可访问性）意味着即使主机进入维护模式，数据也将保持可访问。换句话说，如果主机进入维护模式，我仍应能够访问这些数据。

> 极不建议将三台主机中的两台置于维护模式。我只是在实验环境中进行此操作以观察结果！切勿在生产环境中执行此测试！否则会使您的数据面临巨大的风险！

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="400" role="img" aria-label="图片"><source src="img_008.mp4" type="video/mp4"></video>

我将其置于维护模式，之后在虚拟机上进行了一些测试。如上图 GIF 所示，我能够正常访问虚拟机，并且模拟的读写操作也运行良好。

然而，我们来看看虚拟对象的放置位置。虚拟机的存储策略竟然从 RAID 5 切换到了 RAID 0！简直难以置信！

![图片](img_009.webp)

但这确实是有可能的，其原因与我们选择的“<strong>Ensure accessibility</strong>”（确保可访问性）有关，该选项的优先级高于其他一切设置，包括存储策略。因此，如果您原本拥有 RAID-5 或 RAID-6 对象，并且接二连三地将主机置于维护模式，最终在缺少足够故障域的情况下，vSAN 可能会暂时将其切换为 RAID-0，合并到单台主机上以确保其可访问性；一旦故障域重新联机，它就会恢复到原始配置。

这对我来说也很有趣，坦白讲，我之前并不知道这一点。如果您需要有关此主题的更多信息，建议查阅以下链接。

https://blogs.vmware.com/virtualblocks/2018/09/10/vsan-maintenance-mode-raid-1-and-raid-5-using-ensure-accessibility

### Resyncing Objects（重新同步对象）

第二个工具是正在重新同步的对象（Resyncing Objects），顾名思义，您可以在这里监控当前正在进行的重新同步任务。我们先将主机恢复上线（退出维护模式），然后查看 <strong>Resyncing Options</strong>，以获取有关正在经历该过程的对象状态的更多信息。

![图片](img_010.webp)

各项指标让重新同步过程一目了然。在我的环境中，有一个对象需要重新同步。距离重新同步完成还剩余 59GB 的数据量，预计还需要 36 分钟才能完成。此外，没有其他剩余的对象需要重新同步。

在“<strong>Object Lists</strong>”部分，您可以找到需要同步的条目列表。您可能会问，为什么上面部分只列出了一个对象，而下面却列出了 23 个条目？这是因为上方部分每 10 秒自动刷新一次，而下方部分需要手动刷新。截图时，我忘了在截取前先刷新对象列表。

![图片](img_011.webp)

重新同步已成功完成。

我不想让这篇文章变得冗长乏味；接下来的其他工具和功能我会在下一篇文章中详细说明。希望这些内容对您有所帮助，就像对我一样！
