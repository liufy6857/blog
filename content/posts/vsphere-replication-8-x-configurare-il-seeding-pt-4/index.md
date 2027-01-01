---
title: "vSphere Replication 8.x：配置 Seeding（第 4 部分）"
date: 2019-09-12T09:00:12+02:00
lastmod: 2023-04-12T10:56:24+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "存储", "复制"]
series: ["vSphere Replication 8.x 运维"]
series_order: 4
---

![vmware-vsphere-replication-seeding-01](img_001.webp)

为了减少初始同步产生的网络流量，vSphere Replication 集成了 seeding 功能，用于限制需要传输的数据量。

该选项能够快速完成初始复制，而无需将整个虚拟机传输到目标 datastore。这样可以<strong>减少完成操作所需的时间</strong>，并<strong>限制需要传输的数据量</strong>，尤其是在<strong>网络拥堵</strong>或<strong>可用带宽有限</strong>的情况下。

## 博客系列

[vSphere Replication 8.x 安装 - 第 1 部分](https://nolabnoparty.com/vsphere-replication-8-x-installazione-pt-1/)
[vSphere Replication 8.x 故障切换流程 - 第 2 部分](https://nolabnoparty.com/vsphere-replication-8-x-procedura-di-failover-pt-2/)
[vSphere Replication 8.x 流量隔离 - 第 3 部分](https://nolabnoparty.com/vsphere-replication-8-x-isolamento-del-traffico-pt-3/)
vSphere Replication 8.x 配置 seeding - 第 4 部分

## vSphere Replication 中 seeding 的工作原理

为了<strong>减少初始复制中通过网络传输的数据</strong>，可以将待复制 VM 的虚拟磁盘文件复制到目标 datastore，并在配置复制任务时<strong>将其作为 replication seeds 使用</strong>。

在复制过程中，[vSphere Replication](https://www.vmware.com/latam/products/vsphere/replication.html) 会<strong>比较源站点与目标站点之间的差异</strong>，仅复制<strong>发生更改的数据块</strong>。

![vmware-vsphere-replication-seeding-02](img_002.webp)

在配置复制任务时，需要<strong>指定目标 datastore</strong> 以保存被复制的 VM。选择目标 datastore 后，系统会检查该 datastore 中是否已存在<strong>同名磁盘</strong>。如果发现磁盘名称相同，可以选择<strong>将现有磁盘文件用作复制的 seed</strong>。选择该选项后，向导中会提供一个新的页面，可为 VM 的每个磁盘指定 seed。此功能的结果是网络流量大幅减少，因为只有<strong>发生更改的数据块才会被复制</strong>。

如果不使用 seed 选项，复制文件将<strong>保存在一个具有唯一名称的新目录中</strong>。

## 在 vSphere Replication 中配置 seeding

seeding 流程由三个主要步骤组成：

- 下载源 VMDK 文件
- 将 VMDK 文件上传到目标站点
- 配置复制任务

#### 下载源 VMDK 文件

访问保存源虚拟机的 datastore，<strong>找到该 VM 的文件夹</strong>。选中当前文件夹，单击 <strong>Download</strong>，将 [VMDK 文件](https://nolabnoparty.com/vsphere-vm-encryption-installazione-kms-server-pt-1/)下载到本地计算机。要下载这些文件，当前虚拟机必须处于 <strong>power off</strong> 状态。

![vmware-vsphere-replication-seeding-03](img_003.webp)

单击 <strong>Download</strong> 确认。

![vmware-vsphere-replication-seeding-04](img_004.webp)

包含源 VMDK 文件的 <strong>ZIP 文件</strong>会在所选位置生成。

![vmware-vsphere-replication-seeding-05](img_005.webp)

#### 将 VMDK 文件上传到目标站点

在目标站点中，进入 <strong>Storage</strong> 区域，选择要将 VM 文件复制到的 datastore。单击 <strong>Datastore browser</strong>。

![vmware-vsphere-replication-seeding-06](img_006.webp)

选择目标 datastore 后，单击 <strong>Create directory</strong>。输入 <strong>Directory name</strong>，然后单击 <strong>Create directory</strong> 按钮。

![vmware-vsphere-replication-seeding-07](img_007.webp)

单击 <strong>Upload</strong>，将 VM 文件复制到刚创建的文件夹中。完成[上传过程](https://nolabnoparty.com/vsphere-errore-durante-upload-file-nel-datastore/)后，VM 的所有源文件都保存在所选 datastore 中。

![vmware-vsphere-replication-seeding-08](img_008.webp)

#### 配置复制任务

VM 文件复制到目标 datastore 后，在 vSphere Client 中右键单击待复制的 VM，选择 <strong>All Site Recovery actions > Configure Replication</strong>。将显示 <strong>Configure Replication</strong> 向导，其中展示 <strong>VM validation</strong> 状态，指示所选 VM 是否可以配置复制。单击 <strong>Next</strong>。

![vmware-vsphere-replication-seeding-09](img_009.webp)

指定 <strong>Target Site</strong> 和 <strong>vSphere Replication server</strong>，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-seeding-10](img_010.webp)

指定要使用的 <strong>Target datastore</strong>，并启用 <strong>Select seeds</strong> 选项。单击 <strong>Next</strong>。

![vmware-vsphere-replication-seeding-11](img_011.webp)

在 <strong>Select seed</strong> 部分，单击 <strong>Seed</strong> 下拉菜单，选择 <strong>Browse</strong> 以选择源 VMDK 文件。

![vmware-vsphere-replication-seeding-12](img_012.webp)

访问之前复制的<strong>包含 VM 源文件的文件夹</strong>，选择要进行 seed 的对应硬盘（VMDK 文件）。请注意，示例中源 VMDK 文件的大小为 16 GB。

![vmware-vsphere-replication-seeding-13](img_013.webp)

选择正确的硬盘后，启用 <strong>The selected seeds are correct</strong> 选项，确认选择无误。

![vmware-vsphere-replication-seeding-14](img_014.webp)

要继续配置，必须选中 <strong>The selected seeds are correct</strong> 选项。如果不启用，将显示<strong>错误消息</strong>。

![vmware-vsphere-replication-seeding-15](img_015.webp)

指定复制的 <strong>RPO</strong>，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-seeding-16](img_016.webp)

检查已设置的配置，单击 <strong>Finish</strong> 保存配置并启动复制。

![vmware-vsphere-replication-seeding-17](img_017.webp)

初始同步随之启动。

![vmware-vsphere-replication-seeding-18](img_018.webp)

当复制成功完成时，请注意<strong>传输的数据仅有几 MB</strong>，而不是 VM 的总大小（源 VMDK 文件为 16 GB）。这意味着 seed 复制已正确工作，<strong>仅传输了虚拟机上相对于初始副本发生的更改</strong>。

![vmware-vsphere-replication-seeding-19](img_019.webp)

使用 seed 复制后，占用的带宽和所需时间都<strong>显著减少</strong>，在网络性能和节省时间方面带来了明显收益。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-configurare-il-seeding-pt-4%2F&text=vSphere%20Replication%208.x:%20configurare%20il%20seeding%20-%20pt.4&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-configurare-il-seeding-pt-4%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-configurare-il-seeding-pt-4%2F&title=vSphere%20Replication%208.x:%20configurare%20il%20seeding%20-%20pt.4&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-configurare-il-seeding-pt-4%2F&schema=Array&description=vSphere%20Replication%208.x:%20configurare%20il%20seeding%20-%20pt.4)[WhatsApp](https://wa.me/?text=vSphere%20Replication%208.x:%20configurare%20il%20seeding%20-%20pt.4%20https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-configurare-il-seeding-pt-4%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
