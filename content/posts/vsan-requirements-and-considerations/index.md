---
title: "vSAN 8：要求与注意事项"
date: 2023-07-16T16:56:25Z
lastmod: 2023-07-16T16:56:25Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，你可以访问并探索 VMware vSAN 学习指南中的更多主题。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

如前所述，vSAN 是一项集群功能，与高可用性（High Availability，HA）和分布式资源调度程序（Distributed Resource Scheduler，DRS）等其他集群功能类似，都在集群级别实现和启用。这意味着 vSAN 在集群内的所有主机之间统一运行并管理存储资源。

![图片](img_001.webp)

在集群级别启用 vSAN 可以通过利用集群内每台主机的本地存储设备来建立共享存储池。然而，在启用 vSAN 功能之前，务必确认集群和环境满足所有必要的前提条件。这些要求因所选架构的不同而有所差异：即原始存储架构（Original Storage Architecture，OSA）或快速存储架构（Express Storage Architecture，ESA）。此外，部署类型（标准、双节点、延伸）决定了所需的具体要求，其复杂度和规模可能各不相同。在本篇博文中，我将深入探讨 vSAN 8 的各项要求，重点介绍不同的部署类型及其各自的考量因素。

### 硬件要求

以下要求适用于全部<strong>三种部署类型</strong>（标准、双节点、延伸），无论使用哪一种。因此，环境必须满足这些要求。下表概述了原始存储架构（OSA）中混合集群和全闪存集群的各项要求。

| <strong>原始存储架构 (OSA)</strong> | <strong>混合 vSAN 集群</strong> | <strong>全闪存集群</strong> |
| --- | --- | --- |
| 存储设备要求 | 根据 [VMware 兼容性指南](https://www.vmware.com/resources/compatibility/search.php)，所有容量设备、驱动程序和固件版本必须经过认证并兼容。 |  |
| 处于<strong>直通（passthrough）</strong>模式或 <strong>RAID 0</strong> 模式的 RAID 控制器。 |  |  |
| 1- 缓存层需要<strong>一块 SSD</strong>或 PCIe 闪存设备<br>（容量<strong>至少为容量设备上所消耗存储空间的 10%</strong>，不包括镜像等副本）。<br>2- 容量层需要<strong>一块机械硬盘</strong>。 | 1- 缓存层需要<strong>一块 SSD</strong> 或 PCIe 闪存设备<br>2- 容量层需要<strong>一块 SSD</strong> 或 PCIe 闪存设备 |  |
| 主机内存要求 | 取决于磁盘组和设备的数量 – 使用估算工具来评估内存消耗 – 请参阅 [vsansizer.vmware.com](http://vsansizer.vmware.com/)。 |  |
| 闪存引导设备要求 | 对于全新安装，[VMware 强烈建议](https://kb.vmware.com/s/article/82515)使用 <strong>M.2、SSD</strong> 等设备，而不是 USB/SD 卡。 |  |
| 网络要求 | 最低独占带宽为 <strong>1 Gbps</strong>。 | 最低带宽为 <strong>10 Gbps</strong>，独占或共享皆可。 |
| vSAN 集群中的所有主机必须连接到 vSAN <strong>二层或三层</strong>网络。 |  |  |

下表概述了快速存储架构（ESA）中全闪存集群的各项要求。请注意，在该架构中仅支持全闪存集群。

| <strong>Express Storage Architecture (OSA)</strong> | <strong>全闪存集群（All-Flash Cluster）</strong> |
| --- | --- |
| 存储设备要求 | 所有容量设备、驱动程序和固件版本必须根据 [VMware 兼容性指南](https://www.vmware.com/resources/compatibility/search.php) 获得认证并兼容。 |
| 处于<strong>直通（passthrough）</strong>模式或 <strong>RAID 0</strong> 模式的 RAID 控制器。 |  |
| 每个存储池必须至少包含 <strong>四个 NVMe TLC 设备</strong> |  |
| 主机内存要求 | 主机本身至少需要 512 GB 内存。但是对于 vSAN，内存需求取决于主机存储池中存在的设备数量——请参见 [vsansizer.vmware.com/](http://vsansizer.vmware.com/) |
| 闪存引导设备要求 | 对于全新安装，[VMware 强烈建议](https://kb.vmware.com/s/article/82515)使用类似 <strong>M.2、SSD</strong> 的设备，而非 USB/SD 卡 |
| 网络要求 | 1- 至少 <strong>25 Gbps</strong> 带宽（专有或共享均可）<br>2- vSAN 集群中的所有主机必须连接到 vSAN <strong>二层或三层（Layer 2 or Layer 3）</strong>网络。 |

### 软件要求

- 一致的 ESXi 版本：vSAN 集群内的所有 ESXi 主机必须运行相同的版本。这可确保兼容性并避免由 ESXi 版本混用引发的潜在问题。
- vCenter 兼容性：管理 vSAN 集群的 vCenter 服务器版本可以高于 ESXi。这允许在保持 vSAN 环境稳定性和功能的同时，灵活地独立升级 vCenter。

### 许可证要求

在满足上述所有要求并成功搭建 vSAN 集群后，必须为该集群分配适当的 vSAN 许可证。主要有两种类型的 vSAN 许可证可用：

- 订阅许可（Subscription Licensing）：VMware vSAN 可按每核心（per Core）指标授权，并在 Standard、Advanced、Enterprise 和 vSAN+ 版本中提供。

- 永久许可（Perpetual Licensing）：VMware vSAN 可按 CPU、按虚拟桌面基础架构 (VDI) 的 10 或 100 个许可证包的并发用户数，以及按远程办公室/分支机构 (ROBO) 实施的 25-VM 许可证包中的每台虚拟机 (VM) 进行许可。除 vSAN Enterprise Plus 仅支持按 CPU 许可外，vSAN Standard、Advanced 和 Enterprise 版本均可基于这三个指标进行许可。

这些选项中的每一项都包含多种类型，我强烈建议您参考此 [VMware 官方文档](https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/products/vsan/vmware-vsan-licensing-guide.pdf)获取更多信息。我知道这可能有点复杂。如果您在 vSAN 许可方面需要帮助，请务必咨询专家，他们可以指导您完成整个流程并帮助您做出明智的决定。我们 [ITQ](https://itq.eu/) 的团队由获得 VMware 认证的专业人员组成，随时为您提供从初期咨询到部署的定制化咨询服务。

现在，我将讨论关于为您环境所选择的部署类型的若干注意事项。

### 注意事项

#### 1- 标准 vSAN 集群

![图片](img_002.webp)

在规划 vSAN 的标准部署时，除上述要求外，还必须考虑几个基本的前提条件：

- vSAN 要求集群中至少有 <strong>三台 ESXi</strong> 主机
- 主机之间的<strong>网络往返延迟</strong>不应超过 <strong>1 毫秒</strong>。
- <strong>建议</strong>采用<strong>至少 10 Gbps 的专用</strong>网络连接，以获得最佳性能。

#### 2- 双节点 vSAN 集群

![图片](img_003.webp)

对于资源有限的远程办公室和分支机构 (ROBO) 部署，vSAN 提供了双节点配置。对于此类部署，应考虑以下要求：

- vSAN 要求集群中包含 <strong>两台 ESXi</strong> 主机
- 在双节点配置中，使用 <strong>vSAN 见证 (vSAN Witness)</strong> 设备来提供必要的仲裁法定人数 (Quorum)。它可以作为虚拟机部署，也可以部署在物理硬件设备上。建议将 vSAN 见证设备部署在<strong>第二位置</strong>，不过也可以部署在同一站点内的备用主机上。
- 主机之间的<strong>网络往返延迟 (RTT)</strong>不得超过 <strong>1 毫秒</strong>。
- 主机与见证主机之间的<strong>网络往返延迟</strong>不得超过 <strong>200 毫秒</strong>。

#### 3- vSAN 延伸集群 (Stretched Cluster)

![图片](img_004.webp)

vSAN 延伸集群允许企业跨地理上分散的位置实现高可用性。要实施延伸集群，必须满足以下额外要求：

- 需要一个 <strong>vSAN 见证 (vSAN Witness)</strong> 设备来为延伸集群配置提供必要的仲裁法定人数 (Quorum)。它可以作为虚拟机部署，也可以部署在物理硬件设备上。它应部署在独立于主站点和备用站点、但与这两个站点均保持连接的<strong>第三位置</strong>。
- 主机之间的<strong>网络往返延迟</strong>不得超过 <strong>1 毫秒</strong>。
- 站点之间的<strong>网络往返延迟</strong>不得超过 <strong>5 毫秒</strong>。低延迟、高带宽的网络连接对于<strong>维持同步数据复制</strong>至关重要。
- 站点（主站点和备用站点）与见证主机之间的网络往返延迟应保持在 <strong>200 毫秒</strong>以下。

成功部署 vSAN 环境需要周密的规划并充分考虑各项关键要求。通过确保硬件兼容、软件版本保持最新、网络配置正确并适当定义存储策略，您便可以利用 vSAN 的强大功能构建具有弹性、可扩展且经济高效的软件定义存储基础架构。我认为我们已经充分讨论了每种部署类型的要求和注意事项，现在是时候为安装准备阶段做准备了。

后会有期！
