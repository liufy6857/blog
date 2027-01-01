---
title: "【VMware ESXi】使用 smbiosDump 命令获取服务器硬件信息。"
date: 2024-05-27T14:09:00+08:00
lastmod: 2024-09-08T13:55:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "ESXi", "虚拟化", "smbiosDump"]
---

ESXi 5.x 之前版本，通过 SSH 连接至 ESXi 主机，同常规 Linux 发行版一样，可以使用 dmidecode 命令来了解服务器的硬件信息，但在之后版本的 ESXi 主机上，可以使用 smbiosDump 命令来获取服务器硬件信息。

直接运行 smbiosDump 命令可以获取所有硬件信息，但可以配合 grep 命令来限定某一类型信息的输出，下面以联想IBM服务器为例。

1.获取 ESXi 服务器 System 信息。

```bash
smbiosDump | grep -A 6 'System Info'
```

![图片](img_001.webp)

2.获取 ESXi 服务器 Board 信息。

```bash
smbiosDump | grep -A 10 'Board Info'
```

![图片](img_002.webp)

3.获取 ESXi 服务器 Chassis 信息。

```bash
smbiosDump | grep -A 9 'Chassis Info'
```

![图片](img_003.webp)

4.获取 ESXi 服务器 BIOS 信息。

```bash
smbiosDump | grep -A 23 'BIOS Info'
```

![图片](img_004.webp)

5.获取 ESXi 服务器 CPU 信息。

```bash
smbiosDump | grep -A 20 'Processor Info'
```

![图片](img_005.webp)

6.获取 ESXi 服务器内存插槽数量及支持的最大内存容量。

```bash
smbiosDump | grep -A 5 'Physical Memory Array'
```

![图片](img_006.webp)

7.获取 ESXi 服务器所有内存信息（插槽无输出代表没有插入内存）。

```bash
smbiosDump | grep -A 12 'Memory Device'
```

![图片](img_007.webp)

8.获取 ESXi 服务器某个指定内存插槽的信息。

```bash
smbiosDump | grep -A 12 'Memory Device: #10'
```

![图片](img_008.webp)

9.获取 ESXi 服务器 SAS 端口。

```bash
smbiosDump | grep -A 3 'SAS'
```

![图片](img_009.webp)

10.获取 ESXi 服务器 USB 端口。

```bash
smbiosDump | grep -A 3 'Type: 0x10'
```

![图片](img_010.webp)

11.获取 ESXi 服务器 Network 端口。

```bash
smbiosDump | grep -A 3 'Network Port'
```

![图片](img_011.webp)

12.获取 ESXi 服务器 Video 端口。

```bash
smbiosDump | grep -A 3 'Video Port'
```

![图片](img_012.webp)

13.获取 ESXi 服务器 Serial 端口。

```bash
smbiosDump | grep -A 3 'Serial Port'
```

![图片](img_013.webp)

14.获取 ESXi 服务器 PCIE 端口。

```bash
smbiosDump | grep -A 5 'PCI Express'
```

![图片](img_014.webp)

15.获取 ESXi 服务器 UEFI、ME、CSM、MRC、QPI、DSA、IMM 等固件版本。

```bash
smbiosDump | grep -A 0 'UEFI\|ME\|CSM\|MRC\|QPI\|DSA\|Mgmt'
```

![图片](img_015.webp)

当然运行 esxcfg-info 命令也可以查找主机信息，两者搭配，使用效果更佳。

```bash
esxcfg-info | less
```

![图片](img_016.webp)

输入 /vmnicX 搜索网卡编号为X的信息。

![图片](img_017.webp)

输入 /vmhbaX 搜索HBA卡编号为X的信息。

![图片](img_018.webp)
