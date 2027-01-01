---
title: "ESXTOP 与磁盘性能问题"
date: 2020-01-03T20:41:00Z
lastmod: 2020-01-03T20:41:00Z
categories:
  - "virtualization"
tags: ["VMware", "ESXi", "排错"]
---

软件定义数据中心中常见的问题之一是虚拟机磁盘延迟，这会拖慢应用程序并增加响应时间。当虚拟机所有者或用户反馈系统变慢时，问题随之而来：这种变慢究竟是来自虚拟基础架构、存储设备还是操作系统？又该如何排查？
在本节中，我们将探讨 VMware ESXi 中的存储参数，并向您展示如何在环境中排查磁盘延迟问题。让我们通过 SSH 登录到 ESXi 主机，并利用 esxtop 命令来定位问题。esxtop 支持对所有系统资源（CPU、内存、磁盘和网络）进行监控并收集数据。

通过 SSH 登录到 ESXi 并输入“<strong>esxtop</strong>”，将出现如下窗口，默认显示 CPU 的相关信息。

![图片](img_001.webp)

按“<strong>d</strong>”键切换到磁盘适配器模式以查看关键信息。默认情况下，屏幕每 5 秒刷新一次，可通过输入“<strong>s”</strong>然后再输入<strong>“2”</strong>将其更改为每 2 秒更新一次统计数据。

![图片](img_002.webp)

那么，让我们看看这些统计数据代表什么以及该如何利用它们。

| <strong>CMD/s:</strong> | 每秒发出的命令数。在大多数情况下，它等于 IOPS，除非存在大量的元数据操作（SCSI 命令） |
| --- | --- |
| <strong>READS/s</strong> | 每秒发出的读命令数。 |
| <strong>WRITES/s</strong> | 每秒发出的写命令数。 |
| <strong>DAVG/cmd</strong> | 每条命令在设备上的平均响应时间（以毫秒为单位）。 |
| <strong>KAVG/cmd</strong> | 命令在 VMkernel 中停留的平均响应时间。 |
| <strong>GAVG/cmd</strong> | 客户机（Guest）平均响应时间，计算公式为：DAVG + KAVG = GAVG |

这些计数器报告了 ESX 存储堆栈中三个不同位置的延迟。在下图中，esxtop 中的延迟计数器分别报告了客户机（GAVG）、ESX Kernel（KAVG）和设备（DAVG）的延迟。如您所见，GAVG 是 DAVG 和 KAVG 计数器的总和。

![图片](img_003.webp)

如果 DAVG 参数的延迟较高，则应在底层基础架构中查找问题。如上图所示，DAVG 为 20 毫秒，这与 HBA、光纤网络矩阵（Fabric）、存储阵列 SP 相关。换句话说，您应该检查存储控制器、SAN 交换机、线缆，检查控制器的 CPU 利用率、存储（LUN）的磁盘利用率，以及主机与存储设备之间的任何物理设备，包括存储设备本身。

如果 KAVG 延迟过高，则与您的虚拟基础架构和操作系统相关。请从最底层（即数据存储 datastore）着手排查。查看单个数据存储中的虚拟机数量，并尝试将虚拟机分散到各个数据存储中。每个数据存储都有一个队列，如果上面的虚拟机过多，会导致请求排队，进而导致命令响应延迟。另一个原因可能是虚拟机存储控制器，您使用的是哪种控制器？如果您使用的是 Paravirtual 以外的控制器且您的操作系统支持它，请将控制器更改为 Paravirtual。Paravirtual 支持更高的 IOPS 和更低的 CPU 利用率。我强烈建议您为每个磁盘使用独立的控制器，因为每个 SCSI 控制器都有一个队列，将两个高负载的虚拟磁盘分配给同一个 SCSI 控制器会导致性能下降。

<strong>参考资料</strong>
https://communities.vmware.com/docs/DOC-9279
https://kb.vmware.com/s/article/1008205
http://www.yellow-bricks.com/esxtop/
https://kb.vmware.com/s/article/2053145
