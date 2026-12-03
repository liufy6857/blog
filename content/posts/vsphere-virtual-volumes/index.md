---
title: "关于vSphere Virtual Volumes"
date: 2024-08-29T16:16:15
categories:
  - "storage"
tags: ["虚拟化", "VVOL"]
params:
aliases:
  - "/posts/关于vsphere-virtual-volumes/"
---
## vVOL 工作原理

在 vVOL 的存储支持列表中，在存储设备上安装 Protocol Endpoint(PE)，然后就可以把多个安装有 PE 的存储整合为一个 vSphere Virtual Volumes，vSphere 再直接使用 vSphere virtual volumes。这样做的好处是，例如快照、复制、加密、去重等由 vSphere 直接下发命令到存储设备，由存储设备来完成，效率更高。
