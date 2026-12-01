---
title: "关于 Raw Device Mapping (RDM)"
date: 2024-08-29T16:14:10
categories:
  - "storage"
tags: ["虚拟化", "RDM", "磁盘", "裸映射"]
params:
  original_url: "https://omom.cc:4433/?p=3925"
aliases:
  - "/posts/关于-raw-device-mapping-rdm/"
---
RDM gives a VM direct access to a physical LUN.
The mapping file (-rdm.vmdk) that points a VM to a LUN must be stored on a VMFS datastore.

RDM磁盘不能做快照，也没有磁盘模式的设定。
映射文件不占用DataStore容量，该文件仅包含描述映射到LUN的磁盘信息，真正的数据存储在LUN上。

RDM兼容模式：
物理兼容模式：数据直接从OS到LUN，不支持Snapshot, Clone, FT, 最大可设置64TB，文件名是 *-rdmp.vmdk。
虚拟兼容模式：数据从OS经过VMK到LUN，支持Snapshot, Clone, FT, 最大可设置62TB，文件名是 *-rdm.vmdk。
![](img_001.png)
