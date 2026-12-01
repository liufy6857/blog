---
title: "使用ESXICLI命令查询，网卡，HBA，RIAD卡信息"
date: 2021-03-23T16:19:07
lastmod: 2021-03-23T16:28:25
categories:
  - "storage"
tags: ["虚拟化", "esxcli", "esxi", "hba"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1926"
aliases:
  - "/posts/使用esxicli命令查询-网卡-hba-riad卡信息-1926/"
---
在运维VMware ESXI主机时，经常会遇到紫屏，网络中断，存储访问慢等种疑难杂症。大多时间都是感觉无从下手，只能截图，重启，收集日记，上报厂家CASE。厂家大多的答复是固件，驱动的兼容问题。今天就分享一下如何使用ESXICLI 命令查询三个重灾区：网卡，HBA，RIAD卡信息。
# 一、网卡信息查询：
```c
esxcli network nic list                       显示网卡列表信息
esxcli  network nic get -n vmnicX      显示指定网卡的详细信息
vmkchdev -l |grep vmnicX                显示网卡的VID，DID 等信息
```

![](/blog/images/2021/03/23/f4d0b5fcfab6c705227a0ca5ba03607b.jpg)

二、HBA卡信息查询：
```c
esxcfg-scsidevs -a  显示 IDEV 插槽的列表信息 
esxcli storage san fc list   显示FC的列表信息
vmkchdev -l | gerp vmhba2  显示HBA卡的VID，DID等信息
```

![](/blog/images/2021/03/23/ea682d17111288969b8a0951f7a48d7c.jpg)

三、RAID卡信息查询：
```c
- esxcfg-scsidevs -a  显示 IDEV 插槽的列表信息 
- esxcli storage san sas list  显示RAID卡的详细信息
- vmkchdev -l |grep vmhba X   显示RAID的VID，DID 等信息
```

![](/blog/images/2021/03/23/f34155f52d80cce61b549352e1911202.jpg)
