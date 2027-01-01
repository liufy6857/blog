---
title: "NSX-T 系列：第 06 部分 - 准备配置文件"
date: 2021-08-14T14:05:23+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "配置文件"]
series: ["NSX-T 系列"]
series_order: 6
---

## 1、为ESXi主机准备vtep网络

1、点击<strong>网络>>IP管理>>IP地址池</strong>，在右侧点击<strong>添加IP地址池，</strong>输入池名称：<strong>host-vtep-pool,</strong>在子网下点击<strong>设置</strong>。

![图片](img_001.webp)

2、在该页面，下拉选择IP范围

![图片](img_002.webp)

3、输入该IP池的范围、CIDR网段、DNS信息，点击添加

![图片](img_003.webp)

## 2、为Edge主机准备vtep网络

1、参考上面步骤，新建edge-vtep-pool

![图片](img_004.webp)

2、创建完成，如下图所示

![图片](img_005.webp)

## 3、为ESXi主机创建上行链路配置文件

1、点击<strong>系统>>Fabric>>配置文件>>添加配置文件</strong>

![图片](img_006.webp)

2、输入上行链路配置文件的名称：host-uplink-profile

![图片](img_007.webp)

在绑定标题下，将活动上行链路配置名称为 uplink-1，将传输VLAN配置成 231，点击添加

![图片](img_008.webp)

## 4、为Edge主机创建上行链路配置文件

1、点击<strong>系统>>Fabric>>配置文件>>添加配置文件</strong>，输入配置文件名称：<strong>edge-uplink-profile</strong>

![图片](img_009.webp)

2、在绑定标题下，将活动上行链路配置名称为 uplink-1，将传输VLAN配置成 232，点击添加

![图片](img_010.webp)

3、上行链路配置完成，如下图所示

![图片](img_011.webp)

5、创建传输节点配置文件

点击<strong>系统>>Fabric>>配置文件>>传输节点配置文件>>添加配置文件</strong>

![图片](img_012.webp)

6、输入传输节点配置文件名称： <strong>TNP</strong>

![图片](img_013.webp)

![图片](img_014.webp)

7、传输节点配置文件完成，如下图

![图片](img_015.webp)
