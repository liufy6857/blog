---
title: "在 VMware 上部署 NetApp VSC 9.7"
date: 2021-01-27T15:47:16Z
lastmod: 2021-01-27T15:47:16Z
categories:
  - "storage"
tags: ["存储", "NetApp", "NetApp VSC", "VMware"]
---

本系列文章旨在介绍 NetApp VSC 9.7 的部署。主要展示两种部署类型：全新安装，以及从基于 9.7 版本的现有安装升级并更新至最新的补丁版本。在“截取屏幕截图”时，最新的补丁版本为 9.7p2。实际上，本指南的主要步骤同样适用于未来的版本。本文的初衷是在[家庭实验室（homelab）](https://domalab.com/build-homelab-setup-idea/)中学习并测试 NetApp Virtual Storage Controller (VSC) 的功能、特性和配置。

好消息是 NetApp VSC 9.7 采用 OVA 格式提供，可轻松安装在 [VMware](https://domalab.com/category/virtualisation/vmware/) vSphere 环境中。也非常适合家庭实验室！本系列文章分为以下几个部分：

- 在 VMware 上部署 NetApp VSC 9.7
- NetApp VSC 9.7 安装
- NetApp VSC 9.7 配置
- NetApp VSC 9.7 补丁升级

NetApp Virtual Storage Controller 提供了一种便捷的方式来轻松管理运行在 NetApp ONTAP 阵列上的 VMware 存储。借助 [VASA Provider](https://blogs.vmware.com/virtualblocks/2016/11/30/vasa-provider-considerations-controller-embedded-vs-virtual-appliance/) 等 VMware 原生框架，NetApp VSC 可以直接将 VMware 数据存储管理并提供给 vSphere ESXi 主机，以及通过 VMware vCenter 控制台进行操作。实际上，NetApp VSC 可以使用光纤通道（Fibre Channel）、iSCSI 和 NFS 协议向 VMware 提供存储。对于 NFS 数据存储，则需要额外安装 NFS VAAI 插件。本指南将介绍采用 iSCSI 存储的操作步骤。

## 如何部署 NetApp VSC 9.7

NetApp VSC 9.7 既可以从 VMware vCenter 安装，也可以直接从 ESXi Web Client 安装。在本文中，我们将通过 VMware vCenter 控制台执行部署流程。下载 NetApp OVA 文件后，接下来在 vCenter 控制台中运行部署新 OVA 模板的向导。

![图片](img_001.webp)

按照常规操作，下一步只需选择 OVA 设备的名称以及要部署到的数据中心（Data Center）。

![domalab.com NetApp VSC 9.7 deployment](img_002.webp)

在下一个界面中，根据所选数据中心中的可用主机和集群选择所需的主机。建议选择一台至少有 8GB-12GB 内存可分配给该设备的主机，至少在首次安装时如此。实际上在标准使用中，它几乎从不活跃使用所有分配的内存。这非常不错，尤其是对于相比生产环境资源有限的家庭实验室而言。好消息是 NetApp VSC 还会安装 VM tools，这也有助于管理设备虚拟硬件的资源。

![domalab.com NetApp VSC 9.7 deployment](img_003.webp)

在下一个界面中，只需快速查看信息并继续下一步。对于家庭实验室安装用途，并不严格要求厚置备（Thick Provisioning），这意味着可以节省一些空间。

![domalab.com NetApp VSC 9.7 deployment](img_004.webp)

此时，接受许可协议以继续。

![图片](img_005.webp)

这里是选择安装 NetApp VSC 9.7 设备的存储位置。从性能角度来看，更改为精简置备（Thin Provisioning）也完全没有问题。

![domalab.com NetApp VSC 9.7 deployment](img_006.webp)

在下一步中，向导会提示选择 NetApp VSC 设备将安装到的 VMware 端口组（Port Group）。建议确保其至少与用于与 NetApp ONTAP 管理界面通信的 VMware 端口组相匹配。

![图片](img_007.webp)

这是向导中最重要的部分。该界面主要需要设备和 VMware vCenter 的网络信息。建议确保 DNS 正向和反向名称解析都能正常工作。此外，请避免使用 DHCP，建议分配静态 IP 地址以实现更好的控制。这些详细信息非常重要，因为安装阶段包含一个根据这些值创建证书的例程。

![domalab.com NetApp VSC 9.7 deployment](img_008.webp)

提供并核对所有必要信息后，最终界面将显示主要设置的摘要。部署过程耗时并不长。下一步是为该虚拟设备运行安装程序。

![domalab.com NetApp VSC 9.7 deployment](img_009.webp)
