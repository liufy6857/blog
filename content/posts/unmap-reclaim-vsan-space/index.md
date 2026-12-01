---
title: "取消映射功能回收vSAN存储空间"
date: 2023-05-24T13:27:45
categories:
  - "storage"
tags: ["虚拟化", "RVC", "vSAN", "容量"]
params:
  original_url: "https://omom.cc:4433/?p=2786"
aliases:
  - "/posts/取消映射功能回收vsan存储空间/"
---
SAN 6.7 Update 2 及更高版本支持取消映射命令，这些命令可用于回收映射到 vSAN 分布式文件系统 (VDFS) 中由客户机在 vSAN 对象上创建的已删除文件的存储空间。

删除或移除文件和快照将会释放文件系统内的空间。此可用空间会映射到某个存储设备，直到文件系统释放或取消映射该空间为止。vSAN 支持回收可用空间，也称为取消映射操作。删除文件共享和快照或者整合文件共享和快照时，您可以在 VDFS 中释放存储空间。您可以在删除文件或快照时取消映射存储空间

默认情况下禁用取消映射功能。要在 vSAN 集群上启用取消映射功能，请使用以下 RVC 命令：

`vsan.unmap_support –enable`
