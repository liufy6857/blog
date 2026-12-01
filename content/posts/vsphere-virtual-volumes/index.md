---
title: "关于vSphere Virtual Volumes"
date: 2024-08-29T16:16:15
categories:
  - "storage"
tags: ["虚拟化", "VVOL"]
params:
  original_url: "https://omom.cc:4433/?p=3928"
aliases:
  - "/posts/关于vsphere-virtual-volumes/"
---
在 vVOL 的存储支持列表中，在存储设备上安装 Protocol Endpoint(PE)，然后就可以把多个安装有PE的存储整合为一个vSphere Virtual Volumes，vSphere再直接使用vSphere virtual volumes。这样做的好处是，例如快照、复制、加密、去重等由vSphere直接下发命令到存储设备，由存储设备来完成，效率更高。
