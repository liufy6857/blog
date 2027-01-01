---
title: "配置标准 vSAN 集群 (ESA)"
date: 2023-07-28T23:46:02Z
lastmod: 2023-07-28T23:46:02Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "vSAN ESA"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

标准 vSAN 群集（也称为单站点群集）是大多数组织的主要部署类型。它包含至少<strong>三个位于同一站点的具有相同角色的主机</strong>。由于其在<strong>单站点</strong>内的可扩展性、高性能和容错能力，该部署是通用工作负载的理想选择。但是，务必考虑到由于所有主机都位于同一地理位置，标准 vSAN 群集<strong>缺乏异地冗余能力</strong>，因此极易受到<strong>站点级别潜在故障</strong>的影响。

![图片](img_001.webp)

在这篇博文中，我将指导您完成设置和配置 vSAN 标准群集的过程。出于演示目的，我将利用以下配置来建立一个小规模环境。通过此环境，我能够逐步演示创建和配置标准 vSAN 群集的过程。此外，该配置还将为本系列博文后续章节进行进一步测试奠定坚实的基础。

> 这并没有得到 VMware 的官方支持，因为 <strong>vSAN ESA</strong> 仅在结合使用 <strong>vSAN Ready Nodes</strong> 时才受官方支持。

1. 4 个嵌套（nested）ESXi 主机 (VMware ESXi, 8.0.0, 21203435)
  - 每台主机共有 8 个网络适配器
    - 2 个网络适配器用于管理网络
    - 2 个网络适配器用于生产网络
    - 2 个网络适配器用于 vMotion 网络
    - 2 个网络适配器用于 vSAN 网络
  - 每台主机有 1 块 100 GB 容量的 NVMe 硬盘，供 ESXi 本身使用
  - 每台主机有 4 块 300 GB 容量的 NVMe 硬盘，用于 vSAN 数据存储
  - 每台主机配备 8 核 CPU
  - 每台主机共有 24 GB 内存

我将首先利用其中三台 ESXi 主机建立一个新的 vSAN 群集，第四台主机则用于后续集成，以展示群集的可扩展性。这种方法将对 vSAN 群集如何逐步扩容进行实际演示，展示其根据需要随时容纳更多主机的动态能力。

![图片](img_002.webp)

为了配置 vSAN 标准群集，您的环境必须满足所有要求。有关更多信息，请参见以下链接。

> [vSAN 8：要求和注意事项](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)

### 配置标准 vSAN 群集

该步骤与我们之前设置双节点 vSAN 群集的方法非常相似，仅在网络配置上做了一些微调。进行这些更改是为了探索构建更高效、更健壮的 vSAN 群集网络的替代方案。

> [配置双节点 vSAN 群集 (ESA)](https://blog.yahyazahedi.com/2023/07/21/configure-2-node-vsan-cluster-esa/)

1- 在 vSphere Client 主页中，右键单击数据中心并选择<strong>New Cluster</strong>（新建群集）。

2- 输入群集名称，并启用 <strong>DRS</strong>、<strong>vSphere HA</strong> 以及 <strong>vSAN</strong> 群集功能。

3- 勾选 <strong>Manage all hosts in the cluster with a single image</strong>（使用单个映像管理群集中的所有主机）复选框以创建由单个映像管理的群集，然后单击 <strong>Next</strong>（下一步）。

4- 选择所需的映像并单击 <strong>Next</strong>（下一步）。

5- 检查群集详细信息并单击 <strong>Finish</strong>（完成）。

下面的 GIF 演示了所有这些步骤。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="424" role="img" aria-label="图片"><source src="img_003.mp4" type="video/mp4"></video>

6- 创建群集后，将显示 <strong>Quickstart</strong>（快速入门）工作流，可让您快速配置群集。只需在 <strong>Add hosts card</strong>（添加主机卡片）中单击 <strong>ADD</strong>（添加），即可打开“添加主机”向导。

![图片](img_004.webp)

7- 您有两个选项：为新主机<strong>输入信息</strong>，或从清单中列出的<strong>现有主机</strong>中进行选择。由于我之前没有将它们加入 vCenter，因此我手动输入主机的名称和凭据。由于所有主机共享相同的 root 凭据，我选择<strong>所有主机使用相同的凭据 (Use the same credentials for all of hosts)</strong>。验证主机信息并点击<strong>下一步 (Next)</strong>。

8- 无需选择或导入映像，因为该步骤已在群集创建过程中完成，点击<strong>下一步 (Next)</strong>。验证主机设置，然后点击<strong>完成 (Finish)</strong>。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="424" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

9- 现在我们已成功将主机添加到群集中，接下来需要对其进行配置。点击<strong>配置 (Configure)</strong>启动配置向导，它将引导您完成必要的设置步骤。

![图片](img_006.webp)

10- 在第一步中，您需要配置网络设置，包括设置分布式交换机、端口组和物理适配器。您有两个选项：可以<strong>创建新的分布式交换机</strong>，也可以<strong>利用现有的分布式交换机</strong>。我决定创建<strong>两个分布式交换机</strong>，一个用于 <strong>vMotion 网络</strong>，另一个用于 <strong>vSAN 网络</strong>。在每个分布式交换机中，我都创建了一个端口组。

对于物理适配器，我将 vmnic 4 和 5 分配给<strong>vMotion 分布式交换机</strong>，将 vmnic 6 和 7 分配给<strong>vSAN 分布式交换机</strong>，如 GIF 中清楚所示。配置完成后，点击<strong>下一步 (Next)</strong>。此分布式交换机映射将应用于群集中的所有主机。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="450" role="img" aria-label="图片"><source src="img_007.mp4" type="video/mp4"></video>

11- 配置 <strong>vMotion 流量</strong>的 IP 地址信息，您可以为第一台主机手动输入 IP 地址，然后利用<strong>自动填充 (AutoFill)</strong>功能自动填充第二台主机的信息，或者手动输入，然后点击<strong>下一步 (Next)</strong>。

12 – 配置 <strong>存储流量</strong>的 IP 地址信息，您可以为第一台主机手动输入 IP 地址，然后利用<strong>自动填充 (AutoFill)</strong>功能自动填充第二台主机的信息，或者手动输入，然后点击<strong>下一步 (Next)</strong>。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="498" role="img" aria-label="图片"><source src="img_008.mp4" type="video/mp4"></video>

13- 在<strong>高级选项 (Advanced Options)</strong>页面上，您可以输入群集设置的信息，包括 DRS、HA、vSAN、主机选项和 EVC。其中某些功能已处于激活状态，因为您在创建 vSAN 群集时已启用了它们。除了 vSAN 选项部分外，我保留了默认设置，在该部分中，我选择<strong>单站点群集 (Single Site Cluster)</strong>作为部署类型，并启用了<strong>静态数据加密 (Data-at-Rest encryption)</strong>，然后再进入下一步。

> 静态数据加密是一项安全功能，可在存储设备从群集中移除时保护该设备上的数据，我将在后续文章中对此进行详细说明。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="486" role="img" aria-label="图片"><source src="img_009.mp4" type="video/mp4"></video>

14- 在“声明磁盘 (Claim disks)”页面上，选择用于创建 vSAN 数据存储的存储设备。如果您使用的是经过验证且兼容的磁盘，可以启用<strong>我希望 vSAN 管理磁盘 (I want vSAN to manage the disks)</strong>。否则，应手动进行选择。我的每台主机都配备了 4 块容量为 300 GB 的 NVMe 磁盘，总存储大小约为 3.5 TB。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="486" role="img" aria-label="图片"><source src="img_010.mp4" type="video/mp4"></video>

15- 如果查看网络配置，您会发现已创建了两个分布式交换机，并且它们对应的 VMKernel 也已自动创建。若要继续，您只需将<strong>生产 (production)</strong>网络和<strong>管理 (management)</strong>网络移动到该虚拟交换机即可。

![图片](img_011.webp)

这就是 vSAN 群集内部主机的网络配置外观。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="380" role="img" aria-label="图片"><source src="img_012.mp4" type="video/mp4"></video>

由于我使用的是嵌套实验环境（nested lab），遇到一些警告是正常的，例如我的 NVMe 设备未经过认证。不过对于实验目的而言，我可以忽略（<strong>Silence Alerts</strong>）这些警告。在实际生产环境中，理想情况下所有项目都应显示为绿色，没有任何错误或警告。一旦确保环境正常无误，您就可以放心地在 vSAN 数据存储中托管虚拟机了。

![图片](img_013.webp)

现在，在重新运行测试并检查 vSAN 服务后，一切看起来都恢复正常了。这表明我们现在已经准备好托管虚拟机并执行与 vSAN ESA 相关的各项任务。在检查<strong>虚拟对象（virtual objects）</strong>时，所有对象都应处于<strong>正常（healthy）</strong>状态并显示为<strong>绿色</strong>。此外，在 <strong>Configure</strong> 选项卡下的 <strong>vSAN –> Services</strong> 中，您可以查看当前设置及其各自的状态。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="504" role="img" aria-label="图片"><source src="img_014.mp4" type="video/mp4"></video>

### 结语

在这篇文章中，我的目标是指导您完成标准或单站点 vSAN 集群的配置流程。在接下来的文章中，我将更深入地解释各项特性和功能。敬请关注更多精彩内容，期待很快与您分享！
