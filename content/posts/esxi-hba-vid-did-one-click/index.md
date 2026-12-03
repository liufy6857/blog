---
title: "一键获取ESXi所有HBA的驱动和VID、DID"
date: 2025-12-05T11:21:35
lastmod: 2025-12-05T11:28:06
categories:
  - "storage"
tags: ["虚拟化", "vSAN", "硬件", "驱动"]
params:
aliases:
  - "/posts/一键获取esxi所有hba的驱动和vid-did/"
---
## 获取 HBA 的驱动程序版本和固件

运行此脚本以获取系统中所有 HBA 的驱动程序版本和固件：

```ssh
for name in `vmkchdev -l | grep vmhba | awk '{print$5}'`;do echo $name ; echo "VID :DID  SVID:SDID"; vmkchdev -l | grep $name | awk '{print $2 , $3}';printf "Driver: ";echo `esxcfg-scsidevs -a | grep $name |awk '{print $2}'`;vmkload_mod -s `esxcfg-scsidevs -a | grep $name|awk '{print $2}'` |grep -i version;echo `lspci -vvv | grep $name | awk '{print $1=$NF="",$0}'`;printf "\n";done
```
>https://knowledge.broadcom.com/external/article/323110/determining-networkstorage-firmware-and.html#VSAN
