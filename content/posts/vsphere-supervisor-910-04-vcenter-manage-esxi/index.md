---
title: "VMware vSphere Supervisor 9.1.0 部署_04_vCenter 9管理ESXI"
date: 2026-10-25T20:18:58+08:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "ESXi", "Supervisor"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 4
---
> 管理ESXI多了一个需要配置镜像的过程

## 1.vCenter9.x管理ESXI

### 1.1. 创建DataCenter

![图片](img_001.webp)

### 1.2. 创建Cluster

> 在创建Cluster是，必须要选择一个cluster's image

![图片](img_002.webp)

### 1.3. 提取Base Image

![图片](img_003.webp)<br> ![图片](img_004.webp)<br> ![图片](img_005.webp)<br> ![图片](img_006.webp)

### 1.4. 创建存储

![图片](img_007.webp)<br> ![图片](img_008.webp)<br> ![图片](img_009.webp)<br> ![图片](img_010.webp)<br> ![图片](img_011.webp)<br> ![图片](img_012.webp)

## 2.集群开启RDS和HA

### 2.1. 开启RDS

> RDS的迁移机制可以调整到LOW基本

![图片](img_013.webp)<br> ![图片](img_014.webp)<br> ![图片](img_015.webp)<br> ![图片](img_016.webp)

### 2.2. 开启HA

> das.ignoreRedundantNetWarning= true 是忽略网络冗余

![图片](img_017.webp)<br> ![图片](img_018.webp)<br> ![图片](img_019.webp)<br> ![图片](img_020.webp)
