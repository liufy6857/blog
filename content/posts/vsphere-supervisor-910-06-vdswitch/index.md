---
title: "VMware vSphere Supervisor 9.1.0 部署_06_配置vDswitch交换机"
date: 2026-10-25T20:21:04+08:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "Supervisor", "vDSwitch"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 6
---
## 1.配置分部署交换机

### 1.1.创建一个分布式交换机时版本选择8.0.3版本

![图片](img_001.webp)

![图片](img_002.webp)<br> ![图片](img_003.webp)<br> ![图片](img_004.webp)<br> ![图片](img_005.webp)

### 1.2.创建一个虚拟交换机

![图片](img_006.webp)<br> ![图片](img_007.webp)<br> ![图片](img_008.webp)<br> ![图片](img_009.webp)<br> ![图片](img_010.webp)<br> ![图片](img_011.webp)<br> ![图片](img_012.webp)<br> ![图片](img_013.webp)

### 1.3.添加ESXI机器到分部署交换机

![图片](img_014.webp)<br> ![图片](img_015.webp)<br> ![图片](img_016.webp)

### 1.4.分布式交换机上线接口配置

![图片](img_017.webp)

### 1.5.迁移vmnic0到Dswitch

![图片](img_018.webp)

![图片](img_019.webp)<br> ![图片](img_020.webp)

### 1.6.完成后的状态

![图片](img_021.webp)

![图片](img_022.webp)
