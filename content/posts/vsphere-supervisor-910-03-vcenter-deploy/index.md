---
title: "VMware vSphere Supervisor 9.1.0 部署_03_vCenter部署"
date: 2026-10-24T22:33:02+08:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Supervisor", "部署"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 3
---
## 1.vCenter9.1部署

### 1.1.部署vCenter

- 通过安装ISO内的webui工具进行vCenter虚机部署

![图片](img_001.webp)<br> ![图片](img_002.webp)<br> ![图片](img_003.webp)<br> ![图片](img_004.webp)<br> ![图片](img_005.webp)

- 配置部署位置为ESXI机器

![图片](img_006.webp)<br> ![图片](img_007.webp)

- 配置部署规格为tiny模式

![图片](img_008.webp)

- 配置vcsa部署的磁盘类型为精简模式

![图片](img_009.webp)

- 配置vcsa的网络

![图片](img_010.webp)<br> ![图片](img_011.webp)<br> ![图片](img_012.webp)

### 1.2.初始化vCenter

![图片](img_013.webp)<br> ![图片](img_014.webp)

- 配置vcsa开启ntp同步和开启SSH登录

![图片](img_015.webp)<br> ![图片](img_016.webp)

- 配置vsphere登录账号和登录域

![图片](img_017.webp)<br> ![图片](img_018.webp)<br> ![图片](img_019.webp)<br> ![图片](img_020.webp)
