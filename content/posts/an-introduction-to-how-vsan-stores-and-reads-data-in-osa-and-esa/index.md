---
title: "vSAN 在 OSA 与 ESA 中如何存储和读取数据简介"
date: 2023-02-27T15:19:55Z
lastmod: 2023-02-27T15:19:55Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "vSAN ESA"]
---

在这篇文章中，我将解释 vSAN 如何在 OSA（<strong>原始存储架构</strong>）和 ESA（<strong>快速存储架构</strong>）中存储和读取数据，以加深对 vSAN 的理解。我们将先从早期的 OSA 开始，然后再探讨较新的 ESA，内容涵盖数据处理和存储方面。

OSA 架构既可以配置为<strong>混合（hybrid）</strong>模式，也可以配置为<strong>全闪存（all-flash）</strong>模式。一个磁盘组最多包含一个闪存缓存盘和多达七个容量设备，为 vSAN 集群同时提供性能和容量。当缓存和容量设备均为 SSD 时，即为全闪存配置。需要注意的是，每台主机最多限制为五个磁盘组，这意味着每台 ESXi 主机最多可为 vSAN 集群贡献 35 个容量盘和 5 个闪存盘，总计支持 40 个磁盘设备。请牢记，只有提供给容量层的硬盘和闪存设备才会计入 vSAN 数据存储的容量。

下图展示了配置为<strong>混合</strong>模式的 vSAN 集群中的一台 ESXi 主机，其缓存层有一个 SSD，容量层有七个机械硬盘。

![图片](img_001.webp)

下图展示了配置为<strong>全闪存</strong>模式的 vSAN 集群中的一台 ESXi 主机。该配置包括缓存层的一个 SSD，以及容量层的另外七个 SSD 磁盘。

![图片](img_002.webp)

全闪存配置将缓存层专门用于<strong>写缓存</strong>（写缓冲），而不是读缓存。这是因为两个层级都由 SSD 设备构成，容量层本身就可以高效处理读取操作。然而在混合配置中，缓存层既用作读缓存，也用作写缓冲区。发生<strong>缓存命中</strong>时，读缓存有助于降低 I/O 读取延迟。

<strong>什么是缓存命中？</strong>

当请求的磁盘块是从缓存层而不是机械设备中读取时，就会发生缓存命中。但是，如果请求的块不存在于缓存层中，则从机械设备读取它需要花费更多时间。

![图片](img_003.webp)

在<strong>混合配置</strong>中，如果磁盘组收到了对当前不在缓存中的块的读取请求，系统就需要在容量层中查找该块。找到该块后，应将其保存在缓存层中以备后续请求使用，并将响应返回给虚拟机。

![图片](img_004.webp)

每当磁盘组收到写入请求时，该请求会<strong>首先</strong>定向到缓存，然后由缓存确认该请求，因此您获得的是缓存设备写入速度级别的性能。混合配置将其缓存的 <strong>70%</strong> 分配用于读取，其余 <strong>30%</strong> 用于缓冲写入操作。

在<strong>全闪存配置</strong>中，尽管写入请求的处理方式与混合配置相同，但读取请求不会访问缓存层，因为两个层级都由 SSD 设备构成，容量层即可高效处理读取。因此，整个缓存层完全分配用于写缓冲目的。

vSAN 在<strong>原始架构</strong> (OSA) 下的行为与在<strong>新架构</strong> (ESA) 下的行为有所不同。这就引出一个问题：为什么我们需要一种新架构？本质上，原始架构在过去几年中表现优异，但随着技术的进步以及像 TLC 和 QLC 闪存设备这类新型存储设备的出现，瓶颈已从存储层转移到了涵盖 vSAN 的上层。因此，需要一种新架构来满足效率、高性能、可扩展性等新要求。请记住，此架构至少需要<strong>四块 NVMe TLC</strong> 设备。<strong>目前不支持 QLC。</strong>

![图片](img_005.webp)

新架构通过使用单层池超越了磁盘组、缓存层和容量层等传统概念，允许用户将存储设备分配给集中式“<strong>存储池</strong>”，其中每个设备都为 vSAN 同时贡献<strong>容量和性能</strong>。因此，与之前的架构不同，vSAN 能够增强驱动器可维护性，改善数据可用性管理，并最终通过同时使所有磁盘受益来降低成本。该架构将<strong>受支持的存储设备数量限制</strong>从 vSAN 转移到了更底层（物理服务器）。

![图片](img_006.webp)

新架构基于原始架构构建，并在其上添加了一个新层。vSAN 栈中添加了新的日志结构层（<strong>vSAN 日志结构文件系统</strong>，即 vSAN LFS），它能够快速、高效地摄取新数据，同时为高效率的完整条带写入做好数据准备。vSAN LFS 还使 vSAN 能够以高效且可扩展的方式存储元数据。vSAN LFS 可以在不牺牲任何性能的情况下以具备弹性且高空间利用率的方式写入数据；此外还引入了全新的优化日志结构对象管理器（<strong>vSAN 日志结构对象管理器</strong>，即 vSAN LSOM）和数据结构来存储写入有效负载，同时最大限度地减少元数据所需的开销。它具有高度并行性，且构建高效，无需连接即可向设备发送数据。

![图片](img_007.webp)

vSAN LFS 通过执行多项操作来处理传入的写入，例如<strong>摄取</strong>、<strong>合并</strong>、与元数据进行<strong>打包</strong>，以及写入与对象关联的持久日志。该持久日志位于对象内数据结构的新分支上，称为“<strong>性能分支</strong>”（performance leg）。在收到打包好的数据后，持久日志会立即向客户机虚拟机发送写入确认，以最大限度地减少延迟。为了实现最佳的写入性能，性能分支以组件的形式在多个主机之间以<strong>镜像</strong>方式存储。

一旦形成<strong>完整条带</strong> (512KB)，数据便会传输到<strong>容量分支</strong>（capacity leg），并且元数据会被高效地重新组织并存储在元数据日志中。容量分支采用 RAID-5 或 RAID-6，可提供最佳的空间利用率，但它与性能分支相比并不是使用<strong>不同的闪存设备</strong>类别。性能分支和容量分支都属于同一个存储池。

<strong>链接</strong>

https://blogs.vmware.com/virtualblocks/2019/04/18/vsan-disk-groups/

https://core.vmware.com/blog/introduction-vsan-express-storage-architecture

https://core.vmware.com/blog/raid-56-performance-raid-1-using-vsan-express-storage-architecture

https://www.yellow-bricks.com/2022/11/29/vsan-8-0-esa-dude-where-my-vsan-disk-group/
