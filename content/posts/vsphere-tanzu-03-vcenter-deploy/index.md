---
title: "VMware vSphere Tanzu 7.0 部署_03_vCenter部署"
date: 2024-07-03T14:57:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Tanzu", "安装"]
series: ["VMware vSphere Tanzu 7.0 部署"]
series_order: 3
params:
aliases:
---
## vCenter部署

### 部署vCenter

- 通过安装ISO内的webui工具进行vCenter虚机部署

![](img_001.webp)

![](img_002.webp)

- 配置部署位置为ESXI机器

![](img_003.webp)

![](img_004.webp)

- 配置部署规格为tiny模式

![](img_005.webp)

![](img_006.webp)

- 配置vcsa部署的磁盘类型为精简模式

![](img_007.webp)

- 配置vcsa的网络

![](img_008.webp)

![](img_009.webp)

### 初始化vCenter

![](img_010.webp)

![](img_011.webp)

- 配置vcsa开启ntp同步和开启SSH登录

![](img_012.webp)

- 配置vsphere登录账号和登录域

![](img_013.webp)

![](img_014.webp)

![](img_015.webp)

![](img_016.webp)

### 调整vCenter内存大小

- 在esxi中将vcsa进行关机，并修改vcsa虚拟机内存为8GB

![](img_017.webp)
