---
title: "NSX-T 系列：第 01 部分 - 架构和部署"
date: 2021-08-14T12:09:05+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "架构", "部署"]
series: ["NSX-T 系列"]
series_order: 1
---

## 1、介绍

VMware NSX Data Center提供了敏捷的软件定义基础架构，以构建云原生应用环境。NSX DataCenter专注于为具有异构端点环境和技术栈的新兴应用框架和架构提供网络、安全、自动化和简化的运行方式。NSX Data Center 支持云原生应用、裸机工作负载、多 hypervisor 环境、公有云和多个云。

与服务器虚拟化以编程方式创建、删除和还原基于软件的虚拟机 (VM) 以及拍摄虚拟机快照的方式大致相同，NSX 网络虚拟化以编程方式创建、删除和还原基于软件的虚拟网络以及拍摄虚拟网络快照。

## 2、部署

NSX-T设备在 ova（适用于 ESXi）和 qcow（适用于 KVM）中可用，您可以从 VMware 网站下载。就像VMware其他软件一样，可以直接部署，并计划遵循环境中的最佳实践。NSX-T Manager 应放置在管理集群中，有关架构设计的更好想法，您可以关注VVD for SDDC Reference Architecture。

根据硬件实际情况进行资源规划：

| 设备类型 | CPU | 内存 | 硬盘 |
| --- | --- | --- | --- |
| 微型 | 2vCPU | 8GB RAM | 300GB |
| 小型 | 4vCPU | 16GB RAM | 300GB |
| 中型 | 6vCPU | 24GB RAM | 300GB |
| 大型 | 12vCPU | 48GB RAM | 300GB |

微型：该配置只支持nsx-cloud-service-manager。

小型：该配置支持 Global Manager。

中型：该配置支持 Local Manager Production deployment ('NSX Manager' role) ，支持Global Manager (建议生产环境部署）。

大型：该配置支持 Local Manager Production deployment ('NSX Manager' role) ，支持Global Manager (建议生产环境部署）。

## 3、软件准备

![图片](img_001.webp)

## 4、安装步骤

![图片](img_002.webp)

1、通过浏览器登录vCenter Server，选择需要将NSX Manager OVF导入的集群，右键-部署OVF模板，从本地文件选择NSX Manager OVF模板。

![图片](img_003.webp)

2、输入虚拟机名称，为该虚拟机选择一个合适的存放位置。

![图片](img_004.webp)

3、选择将该OVF放置的计算资源集群或者具体的ESXi主机。

![图片](img_005.webp)

4、查看产品详细信息

![图片](img_006.webp)

5、选择NSX Manager 虚拟机配置类型，每种类型对应的角色都有不同

![图片](img_007.webp)

6、选择存储设备

![图片](img_008.webp)

7、选择网络

![图片](img_009.webp)

8、配置NSX Manager 设备的网络地址和账号密码

![图片](img_010.webp)

9、完成OVF部署

![图片](img_011.webp)
