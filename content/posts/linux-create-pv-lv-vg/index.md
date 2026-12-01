---
title: "Liunx创建PV、LV、VG"
date: 2025-05-17T22:27:55
lastmod: 2025-05-17T22:28:39
categories:
  - "系统与Linux"
tags: ["系统", "liunx"]
params:
  original_url: "https://omom.cc:4433/?p=4183"
aliases:
  - "/posts/liunx创建pv-lv-vg/"
---
```c
查看现有磁盘分区、把nvme0n2、nvme0n3创建为一个lvm磁盘分区
[root@NBU01 ~]# lsblk
NAME          MAJ:MIN RM  SIZE RO TYPE MOUNTPOINT
sr0            11:0    1  7.9G  0 rom
nvme0n1       259:0    0  100G  0 disk
├─nvme0n1p1   259:1    0    1G  0 part /boot
└─nvme0n1p2   259:2    0   99G  0 part
  ├─rhel-root 253:0    0   50G  0 lvm  /
  ├─rhel-swap 253:1    0  7.9G  0 lvm  [SWAP]
  └─rhel-home 253:2    0 41.1G  0 lvm  /home
nvme0n2       259:3    0  300G  0 disk
nvme0n3       259:4    0  200G  0 disk
[root@NBU01 ~]# 

查看物理磁盘
[root@NBU01 ~]# fdisk -l
Disk /dev/nvme0n1：100 GiB，107374182400 字节，209715200 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节
磁盘标签类型：dos
磁盘标识符：0x7f49f361

设备           启动    起点      末尾      扇区 大小 Id 类型
/dev/nvme0n1p1 *       2048   2099199   2097152   1G 83 Linux
/dev/nvme0n1p2      2099200 209715199 207616000  99G 8e Linux LVM


Disk /dev/nvme0n2：300 GiB，322122547200 字节，629145600 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节


Disk /dev/nvme0n3：200 GiB，214748364800 字节，419430400 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节


Disk /dev/mapper/rhel-root：50 GiB，53687091200 字节，104857600 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节


Disk /dev/mapper/rhel-swap：7.9 GiB，8464105472 字节，16531456 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节


Disk /dev/mapper/rhel-home：41.1 GiB，44145049600 字节，86220800 个扇区
单元：扇区 / 1 * 512 = 512 字节
扇区大小(逻辑/物理)：512 字节 / 512 字节
I/O 大小(最小/最佳)：512 字节 / 512 字节
[root@NBU01 ~]#


创建pv
[root@NBU01 ~]# pvcreate /dev/nvme0n2 /dev/nvme0n3
  Physical volume &quot;/dev/nvme0n2&quot; successfully created.
  Physical volume &quot;/dev/nvme0n3&quot; successfully created.

查看创建后的pv
[root@NBU01 ~]# pvdisplay
  --- Physical volume ---
  PV Name               /dev/nvme0n1p2
  VG Name               rhel
  PV Size               &lt;99.00 GiB / not usable 3.00 MiB
  Allocatable           yes (but full)
  PE Size               4.00 MiB
  Total PE              25343
  Free PE               0
  Allocated PE          25343
  PV UUID               uLBJlf-b0vO-b1JT-Yfjd-VlWz-OEKQ-ny9D00

  &quot;/dev/nvme0n2&quot; is a new physical volume of &quot;300.00 GiB&quot;
  --- NEW Physical volume ---
  PV Name               /dev/nvme0n2
  VG Name
  PV Size               300.00 GiB
  Allocatable           NO
  PE Size               0
  Total PE              0
  Free PE               0
  Allocated PE          0
  PV UUID               cPlPUQ-oZ2e-1IUD-1tCl-IkQe-0rp9-3Sh4lX

  &quot;/dev/nvme0n3&quot; is a new physical volume of &quot;200.00 GiB&quot;
  --- NEW Physical volume ---
  PV Name               /dev/nvme0n3
  VG Name
  PV Size               200.00 GiB
  Allocatable           NO
  PE Size               0
  Total PE              0
  Free PE               0
  Allocated PE          0
  PV UUID               Fob49g-djkM-8JCg-ZeGW-eMVT-hjS3-LlDyWq


创建vg
[root@NBU01 ~]# vgcreate vg_data /dev/nvme0n2 /dev/nvme0n3
  Volume group &quot;vg_data&quot; successfully created


查看创建vg
[root@NBU01 ~]# vgdisplay vg_data
  --- Volume group ---
  VG Name               vg_data
  System ID
  Format                lvm2
  Metadata Areas        2
  Metadata Sequence No  1
  VG Access             read/write
  VG Status             resizable
  MAX LV                0
  Cur LV                0
  Open LV               0
  Max PV                0
  Cur PV                2
  Act PV                2
  VG Size               499.99 GiB
  PE Size               4.00 MiB
  Total PE              127998
  Alloc PE / Size       0 / 0
  Free  PE / Size       127998 / 499.99 GiB
  VG UUID               8zsrSl-dRe2-6snd-nhtQ-p1TC-uNkR-pdW1SM


创建lv
[root@NBU01 ~]# lvcreate -l 100%FREE -n lv_data vg_data
  Logical volume &quot;lv_data&quot; created.


查看创建的lv
[root@NBU01 ~]# lvdisplay /dev/vg_data/lv_data
  --- Logical volume ---
  LV Path                /dev/vg_data/lv_data
  LV Name                lv_data
  VG Name                vg_data
  LV UUID                3fkkmr-2D2I-ua6f-QO0Q-3d7z-728E-Btpe5f
  LV Write Access        read/write
  LV Creation host, time NBU01, 2025-05-16 22:02:17 +0800
  LV Status              available
  # open                 0
  LV Size                499.99 GiB
  Current LE             127998
  Segments               2
  Allocation             inherit
  Read ahead sectors     auto
  - currently set to     8192
  Block device           253:3

pv、vg、lv创建完成后查看磁盘分区
[root@NBU01 ~]# lsblk
NAME              MAJ:MIN RM  SIZE RO TYPE MOUNTPOINT
sr0                11:0    1  7.9G  0 rom
nvme0n1           259:0    0  100G  0 disk
├─nvme0n1p1       259:1    0    1G  0 part /boot
└─nvme0n1p2       259:2    0   99G  0 part
  ├─rhel-root     253:0    0   50G  0 lvm  /
  ├─rhel-swap     253:1    0  7.9G  0 lvm  [SWAP]
  └─rhel-home     253:2    0 41.1G  0 lvm  /home
nvme0n2           259:3    0  300G  0 disk
└─vg_data-lv_data 253:3    0  500G  0 lvm
nvme0n3           259:4    0  200G  0 disk
└─vg_data-lv_data 253:3    0  500G  0 lvm


格式化文件系统
[root@NBU01 ~]# mkfs.ext4 /dev/vg_data/lv_data
mke2fs 1.45.4 (23-Sep-2019)
创建含有 131069952 个块（每块 4k）和 32768000 个inode的文件系统
文件系统UUID：ec5190f1-6d84-47c1-ab71-90fcdbc813ad
超级块的备份存储于下列块：
        32768, 98304, 163840, 229376, 294912, 819200, 884736, 1605632, 2654208,
        4096000, 7962624, 11239424, 20480000, 23887872, 71663616, 78675968,
        102400000

正在分配组表： 完成
正在写入inode表： 完成
创建日志（262144 个块）完成
写入超级块和文件系统账户统计信息： 已完成


创建挂载点并挂载lv、并配置重启自动挂载
[root@NBU01 ~]# cd /
[root@NBU01 /]# mkdir nbudata
[root@NBU01 /]# mount /dev/vg_data/lv_data /nbudata
[root@NBU01 /]# echo &quot;/dev/vg_data/lv_data /nbudata ext4 defaults 0 0&quot; &gt;&gt; /etc/fstab
[root@NBU01 /]# cat /etc/fstab

确认挂载情况
[root@NBU01 ~]# df -h
文件系统                     容量  已用  可用 已用% 挂载点
devtmpfs                     7.8G     0  7.8G    0% /dev
tmpfs                        7.9G     0  7.9G    0% /dev/shm
tmpfs                        7.9G  9.0M  7.9G    1% /run
tmpfs                        7.9G     0  7.9G    0% /sys/fs/cgroup
/dev/mapper/rhel-root         50G  6.7G   44G   14% /
/dev/mapper/rhel-home         42G  326M   41G    1% /home
/dev/mapper/vg_data-lv_data  492G   73M  467G    1% /nbudata
/dev/nvme0n1p1              1014M  162M  853M   16% /boot
tmpfs                        1.6G     0  1.6G    0% /run/user/0


查看fstab文件
[root@NBU01 /]# cat /etc/fstab

#
# /etc/fstab
# Created by anaconda on Sat May 17 04:58:46 2025
#
# Accessible filesystems, by reference, are maintained under &#039;/dev/disk/&#039;.
# See man pages fstab(5), findfs(8), mount(8) and/or blkid(8) for more info.
#
# After editing this file, run &#039;systemctl daemon-reload&#039; to update systemd
# units generated from this file.
#
/dev/mapper/rhel-root   /                       xfs     defaults        0 0
UUID=f738278b-2c15-4888-ac4f-4d8980062c50 /boot                   xfs     defaults        0 0
/dev/mapper/rhel-home   /home                   xfs     defaults        0 0
/dev/mapper/rhel-swap   swap                    swap    defaults        0 0
/dev/vg_data/lv_data /nbudata ext4 defaults 0 0
[root@NBU01 /]#



新增一个400G硬盘进行lvm的扩容
[root@NBU01 ~]# lsblk
NAME              MAJ:MIN RM  SIZE RO TYPE MOUNTPOINT
sr0                11:0    1  7.9G  0 rom
nvme0n1           259:0    0  100G  0 disk
├─nvme0n1p1       259:1    0    1G  0 part /boot
└─nvme0n1p2       259:2    0   99G  0 part
  ├─rhel-root     253:0    0   50G  0 lvm  /
  ├─rhel-swap     253:1    0  7.9G  0 lvm  [SWAP]
  └─rhel-home     253:3    0 41.1G  0 lvm  /home
nvme0n2           259:3    0  300G  0 disk
└─vg_data-lv_data 253:2    0  500G  0 lvm  /nbudata
nvme0n3           259:4    0  200G  0 disk
└─vg_data-lv_data 253:2    0  500G  0 lvm  /nbudata
nvme0n4           259:5    0  400G  0 disk

把新增磁盘创建为pv
[root@NBU01 ~]# pvcreate /dev/nvme0n4
  Physical volume &quot;/dev/nvme0n4&quot; successfully created.
  
把新增的磁盘扩容到vg中
[root@NBU01 ~]# vgextend vg_data /dev/nvme0n4
  Volume group &quot;vg_data&quot; successfully extended

把新增的容量全部扩容到lv中  
[root@NBU01 ~]# lvextend -l +100%FREE /dev/vg_data/lv_data
  Size of logical volume vg_data/lv_data changed from 499.99 GiB (127998 extents) to &lt;899.99 GiB (230397 extents).
  Logical volume vg_data/lv_data successfully resized.


重新调整分区大小	# 若为 ext4/xfs 文件系统需调整文件系统大小
[root@NBU01 ~]# resize2fs /dev/vg_data/lv_data
resize2fs 1.45.4 (23-Sep-2019)
/dev/vg_data/lv_data 上的文件系统已被挂载于 /nbudata；需要进行在线调整大小

old_desc_blocks = 63, new_desc_blocks = 113
/dev/vg_data/lv_data 上的文件系统现在为 235926528 个块（每块 4k）。

确认挂载点容量增加成功
[root@NBU01 ~]# df -h
文件系统                     容量  已用  可用 已用% 挂载点
devtmpfs                     7.8G     0  7.8G    0% /dev
tmpfs                        7.9G     0  7.9G    0% /dev/shm
tmpfs                        7.9G  9.0M  7.9G    1% /run
tmpfs                        7.9G     0  7.9G    0% /sys/fs/cgroup
/dev/mapper/rhel-root         50G  4.3G   46G    9% /
/dev/nvme0n1p1              1014M  162M  853M   16% /boot
/dev/mapper/rhel-home         42G  326M   41G    1% /home
/dev/mapper/vg_data-lv_data  885G  2.5G  842G    1% /nbudata
tmpfs                        1.6G     0  1.6G    0% /run/user/0
```
