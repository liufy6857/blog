---
title: "将厚磁盘转换为精简配置"
date: 2023-07-17T14:49:54
categories:
  - "storage"
tags: ["虚拟化", "vmdk", "磁盘模式", "虚拟机"]
params:
  original_url: "https://omom.cc:4433/?p=2989"
aliases:
  - "/posts/将厚磁盘转换为精简配置/"
---
无法就地将磁盘文件从厚转换为瘦。相反，克隆磁盘（或计算机）允许您更改置备类型，从而启用精简磁盘。克隆完成后，删除原始克隆，您就可以开始了。

您可以克隆整个计算机，也可以使用 CLI 或服务控制台克隆磁盘：

 `vmkfstools -i <srcDisk.vmdk> -d thin <dstDisk.vmdk>`
