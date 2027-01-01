---
title: "vSphere Replication：升级流程"
date: 2019-12-10T09:00:45+01:00
lastmod: 2023-04-12T10:56:13+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "升级"]
series: ["vSphere Replication 8.x 运维"]
series_order: 5
---

![vsphere-replication-upgrade-procedure-01](img_001.webp)

随着 VMware 发布 [vSphere Replication](https://nolabnoparty.com/vsphere-replication-8-x-installazione-pt-1/) 8.2，旧安装应进行升级，以使用新增的可用功能。

该流程非常简单，只需要 appliance 出现<strong>极短的服务中断</strong>。

## vSphere Replication 升级路径

vSphere Replication 可以根据已安装且待升级的版本，采用多种方式进行升级：

- <strong>ISO 文件</strong> - 用于将 vSphere Replication 升级到更高版本（例如从 6.5.1 或 8.1 升级到 8.2）
- <strong>VAMI、Update Manager、ISO 文件</strong> - 用于安装发行更新（例如从 8.1 升级到 8.2）

要遵循<strong>正确的升级方式</strong>，请查看 [Compatibility Matrices for vSphere Replication 8.2](https://docs.vmware.com/en/vSphere-Replication/8.2/rn/vsphere-replication-compat-matrix-8-2.html)。<strong>VAMI 或 vSphere Update Manager</strong> 不能用于将 vSphere Replication 从 6.5.1 版本升级到 8.2。

## 通过 ISO 文件升级 appliance

从 VMware 网站下载 <strong>ISO 格式</strong>的 vSphere Replication Appliance 最新版本（当前为 8.2.0.2），并将其保存到<strong>主机可访问的 datastore</strong> 中。尽管示例中使用的版本是 8.2.0.1，但流程并不会改变。

在 vSphere Client 中，右键单击 vSphere Replication Appliance，选择 <strong>Edit Settings</strong>。

![vsphere-replication-upgrade-procedure-02](img_002.webp)

在 <strong>CD/DVD drive 1</strong> 部分，从下拉菜单中选择 <strong>Datastore ISO file</strong> 选项。

![vsphere-replication-upgrade-procedure-03](img_003.webp)

选择之前保存 ISO 文件的文件夹，选择该文件。单击 <strong>OK</strong>。

![vsphere-replication-upgrade-procedure-04](img_004.webp)

勾选 <strong>Connected</strong> 选项，使 ISO 文件在 vSphere Replication Appliance 中可用。单击 <strong>OK</strong> 保存配置。

![vsphere-replication-upgrade-procedure-05](img_005.webp)

在常用浏览器中，输入以 https://IP_vSphere_Replication:5480 格式构成的 <strong>Management Console</strong> 访问地址。输入正确的凭据，单击 <strong>Login</strong>。

![vsphere-replication-upgrade-procedure-06](img_006.webp)

进入 <strong>Update</strong> > <strong>Settings</strong> 部分。在 <strong>Update Repository</strong> 下选择 <strong>Use CDROM Updates</strong> 选项，以从 ISO 文件获取更新。也可以使用 <strong>Use Default Repository</strong> 选项执行次要更新。

![vsphere-replication-upgrade-procedure-07](img_007.webp)

在 <strong>Update</strong> 部分进入 <strong>Status</strong> 区域，单击 <strong>Check Updates</strong> 按钮。

![vsphere-replication-upgrade-procedure-08](img_008.webp)

检测到新版本后，单击 <strong>Install Updates</strong> 继续升级。

![vsphere-replication-upgrade-procedure-09](img_009.webp)

单击 <strong>OK</strong> 确认。

![vsphere-replication-upgrade-procedure-10](img_010.webp)

appliance 正在更新。

![vsphere-replication-upgrade-procedure-11](img_011.webp)

更新操作完成后，需要重启 appliance 以应用新配置。

![vsphere-replication-upgrade-procedure-12](img_012.webp)

进入 <strong>System > Information</strong> 部分，单击 <strong>Reboot</strong>。

![vsphere-replication-upgrade-procedure-13](img_013.webp)

单击 <strong>Reboot</strong> 确认操作。

![vsphere-replication-upgrade-procedure-14](img_014.webp)

appliance 重启后，重新登录。

![vsphere-replication-upgrade-procedure-15](img_015.webp)

进入 <strong>System > Information</strong> 部分，确认已安装的版本。升级已正确安装。

![vsphere-replication-upgrade-procedure-16](img_016.webp)

vSphere Replication Appliance 现已更新到最新版本，可以使用<strong>新增的可用功能</strong>。有关 vSphere Replication 的更多信息，请参阅 [Release Notes](https://docs.vmware.com/en/vSphere-Replication/8.2/rn/vsphere-replication-82-release-notes.html)。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-procedura-di-aggiornamento%2F&text=vSphere%20Replication:%20procedura%20di%20aggiornamento&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-procedura-di-aggiornamento%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-procedura-di-aggiornamento%2F&title=vSphere%20Replication:%20procedura%20di%20aggiornamento&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-procedura-di-aggiornamento%2F&schema=Array&description=vSphere%20Replication:%20procedura%20di%20aggiornamento)[WhatsApp](https://wa.me/?text=vSphere%20Replication:%20procedura%20di%20aggiornamento%20https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-procedura-di-aggiornamento%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
