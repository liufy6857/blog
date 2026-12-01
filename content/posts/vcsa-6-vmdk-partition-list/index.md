---
title: "vCenter Server Appliance 6.0 的 VMDK 列表 - 大小、挂载点和用途"
date: 2020-06-10T07:01:09
categories:
  - "virtualization"
tags: ["虚拟化"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=593"
aliases:
  - "/posts/vcenter-server-appliance-6-0-的-vmdk-列表-大小-挂载点和用途/"
---
此表列出了 vCenter Server Appliance 6.0 中的 VMDK 及其相应组件。 

**注意**：提供的大小从使用微型规格部署的 vCenter Server Appliance 生成。您的环境可能有所不同，具体取决于使用的大小。 

**默认大小**
（微型 VCSA）**挂载点****目的**VMDK112 GB/(10 GB)
/boot (132 MB)
SWAP (1 GB)存储内核映像和引导加载配置的引导目录VMDK21.3 GB/tmp临时目录，用于存储生成的临时文件或供 vCenter Server 中的服务使用VMDK325 GBSWAP当系统内存不足以交换到磁盘时使用的交换目录VMDK425 GB/storage/core用于存储 vCenter Server 中 VPXD 进程的核心转储文件的核心目录VMDK510 GB/storage/log供 vCenter Server 存储环境所有日志的日志目录VMDK610 GB/storage/dbVMware Postgres 数据库存储位置VMDK75 GB/storage/dblogVMware Postgres 数据库日志记录位置VMDK810 GB/storage/seatVMware Postgres 的统计信息、事件、警报和任务 (SEAT) 目录VMDK91 GB/storage/netdumpVMware Netdump Collector 存储库，用于存储 ESXi 转储VMDK1010 GB/storage/autodeployVMware Auto Deploy 存储库，存储用于 ESXi 主机无状态引导的 thinpackageVMDK115 GB/storage/invsvcVMware Inventory Service 目录，xDB、Inventory Service 引导程序配置文件和 tomcat 配置文件位于此目录中

> 
 [https://kb.vmware.com/s/article/70643?lang=zh_cn](https://kb.vmware.com/s/article/70643?lang=zh_cn) 
 vCenter Server Appliance 6.0 的 VMDK 列表 - 大小、挂载点和用途 (70643)
