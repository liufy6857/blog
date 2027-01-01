---
title: "VMware vSphere Supervisor 9.1.0 部署_12_创建Supervisor命名空间"
date: 2026-10-25T20:28:02+08:00
categories:
  - "cloud-native"
tags: ["VMware", "Supervisor", "Kubernetes", "命名空间"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 12
---
## 创建vks工作负载命名空间

### 创建命名空间

- 创建svc-tkg-vks命名空间

![图片](img_001.webp)<br> ![图片](img_002.webp)<br> ![图片](img_003.webp)<br> ![图片](img_004.webp)

### 配置命名空间

- 配置vks的存储

![图片](img_005.webp)<br> ![图片](img_006.webp)

- 配置kubernetes services

![图片](img_007.webp)<br> ![图片](img_008.webp)

- 配置vm-class

![图片](img_009.webp)<br> ![图片](img_010.webp)

- 配置内容库

![图片](img_011.webp)
