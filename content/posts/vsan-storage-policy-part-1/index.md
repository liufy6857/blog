---
title: "vSAN 存储策略 – 第 1 部分"
date: 2023-08-06T13:11:16Z
lastmod: 2023-08-06T13:11:16Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "存储策略"]
---

这是 VMware vSAN 指南博文系列的一部分。通过使用以下链接，您可以访问并探索 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在上一篇博文中，我们成功配置了 vSAN 集群。现在，我们已准备好在该集群中创建虚拟机并使用 vSAN 数据存储。在虚拟机创建或迁移过程中起着关键作用的重要选项之一是 <strong>虚拟机存储策略（VM Storage Policy）</strong>。但它究竟是什么，又如何影响虚拟机及其与 vSAN 的关系？请继续跟随我深入了解。

![图片](img_001.webp)

<strong>虚拟机存储策略（VM storage policy）</strong>充当了一个蓝图，用于定义虚拟机（VM）及其关联对象在集群中如何存储和保护。它对各个存储方面（如<strong>性能</strong>、<strong>可用性</strong>和<strong>数据保护</strong>）提供了细粒度的控制，允许管理员自定义其虚拟基础架构的行为，以满足多样化的工作负载需求。

如前所述，vSAN 数据存储中的每个虚拟机都会附带一个 <strong>虚拟机存储策略（VM Storage Policy）</strong>，即使您在创建过程中没有明确选择策略，它也会自动使用 <strong>vSAN 默认存储策略（vSAN Default Storage Policy）</strong>。因此，每个虚拟机都有一个与之关联的虚拟机存储策略。现在，让我们仔细了解一下该策略的具体内容及其包含的设置。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="550" role="img" aria-label="图片"><source src="img_002.mp4" type="video/mp4"></video>

如您所见，共有四个不同的选项卡，允许您定义可用性与冗余、性能与容量、安全功能以及一些高级设置。此外，您还可以根据自己的偏好设置存储关联性（storage affinity）。

在本文中，我将深入探讨第一个选项卡，旨在对所有可用配置选项进行全面概述。读完之后，您将对本部分提供的各类配置有清晰的了解。

### 站点容灾度（Site disaster tolerance）

在第一个选项卡中，有两个配置设置。第一个是<strong>站点容灾度（Site disaster tolerance）</strong>，它指的是 vSAN 集群承受整个站点故障而不会丢失数据或中断虚拟机运行的能力。在多站点 vSAN 环境中，数据跨不同物理位置分布和复制，从而提供针对站点故障（包括自然灾害、断电或网络故障）的保护。

![图片](img_003.webp)

<strong>无 (标准集群)（None (standard cluster)）</strong>：这是默认值，不提供容灾功能。

<strong>主机镜像 (双节点集群)（Host Mirroring (2-node cluster)）</strong>：当使用双节点集群时会用到此设置，它在双节点集群中的单台主机内部启用复制。要使用此规则，每个数据主机在存储池中必须至少拥有三块磁盘。

<strong>站点镜像 (延伸集群)（Site mirroring (stretched cluster)）</strong>：数据跨两个站点进行分布和复制，提供针对站点级故障的保护。如果一个站点因自然灾害、断电或网络故障而停机，另一个站点将继续处理虚拟机的运行和数据访问。这种设置可确保在站点发生故障时实现高可用性并最大限度减少数据丢失。

![图片](img_004.webp)

<strong>无 - 将数据保留在首选站点 (延伸集群)（None – keep data on Preferred (stretched cluster)）</strong>：当需要将数据固定到特定站点时，请使用此设置。例如，如果您正在使用 Hadoop、Spark 或 NoSQL 等大数据技术，它们已在应用层维护了数据冗余，您可能希望避免复制此虚拟机，而是将其固定在单个站点（在本例中为首选站点）。

> 为了正确部署此设置，您必须考虑关闭 vSphere DRS 和 HA 选项，以防止虚拟机的自动移动。

![图片](img_005.webp)

<strong>无 - 将数据保留在辅助站点（延伸集群）(None – keep data on Secondary (stretched cluster))</strong>。此设置与上述选项类似，唯一的区别在于，在这种情况下，虚拟机被固定在辅助站点上。

<strong>无 - 延伸集群 (None – stretched cluster)</strong>：此设置不提供站点弹性保护；它仅使用一个站点来存储数据，并且 vSAN 集群将根据存储容量和性能等因素自动处理两个站点之间的数据分配。如果集群所在的站点发生灾难性事件，数据可能会面临风险，并且虚拟机操作可能会中断，直到问题解决。

### 允许的故障数 (Failures to tolerate)

vSAN 存储策略提供了多种可用性和冗余选项，以满足不同应用程序的需求。管理员可以定义<strong>允许的故障数</strong>（通常缩写为 <strong>FTT</strong>），它决定了 vSAN 集群中保留的虚拟机数据副本数量。在发生硬件故障或维护事件时，虚拟机仍受到保护并继续无缝运行，从而防止数据丢失并最大限度地减少停机时间。根据您选择的<strong>站点灾难容忍度 (Site disaster tolerance)</strong>选项，<strong>允许的故障数 (Failures to tolerate)</strong>级别会有所不同。在延伸集群的情况下，它定义了每个站点可以容忍的磁盘或主机故障数。对于非延伸集群，它定义了可以容忍的磁盘故障、主机故障或<strong>故障域 (fault domains)</strong>的数量。

> 什么是故障域 (Fault Domain)？请允许我在本文末尾对其进行完整解释。

![图片](img_006.webp)

您可能会注意到，有两种复制方法：<strong>RAID-1</strong> <strong>（镜像）</strong>和 <strong>RAID-5/6（纠删码）</strong>。RAID-1（镜像）使用更多的磁盘空间来存储对象的冗余副本，但在访问这些对象时能提供更好的性能。另一方面，RAID-5/6（纠删码）使用的磁盘空间较少，但其性能相对有所降低。然而，在 vSAN ESA 中，您可以实现<strong>以 RAID-1 的性能获得纠删码的效率！</strong>这看似难以置信，但这是由于新架构（<strong>Express Storage Architecture</strong>）处理 I/O 的创新方式所带来的。

<strong>无数据冗余 (No data redundancy)</strong>：此选项不为虚拟机对象提供保护，当 vSAN 集群遇到设备或主机故障时，您可能会丢失数据。将主机置于维护模式也需要时间，因为 vSAN 必须将对象从主机中迁出，维护操作才能成功完成。

容量消耗取决于您选择的站点灾难容忍度。

| 站点灾难容忍度 | 容量消耗 |
| --- | --- |
| 无（标准集群） | 不容忍故障，消耗 1 倍的主数据容量 |
| 主机镜像（2 节点集群） | 容忍单台主机故障，消耗 2 倍的主数据容量 |
| 站点镜像（延伸集群） | 容忍单个站点故障，消耗 2 倍的主数据容量 |

<strong>具有主机地缘性的无数据冗余 (No data redundancy with host affinity)</strong>：此选项专为需要将数据绑定到特定主机的情况而设计。例如，在使用 Hadoop、Spark 或 NoSQL 等大数据技术，以及其他在应用层维护数据冗余的应用程序时，您可能不希望复制此虚拟机。此选项仅适用于<strong>无 - 标准集群 (None-Standard Cluster)</strong>或 <strong>无 - 延伸集群 (None-Stretched Cluster)</strong>。

<strong>1 failure – RAID-1 (Mirroring)</strong>：此选项允许容忍单台主机或单个设备的故障，并通过利用 RAID-1 技术创建一个与原始大小相同的副本对象来保护虚拟机对象。对于大小为 100 GB 的虚拟机，它会创建另一个 100 GB 的副本。但是，副本数量和容量消耗取决于您选择的站点容灾方式（Site Disaster Tolerance）。

| 站点容灾方式（Site Disaster Tolerance） | 容量消耗 |
| --- | --- |
| 无（标准集群） | 容忍单台主机故障，消耗主数据容量的 2 倍 |
| 主机镜像（2 节点集群） | 容忍单台主机故障以及剩余主机中的一块磁盘故障，消耗主数据容量的 4 倍，这意味着每台主机上有 2 个副本！ |
| 站点镜像（延伸集群） | 容忍每个站点中的单台主机或磁盘故障，消耗主数据容量的 4 倍，这意味着每个站点上有 2 个副本！ |

<strong>1 failure – RAID-5 (Erasure Coding)</strong>：如果您的虚拟机对象可以通过利用 RAID-5 技术容忍单台主机或设备故障，请指定此选项。对于 vSAN 原生存储架构（OSA），要使用 FTT 为 1 的 RAID-5（纠删码）保护 100 GB 的虚拟机对象，将消耗 133.33 GB，并且至少需要 4 台主机。这意味着数据被写入为由 <strong>3 个数据位和 1 个奇偶校验</strong>位组成的条带，分布在至少 4 台主机上。

> 在此，我仅考虑 vSAN ESA，因此所有假设均基于该架构。

另一方面，vSAN 快速存储架构（ESA）会<strong>根据集群规模创建优化的 RAID-5 格式</strong>。如果集群中的主机数量少于 6 台，vSAN 会创建 <strong>RAID-5 (2+1) 格式</strong>。如果主机数量大于 6 台，vSAN 则使用 <strong>RAID-5 (4+1)</strong> 格式。此外，如果扩展或缩减集群，格式将在发生更改后的 24 小时内自动重新调整。

下图展示了 <strong>RAID-5 2+1</strong>（2 个数据 + 1 个奇偶校验）和 <strong>4+1</strong>（4 个数据 + 1 个奇偶校验）架构方案。

![图片](img_007.webp)

容量消耗取决于您选择的站点容灾方式。

| 站点容灾方式（Site Disaster Tolerance） | 容量消耗 |
| --- | --- |
| 无（标准集群） | 容忍单台主机故障，消耗主数据容量的 1.33 倍 |
| 主机镜像（2 节点集群） | 容忍单台主机故障以及剩余主机中的一块磁盘故障，消耗主数据容量的 2.66 倍 |
| 站点镜像（延伸集群） | 容忍每个站点中的单台主机或磁盘故障，消耗主数据容量的 2.66 倍 |

<strong>2 failures – RAID-1 (Mirroring)</strong>：如果您的虚拟机对象需要使用镜像技术容忍最多两处设备故障，请指定此选项。由于使用 RAID-1（镜像）需要设置 FTT 为 2，因此存在容量开销，在某些情况下可能开销过高。是否使用它取决于具体的场景和需求。

![图片](img_008.webp)

容量消耗取决于您选择的站点容灾方式。

| 站点容灾方式（Site Disaster Tolerance） | 容量消耗 |
| --- | --- |
| 无（标准集群） | 容忍两台主机故障，消耗主数据容量的 3 倍 |
| 主机镜像（2 节点集群） | 容忍单台主机故障以及剩余主机中的两块磁盘故障，消耗主数据容量的 6 倍 |
| 站点镜像（延伸集群） | 容忍每个站点中的两台主机或磁盘故障，消耗主数据容量的 6 倍 |

<strong>2 failures – RAID-6 (Erasure Coding)</strong>：如果您的虚拟机对象可以容忍最多两处设备故障，请选择此选项。要使用 FTT 为 2 的 RAID-6（纠删码）保护 100 GB 的虚拟机对象，您将需要 150 GB 的存储空间。如下面的图像所示，数据被写入为由 4 个数据位和 2 个奇偶校验位组成的条带，分布在至少 6 台主机上。

![图片](img_009.webp)

容量消耗取决于您选择的站点容灾容错能力（Site Disaster Tolerance）。

| 站点容灾容错能力 | 容量消耗 |
| --- | --- |
| 无（标准集群） | 可容忍两台主机故障，消耗 1.5 倍主数据容量 |
| 主机镜像（2 节点集群） | 可容忍一台主机故障以及剩余主机中的两块磁盘故障，消耗 3 倍主数据容量 |
| 站点镜像（延伸集群） | 可容忍每个站点中两台主机或两块磁盘故障，消耗 3 倍主数据容量 |

<strong>3 个故障 – RAID-1（镜像）</strong>：如果您的虚拟机对象可以使用镜像技术容忍多达三台主机或三块磁盘故障，请指定此选项；这可能会引入对于常规工作负载而言过高的容量开销。在极少数情况下，您可能需要此选项。

![图片](img_010.webp)

容量消耗取决于您选择的站点容灾容错能力（Site Disaster Tolerance）。

| 站点容灾容错能力 | 容量消耗 |
| --- | --- |
| 无（标准集群） | 可容忍三台主机故障，消耗 3 倍主数据容量 |
| 主机镜像（2 节点集群） | 可容忍一台主机故障以及剩余主机中的 3 块磁盘故障，消耗 8 倍主数据容量 |
| 站点镜像（延伸集群） | 可容忍每个站点内部三台主机或三块磁盘故障，消耗 8 倍主数据容量 |

如您所见，可以通过使用存储策略在虚拟机级别配置 FTT，以确定应为每个虚拟机的数据创建的副本数量。FTT 的可用选项为 1、2 或 3。FTT 值越高，维护的副本越多，从而带来更高的数据冗余度，但也可能会影响可用存储容量。

通过将<strong>站点容灾容错能力</strong>与适当的 <strong>FTT</strong> 设置相结合，您可以设计出一个高可用且具备弹性的 vSAN 环境，从而防范<strong>全站点</strong>故障以及单台主机故障。

### 故障域（Fault Domains）

我们来讨论一下故障域的概念。我已经多次提到过它，现在正是详细解释该术语的好时机。故障域是指根据 vSAN 主机及其关联存储设备在数据中心内的物理位置，对其进行逻辑分组。<strong>故障域</strong>使 vSAN 不仅能够容忍单个主机、容量设备、网络链路或专用于某个故障域的网络交换机的故障，还能够容忍整个物理机架的故障。

通过了解并正确设置故障域，VMware vSAN 可以优化数据放置、数据复制和故障处理，从而提供更强大、更有弹性的解决方案。让我们看一个示例：数据中心内的 VMware vSAN 集群具有三个机架，每个机架包含三台主机及其关联的存储设备。

![图片](img_011.webp)

默认情况下，vSAN 集群中的每个 ESXi 主机都被视为一个独立的故障域。因此，vSAN 无法保证实现能够确保最高可用性的对象放置，因为它无法感知底层的机架或刀片机箱基础架构。例如，当使用以下配置将数据写入 vSAN 集群时：

- 站点容灾容错能力：<strong>无（标准集群）</strong>
- 允许的故障数（Failures to tolerate）：<strong>1 个故障 – RAID-1（镜像）</strong>。

vSAN 会将数据的两份副本放置在不同的<strong>故障域</strong>中，以确保数据可用性并防范故障。但是，由于我没有配置任何故障域，并且默认情况下 vSAN 中的每个 ESXi 主机都被视为一个故障域，因此它可能会将数据副本放置在同一个机架中（如上图所示）。因此，如果第一个机架发生硬件故障，影响该机架中的所有三台主机，则可能导致数据与副本同时丢失。为了防止此类故障，在这种情况下考虑配置故障域至关重要。

![图片](img_012.webp)

在这种情况下，vSAN 配置为为每个机架创建一个<strong>故障域（fault domain）</strong>，这意味着每个机架中的主机和存储设备被组合在一起作为一个单一故障域。当数据写入 vSAN 集群时，vSAN 会确保数据的多个副本<strong>分布在各个故障域中</strong>以实现冗余。在这里，vSAN 会将数据副本放置在不同的故障域中，以确保数据可用性并防范故障。由于 vSAN 将第一个机架中的数据副本分布在另一个故障域（第二个机架）中，即使整个机架发生故障，数据仍可访问并继续提供服务，集群仍可在不丢失数据的情况下运行并保持高可用性。

### 总结

通过理解并有效利用<strong>站点容灾能力（site disaster tolerance）</strong>、<strong>允许的故障数（failures to tolerate）</strong>设置以及<strong>故障域（fault domains）</strong>，管理员可以设计出高可用且灵活的 vSAN 环境，既能满足其组织的特定需求，又能确保集群内虚拟机的无缝运行和数据保护。

在下一篇文章中，我将探讨第二个标签页，敬请期待！

<strong>参考资料</strong>：

https://core.vmware.com/blog/adaptive-raid-5-erasure-coding-express-storage-architecture-vsan-8

https://core.vmware.com/blog/raid-56-erasure-coding-enhancements-vsan-7-u2

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-AD408FA8-5898-4541-9F82-FE72E6CD6227.html

https://core.vmware.com/blog/raid-56-performance-raid-1-using-vsan-express-storage-architecture
