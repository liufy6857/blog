---
title: "配置双节点 vSAN 集群 (ESA)"
date: 2023-07-21T10:47:52Z
lastmod: 2023-07-21T10:47:52Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "vSAN ESA"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多目标内容。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

双节点（2-node）vSAN 集群是一种仅使用两台物理主机即可构建高可用且具备容错能力存储基础架构的配置方案。对于资源有限但仍需要 vSAN 优势的中小型企业或远程办公室/分支机构（ROBO）环境而言，这种架构非常理想。

![图片](img_001.webp)

正如我在[这篇文章](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)中提到的，双节点 vSAN 集群需要集群中的<strong>两台 ESXi</strong> 主机，以及一个可以部署为虚拟机或硬件设备的 <strong>vSAN Witness</strong>（见证节点）。我将使用虚拟设备来达成这一目标，因为 <strong>vSAN Witness Appliance</strong>（vSAN 见证虚拟设备）与 ESXi 主机类似，通过 <strong>vSphere Lifecycle Manager</strong> 可以轻松进行维护和补丁更新。确保环境满足此类 vSAN 部署的所有必要要求至关重要。

> [vSAN 8：要求与注意事项](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)

为了本次演示，我采用以下配置来搭建一个小型环境。通过此设置，我将演示搭建和配置双节点 vSAN 集群所涉及的步骤，如下图所示。

> VMware 官方并不对此提供正式支持，因为 <strong>vSAN ESA</strong> 仅在采用 <strong>vSAN Ready Nodes</strong> 时才获得官方支持。

1. 2 台嵌套（nested）ESXi 主机（VMware ESXi, 8.0.0, 21203435）
  - 每台主机共有 8 个网络适配器
    - 2 个网络适配器用于管理网络
    - 2 个网络适配器用于生产网络
    - 2 个网络适配器用于 vMotion 网络
    - 2 个网络适配器用于 vSAN 网络
  - 每台主机配备 1 块容量为 100 GB 的 NVMe 硬盘，供 ESXi 系统本身使用
  - 每台主机配备 1 块容量为 300 GB 的 NVMe 硬盘，用于 vSAN 数据存储
  - 每台主机由 8 核 CPU 提供支持
  - 每台主机总内存为 24 GB
2. 一台 vSAN Witness 虚拟设备
  - 1 个网络适配器用于管理网络
  - 1 个网络适配器用于 vSAN 网络

![图片](img_002.webp)

我将首先部署 vSAN Witness Appliance，接着配置双节点 vSAN 集群，随后模拟主机和见证节点故障，以测试该配置的弹性韧性。

### 部署 vSAN Witness Appliance

1- 从 VMware 官网下载虚拟设备（因为我要部署 vSAN ESA，所以选择了 ESA 版本）。

https://customerconnect.vmware.com/de/downloads/info/slug/datacenter_cloud_infrastructure/vmware_vsan/8_0#drivers_tools

![图片](img_003.webp)

2- 右键单击数据中心、集群或主机，然后选择 <strong>Deploy OVF Template</strong>（部署 OVF 模板）。

3- 指定 vSAN Witness Appliance 的<strong>位置</strong>，然后点击 <strong>Next</strong>（下一步）。

4- 为虚拟机输入一个<strong>唯一名称</strong>，选择部署位置，然后点击 <strong>Next</strong>（下一步）。

5- 选择用于运行 vSAN Witness Appliance 的<strong>集群或主机</strong>，然后点击 <strong>Next</strong>（下一步）。

6- 验证 vSAN Witness Appliance 的详细信息，然后点击 <strong>Next</strong>（下一步）。

7- 选择一个<strong>部署配置</strong>，然后点击 <strong>Next</strong>（下一步）。

8- 为 vSAN Witness Appliance 选择<strong>磁盘格式</strong>，接着选择一个<strong>数据存储</strong>，然后点击 <strong>Next</strong>（下一步）。

下面的 GIF 动图演示了所有这些步骤。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_004.mp4" type="video/mp4"></video>

9- 为<strong>管理网络</strong>和<strong>次要网络（Secondary Network）</strong>选择目标网络，然后点击 <strong>Next</strong>（下一步）。

10- 设置 <strong>root</strong> 密码以及网络属性，包括 vSAN 网络和管理网络配置（例如 IP 地址、网关和 DNS），然后单击 <strong>Next</strong>。

> 默认情况下，将选择 <strong>辅助网络 (secondary network)</strong> 作为 <strong>vSAN 流量 (vSAN traffic)</strong> 网络，但您也可以根据需要进行更改。

11- 检查配置页面并单击 <strong>Finish</strong>。部署虚拟机可能需要一些时间。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

12- 部署完成后，打开虚拟设备电源以启动初始化过程，这可能需要几分钟才能完成。如图所示，有两个 IPv4 地址：一个用于 <strong>管理 (management)</strong>，另一个用于 <strong>vSAN 流量 (vSAN traffic)</strong>。

![图片](img_006.webp)

13- 将该设备作为见证 ESXi 主机添加到 vCenter Server，请使用管理地址。

![图片](img_007.webp)

确保 vSAN 见证设备具有两个 VMkernel 接口（<strong>Management</strong> 和 <strong>vSAN</strong>）。

![图片](img_008.webp)

现在 vSAN 见证设备已准备就绪！我们来配置集群。

> 一个 vSAN 见证设备最多可跨 64 个双节点集群共享，支持多达 64,000 个组件，并且为该见证设备分配的资源至少需要 6 个 CPU 和 32GB 内存。

### 配置双节点集群

1- 在 vSphere Client 主页中，右键单击数据中心并选择 <strong>New Cluster</strong>。

2- 输入集群名称，并启用 DRS、vSphere HA 和 vSAN 集群功能。

3- 勾选 <strong>Manage all hosts in the cluster with a single image</strong>（使用单一映像管理集群中的所有主机）复选框以创建使用单一映像进行管理的集群，然后单击 <strong>Next</strong>。

4- 设置所需的映像并单击 <strong>Next</strong>。

5- 查看集群详细信息并单击 <strong>Finish</strong>。

以下 GIF 演示了所有这些步骤。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_009.mp4" type="video/mp4"></video>

6- 集群将显示在 vCenter Server 清单中，并显示 <strong>Quickstart</strong> 工作流。您可以使用 <strong>Quickstart</strong> 工作流快速配置集群。在 <strong>Add hosts card</strong>（添加主机卡片）下，单击 <strong>ADD</strong> 以打开“添加主机”向导。

![图片](img_010.webp)

8- 您有两个选项：为新主机<strong>输入信息</strong>，或从清单中列出的<strong>现有主机</strong>中进行选择。由于我已经将主机添加到了 vCenter，因此我选择 <strong>Existing hosts</strong> 选项并单击 <strong>Next</strong>。

9- 验证主机设置并单击 <strong>Next</strong>，然后在下一页上单击 <strong>Finish</strong>。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_011.mp4" type="video/mp4"></video>

11- 系统将执行一次快速而全面的测试，如果发现任何问题，都会显示在此处。我收到了一些警告，不过由于这是一个嵌套实验环境，只要没有错误，这些警告就无大碍。在 <strong>Configure cluster</strong> 卡片上，单击 <strong>Configure</strong> 打开集群配置向导。

![图片](img_012.webp)

在第一步中，需要配置网络设置，包括设置分布式交换机、端口组和物理适配器。您有两个选项：创建新的分布式交换机，或者使用现有的分布式交换机。

参考我之前分享的图表，我已经按照提供的拓扑专门为此目的创建了一个分布式交换机（Distributed Switch）。在这个环境中我没有使用 VLAN，而是通过物理隔离每个端口组和上行链路来确保隔离性并维持独立的网络段。

![图片](img_013.webp)

12- 我点击 <strong>Use Existing</strong>（使用现有）来选择现有的分布式交换机，然后为 <strong>vMotion network</strong>（vMotion 网络）和 <strong>vSAN network</strong>（vSAN 网络）选择对应的分布式端口组。需要注意的是，快速配置只允许配置 vMotion 和 vSAN 流量。为了正确分配网络适配器，我决定保留前四个网络适配器不变，将剩余的四个网络适配器分配给分布式交换机，如 GIF 所示，然后点击 <strong>Next</strong>（下一步）。

这种与分布式交换机的映射关系将应用到集群中的所有主机。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_014.mp4" type="video/mp4"></video>

13- 在此页面上，为 <strong>vMotion traffic</strong>（vMotion 流量）配置 IP 地址信息。你可以为第一台主机手动输入 IP 地址，然后利用 <strong>AutoFill</strong>（自动填充）功能自动填充第二台主机的信息，或者手动输入，然后点击 <strong>Next</strong>（下一步）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_015.mp4" type="video/mp4"></video>

14- 在 Storage traffic（存储流量）页面上，为 <strong>Storage traffic</strong>（存储流量）配置 IP 地址信息。你可以为第一台主机手动输入 IP 地址，然后利用 <strong>AutoFill</strong>（自动填充）功能自动填充第二台主机的信息，或者手动输入，然后点击 <strong>Next</strong>（下一步）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_016.mp4" type="video/mp4"></video>

15- 在 <strong>Advanced Options</strong>（高级选项）页面上，输入集群设置信息，包括 DRS、HA、vSAN、主机选项和 EVC。我保留默认配置，仅在 <strong>vSAN options</strong>（vSAN 选项）部分中，将部署类型选择为 <strong>Two node vSAN cluster</strong>（双节点 vSAN 集群），然后点击 <strong>Next</strong>（下一步）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_017.mp4" type="video/mp4"></video>

16- 在 Claim disks（声明磁盘）页面上，选择用于创建 vSAN 数据存储的存储设备。如果你使用的是经过验证且兼容的磁盘，可以启用 <strong>I want vSAN to manage the disks</strong>（我想让 vSAN 管理磁盘）。否则，你应该手动选择。我在上一篇文章中提到过，至少需要 4 块 NVMe 磁盘，但在我的实验环境中，我只使用了一块。尽管会显示警告，但我忽略了它，选择了第一块 NVMe 300 GB 磁盘并点击 <strong>Next</strong>（下一步）。如你所见，总计声明的空间为 600 GB。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_018.mp4" type="video/mp4"></video>

17- 选择已添加到 vCenter 清单中充当 <strong>witness host</strong>（见证主机）的主机，然后点击 <strong>Next</strong>（下一步）。在 Review（复核）页面上，检查集群设置，确认无误后，点击 <strong>Finish</strong>（完成）。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_019.mp4" type="video/mp4"></video>

<strong>vSAN</strong> 现已完全配置完毕，处于 <strong>正常</strong> <strong>运行</strong> 状态，并准备好托管虚拟机。因此，我们可以继续创建新的虚拟机，并选择 <strong>vSAN datastore</strong>（vSAN 数据存储）作为存储解决方案。这样我们便能探索 vSAN 上的对象布局以进行进一步检查。

创建了一个带有单个硬盘的 Linux 虚拟机后，我导航到 vSAN 集群并点击了 <strong>Monitor</strong>（监控）选项卡。在 vSAN 部分下，我选择了 <strong>Virtual Objects</strong>（虚拟对象）以访问 vSAN 集群内对应的虚拟对象。需要说明的是，与该特定虚拟机相关联的对象共有三个，如下面的 GIF 所示。

- Hard Disk 1（硬盘 1）：该虚拟磁盘用于存储虚拟机硬盘驱动器的内容。
- Virtual Machine Swap Object 1（虚拟机交换对象 1）：由于虚拟机已开机且未预留其内存，因此会创建该对象。
- VM Home（虚拟机主目录）：该对象是一个目录，其中存储了所有虚拟机小文件，包括 .nvram、.vmsd、.vmx、.vmx-*、.vswp、.log 和 .hlog 文件。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_020.mp4" type="video/mp4"></video>

正如您在上面的 GIF 中所观察到的，当我点击 Hard Disk 1 的 <strong>View Placement Details</strong> 时，Hard Disk 1 前面显示为 <strong>RAID 1</strong>。这表明该硬盘使用 RAID 1 进行保护，这意味着与该硬盘关联的有<strong>两个数据组件</strong>和<strong>一个见证组件 (witness)</strong>。其中一个组件充当副本并托管在第二台主机上，从而确保能够容忍单点故障。见证组件<strong>不存储任何数据</strong>；它仅包含达成仲裁 (quorum) 所需的元数据。

为什么要使用 RAID 1 来实现这一点？因为应用了默认的 vSAN 策略，该策略包含以下设置：<strong>NumberOfFailuresToTolerate=1</strong>，并采用 <strong>RAID 1</strong> 技术。

![图片](img_021.webp)

我们的双节点 vSAN 集群运行正常！现在让我故意制造一些故障，以检验系统的行为。

### 见证主机不可用！！

如果 vSAN 见证节点不可用或与集群发生网络分区，虚拟机将继续在两个位置运行。但是，由于该双节点 vSAN 集群已经经历了一处站点故障，因此至关重要的是让 vSAN 见证主机恢复联机，或者为集群部署一个新的见证主机。

作为一项实验，我关闭了 vSAN 设备以观察集群中虚拟机的行为。结果，见证状态变为了 <strong>absent</strong>，但虚拟机仍在正常运行，且两个数据组件均处于正常状态。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_022.mp4" type="video/mp4"></video>

### ESXi 主机不可用！！

如果某台主机发生故障或网络分区，vSAN 会关闭该主机上运行的虚拟机。发生这种情况是因为由于失去仲裁，该虚拟机的组件变得不可访问。但是，另一台主机将启动该虚拟机，并且此主机上的虚拟机将重新获得对其数据的访问权限并可以正常开机。

现在，我将关闭托管 CentOS 虚拟机的 ESXi 主机，看看会发生什么。正如您所见，起初 ESXi01 变为 <strong>unresponsive</strong>，这导致虚拟机变为 <strong>inaccessible</strong>。然而，几秒钟后，虚拟机在<strong>另一台主机</strong>上成功开机启动。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_023.mp4" type="video/mp4"></video>

在这篇文章中，我努力提供了一份详尽的分步指南，介绍如何配置双节点 vSAN 集群并演示其在故障期间的行为。在接下来的文章中，我将引导您完成标准 vSAN 集群的搭建过程，这也将作为本系列后续文章的基础。

希望本文对您有所帮助！
