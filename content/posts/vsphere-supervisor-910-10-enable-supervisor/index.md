---
title: "VMware vSphere Supervisor 9.1.0 部署_10_开启Supervisor功能"
date: 2026-10-25T20:25:44+08:00
categories:
  - "cloud-native"
tags: ["VMware", "VCF", "vSphere", "Supervisor"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 10
---
## 1.开启Supervisor功能

### 1.1. Supervisor开启的必要条件

- 网络需要为vds网络或者nsx网络
- esxi集群需要开启DRS和HA功能
- 配置vSphere Zones
- 需要配置存储策略
- 需要部署有负载均衡(Foundation Load Balancer/NSX/HAPROXY/NSX AVI)
- 需要配置有vkr Kubernetes内容库

### 1.2. 配置vSphere Zones

- 如下界面的Configure--vSphere Zones里面配置

![图片](img_001.webp)<br> ![图片](img_002.webp)<br> ![图片](img_003.webp)

### 1.3. 开启Supervisor Management

> 采用内置的Foundation Load Balancer作为负载均衡器

![图片](img_004.webp)<br> ![图片](img_005.webp)

- 选择vsphere zone

![图片](img_006.webp)

- 选择存储策略

![图片](img_007.webp)

- 配置SupervisorControlPlaneVM管理网络(需要5个连续的IP地址)

![图片](img_008.webp)

- 配置工作负载网络

> 内部的kubernetes Services 改为10.96.0.0/24<br> 选择workload的port Group，并配置分配的IP网段和配置网关

![图片](img_009.webp)

- 配置Foundation Load Balancer

> 选择网络模式为One Arm<br> 配置Size大小为Small<br> 配置FLB数量为 1<br> 配置管理网络<br> 配置VS网络<br> 配置VIP SLB网络

![图片](img_009.webp)

> 管理网络配置

![图片](img_010.webp)

> 配置virtual Server Network

![图片](img_011.webp)<br> ![图片](img_012.webp)

- 选择SupervisorControlPlane配置大小

![图片](img_013.webp)

- 全部配置信息

![图片](img_014.webp)

### 1.4. 开启后的状态

![图片](img_015.webp)<br> ![图片](img_016.webp)
