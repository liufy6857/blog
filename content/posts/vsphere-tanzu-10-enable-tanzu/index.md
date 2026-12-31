---
title: "VMware vSphere Tanzu 7.0 部署_10_开启Tanzu功能"
date: 2024-07-03T17:23:00
categories:
  - "cloud-native"
  - "virtualization"
tags: ["Tanzu", "Kubernetes", "vSphere", "功能开启"]
series: ["VMware vSphere Tanzu 7.0 部署"]
series_order: 10
params:
aliases:
---
## 1.开启Tanzu功能

### 1.1. Tanzu开启的必要条件

- 网络需要为vds网络或者nsx网络
- esxi集群需要开启DRS和HA功能
- 需要配置Tanzu存储策略
- 需要部署有负载均衡(nsx或者haproxy或者nsx avi)
- 需要配置有Tanzu Kubernetes内容库

### 1.2. 初始化Tanzu

- 启用Tanzu功能

![](img_001.webp)

- 选择tanzu网络为VDS网络

![](img_002.webp)

- 选择需要开启Tanzu的集群

![](img_003.webp)

- 选择Tanzu存储策略

![](img_004.webp)

- 配置外部HAProxy负载器

![](img_005.webp)

- 复制HAProxy ca证书到窗口内

![](img_006.webp)

- 配置控制节点网络(需要5个连续的IP地址)

![](img_007.webp)

- 配置工作负载网络

![](img_008.webp)

- 配置workload分配的IP地址范围

![](img_009.webp)

- 配置Tanzu kubernetes内容库

![](img_010.webp)

- 配置控制平面大小为微型

![](img_011.webp)

- 完成Tanzu功能开启

![](img_012.webp)

![](img_013.webp)
