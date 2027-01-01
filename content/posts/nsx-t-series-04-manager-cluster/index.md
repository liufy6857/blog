---
title: "NSX-T 系列：第 04 部分 - 配置 NSX Manager 集群"
date: 2021-08-14T13:09:59+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "集群"]
series: ["NSX-T 系列"]
series_order: 4
---

## 1、介绍

组成 NSX Manager 或全局管理器集群可以提供高可用性和可靠性。仅在 vCenter Server 管理的 ESXi 主机上支持使用 UI 部署节点。

从 UI 中部署新节点时，该节点连接到第一个部署的节点以组成集群。第一个部署的节点的所有存储库详细信息和密码将与新部署的节点进行同步。第一个节点称为 Orchestrator 节点，因为它包含准备集群主机所需的 VIB 和安装文件的原始副本。Orchestrator 节点还帮助确定正在运行升级协调器的节点。在将新节点添加到集群后，NSX-T Data Center 使用存储库 IP 同步新集群节点上的 VIB 和安装文件的存储库。

要创建 NSX Manager 集群，请部署两个其他节点以组成集群（总共包含三个节点）。

要创建全局管理器集群，请部署两个其他节点以组成集群（总共包含三个节点）。不过，如果全局管理器安装了 NSX-T Data Center 3.0.0，请仅部署一个节点，而不要组成集群。

## 2、添加NSX Manager

1、通过浏览器登录NSX Manager 管理界面，依次点击<strong>系统</strong>-<strong>设备</strong>-<strong>NSX Manager,</strong>在右侧点击<strong>添加NSX设备，</strong>将会出现添加设备的向导。

![图片](img_001.webp)

2、根据页面提示，输入第二台NSX Manager设备的主机名和IP地址信息，以及设备的节点大小。

![图片](img_002.webp)

3、在配置页面，选择第二台NSX Manager存放的计算管理器和集群资源、网络资源信息

![图片](img_003.webp)

4、在访问权限和凭据页面，按需够玄是否启用SSH服务和启用root访问权限，输入各个角色密码

![图片](img_004.webp)

5、接着部署第3台NSX Manager设备

![图片](img_005.webp)

6、与部署第2台设备的步骤一样，输入主机名和IP地址信息，选择节点大小。

![图片](img_006.webp)

7、选择计算管理器和虚拟机主机和存储网络资源

![图片](img_007.webp)

8、正在部署中

![图片](img_008.webp)

9、部署完成

![图片](img_009.webp)

## 3、配置集群VIP

1、点击设置虚拟IP

![图片](img_010.webp)

2、输入规划的NSX Manager 的VIP地址

![图片](img_011.webp)

3、VIP配置完成，后续可通过该VIP访问NSX Manager 管理控制台

![图片](img_012.webp)
