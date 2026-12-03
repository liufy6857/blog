---
title: "虚拟机内存机制"
date: 2024-08-29T15:52:08
categories:
  - "virtualization"
tags: ["虚拟化", "内存", "虚拟机"]
params:
aliases:
  - "/posts/虚拟机内存机制/"
---
如果 VM 只使用 1GB，但是配置的 4G，ESXi 按需分配，只给 1GB。如果 VM 现在要 6G 的内存。差的 2GB 内存 VMkernel 不会再为其分配内存了。开始使用到 pagefile.sys/swap 分区。

假设虚拟机上的应用内存使用量下降了，降为 1G，但是虚拟机并不会把已经分配给它的内存还给 ESXi 主机（操作系统把空闲内存握在自己手里）。只有当 ESXi 主机内存紧张时，才会关心这些内存的回收。

## ESXi 内存回收机制（一般剩余内存低于 10%，就会触发）

## TPS (Transparent Page Sharing, 透明页面共享)

内容相同的内存页面（虚拟机内部以及虚拟机之间）只保留一份，类似存储的去重技术
默认情况下，虚拟机内部的透明页共享是开启的，即相同的内存页只写一份。出于安全考虑，虚拟机之间的透明共享没有开闭，通过命令行的方式开启虚拟机的透明页共享。即：Intra-VM 开启；Inter-VM 关闭。

## Balloon Driver （气球驱动）： 65% ~ 75%

VMware Tools ---> tools 里的 vmmemctl 进程 (内存释放驱动程序)

首先回收 Free Memory 和 Idle Memory ---> VM 性能无影响
按照默认 65%的基准点进行回收，回收到虚拟机所有内存的 65%就停止回收。不建议修改，如果要修改，建议范围是 65% ~75%

其次回收 Active Memory ---> pagefile/swap ----> VM 性能有影响
如果 Free 和 Idle 都回收后，还是达不到 65% 的内存，就要回收 active memory 了。

## Memory Compression (内存压缩)

将剩下还在用的虚拟机内存进行压缩，从 4KB 压缩小 2KB，VM 性能有影响。

## Host Swap Cache (主机交换缓存)：(option)

在主机上配置本地的 SSD 盘，来作 swap 文件。
一般不用，还不如买内存加到主机上。

## Swap File （交换文件）

.vswp 文件，VM 开机时产生，关机时自动删除
vswp = VM Allocation - VM Reservation(默认为 0)
当所有的内存回收机制都完成后，ESXi 主机还是没有拿到足够的内存。假如 ESXi 主机还要 1G 内存，其上有 10 个虚拟机，则每个虚拟机需要给出 100M 的内存，则在虚拟机内存中随机取出 100M 内容放到 .vswp 文件中。VM 性能严重影响。
该功能是系统预置功能，没法关闭。可以将这个文件放置到本地磁盘来节省空间，但是会影响 vMotion。
