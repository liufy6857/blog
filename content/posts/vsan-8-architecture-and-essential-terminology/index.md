---
title: "vSAN 8：架构与核心术语"
date: 2023-07-06T13:03:34Z
lastmod: 2023-07-06T13:03:34Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多学习目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

正如在[上一篇博文](https://blog.yahyazahedi.com/2023/06/30/vsan-and-its-role-in-virtualized-environments/)中所述，vSAN（即 VMware vSAN）是一种作为 ESXi Hypervisor 一部分运行的软件定义存储解决方案。它作为一种<strong>内核级（kernel-level）</strong>、<strong>基于对象（object-based）</strong>的存储解决方案运行，能够按虚拟机级别提供<strong>存储功能（storage capabilities）</strong>。它通过聚合主机集群的本地或直连容量设备来创建一个共享存储池，然后在 vSAN 集群中的所有主机之间进行共享。通过消除对外部共享存储的需求，vSAN 简化了存储配置和虚拟机置备流程。

自 2014 年正式发布以来，vSAN 主要依赖于原有存储架构（Original Storage Architecture，简称 OSA），该架构旨在配合当时盛行的 SATA/SAS 设备提供高性能存储。在 OSA 中，每个向 vSAN 数据存储提供存储设备的主机都必须提供至少一个用于闪存缓存的设备以及至少一个用于容量的设备。这些设备组成一个或多个磁盘组（disk group），每个磁盘组包含一个闪存缓存设备和一个或多个用于持久化存储的容量设备。每台主机配置多个磁盘组的能力使企业能够最大化性能和容量。

![图片](img_001.webp)

然而，随着硬件技术的飞速发展，VMware 意识到需要引入一种新架构来充分发挥现代存储设备的潜力。随着 vSAN 8 的推出，vSAN 中增加了一种名为 vSAN 快速存储架构（Express Storage Architecture，简称 ESA）的全新可选架构。ESA 是一种旨在以全新的效率、可扩展性和性能水平处理和存储数据的替代架构。在 ESA 中，vSAN 声明的所有存储设备都同时提供容量和性能。每个主机被 vSAN 声明的存储设备共同构成一个存储池，代表该主机向 vSAN 数据存储提供的缓存和容量总和。

ESA 的一个显著优势在于能够释放现代硬件的潜力，特别是基于 NVMe 的高性能 TLC 闪存设备。通过优化对此类设备的支持，ESA 确保企业能够充分利用其存储基础架构的潜力，从而提升性能和可扩展性。这种架构上的演进使 vSAN 能够适应企业不断变化的存储需求，并提供了根据特定要求量身定制架构的灵活性。

在这篇博文中，我将深入探讨这两种架构，并为您提供有效使用 vSAN 所需的基本术语

![图片](img_002.webp)

![图片](img_003.webp)

### vSAN 原有存储架构（Orginal Storage Architecture）

vSAN 原有存储架构提供<strong>两种主要配置</strong>：将闪存设备与机械磁盘相结合的<strong>混合配置（hybrid configuration）</strong>，以及在缓存层和容量层均采用闪存技术的<strong>全闪存配置（all-flash configuration）</strong>。

在<strong>混合配置</strong>中，基于服务器的<strong>闪存设备</strong>用于创建<strong>缓存层（cache layer）</strong>以优化性能。同时，<strong>机械磁盘</strong>用于提供<strong>容量（capacity）</strong>和持久数据存储，确保在性能和存储容量之间取得平衡。这种组合为各种工作负载提供了企业级性能和高弹性存储平台。

![图片](img_004.webp)

另一方面，<strong>全闪存配置</strong>在<strong>缓存</strong>和<strong>容量</strong>层均使用<strong>闪存设备</strong>，可提供更高水平的性能和响应能力。通过在整个系统中使用闪存存储，vSAN 能够为严苛的应用提供卓越的性能。

可以在现有主机集群上或在创建新集群时激活 vSAN，从而为各种部署方案提供灵活性。为实现最佳性能，建议确保集群内的所有 ESXi 主机具有相似或相同的配置（包括存储设置）。提供存储的主机上的设备会构成一个或多个<strong>磁盘组（disk group）</strong>（在上图中，可以看到每台主机贡献了两个磁盘组）。<strong>一个磁盘组</strong>包含<strong>一个闪存缓存设备</strong>和 <strong>1 到 7 个用于持久存储的容量设备</strong>。根据所选配置的不同，容量设备既可以是闪存设备，也可以是机械磁盘。

在<strong>混合配置</strong>中，vSAN 中的缓存设备具有双重用途，既充当<strong>读取缓存</strong>（占用缓存设备容量的 70%），又充当<strong>写入缓冲区</strong>（占用缓存设备容量的 30%）。当读取缓存中存在某个数据块时，vSAN 会直接从中检索数据以满足读取请求。但是，如果发生读取未命中且在读取缓存中未找到该数据块，vSAN 将从容量层检索数据并提供给发出请求的应用程序。这样可确保高效利用缓存设备，并最大限度地减少为执行读取操作而访问较慢容量层的需求。

在<strong>全闪存配置</strong>中，<strong>整个缓存设备</strong>完全专用于<strong>写入缓冲</strong>。与混合配置不同，此时<strong>没有读取缓存</strong>可用。如果请求的数据块存在于写入缓冲区中，vSAN 会直接从中响应请求。但是，如果在写入缓冲区中未找到该数据块，vSAN 则从容量层读取数据。由于容量层全部由闪存存储组成，且闪存存储相比传统硬盘能提供更快的读取速度，因此为读取操作访问容量层所产生的影响微乎其微。

通过优化缓存设备的利用率并充分发挥闪存存储的性能优势，vSAN 中的混合配置和全闪存配置均旨在为应用程序提供高效且响应迅速的数据访问，同时兼顾成本效益与性能需求。

### vSAN Express Storage Architecture

如前所述，vSAN ESA（<strong>Express Storage Architecture</strong>）是 vSAN 8 中引入的一种全新可选架构。与早期 vSAN 版本中使用的旧存储架构（OSA）相比，vSAN ESA 在效率、可扩展性和性能方面都取得了显著飞跃。

需要注意的是，vSAN ESA（Express Storage Architecture）并非旨在<strong>取代现有的 vSAN 架构</strong>（该架构现称为 vSAN 原始存储架构，即 Original Storage Architecture，简称 OSA）。相反，vSAN ESA 是一种构建在现有 vSAN 架构之上的备选架构。此外，vSAN ESA 提供了多项升级，使 vSAN 能够充分利用最新的服务器硬件（基于 NVMe 的闪存设备）和协议，从而带来更强大的功能和更卓越的性能。

![图片](img_003.webp)

正如在上图中所见，新架构通过采用单层存储池，打破了磁盘组、缓存层和容量层等传统概念；这使得 vSAN 声明的所有存储设备现在都能同时贡献容量和性能，并构成<strong>一个存储池</strong>。因此，与之前的架构不同，vSAN 能够同时惠及所有磁盘，从而增强磁盘的可维护性、改进数据可用性管理并最终降低成本。所以，该架构将<strong>支持的存储设备数量上限</strong>从 vSAN 层面转移到了更底层的层面（主机配置）。

这一新架构彻底改变了数据处理与存储方式。它在原有架构的基础上增加了一层，称为 <strong>vSAN 日志结构文件系统 (LFS)</strong>，能够快速、高效地处理传入数据，同时优化数据以实现高效存储。<strong>vSAN LFS</strong> 还确保了高能效且可扩展的元数据存储。<strong>vSAN LFS</strong> 在不牺牲性能的前提下，以高弹性且节省空间的方式写入数据。此外，全新的经过优化的日志结构对象管理器 (<strong>vSAN Log-Structured Object Manager</strong>) 和数据结构在最小化元数据开销的同时，实现了向设备并行且高效地传输数据。

![图片](img_005.webp)

有关这两种架构在数据读取和存储方面的差异的更多信息，请阅读以下文章。

> [了解 vSAN 在 OSA 和 ESA 中如何存储和读取数据](https://blog.yahyazahedi.com/2023/02/27/an-introduction-to-how-vsan-stores-and-reads-data-in-osa-and-esa/)

### vSAN 数据存储 (vSAN Datastore)

在群集上启用 vSAN（无论是 ESA 还是 OSA）后，都会创建一个 <strong>vSAN 数据存储 (vSAN datastore)</strong>，它与 Virtual Volume、VMFS 和 NFS 一起显示为另一种数据存储类型。需要注意的是，vSAN 提供了群集中所有主机均可访问的单一数据存储。在 OSA 架构中，<strong>只有用于容量的磁盘和闪存设备</strong>才会<strong>贡献给</strong> vSAN 数据存储，但在 ESA 中，<strong>所有磁盘都会贡献给</strong> <strong>vSAN 数据存储</strong>。在 vCenter Server 中，vSAN 数据存储的存储特征体现为一组功能集，可在为虚拟机定义<strong>存储策略 (storage policies)</strong>时使用。这些策略可帮助 vSAN 根据虚拟机的特定需求确定其最佳置放位置。

![图片](img_006.webp)

### 对象和组件 (Object and Component)

如前所述，vSAN 是一种<strong>基于对象的存储 (object-based storage)</strong>，这意味着以对象的形式存储和管理数据，但<strong>什么是对象？</strong>
它是 vSAN 中最小的可管理数据单元，允许我们以<strong>特定的块大小</strong>、<strong>保护级别</strong>和<strong>条带大小</strong>来存储数据。例如，每个 VMDK 都作为一个对象，您可以为每个单独的 VMDK 定义块大小、保护级别和条带大小。为了更好地理解这个概念，让我们来看看一个典型的虚拟机及其包含的文件。
数据存储中的典型虚拟机包含以下文件：

- <strong>.vmx</strong>：虚拟机配置文件
- <strong>.nvrm</strong>：虚拟机 BIOS 或 EFI 配置
- .<strong>log</strong>：虚拟机日志文件
- <strong>.vmdk</strong>：虚拟机磁盘特征文件
- <strong>-flat.vmdk</strong>：虚拟机数据磁盘
- <strong>.vswp</strong>：虚拟机交换文件
- <strong>.delta-vmdk</strong>：拍摄虚拟机快照时创建的此类 VMDK。
- <strong>.mem</strong>：虚拟机分页备份文件（如果快照包含内存选项）。

此处未提及其他虚拟机文件，但您可以在[此链接](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vm_admin.doc/GUID-CEFF6D89-8C19-4143-8C26-4B6D6734D2CB.html)中找到有关它们的更多信息。现在，让我们将 VMDK、MEM 和 SWAP 文件等每个大文件视为独立的对象，而较小尺寸的文件将组合在一起形成一个称为 <strong>VM Home</strong> <strong>Namespace</strong>（虚拟机主目录命名空间）的新对象。因此，当前的对象列表如下：

- <strong>VM 主命名空间 (VM Home Namespace)</strong>：存放虚拟机所有小文件的目录，包括 .nvram、.vmsd、.vmx、.vmx-*、.vswp、.log 和 .hlog 文件。
- <strong>VMDK</strong> <strong>对象 (Objects)</strong>：存储虚拟机硬盘驱动器内容的虚拟机磁盘。
- <strong>VM 交换 (VM Swap)</strong> <strong>对象 (Objects)</strong>：在虚拟机开机且其内存未预留时创建。
- <strong>快照增量 VMDK (Snapshot Delta VMDK)</strong> <strong>对象 (Objects)</strong>：在拍摄虚拟机快照时创建该类型的对象。
- <strong>内存 (Memory)</strong> <strong>对象 (Objects)</strong>：如果在创建快照或挂起虚拟机时选择了内存快照，则会创建内存对象，它们被标识为 .vmem 文件。
- <strong>iSCSI 相关对象</strong>
- <strong>vSAN 文件共享相关对象</strong>
- <strong>vSAN 性能数据对象</strong>

在讨论了什么是对象之后，了解<strong>每个对象</strong>都是由<strong>一个或多个组件 (Components)</strong>组成这一点非常重要。这些组件本质上是对象数据块的<strong>副本 (replicas)</strong>或<strong>分段 (segments)</strong>。换句话说，组件代表构成对象的实际数据块或数据块副本。

在 vSAN 集群中，组件存储在各个独立的主机上。一个对象拥有的组件数量会因配置的 <strong>vSAN 存储策略</strong> 而异。存储策略决定了该对象所需的数据保护和可用性级别。例如，如果对象的大小大于 255GB，vSAN 会自动将其划分为多个组件；或者根据你在存储策略中选择的保护级别，可能会涉及更多组件。我将在稍后阶段（存储策略部分）详细解释这些组件以及它们如何存储在 vSAN 数据存储中。

![图片](img_007.webp)

### 存储策略 (Storage Policy)

我之前提到过，在使用 vSAN 时，vSAN 数据存储的存储特性表现为一组功能集。这些功能允许你通过<strong>策略</strong>为虚拟机定义<strong>存储需求</strong>。这些策略在决定诸如<strong>性能</strong>和<strong>可用性</strong>等因素方面起着至关重要的作用。

vSAN 确保 vSAN 数据存储上的所有虚拟机都至少分配有一个存储策略。如果你在部署期间未指定策略，vSAN 会自动应用默认策略，其设置包括<strong>允许的故障数 (Failures to tolerate) 为 1</strong>、<strong>每个对象单个磁盘条带</strong>以及<strong>精简置备的虚拟磁盘</strong>。然而，强烈建议定义自己的存储策略，即使它们与默认策略的要求相同。这种做法可确保获得最佳效果，并允许你根据特定需求自定义策略。

![图片](img_008.webp)

通过定义自己的存储策略，你可以更好地控制虚拟机的性能和可用性。你可以根据工作负载需求定制策略，综合考虑冗余度、磁盘条带化和置备选项等因素。我将在后续阶段更详细地解释存储策略。

### 重复数据删除和压缩 (Deduplication and Compression)

我在[上一篇文章](https://blog.yahyazahedi.com/2023/06/30/vsan-and-its-role-in-virtualized-environments/)中提到的特性之一是 vSAN 能够利用<strong>高级缓存和数据本地化</strong>技术来提供高性能存储。vSAN 为实现这一目标所采用的一项技术就是<strong>重复数据删除</strong>和<strong>压缩</strong>。vSAN 结合了重复数据删除和压缩技术，以减少存储占用空间并优化资源利用率。<strong>重复数据删除可消除冗余数据</strong>，而<strong>压缩可缩减数据块的大小</strong>。这些特性有助于提高可用容量并改善整体系统性能。

![图片](img_009.webp)

### RAID-1（镜像）和 RAID-5/6（纠删码）

vSAN 提供了不同的数据保护机制。RAID-1 镜像跨多个主机复制数据，以确保冗余和高可用性。RAID-5/6 纠删码通过奇偶校验信息对数据进行分布存储，在保持韧性的同时实现存储资源的高效利用。

![图片](img_010.webp)

### 总结

了解 VMware vSAN 的基本术语，对于有效管理并最大化发挥这款强大软件定义存储解决方案的优势至关重要。在本文及上一篇文章中，我探讨了诸如软件定义数据中心、软件定义存储、VMware vSAN、磁盘组、存储池、对象、基于策略的管理等关键术语。掌握了这些知识，您将能更好地继续阅读本系列指南。在下一篇文章中，我将详细介绍 vSAN 的部署类型。敬请关注后续关于 VMware vSAN 及其他前沿技术的深入探讨文章。

参考资料：

https://core.vmware.com/blog/introduction-vsan-express-storage-architecture

https://core.vmware.com/resource/vmware-vsan-design-guide

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-planning/GUID-18F531E9-FF08-49F5-9879-8E46583D4C70.html
