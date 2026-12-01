---
title: "一键获取ESXi所有HBA的驱动和VID、DID"
date: 2025-12-05T11:21:35
lastmod: 2025-12-05T11:28:06
categories:
  - "storage"
tags: ["虚拟化", "vSAN", "硬件", "驱动"]
params:
  original_url: "https://omom.cc:4433/?p=4409"
aliases:
  - "/posts/一键获取esxi所有hba的驱动和vid-did/"
---
运行此脚本以获取系统中所有 HBA 的驱动程序版本和固件：

```ssh
for name in &#x60;vmkchdev -l | grep vmhba | awk &#039;{print$5}&#039;&#x60;;do echo $name ; echo &quot;VID :DID  SVID:SDID&quot;; vmkchdev -l | grep $name | awk &#039;{print $2 , $3}&#039;;printf &quot;Driver: &quot;;echo &#x60;esxcfg-scsidevs -a | grep $name |awk &#039;{print $2}&#039;&#x60;;vmkload_mod -s &#x60;esxcfg-scsidevs -a | grep $name|awk &#039;{print $2}&#039;&#x60; |grep -i version;echo &#x60;lspci -vvv | grep $name | awk &#039;{print $1=$NF=&quot;&quot;,$0}&#039;&#x60;;printf &quot;\n&quot;;done
```
>https://knowledge.broadcom.com/external/article/323110/determining-networkstorage-firmware-and.html#VSAN
