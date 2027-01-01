---
title: "Synology DS620Slim 存储池配置"
date: 2020-05-18T10:00:55Z
lastmod: 2020-05-18T10:00:55Z
categories:
  - "storage"
tags: ["存储", "Synology", "NAS"]
---

作为专门介绍 Synology [NAS 解决方案](https://synology.com)系列文章的一部分，本文主要聚焦于 [Synology DS620Slim](https://domalab.com/tag/synology-ds620Slim) 存储池（Storage Pool）的配置。存储池本质上是同一配置下磁盘的逻辑组合。它构成了构建在存储池之上的后续逻辑结构（例如存储卷和 LUN）的基础。最终，LUN 作为物理存储呈现，VMware vSphere Hypervisor 和其他常规操作系统可对其进行访问，以创建并分配所需的存储空间。例如，创建 VMware 数据存储（Datastore）或物理存储来为操作系统创建磁盘卷。一切都是软件定义的。这意味着在需要时添加、移除或更换磁盘是一个非常简单的过程，例如用于扩容或更换老化损坏的驱动器。存储池负责处理这些方面，并在正确配置后为面向应用程序和操作系统提供透明的存储访问。本文旨在介绍 Synology DS620Slim 存储池的配置步骤，并提供 LUN 以创建多个 VMware 数据存储。

## Synology DS620Slim 存储池

配置 Synology DS620Slim 存储池的步骤非常简单，而且大部分都是向导式的。这意味着整个设置过程只需在后续屏幕上点击几次即可完成。正如预期的那样，可以从“控制面板”（Control Panel）启动“存储空间管理员”（Storage Manager），或者更快捷地从开始菜单中选择链接：开始菜单 > 存储空间管理员 > 存储池。在继续操作之前，建议将 NAS 设备更新到[最新固件](https://domalab.com/update-synology-nas/)。在此情况下，更新过程同样是向导式的，非常易于操作。

本示例仅使用 SSD 磁盘作为存储池的一部分。随着成本的降低，投资 SSD 相比传统 SATA 硬盘是更明智的选择。如果有 SATA 磁盘可用甚至确有需求，也可以配置 SSD 缓存作为“性能层”，以加快对热点数据的访问。当存储池本身已运行在 SSD 存储上时，SSD 缓存将被禁用。下一步是单击“创建”（Create）以启动存储池组的建立。

![domalab.com DS620Slim Storage Pool](img_001.webp)

如果 DS620Slim 存储池需要支持多个存储卷，那么关于“较高灵活性”（Higher Flexibility）的第二个选项是最佳选择。在本文的特定场景中，仅创建一个存储卷。该卷将承载挂载给 VMware vSphere 基础架构的各个 LUN。因此，第一个选项“更佳性能”（Better Performance）最为合适。

![domalab.com DS620Slim Storage Pool](img_002.webp)

在下一个屏幕中，可以选择 DS620Slim 存储系统用于在不同物理磁盘之间创建和管理条带的 RAID 类型。根据实际安装并识别到的驱动器数量，下拉菜单中将仅提供适用的 RAID 类型。考虑到实际安装的驱动器数量（3 块）以及读多写少的工作负载类型，RAID 5 在容错能力和性能之间提供了良好的平衡。当然，通过[备份](https://domalab.com/tag/veeam-backup-and-replication/)保护数据，可以在单块磁盘损坏甚至整个 RAID 无法恢复时确保数据安全无虞。

![domalab.com DS620Slim Storage Pool](img_003.webp)

下一步是选择将成为存储池一部分的已安装驱动器。如下方屏幕截图所示，第 3 块磁盘位于位置 6（盘位编号）。DS620Slim 支持驱动器热插拔。

![domalab.com DS620Slim Storage Pool](img_004.webp)

在下一个屏幕中，只需确认接受并让 NAS 开始擦除驱动器的内容即可。该操作不可逆，因此务必确认并选择正确的驱动器！

![图片](img_005.webp)

此时，DS620Slim 存储系统已具备使用 RAID 5 格式化创建磁盘池以实现数据冗余所需的信息。它还会显示总容量。在由 3 块各 1 TB 的磁盘组成的 RAID 5 中，始终有一块磁盘用于数据奇偶校验，可用容量总计为 2 TB。当然，这种类型的 RAID 最多可承受一块磁盘发生故障。好消息是，DS620Slim 最多提供 6 个盘位。这意味着如果需要应对多块磁盘同时发生故障的恢复需求，还可以使用其他 RAID 类型。

![domalab.com DS620Slim Storage Pool](img_006.webp)

确认设置后，DS620Slim 存储系统便会创建并格式化存储池（Storage Pool）。此操作将在后台进行，在此期间仍可正常运行其他应用程序。根据已安装的 RAM 内存大小和驱动器总容量，该操作可能会更快完成。无论如何，DS620Slim 还允许扩展额外的 RAM 内存。官方支持最高 6 GB 内存，也可以通过[扩展插槽添加更高容量的内存](https://domalab.com/synology-ds620slim/)。

![图片](img_007.webp)

访问“存储空间管理员”（Storage Manager）>“存储池”（Storage Pool）页面即可查看当前进度。

![domalab.com DS620Slim Storage Pool](img_008.webp)

## 总结

DS620Slim 存储池的配置过程非常简单直观。当混合使用 SATA 硬盘和 SSD 磁盘时，它甚至允许创建和管理 SSD 缓存层。而在纯 SSD 驱动器环境下，该选项自然会被禁用。考虑到最新的技术趋势、成本和性能，投资最新规格是明智之选。整个过程均基于向导引导，并支持极其简便地更换驱动器（在驱动器发生故障时）以及添加新驱动器来扩展容量。所选的 RAID 类型将格式化并扩展存储池，以容纳新的数据条带。存储池还支持数据清理（Data Scrubbing）和 RAID 重新同步速度限制（RAID ReSync speed limits）等额外配置，这些将在后续的专题文章中进行介绍。

![domalab.com DS620Slim Storage Pool](img_009.webp)
