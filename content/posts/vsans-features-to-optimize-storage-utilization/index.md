---
title: "用于优化存储利用率的 vSAN 功能"
date: 2023-10-03T12:04:41Z
lastmod: 2023-10-03T12:04:41Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以通过以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在这篇博文中，我将探讨 vSAN 存储空间效率技术，以减少所需的总存储容量并最大化利用您的资源价值。我已经在之前的文章中提到过其中的一些技术，但在本文中，我将把它们整合在一起，提供一个全面的概述。

- <strong>重复数据消除（Deduplication）</strong>
- <strong>压缩（Compression）</strong>
- <strong>TRIM/UNMAP</strong>
- <strong>精简置备（Thin Provisioning）</strong>
- <strong>RAID 技术</strong>

### 重复数据消除

<strong>重复数据消除（Deduplication）</strong>是一种识别数据中重复数据块的方法，它使用哈希表指向该数据块的单个实例，从而避免多次存储相同的数据块。

![图片](img_001.webp)

在 vSAN 8 的 Express Storage Architecture (ESA) 中不提供重复数据消除功能。因此，如果您计划使用重复数据消除，应选择 Original Storage Architecture (OSA)，该架构在 vSAN 8 中也得到了支持和改进。

### 压缩

<strong>压缩（Compression）</strong>侧重于通过使用编码方法在给定量的数据内更高效地表示信息，从而优化数据存储。

![图片](img_002.webp)

在 ESA 中，<strong>压缩引擎（Compression engine）</strong>已移至 vSAN 存储堆栈的最顶层。这种设计有助于在传入写入操作进入时对其进行压缩，然后再分发到其他主机之间。该操作仅执行一次，它不仅消除了在持有该对象的其他主机上压缩数据的必要性，还减少了在网络上传输的数据量。CPU 和网络资源使用量的减少对整个集群都是有益的。

![图片](img_003.webp)

当客户机虚拟机发起写入操作时，数据一进入 vSAN 堆栈的最顶层就会立即被压缩。系统会以 512 字节的扇区大小对每个传入的 4KB 块进行评估，如果写入的数据是可压缩的，则允许以更精细的粒度级别进行数据压缩。

数据压缩可以通过 vSAN ESA 中的存储策略进行管理，因此可以按虚拟机分别启用或禁用。它默认处于启用状态，除非特定应用程序执行了自己的压缩，否则 VMware 建议保持其启用状态。

您可以在 vSAN 集群的监控选项卡中的<strong>容量（Capacity）</strong>下查看压缩率和节省的存储空间量。

![图片](img_004.webp)

### TRIM/UNMAP

TRIM 和 UNMAP 是高效管理存储空间的机制：<strong>Trim</strong> 是存储系统中的一种命令，用于标记并释放不再需要的数据块，从而提升性能和使用寿命；<strong>Unmap</strong> 是存储系统中的一种命令，用于释放和回收未使用的存储空间，常用于虚拟化环境中以实现高效的存储管理。

vSAN 能够有效识别由客户机操作系统发起的 TRIM 和 UNMAP 命令，使其能够将之前分配的存储空间回收为可用容量。假设您创建了一个存储容量为 500GB 的虚拟机。接着您安装了操作系统、各种应用程序并在其中存储数据。一年后，您决定从该虚拟机中删除一些数据（例如 200GB）。但是，即使您删除了 200GB 的数据，该虚拟机的磁盘大小仍保持在最大值 500GB。因此，这些遗留的未使用空间无法用于其他目的或供其他虚拟机使用。这正是 TRIM 和 UNMAP 功能发挥关键作用的地方。

![图片](img_005.webp)

它们有助于确保回收空间并将其提供给新数据使用，这对于长期维持 vSAN 数据存储的性能和容量至关重要。

### 精简置备

默认情况下，vSAN 以精简置备磁盘模式置备对象，该模式仅为数据存储上创建的对象分配所需的最小存储量。正如我在以下文章中所述，它可以在 vSAN 存储策略中定义为部署虚拟机时必须预留的对象大小百分比。

> [vSAN 存储策略 – 第 2 部分](https://blog.yahyazahedi.com/2023/08/14/vsan-storage-policy-part-2/)

如果您正计划采用精简置备并希望检查 vSAN 数据存储的状态，vSAN 监控中提供了一个名为“<strong>超额置备 (Oversubscription)</strong>”的选项。此选项会报告在所有精简置备的虚拟机和用户对象达到全容量使用时所需的 vSAN 容量。

![图片](img_006.webp)

它会显示所需使用量与 vSAN 总容量的比率。假设分析 (What-if analysis) 允许您确定超额置备水平，并根据所选的存储策略估算可用空间。

> vSAN 在计算超额置备时会包含所有可用虚拟机、用户对象以及存储策略开销，但不考虑 <strong>vSAN 命名空间</strong>和 <strong>交换对象 (swap objects)</strong>。

如果您希望在创建磁盘时，预先在 vSAN 数据存储内的磁盘上分配一定量的存储容量，则可以通过 vSAN 存储策略进行配置。

### RAID 技术

vSAN 提供两种数据保护机制：RAID-1 镜像跨多台主机复制数据，以确保冗余和高可用性；RAID-5/6 纠删码通过奇偶校验信息分布数据，在保持弹性的同时实现存储资源的高效利用。您可以在 vSAN 存储策略中配置这些设置以及其他虚拟机存储需求。

> [vSAN 存储策略 – 第 1 部分](https://blog.yahyazahedi.com/2023/08/06/vsan-storage-policy-part-1/)

RAID-1（镜像）使用更多磁盘空间来存储对象的冗余副本，但它在访问这些对象时提供更好的性能。另一方面，RAID-5/6（纠删码）使用的磁盘空间较少，但性能相对有所降低。然而，在 <strong>vSAN ESA</strong> 中，您可以实现 <strong>以 RAID-1 的性能享受纠删码的高效率！</strong> 这看似难以置信，但这是由于新架构（<strong>Express Storage Architecture</strong>）处理 I/O 的创新方式所带来的。

vSAN ESA 还引入了<strong>自适应 RAID-5 纠删码</strong>，可根据集群规模创建<strong>优化的 RAID-5 格式</strong>。如果集群中的主机数量少于 6 台，vSAN 会创建 <strong>RAID-5 (2+1) 格式</strong>。如果主机数量大于 6 台，vSAN 则使用 <strong>RAID-5 (4+1)</strong> 格式。

![图片](img_007.webp)

因此，我们有两种方案可选：2+1 和 4+1。您可能会好奇，为什么在 4+1 方案中集群至少需要 6 台主机。之所以有此要求，是因为在随后的主机维护模式期间或发生故障时，必须至少有一台额外的主机来维持推荐的弹性级别。

> 如果您扩容或缩减集群，格式将在发生变更后的 24 小时内自动重新调整。

### 参考资料：

https://core.vmware.com/blog/vsan-8-compression-express-storage-architecture

https://core.vmware.com/blog/adaptive-raid-5-erasure-coding-express-storage-architecture-vsan-8

https://core.vmware.com/resource/vsan-space-efficiency-technologies

https://core.vmware.com/blog/raid-56-performance-raid-1-using-vsan-express-storage-architecture
