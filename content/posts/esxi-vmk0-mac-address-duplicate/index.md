---
title: "ESXi — VMK0 适配器 MAC 地址重复问题"
date: 2026-12-28T09:45:41
categories:
  - "virtualization"
tags: ["虚拟化", "esxi", "vmware", "网络", "mac"]
params:
aliases:
  - "/posts/esxi-vmk0-适配器-mac-地址重复问题/"
---
安装 ESXi 时会自动创建一个虚拟适配器 vmk0，它有一个 MAC 地址，该地址复制自第一个被使用的物理网卡。之后即使物理上更换网卡，这个 MAC 地址也不会改变。如果把这网卡插到另一台服务器上安装 ESXi，就会得到一个具有相同 MAC 地址的 vmk0。这非常糟糕：两个 MAC 地址相同的虚拟化主机（hypervisor）开始出现各种异常。

出现同样效果的情况有很多种：

- 安装 ESXi 时使用同一块网卡。
- 用同一个镜像批量部署 ESXi 到多台服务器。
- 手动修改 ESXi 配置文件。
- 使用装在 U 盘里的 ESXi，并把它插到另一台服务器上。
- 把装有 ESXi 的硬盘移到另一个机箱。
- 更换带有板载网卡的主板。
- 更换网卡。

我就是这样把装有 VMFS 的硬盘换到了另一台服务器上，重新配置后保留了原来的 ESXi 系统。而旧服务器则跑了一段时间 Windows，后来又改回了虚拟化平台。问题就是从那时开始的。

管理界面开始时不时失联，vCenter 会丢失主机，虚拟机无法迁移。报错五花八门，例如：

> Failed waiting for data. Error 195887179. Connection reset by peer.
>
> VMotionStream [168574494:1553682792364674222] timed out while waiting for disk 1's queue count to drop below the maximum limit of 32768 blocks. This could indicate either network or storage problems preventing proper block transfer.
>
> Failed to copy source (/vmfs/volumes/60ffef52-911280f8-2ea4-48df37728a30/kafka01/kafka01_1.vmdk) to destination (/vmfs/volumes/59db4f58-78b7c9bc-f177-5820b1e03c90/kafka01/kafka01_1.vmdk): Timeout.
>
> Failed to copy one or more disks.
>
> A fatal internal error occurred. See the virtual machine's log for more details.
>
> The migration transfer failed during the receive operation to socket 73780444154944: received 0/36 bytes: Connection reset by peer.
>
> vMotion migration [168574494:1553682792364674222] failed to read stream keepalive: Connection reset by peer
> Failed waiting for data. Error 195887179. Connection reset by peer.

![](img_001.webp)

网络组的同事帮忙发现了 MAC 地址的问题。我开始排查，并找到了问题根源。

第一台虚拟化主机上的正确配置。物理适配器上的 MAC 地址为 48:df:37:72:8a:30：

![](img_002.webp)

第一台服务器上 vmk0 的 MAC 地址为 48:df:37:72:8a:30：

![](img_003.webp)

两者 MAC 地址一致。

第二台虚拟化主机上的正确配置。物理适配器上的 MAC 地址为 98:03:9b:3c:b4:62：

![](img_004.webp)

第二台服务器上 vmk0 的 MAC 地址为 48:df:37:72:8a:30：

![](img_005.webp)

问题就在这里：两台服务器的 vmk0 使用了同一个 MAC 地址。

### 解决方法

这是一个已知问题：

[https://kb.vmware.com/s/article/1031111](https://kb.vmware.com/s/article/1031111)

最正确的做法是让系统自动识别物理适配器的新 MAC 地址并使用它，对应的命令是：

```bash
esxcfg-advcfg -s 1 /Net/FollowHardwareMac
```

麻烦在于执行后需要重启。而我主机上跑着虚拟机，不能关掉。虚拟机可以迁移，但迁移又会报上面那些错误。怎么办？

再创建一个适配器 vmk1，在它上面启用 vMotion，同时在 vmk0 上禁用 vMotion。也可以把 Management 一起切过去，但我不想去折腾地址和 DNS。

![](img_006.webp)

给 vmk1 配置好网络，使它能够用来迁移虚拟机。现在虚拟机可以正常迁移了。把主机上的虚拟机全部迁走，然后删除 vmk1 适配器。

执行以下命令（SSH 可用就在 SSH 里执行，否则在 ESXi Shell 中执行）：

```bash
esxcfg-advcfg -s 1 /Net/FollowHardwareMac
```

![](img_007.png)

重启服务器。

![](img_008.webp)

搞定！

---

原文：[ESXi — дублирование MAC адреса на адаптере VMK0](https://internet-lab.ru/vmk0_mac_duplicate)（作者：Олег，2022-10-14）
