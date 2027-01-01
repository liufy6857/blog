---
title: "VMware vSphere Supervisor 9.1.0 部署_02_ESXI系统安装"
date: 2026-10-24T22:31:40+08:00
categories:
  - "virtualization"
tags: ["VMware", "ESXi", "Supervisor", "安装"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 2
---
## 1.ESXI8.0U3系统安装

### 1.1.设置虚拟闪存占用为16G

> 安装ESXI8.0时，默认会占用128G的VMFSL虚拟闪存大小，侵占磁盘空间。可以在安装过程中按shift + 字母o键，添加使用参数：autoPartitionOSDataSize=16384

![图片](img_001.webp)

### 1.2.安装系统

![图片](img_002.webp)<br> ![图片](img_003.webp)<br> ![图片](img_004.webp)<br> ![图片](img_005.webp)<br> ![图片](img_006.webp)<br> ![图片](img_007.webp)<br> ![图片](img_008.webp)<br> ![图片](img_009.webp)

### 1.3.配置网络

![图片](img_010.webp)<br> ![图片](img_011.webp)<br> ![图片](img_012.webp)
