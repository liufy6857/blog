---
title: "Synology DS620Slim 存储卷配置"
date: 2020-05-19T10:00:12Z
lastmod: 2020-05-19T10:00:12Z
categories:
  - "storage"
tags: ["存储", "Synology", "NAS"]
---

Synology DS620Slim 的卷（Volume）配置是一个简单的过程，通常紧跟在配置[存储池 (Storage Pool)](http://domalab.com/synology-ds620slim-storage)之后进行。卷是 [Synology](https://www.synology.com/en-global/products/DS620slim) 用于定义可分配给 iSCSI LUN 或其他文件系统（如 SMB 共享）的“物理”空间的逻辑或软件构造。在本例中，创建 Synology DS620Slim 卷是为了支持物理 LUN，以便 VMware vSphere 能够进行连接并创建 iSCSI 数据存储（Datastore）。卷的大小可以根据需求随时更改，不过根据可预见的未来提前规划所需空间、并在必要时进行扩容始终是一个好习惯。

## Synology DS620Slim 卷设置

本文是关于 [Synology DS620Slim](https://domalab.com/tag/synology-ds620Slim) 系列文章的一部分，并假设存储池（Storage Pool）已创建完毕。可以通过“存储管理器 (Storage Manager) > 卷 (Volume) > 新增 (Create)”来创建 Synology DS620 卷。在此场景下，只有“自定义 (Custom)”选项可用，因为所有已安装的驱动器都已作为现有 RAID 的一部分归属于存储池。若有未使用的驱动器，则可选择默认选项。

![domalab.com Synology DS620Slim Volume](img_001.webp)

按照之前的说明，下一步是选择一个现有的存储池。

![domalab.com Synology DS620Slim Volume](img_002.webp)

此时会显示所选存储池的主要详细信息，如果确认无误，直接进入下一个界面即可。

![domalab.com Synology DS620Slim Volume](img_003.webp)

在此步骤中，可以为 Synology DS620Slim 卷输入描述并设置大小。该值以 GiB 为单位。用户可以在此处选择仅使用存储池中的一部分可用空间，稍后再编辑/增加此数值。例如，仅使用一半的空间可以为其他用途（如 SMB 或 NFS 存储）预留创建另一个卷的空间。本次部署将使用存储池中的最大可用空间，即 1853 GiB，约合 2 TB 扣除初始 RAID 设置所占空间后的容量。

![图片](img_004.webp)

另一个重要的设置是用于格式化 Synology DS620Slim 卷的文件系统。在撰写本文时，可用选项为 Btrfs 和 ext4。尽管后者是一种尤其在 Linux 系统中广泛使用的健壮文件系统，但前者在存储层面上提供了非常实用的高级功能，例如快照、复制等。

![domalab.com Synology DS620Slim Volume](img_005.webp)

此时将进入最后一个界面以检查并确认设置。

![图片](img_006.webp)

创建新的 Synology DS620Slim 卷速度非常快，只需片刻即可上线。此时便可以开始创建用于托管 VMware 数据存储的 iSCSI LUN Target。

![domalab.com Synology DS620Slim Volume](img_007.webp)

如果需要更改存储卷的已选设置，只需在“动作 (Action)”菜单中编辑设置即可。例如分配的大小以及“记录文件访问时间频率 (Record file access frequency)”。默认设置为“每天 (Daily)”，同时还支持“每月 (Monthly)”和“从不 (Never)”等选项。在为繁忙或大型卷提升存储复制性能时，可能会用到这些设置。

![图片](img_008.webp)

基于 SSD 存储池构建的存储卷还有另一个实用功能是“SSD TRIM”。该例程支持计划运行，可改善读写性能并延长 SSD 寿命，使驱动器的访问更加高效。不过在某些场景下无法启用 SSD TRIM，其中包括块级（block-level）iSCSI LUN。

![图片](img_009.webp)
