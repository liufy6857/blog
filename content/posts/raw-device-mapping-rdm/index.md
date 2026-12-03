---
title: "关于 Raw Device Mapping (RDM)"
date: 2024-08-29T16:14:10
categories:
  - "storage"
tags: ["虚拟化", "磁盘"]
params:
aliases:
  - "/posts/关于-raw-device-mapping-rdm/"
---

## RDM 概述

RDM gives a VM direct access to a physical LUN.
The mapping file (`-rdm.vmdk`) that points a VM to a LUN must be stored on a VMFS datastore.

RDM 磁盘不能做快照，也没有磁盘模式的设定。
映射文件不占用 DataStore 容量，该文件仅包含描述映射到 LUN 的磁盘信息，真正的数据存储在 LUN 上。

## RDM 兼容模式
物理兼容模式：数据直接从 OS 到 LUN，不支持 Snapshot, Clone, FT, 最大可设置 64TB，文件名是 `*-rdmp.vmdk`。
虚拟兼容模式：数据从 OS 经过 VMK 到 LUN，支持 Snapshot, Clone, FT, 最大可设置 62TB，文件名是 `*-rdm.vmdk`。
![](img_001.webp)
