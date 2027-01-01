---
title: "逻辑卷管理 LVM"
date: 2021-04-04T18:16:00+08:00
lastmod: 2022-04-18T09:55:00+08:00
categories:
  - "storage"
tags: ["Linux", "LVM", "逻辑卷", "存储"]
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/14616684.html"
---
## LVM 层级

![图片](img_001.webp)

## LVM 架构

![图片](img_002.webp)

- PP：物理分区（Physical Partition），如硬盘的分区、RAID 分区。
- PV：物理卷（Physical Volume），是 PP 的 LVM 抽象，它维护了 PP 的结构信息，是组成 VG 的基本逻辑单元，一般一个 PV 对应一个 PP。
- PE：物理扩展单元（Physical Extends），每个 PV 都会以 PE 为基本单元划分。
- VG：卷组（Volume Group），即 LVM 卷组，它可由一个或数个 PV 组成，相当于 LVM 的存储池。
- LE：逻辑扩展单元（Logical Volume），组成 LV 的基本单元，一个 LE 对应一个 PE。
- LV：逻辑卷（Logical Volume），它建立在 VG 之上，文件系统之下，由若干个 LE 组成。

## LVM 原理

![图片](img_003.webp)

- LVM（Logical Volume Manager）：是 Linux 中一个硬盘系统工具
- LVM 在每个物理卷（PV）头部都维护了一个 MetaData，叫做卷组描述域（VGDA，Volume Group Description Area），每个 VGDA 中都包含了整个 VG（Volume Group）的信息，包括每个 VG 的布局配置、PV 的编号、LV 的编号，以及每个 PE 到 LE 的映射关系。同一个 VG 中的每个 PV 头部的信息是相同的，这样有利于发生故障时进行数据恢复。
- LVM 对上层文件系统提供 LV 层，隐藏了操作细节。对文件系统而言，对 LV 的操作与原先对 Partition 的操作没有差别。当对 LV 进行写入操作时，LVM 定位相应的 LE，通过 PV 头部的映射表，将数据写入到相应的 PE 上。
- LVM 实现的关键在于在 PE 和 LE 间建立映射关系，不同的映射规则决定了不同的 LVM 存储模型。LVM 支持多个 PV 的 Stripe 和 Mirror，这点和软 RAID 的实现十分相似。
- LVM 对上层文件系统提供抽象层，隐藏了操作细节，对文件系统而言，对 LV 的操作与原先对分区（ Partition）的操作没有差别。当对 LV 进行写入操作时，LVM 定位相应的 LE，通过 PV 头部的映射表，将数据写入到相应的 PE 上。

## LVM 优缺点

- 优点：
  - 文件系统可以跨多个磁盘，因此大小不会受物理磁盘的限制。
  - 可以在系统运行状态下动态地扩展文件系统大小。
  - 可以增加新磁盘到 LVM 的存储池中。
  - 可以以镜像的方式冗余重要数据到多个物理磁盘上。
  - 可以很方便地导出整个卷组，并导入到另外一台机器上。
- 缺点：
  - 在从卷组中移除一个磁盘时必须使用 reducevg，否则会出问题。
  - 当卷组中的一个磁盘损坏时，整个卷组都会受影响。
  - 仅支持有限个文件系统类型的减小操作（ext3 不支持减少文件系统大小的操作）。
  - 因为加入了额外的操作，存储性能会受影响（使用 Stripe 的情况另当别论）

## LVM 实验

### 实验说明

参考：https://www.linuxprobe.com/linux-lvm.html

测试在 Linux 中创建和管理 LVM 卷。

1. 在一个硬盘上创建多个逻辑卷，然后将它们挂载在/lvm-mount 目录
2. 对创建好的卷调整大小
3. 用另一块硬盘增加额外的卷到 LVM 中

### 实验环境

- CentOS 7
- 系统盘 20G
- 添加一块 5G 的硬盘
  ![图片](img_004.webp)

### 准备磁盘分区（PP）

- 创建 3 个 1GB 分区
- 分区需要使用“8e”类型（用于创建逻辑卷）
  ![图片](img_005.webp)
- 重复上述，实现如下
  ![图片](img_006.webp)
- 保存更改，并 fdisk-l 查看
  ![图片](img_007.webp)
- 同步分区结果
  ![图片](img_008.webp)

### 准备物理卷（PV）

刚创建的分区是用来存储物理卷（PV）的，LVM 可以使用不同大小的物理卷。

- 创建物理卷（PV）
  ![图片](img_009.webp)
- 查看创建好的物理卷（PV），两种办法：pvs、pvdisplay
  ![图片](img_010.webp)
  ![图片](img_011.webp)
- 删除物理卷（PV）（示范，实验中不要删除）
  ![图片](img_012.webp)

### 准备卷组（VG）

- 使用/dev/sdb1，/dev/sdb2，/dev/sdb3 创建名为“volume-group”
  ![图片](img_013.webp)
- 删除卷组，vgremove volume-group

### 创建逻辑卷（LV）

- 创建一个名为“LV1”的逻辑卷，大小为 100M，使用上面创建卷组的空间
  ![图片](img_014.webp)
  ![图片](img_015.webp)
- 使用逻辑卷，格式化，挂载
  ![图片](img_016.webp)
  ![图片](img_017.webp)
- 若要永久挂载需要写入/etc/fstab 中，参考：https://www.cnblogs.com/Skybiubiu/p/14616246.html
  ![图片](img_018.webp)
- 删除逻辑卷，先取消挂载 umount /mnt/lvm-mount，再删除逻辑卷 lvremove /dev/volume-group/LV1
  ![图片](img_019.webp)

### 扩展 LVM 卷

- 卸载逻辑卷
- 重新设置大小
- 检查磁盘错误
- 拓展文件系统
- 重新挂载逻辑卷
  ![图片](img_020.webp)

### 缩减 LVM 卷

- 卸载逻辑卷
- 检查磁盘错误
- 缩小文件系统，更新 ext4 信息
- 减少逻辑卷大小
  ![图片](img_021.webp)

### 扩展一个卷组

- 查看卷组大小
  ![图片](img_022.webp)
- 添加一块新硬盘 5G
  ![图片](img_023.webp)
- 创建一个物理卷/dev/sdc，将新物理卷增加到卷组“volume-group”上
  ![图片](img_024.webp)
