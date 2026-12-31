---
title: "VMware vSphere Tanzu 7.0 部署_11_创建TKC命名空间"
date: 2024-07-03T17:39:00
categories:
  - "cloud-native"
  - "virtualization"
tags: ["Tanzu", "TKC", "命名空间", "Kubernetes"]
series: ["VMware vSphere Tanzu 7.0 部署"]
series_order: 11
params:
aliases:
---
## 创建TKC命名空间

### 创建命名空间

- 窗口tkc-01命名空间

![](img_001.webp)

![](img_002.webp)

### 授权命名空间权限

- 配置命名空间的访问权限

![](img_003.webp)

![](img_004.webp)

- 配置tkc-01命名空间调用的存储

![](img_005.webp)

![](img_006.webp)

- 配置tkc-01关联的VM服务

![](img_007.webp)

> 此处勾选的VM类，将决定tkc集群可部署的集群节点大小和类型

![](img_008.webp)

![](img_009.webp)
