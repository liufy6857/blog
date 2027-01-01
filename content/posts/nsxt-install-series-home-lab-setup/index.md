---
title: "NSX-T 安装系列：实验环境——为 NSX-T 配置嵌套 ESXi 主机网络"
date: 2019-12-18T21:30:18+00:00
lastmod: 2020-03-02T18:00:08+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "ESXi", "嵌套虚拟化", "实验环境", "Homelab"]
series: ["NSX-T 安装系列"]
series_order: 2
---

我早就想写一个关于 [NSX-T 安装](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的博客系列，但工作和相关的出差一直占据优先位置。不过，这个圣诞假期给了我机会来撰写一个“逐步”系列，以帮助更广泛的 vCommunity。

正如标题所示，这篇博客适合 SDN 学习者，帮助他们为 NSX-T 环境准备嵌套 ESXi 主机的网络。我将简要介绍我的家庭实验室环境搭建，你可以照此复制以运行全嵌套环境，或根据你拥有的物理服务器和交换机数量进行调整。

我使用一台物理服务器——“Xeon E5-2630L v4”、“192 Gb”内存，以及混合配置的本地安装 NVMe、SSD 和机械硬盘，还有八个物理网卡，这些足以满足（目前 :-)）运行全嵌套环境的所有需求。

我还有一台 Cisco SG350 管理型交换机——但我决定不使用它，因为由于成本增加，许多人投资额外的网络设备并不现实。如果你正在跟读我的“逐步”[NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)，[第 0 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/) 会讨论“高层设计”，即我们要实现的目标，其中包括关于我用什么来模拟物理路由器的快速提示。

即使在家庭实验室中，我也喜欢遵循 VMware VVD 标准；因此，我有一个管理/Edge 合并集群以及相关的计算集群。

<strong>管理集群</strong> – 上述单台物理服务器有两个标准交换机，配置了相应的端口组，如下所示：

| vSwitch | 端口组 | 详情/相关性 |
| --- | --- | --- |
| vSwitch0<br>（1 个物理网卡） | Management Network | 物理 ESXi 主机 |
|  | VMotion | VMotion 网络 |
|  | VM Network | 供所有虚拟机使用，即 vCenter Server、NSX-T 管理集群、ESXi 虚拟机（嵌套）及其他 |
|  | PG-ToR-A-11 | 站点 A 机架顶部交换机网络 |
|  | PG-ToR-A-12 | 站点 A 机架顶部交换机网络 |
|  | PG-ToR-B-11 | 站点 B 机架顶部交换机网络 |
|  | PG-ToR-B-12 | 站点 B 机架顶部交换机网络 |
| vSwitch1<br>（无物理网卡） | NSX-T Overlay | Geneve 封装流量 |

<strong>注意：“</strong>vSwitch1”未分配任何物理网卡，而“vSwitch0”只有 1 个（也可以更多，但由于所有内容都以嵌套方式运行，这应该足够）。下图有助于直观展示上述设置：

![图片](img_001.webp)

<strong>计算集群 –</strong>有两个计算集群，每个站点一个。所有 ESXi 主机（位于各站点相应的计算集群中）都作为虚拟机托管在“Mgmt”集群中（即前面所述的单台物理 ESXi 主机）。每个计算 ESXi 虚拟机有 4 个网卡，前两个连接到“VM Network”，其余两个连接到“NSXt-Overlay”端口组，如下图所示：

![图片](img_002.webp)

计算 ESXi 主机被添加到相应站点 A/B 的 vCenter Server 计算集群中。
站点 A 使用 <em>“Compute-NSXt-A-11_vDS”</em> 用于前两个网卡，其余两个未使用（之后在“逐步”[NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 中由 N-VDS 使用）：

![图片](img_003.webp)

在“<em>Compute-NSXt-A-11_vDS”</em> 下配置的端口组用于管理和 VMotion 网络流量，如下图所示：

![图片](img_004.webp)

上述图片仅来自站点 A 的 ESXi 主机。站点 B 的 ESXi 主机网络完全相同，只是标识命名规则不同，例如“<em>Compute-NSXt-B-11_vDS”等。</em>

至此，vSphere 和嵌套 ESXi 主机网络的家庭实验室搭建就完成了。希望这些内容对你有帮助，接下来——让我们看看 [NSX-T 安装系列：第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)。
