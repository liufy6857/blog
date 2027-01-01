---
title: "在 Minisforum MS-01 上部署 vSAN 8 ESA"
date: 2024-05-14T09:00:40+02:00
lastmod: 2024-05-14T09:00:40+02:00
categories:
  - "storage"
tags: ["vSAN", "vSAN ESA", "Homelab", "硬件", "存储"]
---

![vsan-8-esa-on-minisforum-ms-01-01](img_001.webp)

要在 [Minisforum MS-01](https://store.minisforum.com/products/minisforum-ms-01) 上安装新的 [vSAN 8 ESA](https://core.vmware.com/blog/introduction-vsan-express-storage-architecture)（Express Storage Architecture），主机的内部存储中必须<strong>仅安装 NVMe 磁盘</strong>。

检查用作 hypervisor 的 Minisforum MS-01 的硬件兼容性时，前提条件并未 100% 满足（会提示 NVMe 磁盘不兼容），但<strong>足以完成安装</strong>。

![vSAN 8 ESA 1](img_002.webp)

## 前提条件

本次实施使用了三台 <strong>Minisforum MS-01</strong>，每节点配备 <strong>i9-12900H CPU</strong> 和 <strong>64GB 内存</strong>。

在实施 vSAN 8 ESA 之前，请确认 <strong>Physical adapters</strong> 已正确连接。

![vSAN 8 ESA 2](img_003.webp)

在 Distributed Switch（或 Virtual Switch）中配置一个<strong>专用的 vSAN 端口组</strong>来管理 vSAN 流量。vSAN 流量使用 Minisforum MS-01 提供的 <strong>10 Gbit/s NIC</strong>。

![vSAN 8 ESA 3](img_004.webp)

## 在 Minisforum MS-01 上启用 vSAN 8 ESA

要配置 vSAN 8 ESA，首先需要选择 <strong>vSphere 集群</strong>，然后进入 <strong>Configure > vSAN > Services</strong> 部分。请注意，如果<strong>已启用 HA</strong>，则无法启用 vSAN。单击 <strong>Go to HA Settings</strong> 链接禁用该服务。

![vSAN 8 ESA 4](img_005.webp)

禁用 HA 服务后，即可启用 vSAN。

![vSAN 8 ESA 5](img_006.webp)

vSAN 提供<strong>多种部署选项</strong>：

- <strong>vSAN HCI</strong> - 这是传统的部署方式，计算和存储资源聚合在组成 vSAN HCI 集群的同一批主机中。
- <strong>vSAN Compute Cluster</strong> - 这种拓扑（以前称为 <em>HCI Mesh</em>）仅向同一数据中心内以及来自远程 vCenter 的 vSAN Max 集群提供<strong>计算资源</strong>。
- <strong>vSAN Max</strong> - 这种拓扑仅向同一数据中心内以及来自远程 vCenter 的<strong>一个或多个 vSphere 集群</strong>提供<strong>存储资源</strong>（不提供计算资源）。

在 <strong>Configure > vSAN > Services</strong> 部分，选择 <strong>vSAN HCI</strong> 作为配置类型，<strong>Single site vSAN cluster</strong> 作为拓扑（此配置至少需要三个节点）。单击 <strong>Configure</strong>。

![vSAN 8 ESA 6](img_007.webp)

启用 <strong>vSAN ESA</strong> 开关以使用 vSAN 8 ESA 功能，然后单击 <strong>Next</strong>。

![vSAN 8 ESA 7](img_008.webp)

如果 [vSAN encryption](https://nolabnoparty.com/vsphere-vm-encryption-installazione-kms-server-pt-1/) 不是必需项，单击 <strong>Next</strong>。

![vSAN 8 ESA 8](img_009.webp)

检测到的 NVMe 磁盘<strong>被列为不兼容</strong>，因为它们不在 HCL 中（不过这是实验环境）。对这些磁盘执行<strong>手动 claim</strong>。完成 NVMe 磁盘的 claim 后，单击 <strong>Next</strong> 继续配置。

![vSAN 8 ESA 9](img_010.webp)

如果无需定义 <strong>fault domains</strong>，单击 <strong>Next</strong>。

![vSAN 8 ESA 10](img_011.webp)

单击 <strong>Finish</strong> 启动 vSAN 8 ESA。

![vSAN 8 ESA 11](img_012.webp)

集群正在系统中创建。

![vSAN 8 ESA 12](img_013.webp)

可以在 <strong>Recent Tasks</strong> 部分查看进度状态。

![vSAN 8 ESA 13](img_014.webp)

几分钟后，vSAN <strong>配置成功</strong>。

![vSAN 8 ESA 14](img_015.webp)

<strong>Skyline Health</strong> 也几乎完美。

![vSAN 8 ESA 15](img_016.webp)

只有一个关于<strong>不受支持的 NVMe 磁盘</strong>的警告，但这在意料之中。放心单击 <strong>Silence Alert</strong> 即可。

![vSAN 8 ESA 16](img_017.webp)

vSAN 8 ESA 现已在 VMware 环境中完成配置。请记得<strong>重新启用 HA 服务</strong>。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsan-8-esa-su-minisforum-ms-01%2F&text=vSAN%208%20ESA%20su%20Minisforum%20MS-01&url=https%3A%2F%2Fnolabnoparty.com%2Fvsan-8-esa-su-minisforum-ms-01%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsan-8-esa-su-minisforum-ms-01%2F&title=vSAN%208%20ESA%20su%20Minisforum%20MS-01&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsan-8-esa-su-minisforum-ms-01%2F&schema=Array&description=vSAN%208%20ESA%20su%20Minisforum%20MS-01)[WhatsApp](https://wa.me/?text=vSAN%208%20ESA%20su%20Minisforum%20MS-01%20https%3A%2F%2Fnolabnoparty.com%2Fvsan-8-esa-su-minisforum-ms-01%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
