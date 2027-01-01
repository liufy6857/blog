---
title: "vSphere Replication 8.x：故障切换流程（第 2 部分）"
date: 2019-09-05T09:00:05+02:00
lastmod: 2023-04-12T10:56:47+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "故障切换", "高可用"]
series: ["vSphere Replication 8.x 运维"]
series_order: 2
---

![vmware-vsphere-replication-failover-01](img_001.webp)

当生产站点发生故障时，可以启动通过 vSphere Replication 复制到 DR 站点的 VM 的 failover 流程，以<strong>恢复网络服务</strong>。

failover 流程在 [VMware vSphere](https://nolabnoparty.com/vmware-vsphere-6-7-update-2-rilasciato/) Replication 中执行起来非常简单，只需几个步骤即可启动被复制的 VM。

## 博客系列

[vSphere Replication 8.x 安装 - 第 1 部分](https://nolabnoparty.com/vsphere-replication-8-x-installazione-pt-1/)
vSphere Replication 8.x 故障切换流程 - 第 2 部分
[vSphere Replication 8.x 流量隔离 - 第 3 部分](https://nolabnoparty.com/vsphere-replication-8-x-isolamento-del-traffico-pt-3/)
[vSphere Replication 8.x 配置 seeding - 第 4 部分](https://nolabnoparty.com/vsphere-replication-8-x-configurare-il-seeding-pt-4/)

## 启用 failover

要查看<strong>已复制 VM 的状态</strong>（准备好在需要时开机），进入 <strong>Site Recovery</strong> 的 <strong>Replications</strong> 区域。

![vmware-vsphere-replication-failover-02](img_002.webp)

如果生产虚拟机出现问题，可以启动其在 DR 站点中的副本，以<strong>快速恢复所提供服务</strong>。

要执行 failover，进入 <strong>Site Recovery Replication</strong> 页面，右键单击要开机的 VM，从可用选项中选择 <strong>Recover</strong>。请注意，被复制 VM 中保存的数据会更新到<strong>最近一次复制</strong>的状态。

![vmware-vsphere-replication-failover-03](img_003.webp)

选择要使用的 <strong>Recovery option</strong>：

- <strong>Synchronize recent changes</strong> - 在生产站点正常运行的情况下可用，此选项应用于生产站点的<strong>计划维护或停机</strong>。
- <strong>Use latest available Data</strong> - 如果<strong>生产站点出现问题</strong>，则应使用此选项。

此外，还可以启用 <strong>Power on the virtual machine after recovery</strong> 选项，自动开启 VM。单击 <strong>Next</strong>。

![vmware-vsphere-replication-failover-04](img_004.webp)

指定恢复站点中 VM 的 <strong>Folder</strong>，单击 <strong>Next</strong>。

![vmware-vsphere-replication-failover-05](img_005.webp)

指定恢复站点中要使用的 <strong>Resource</strong>，单击 <strong>Next</strong>。

![vmware-vsphere-replication-failover-06](img_006.webp)

单击 <strong>Finish</strong> 启动副本。请务必记住，恢复后的 VM 中的<strong>网络设备将被断开连接</strong>，以避免与生产站点可能发生的冲突。

![vmware-vsphere-replication-failover-07](img_007.webp)

几秒钟后，所选 VM 会在指定的 DR 站点中运行，<strong>Status</strong> 显示为 <strong>Recovered</strong>。

![vmware-vsphere-replication-failover-08](img_008.webp)

查看 vSphere Client，可以看到<strong>已恢复的虚拟机</strong>。

![vmware-vsphere-replication-failover-09](img_009.webp)

要将恢复的 VM 连接到网络，需要<strong>连接 Network device</strong>。右键单击并选择 <strong>Edit Settings</strong>。为 VM 的网络适配器启用 <strong>Connect</strong> 选项。

![vmware-vsphere-replication-failover-10](img_010.webp)

如果已配置 RPO 策略，恢复的 VM 会<strong>根据所设置的 RPO 提供一定数量的 snapshot</strong>。选择其中一个 snapshot，可以将 VM 恢复到<strong>特定的 point in time</strong>。

![vmware-vsphere-replication-failover-11](img_011.webp)

要执行向生产环境的 failback 并<strong>保留 VM 中发生的变更</strong>，需要从 DR 站点向生产站点<strong>配置反向复制</strong>。

如果 [vSphere Replication](https://docs.vmware.com/en/vSphere-Replication/index.html) 使用默认网络进行配置，则 <strong>appliance 会使用管理网络</strong>传输复制数据，从而占用生产网络并影响应用性能。为避免这种情况，应使用专用网络隔离复制流量。在[第 3 部分](https://nolabnoparty.com/vsphere-replication-8-x-isolamento-del-traffico-pt-3/)中，将介绍如何隔离流量，以在不使用管理网络传输数据的情况下<strong>改善整体性能</strong>。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-procedura-di-failover-pt-2%2F&text=vSphere%20Replication%208.x:%20procedura%20di%20failover%20-%20pt.2&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-procedura-di-failover-pt-2%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-procedura-di-failover-pt-2%2F&title=vSphere%20Replication%208.x:%20procedura%20di%20failover%20-%20pt.2&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-procedura-di-failover-pt-2%2F&schema=Array&description=vSphere%20Replication%208.x:%20procedura%20di%20failover%20-%20pt.2)[WhatsApp](https://wa.me/?text=vSphere%20Replication%208.x:%20procedura%20di%20failover%20-%20pt.2%20https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-procedura-di-failover-pt-2%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
