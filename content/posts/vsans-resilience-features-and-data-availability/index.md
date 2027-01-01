---
title: "vSAN 的弹性功能与数据可用性"
date: 2023-09-04T17:12:04Z
lastmod: 2023-09-04T17:12:04Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南博文系列的一部分。通过以下链接，你可以访问并探索 VMware vSAN 学习指南中的更多主题。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在这篇博文中，我将深入探讨 vSAN 的弹性特性和数据可用性机制，展示它如何帮助你在 vSAN 环境中保护数据安全。

### vSAN 组件状态

在 vSAN 中，组件可能处于活动（Active）、缺失（Absent）、降级（Degraded）或正在重新配置（Reconfiguring）状态。

- <strong>Active（活动）</strong>：活动组件处于正常且可运行的状态。它正在积极参与 vSAN 集群内的读写操作。活动组件功能完好，为虚拟机提供数据服务。
- <strong>Absent（缺失）</strong>：处于缺失状态的组件基本上在 vSAN 集群中遗失或不可用。这可能是由各种原因引起的，例如硬件故障或网络问题。当一个组件被标记为缺失时，意味着 vSAN 无法访问存储在该组件上的数据，并且 vSAN 会检测到一种临时组件故障，即该组件可能会恢复并恢复其工作状态。如果缺失组件在特定时间间隔（默认为 60 分钟）内仍不可用，vSAN 将开始使用数据冗余机制（如 RAID 或镜像）重新构建该组件。
- <strong>Degraded（降级）</strong>：降级状态表示永久性组件故障，并假定该组件不会再恢复到正常工作状态。例如，降级组件可能遭遇了磁盘故障或存储控制器故障，使其可靠性低于其他组件。vSAN 将立即开始重新构建降级组件。
- <strong>Reconfiguring（正在重新配置）</strong>：正在重新配置状态意味着 vSAN 正在主动更改组件或其关联数据的配置。当执行维护任务（如添加或移除磁盘、更改存储策略）时，或者在发生故障后进行数据修复/重建的过程中，可能会出现这种情况。

在正常且健康的情况下，所有组件都标记为活动（Active）。但是，如果某台 ESXi 主机出现问题（例如磁盘故障），组件会被标记为降级（Degraded），vSAN 会尝试对它们进行重新构建。

例如，如果你需要为 ESXi 主机安装补丁并在默认设置下将其置于维护模式，则该组件将转换为缺失（Absent）状态。但是，vSAN 不会立即启动重建过程。相反，它会等待一个预定义的计时器，默认设置为 60 分钟。如果主机在此时限内未退出维护模式，vSAN 将继续启动重建过程。

![图片](img_001.webp)

从下面的屏幕截图中可以看到，属于该虚拟机的所有组件都处于 Active 状态。

![图片](img_002.webp)

现在，如果我尝试将一台主机 (ESXi02) 置于维护模式，该主机内的所有组件都将转换为 <strong>Absent</strong> 状态，如下面的屏幕截图所示。

![图片](img_003.webp)

### vSAN 重新同步

vSAN 重新同步涉及恢复降级或缺失的组件，并同步过时组件以确保它们保持最新状态。当硬件设备、主机或网络发生故障，或者主机置于维护模式后长时间处于离线状态时，将启动此过程。

vSAN 主要在以下场景中执行重新同步：

- 编辑虚拟机 (VM) 存储策略时。
- 主机在故障后重新启动时。
- 主机持续不可用超过 60 分钟（<strong>对象修复计时器 / Object Repair Timer</strong>）。
- 在启用了“完全数据迁移”（Full data migration）模式下将主机置于维护模式时。

![图片](img_004.webp)

> 这正是建议 vSAN 集群中配置的主机数超过最低要求数量的原因之一，以此确保始终能够进行重新同步并保持合规性。

考虑以下场景：在重新同步过程中，之前出现故障的主机重新恢复并返回环境中。vSAN 会如何处理？是会继续构建新组件，还是更新现有组件？

在这种情况下，vSAN 会分别计算构建新组件和重新同步现有组件所需的时间。在评估完每种方法所需的时间后，vSAN 会选择耗时最少的一种方式。

### 持久性组件 (Durability Components)

持久性组件通过创建临时组件来捕获新的写入，从而进一步减少执行重新同步所需的时间。在 vSAN ESA 中，当使用 <strong>Ensure Accessibility</strong>（确保可访问性）选项将主机置于维护模式，且对象使用的是 RAID-5 或 RAID-6 纠删码，同时有足够的故障域可用于写入新的或更新的数据时，系统会在新的故障域上创建一个持久性组件，以捕获所有新的和增量的写入。如果缺失的组件在 <strong>Object Repair Timer</strong>（对象修复计时器）内恢复，它将从持久性组件进行重新同步并重新变为活动状态。随后，该持久性组件将被删除。

![图片](img_005.webp)

参考资料：

https://core.vmware.com/blog/durability-components-raid-56-using-vsan-esa-vsan-8-u1

https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vsan-monitoring.doc/GUID-04ED9C07-BC61-4E3C-9188-9D2E460C9CA3.html

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-monitoring-troubleshooting/GUID-3863B640-3449-46A2-84E0-AC07E5A604FD.html
