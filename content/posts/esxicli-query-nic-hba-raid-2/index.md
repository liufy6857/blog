---
title: "使用ESXICLI命令查询，网卡，HBA，RIAD卡信息"
date: 2023-05-24T15:30:46
categories:
  - "storage"
tags: ["虚拟化", "esxi", "hba", "Raid卡", "固件", "网卡", "驱动"]
params:
  original_url: "https://omom.cc:4433/?p=2818"
aliases:
  - "/posts/使用esxicli命令查询-网卡-hba-riad卡信息/"
---
运维VMware ESXI主机时，经常会遇到紫屏，网络中断，存储访问慢等种疑难杂症。大多时间都是感觉无从下手，只能截图，重启，收集日记，上报厂家CASE。厂家大多的答复是固件，驱动的兼容问题。今天就分享一下如何使用ESXICLI 命令查询三个重灾区：网卡，HBA，RIAD卡信息。
# 一、网卡信息查询：
- esxcli network nic list      显示网卡列表信息
- esxcli  network nic get -n vmnicX  显示指定网卡的详细信息
- vmkchdev -l |grep vmnicX  显示网卡的VID，DID 等信息
![](img_001.jpg)
# 二、HBA卡信息查询：
- esxcfg-scsidevs -a  显示 IDEV 插槽的列表信息 
- esxcli storage san fc list   显示FC的列表信息
- vmkchdev -l | gerp vmhba2  显示HBA卡的VID，DID等信息
![](img_002.jpg)
# 三、RAID卡信息查询：
- esxcfg-scsidevs -a  显示 IDEV 插槽的列表信息 
- esxcli storage san sas list  显示RAID卡的详细信息
- vmkchdev -l |grep vmhba X   显示RAID的VID，DID 等信息
![](img_003.jpg)
