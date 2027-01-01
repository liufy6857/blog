---
title: "NVIDIA 网络加速的 VMware vSphere with Tanzu 集群参考设计指南（RDG）"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "Tanzu", "vSphere", "网络", "Kubernetes", "RDG"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 7
---

## 简介
以下<strong>参</strong>考<strong>部</strong>署<strong>指</strong>南（<strong>RDG</strong>）介绍了如何在基于 NVIDIA® 加速的端到端 25/100 Gbps 以太网方案上，在单个 vSphere 集群中安装并配置 VMware vSphere Tanzu 7.0 Update 3d 版本以及 NSX-Data Center 3.2 版本。该配置能够运行基于 RDMA 和 DPDK 的应用程序。VMware 的 [vSAN over RDMA](https://www.hpcwire.com/off-the-wire/mellanox-extends-vsphere-with-25g-ethernet-and-a-preview-of-vsan-over-rdma/) 将用作 vSphere Tanzu 工作负载的共享存储。

## 缩写与首字母缩略词
## 简介
为运行基于 RDMA 和 DPDK 的工作负载而配置 Tanzu Kubernetes 集群，可能是一项极其复杂的任务。合理的设计以及软件和硬件组件的选择，可能成为成功部署的关卡性任务。

本指南提供了在单个 vSphere 集群上部署集管理、边缘和工作负载功能于一体的 vSphere with Tanzu 的分步说明，包括技术概述、设计、组件选择和部署步骤。

vSphere with Tanzu 需要特定的网络配置，以实现与 Supervisor Cluster、vSphere 命名空间以及命名空间内运行的所有对象（如 vSphere Pod、VM 和 Tanzu Kubernetes 集群）的连接。我们将通过部署新的 NSX-T Data Center 实例和 vSphere VDS 来手动配置网络。

VMware 的 [vSAN over RDMA](https://www.hpcwire.com/off-the-wire/mellanox-extends-vsphere-with-25g-ethernet-and-a-preview-of-vsan-over-rdma/) 自 ESXi 7.0 U2 版本起已完全通过认证并可用，可用于实际部署。

在本文档中，我们将使用 NVIDIA Network Operator，它负责以 [Host Device Network 模式](https://docs.nvidia.com/networking/display/COKAN10/Network+Operator#NetworkOperator-NetworkOperatorDeploymentwithaHostDeviceNetwork)进行部署和配置。这允许在 Tanzu Kubernetes 集群工作节点上运行 RDMA 和 DPDK 工作负载。

## 参考资料
- [什么是 RDMA？](https://support.mellanox.com/s/article/what-is-rdma-x)
- [RDMA over Converged Ethernet (RoCE)](https://en.wikipedia.org/wiki/RDMA_over_Converged_Ethernet)
- [VMware® ESXi Server 的 ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29&mtag=vmware_driver)
- [NVIDIA Cumulus](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)
- [vSphere with Tanzu](https://www.vmware.com/il/products/vsphere/vsphere-with-tanzu.html)
- [Supervisor Cluster 网络](https://docs.vmware.com/en/VMware-vSphere/7.0/vmware-vsphere-with-tanzu/GUID-B156CDA6-B056-4D1C-BBC5-07D1A701E402.html)
- [VMware vSAN 7 设计指南](https://docs.vmware.com/en/VMware-vSphere/7.0/vsan-70-planning-deployment-guide.pdf)
- [操作指南：配置带 NVIDIA 网络架构的 vSphere Distributed Switch。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=58754901)
- [RDG：VMware vSphere 7.0 U3 上的 VMware vSAN over RoCE。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=47035128)
- [NVIDIA Network Operator](https://docs.nvidia.com/networking/display/COKAN10/Network+Operator)

## 解决方案架构
### 关键组件与技术
- [<strong>NVIDIA Spectrum 以太网交换机</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/)
  灵活的外形规格，提供 16 到 128 个物理端口，支持 1GbE 到 400GbE 的速率。
  NVIDIA Spectrum 交换机基于突破性的硅片技术，针对性能和可扩展性进行了优化，是构建高性能、高性价比且高效的云数据中心网络、以太网存储架构和深度学习互连的理想选择。
  NVIDIA 将基于业界领先的专用集成电路（ASIC）技术的 [NVIDIA Spectrum™](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn4000/) 交换机的优势，与多种现代网络操作系统的选择相结合，包括 [NVIDIA Cumulus® Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)、[SONiC](https://www.nvidia.com/en-us/networking/ethernet-switching/sonic/) 和 [NVIDIA Onyx®](https://www.nvidia.com/en-us/networking/ethernet-switching/onyx/)。

- [<strong>NVIDIA Cumulus Linux</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)
  NVIDIA® Cumulus® Linux 是业界最具创新性的开放网络操作系统，可让您以前所未有的方式自动化、定制和扩展数据中心网络。

- [<strong>NVIDIA ConnectX SmartNIC</strong>](https://www.nvidia.com/en-us/networking/ethernet-adapters/)
  10/25/40/50/100/200 和 400G 以太网网络适配器
  业界领先的 NVIDIA® ConnectX® 系列智能网络接口卡（SmartNIC）提供先进的硬件卸载和加速功能。
  NVIDIA 以太网适配器为超大规模、公有云和私有云、存储、机器学习、AI、大数据以及电信平台带来最高的投资回报率和最低的总拥有成本。

- [<strong>NVIDIA LinkX 线缆</strong>](https://www.nvidia.com/en-us/networking/interconnect/)
  NVIDIA® LinkX® 线缆和收发器产品系列为云、HPC、超大规模、企业、电信、存储和人工智能数据中心应用提供业界最完整的 10、25、40、50、100、200 和 400GbE 以太网产品以及 100、200 和 400Gb/s InfiniBand 产品线。

- [<strong>vSphere with Tanzu</strong>](https://www.vmware.com/il/products/vsphere/vsphere-with-tanzu.html)
  使用现有的 IT 基础设施运行 Kubernetes 工作负载。vSphere with Tanzu 弥合了 IT 与开发者之间的差距，支持本地和云端的云原生应用<strong>。</strong>
- [<strong>VMware vSphere Distributed Switch</strong>](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.networking.doc/GUID-B15C6A13-797E-4BCB-B9D9-5CBC5A60C3A6.html)（VDS）提供了一个集中式界面，您可以通过它配置、监控和管理整个数据中心的虚拟机接入交换。VDS 提供简化的虚拟机网络配置以及增强的网络监控和故障排除能力。
- [<strong>VMware NSX-T Data Center</strong>](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/index.html) 提供敏捷的软件定义基础设施，用于构建云原生应用环境。
  NSX-T Data Center 致力于为具有异构端点环境和技术栈的新兴应用框架和架构提供网络、安全、自动化和运营简化能力。NSX-T Data Center 支持云原生应用、裸机工作负载、多虚拟化管理程序环境、公有云和多云环境。
  NSX-T Data Center 专为开发组织的管理、运营和消费而设计。NSX-T Data Center 允许 IT 团队和开发团队选择最适合其应用的技术。
- [<strong>VMware 的 vSAN over RoCE 支持</strong>](https://core.vmware.com/blog/vsan-7-update-2-rdma-support)（vSAN RDMA）可为 vSAN 提供更高的性能。
- [<strong>RDMA</strong>](https://en.wikipedia.org/wiki/Remote_direct_memory_access)（远程直接内存访问）是一项创新技术，可提升数据通信性能和效率。RDMA 使数据传输更加高效，并支持在服务器与存储之间快速移动数据，而无需使用操作系统或加重服务器 CPU 的负担。吞吐量得以提高，延迟得以降低，CPU 则被解放出来用于运行应用程序。
- [<strong>RDMA over Converged Ethernet</strong>](https://en.wikipedia.org/wiki/RDMA_over_Converged_Ethernet)（RoCE）或 InfiniBand over Ethernet（IBoE）[\[1\]](https://en.wikipedia.org/wiki/RDMA_over_Converged_Ethernet#cite_note-1) 是一种网络协议，允许在[以太网](https://en.wikipedia.org/wiki/Ethernet)上实现[远程直接内存访问](https://en.wikipedia.org/wiki/Remote_direct_memory_access)（RDMA）。它通过将以太网上的 [InfiniBand](https://en.wikipedia.org/wiki/InfiniBand)（IB）传输数据包进行封装来实现这一点。
- [<strong>NVIDIA Network Operator</strong>](https://docs.nvidia.com/networking/display/COKAN10/Network+Operator) 利用 [Kubernetes CRD](https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/) 和 [Operator SDK](https://github.com/operator-framework/operator-sdk) 来管理与网络相关的组件，从而为 Kubernetes 集群中的工作负载实现快速网络、RDMA 和 GPUDirect。

### 逻辑设计
该设置为使用一个 vSphere 集群，其中包含 4 台 ESXi 服务器，连接到两台 [NVIDIA® Spectrum® SN2010 以太网交换机](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn2000/)（管理、入口和出口流量）和一台 [NVIDIA® Spectrum® 2 SN3700 以太网交换机](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn3000/)（高速 vSAN、RDMA 和 DPDK 流量）。

vCenter 和 NSX-T Manager 虚拟机将部署在同一集群中。
![image2022-5-26_11-5-58.png](img_001.webp)

对于生产环境设计，我们建议将 vCenter 和 NSX-T Manager 部署在单独的管理集群中。这也是 VMware Validated Design（VVD）以及基于 VVD 的 VMware Cloud Foundation（VCF）所推荐的做法。

### 网络设计
#### vSphere Tanzu 网络
vSphere with Tanzu 需要特定的网络配置，以实现与 Supervisor Cluster、vSphere 命名空间以及命名空间内运行的所有对象（如 vSphere Pod、VM 和 Tanzu Kubernetes 集群）的连接。

我们将通过部署新的 NSX-T Data Center 实例来手动配置 Supervisor Cluster 网络。

<strong>SL-WL01-DS-01 VDS：</strong>

- <strong>管理网络</strong>（VLAN 1 - 192.168.1.x/24）
  此处将放置 ESXi VMkernel 接口和管理虚拟机，例如 NSX-T Manager 和 vCenter。
  需要 DHCP 和 DNS 服务。本指南不涵盖这些组件的安装和配置。
- <strong>vMotion 网络</strong>（VLAN 1611 – 192.168.11.0/24）
  此处将放置 ESXi vMotion VMkernel 接口。
- <strong>用于 ESXi 主机的 NSX-T Geneve 覆盖网络</strong>（VLAN 1624 - 192.168.24.0/24）——此网络将由 ESXi 主机上的 Geneve 覆盖隧道端点 VMkernel 接口使用。
- <strong>用于 Edge VM 的 NSX-T Geneve 覆盖网络</strong>（VLAN 1625 - 192.168.25.0/24）——此网络将由 Edge VM 上的 Geneve 覆盖隧道端点 VMkernel 接口使用。
- <strong>NSX-T Edge VM 上行链路网络</strong>（VLAN 1630 -192.168.25.0/24）——此网络将用于

<strong>SL-WL01-DS-02 VDS：</strong>

- <strong>vSAN 网络</strong>（VLAN 1612 – 192.168.12.0/24）
  此处将放置 ESXi vSAN VMkernel 接口。
- <strong>RDMA 网络</strong>（VLAN 1614 – 192.168.14.0/24）
  此处将放置 ESXi vSAN VMkernel 接口。

<strong>互联网网络</strong> – 该环境（包括 TKG 集群）可以访问互联网。

![image2022-4-12_14-47-15.png](img_002.webp)

#### Supervisor Cluster 网络
工作负载管理将通过 NSX-T 实现。

- <strong>Pod CIDR</strong>（默认 – 10.244.0.0/20）– 此网络用于 Kubernetes Pod。它将进一步按命名空间或按 TKG 集群划分为 /28 网段。这是一个内部地址池，无需从物理路由器进行路由。
- <strong>Services CIDR</strong>（默认 10.96.0.0/23）– 此网络池将在创建 Kubernetes 服务时使用。这是一个内部地址池，无需从物理路由器进行路由。
- <strong>Ingress CIDR</strong>（192.168.100.0/24）– 当应用部署需要负载均衡服务时，此网络池将提供地址。例如，一个 NSX-T 负载均衡 VIP 将被分配给 Supervisor Cluster 的控制平面 IP 地址。
- <strong>Egress CIDR</strong>（192.168.200.0/24）– 当 Pod 需要与 NSX-T 环境之外的网络通信（例如访问互联网）时，将使用此网络池。例如，当 Pod 访问互联网时，一个 IP 将被分配给 T0 路由器作为源 NAT（SNAT）源地址。
  Ingress 和 Egress CIDR 网络都需要在物理路由器上路由到 T0 作为下一跳。

![image2022-2-17_16-32-30.png](img_003.webp)

### 软件栈组件
本指南假设已安装以下软件和驱动：

- VMware ESXi 7.0.3，内部版本 17630552
- VMware vCenter 7.0.3，内部版本 17694817
- Distributed Switch 7.0.3
- NSX-T 3.2
- 适用于 VMware ESXi Server 的 NVIDIA® ConnectX® 驱动 v4.21.71.101
- NVIDIA® ConnectX®-6DX 固件版本 22.32.2004
- NVIDIA® ConnectX®-6LX 固件版本 26.32.1010
- 网络操作系统（NOS）：NVIDIA Cumulus™ v5.1

### 物料清单
本指南所述 vSphere 环境采用以下硬件配置。

<strong>Supervisor Cluster 硬件：</strong>
![image2022-5-24_10-21-25.png](img_004.webp)

<strong>Supervisor Cluster 计算/存储：</strong>

## 部署与配置
安装 ESXi、vCenter、ESXi 主机、vCenter、配置虚拟 DC、集群、虚拟数据中心、vSphere 集群，以及将 ESXi 主机添加到集群等操作不在本文档的范围内。

![image2022-2-13_22-0-5.png](img_005.webp)

### 布线
本文档涵盖高可用的 VMware vSphere 集群部署。

<strong>Supervisor Cluster：</strong>

![image2022-5-26_11-9-10.png](img_006.webp)

#### vSphere Distributed Switch 设计
![image2022-2-17_11-10-13.png](img_007.webp)

### 网络
#### 前提条件
- <strong>交换机操作系统</strong>
  NVIDIA® Cumulus® Linux v5.1
- <strong>网络适配器</strong>
  NVIDIA ConnectX-6 Lx 和 ConnectX-6 Dx 适配器卡。
  使用最新的固件和驱动版本。有关更多信息，请参阅：
  [操作指南：在 VMware ESXi 6.5 及更高版本上更新 NVIDIA ConnectX-5/6 适配器固件。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=15051708)
  [操作指南：在 VMware ESXi 6.7/7.0 及更高版本上升级 NVIDIA ConnectX 驱动。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=15051785)
- <strong>vSAN over RDMA</strong>
  需要支持 vSAN RDMA Ready 的网络适配器，可在 [vSAN VCG](https://www.vmware.com/resources/compatibility/search.php?deviceCategory=rdmanic&details=1&vsan_type=rdmanic&page=1&display_interval=10&sortColumn=Partner&sortOrder=Asc) 上查找。
- <strong>管理网络</strong>
  需要 DHCP 和 DNS 服务。
  本指南不涵盖这些组件的安装和配置。

#### 主机网络配置
此表提供了 ESXi 服务器、交换机名称及其网络配置的详细信息。

<strong>SL-WL01-Cluster01 Supervisor Cluster</strong>

#### 网络交换机配置
<strong>ESXi 到 Leaf 的连接</strong>

![Switches01.png](img_008.webp)

##### 端口通道和 VLAN 配置
在 <strong>Supervisor Cluster</strong> 中的两台 <strong>Leaf</strong><strong>NVIDIA SN2010</strong> 交换机上运行以下命令，以配置端口通道和 VLAN。
<strong>clx-swx-033</strong> 交换机示例：

###### 交换机控制台
<strong>clx-swx-034</strong> 交换机示例：

交换机控制台

##### 高速 <strong>NVIDIA SN2100 交换机</strong>上的端口通道和 VLAN 配置
在 <strong>vSphere Cluster</strong> 中的高速交换机上运行以下命令，以配置端口通道和 VLAN。

<strong>clx-swx-035</strong> 示例：

###### 交换机控制台
##### 在高速 SN2100 交换机上启用无损 RDMA over Converged Ethernet（使用 PFC 和 ETS）
RoCE 传输用于加速 vSAN 网络。为获得尽可能高的性能，网络被配置为<strong>无损</strong>。

在 NVIDIA Cumulus 的所有 Leaf 交换机上运行以下命令，以配置<strong>无损</strong>网络。

###### 交换机控制台
要检查 RoCE 配置，请运行以下命令：

交换机控制台

### Supervisor Cluster 配置
#### 前提条件
- <strong>主机 BIOS</strong>
  确认正在使用支持 <strong>SR-IOV</strong> 的服务器平台，并查阅服务器平台厂商文档中的 BIOS 设置以在 <strong>BIOS</strong> 中启用 <strong>SR-IOV</strong>。
- <strong>物理服务器配置</strong>
  所有 ESXi 服务器必须为网卡配置相同的 PCIe 插槽位置，并暴露相同的接口名称。
- <strong>Kubernetes 经验</strong>
  熟悉 Kubernetes 集群架构是必不可少的。
- 验证您的环境满足将 vSphere 集群配置为 Supervisor Cluster 的系统要求。有关要求的信息，请参阅[使用 NSX-T Data Center 设置 vSphere with Tanzu 的系统要求](https://docs.vmware.com/en/VMware-vSphere/7.0/vmware-vsphere-with-tanzu/GUID-B1388E77-2EEC-41E2-8681-5AE549D50C77.html#GUID-B1388E77-2EEC-41E2-8681-5AE549D50C77)。
- 为将成为 Supervisor Cluster 一部分的所有 ESXi 主机分配 VMware vSphere 7 Enterprise Plus with an Add-on for Kubernetes 许可证。
- 验证您对集群拥有<strong>修改集群范围配置</strong>权限。
- 验证您的环境中已配置 NTP 并正常工作。![NTP on ESXi.PNG](img_009.webp) ![NTP on vCenter.PNG](img_010.webp)
- 使用以下文档创建并配置 2 个 VMware VDS - [操作指南：配置带 NVIDIA 网络架构的 vSphere Distributed Switch。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=58754901)
  环境中将使用两个 VDS：
  - <strong>SL-WL01-DS01</strong>，包含以下端口组：
    - <strong>SL-WL01-MGMT-VLAN1</strong>
    - <strong>SL-WL01-vMotion-VLAN611</strong>
    - <strong>SL-WL01-Trunk-PG</strong>
  - <strong>SL-WL01-DS02</strong>，包含以下端口组：
    - <strong>SL-WL01-vSAN-VLAN1612</strong>
    - <strong>SL-WL01-RDMA-VLAN1614</strong>
- 使用以下文档创建并配置 VMware vSAN RDMA 集群 - [RDG：VMware vSphere 7.0 U3 上的 VMware vSAN over RoCE。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=47035128)
  作为 Supervisor Cluster 配置的前提条件之一，您需要<strong>创建 VM 存储策略</strong>。在我们的案例中，我们将使用 <strong>vSAN 存储策略</strong>。
- 在 <strong>SL-WL01-Cluster01</strong> vSphere 集群上启用 DRS 和 HA。![DRS On.PNG](img_011.webp) ![HA on.PNG](img_012.webp)
- <strong>启用 SR-IOV。</strong>
  NVIDIA Network Operator 利用 Kubernetes CRD 和 Operator SDK 管理与网络相关的组件，为 TKG 集群中的工作负载实现快速网络和 RDMA。快速网络是 K8s 集群的辅助网络，适用于需要高带宽或低延迟的应用。
  在 Tanzu Kubernetes 集群中，我们可以使用 Dynamic DirectPath I/O 将多个 PCI 直通或 SR-IOV 设备分配给 Kubernetes 工作负载 VM。
  要使其工作，我们需要在 ConnectX-6 Dx 网络适配器上启用 SR-IOV 功能。
  启用 SR-IOV 的步骤：
  1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
  2. 导航到某台 ESXi 主机并选择 <strong>配置</strong><strong>→ 硬件 →</strong><strong>PCI 设备</strong>。单击 <strong>所有 PCI 设备</strong>。单击 <strong>筛选器</strong>。
     ![SR-IOV Enable 01.PNG](img_013.webp)
  3. 输入 <strong>Mellanox</strong> 并单击 <strong>供应商名称</strong>。
     ![SR-IOV Enable 02.PNG](img_014.webp)
  4. 选择 <strong>ConnectX-6 Dx 网卡</strong>。
     ![SR-IOV Enable 03.PNG](img_015.webp)
  5. 单击 <strong>配置 SR-IOV</strong>。
     ![SR-IOV Enable 04.PNG](img_016.webp)
  6. 启用 <strong>SR-IOV</strong> 并设置<strong>虚拟功能（VF）的数量</strong>。
  7. 单击 <strong>确定</strong>。
     ![SR-IOV Enable 05.PNG](img_017.webp)
  8. 单击 <strong>已启用直通的设备</strong>，验证已启用 <strong>8 个 VF</strong>。
     ![SR-IOV Enable 06.PNG](img_018.webp)
- <strong>启用内容库。</strong>
  启用内容库的步骤：
  1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
  2. 导航到 <strong>vCenter</strong><strong>→</strong><strong>菜单</strong><strong>→</strong><strong>内容库</strong>。
     ![Create Content Library 01.PNG](img_019.webp)
  3. 单击 <strong>创建</strong>。
  4. 填写 <strong>名称</strong><strong>→ Tanzu</strong>。
  5. 单击<strong>下一步</strong>。
     ![Create Content Library 02.PNG](img_020.webp)
  6. 选择“已订阅的内容库”。填写 <strong>订阅 URL</strong><strong>→</strong>https://wp-content.vmware.com/v2/latest/lib.json。
  7. 单击<strong>下一步</strong>。
     ![Create Content Library 03.PNG](img_021.webp)
  8. 单击 <strong>是</strong>。
     ![Create Content Library 04.PNG](img_022.webp)
  9. 单击<strong>下一步</strong>。
     ![Create Content Library 05.PNG](img_023.webp)
  10. 选择用于存储 OVA 映像的存储 <strong>→ datastore01-ISCSI</strong>。
  11. 单击<strong>下一步</strong>。
      ![Create Content Library 06.PNG](img_024.webp)
  12. 单击<strong>完成</strong>。
      ![Create Content Library 07.PNG](img_025.webp)
  映像成功下载后如下所示。
  ![Create Content Library 08.PNG](img_026.webp)
- 按照文档 - [操作指南：安装并配置带 NVIDIA 网络架构的 NSX-T。](https://docs.nvidia.com/networking/pages/editpage.action?pageId=71022743) 安装并配置适用于 vSphere 的 VMware NSX-T Data Center。
- <strong>创建 Tier-0 上行链路所需的网段。</strong>
  创建网段的步骤：

1.
  1. 使用 URL<strong>"</strong>[<strong>https://<fqdn or IP></strong>](https://fqdn/)<strong>"</strong> 登录 NSX Manager UI 登录页面。
  2. 导航到 <strong>网络 →</strong><strong>网段</strong>。
  3. 单击 <strong>添加网段</strong>。![Create the Segment required for Tier-0 Uplinks 01.PNG](img_027.webp)
  4. 填写<strong>网段名称</strong>、<strong>传输区域</strong>、<strong>子网</strong>和 <strong>VLAN</strong>。
  5. 单击 <strong>保存</strong>。![Create the Segment required for Tier-0 Uplinks 02.PNG](img_028.webp)
  6. 单击 <strong>否</strong>。![Create the Segment required for Tier-0 Uplinks 03.PNG](img_029.webp) 网段已创建。![Create the Segment required for Tier-0 Uplinks 04.PNG](img_030.webp)

- <strong>配置 Tier-0 网关。</strong>
  配置 Tier-0 网关的步骤：

1.
  1. 使用 URL<strong>"</strong>[<strong>https://<fqdn or IP></strong>](https://fqdn/)<strong>"</strong> 登录 NSX Manager UI 登录页面。
  2. 导航到 <strong>网络 →</strong><strong>Tier-0 网关</strong>。
  3. 单击 <strong>DD Gateway</strong> 并选择 <strong>Tier-0</strong>。![Configure the Tier-0 Gateway 01.PNG](img_031.webp)
  4. 填写 Tier-0 网关<strong>名称</strong><strong>→ T0-EdgeCluster1</strong>。选择 <strong>HA 模式</strong><strong>→ 主备（在我们的案例中，您可以选择主主）</strong>、<strong>故障转移</strong><strong>→ 抢占式</strong>、<strong>Edge 集群 → EdgeCluster1</strong> 以及 <strong>首选 Edge → sl01wl01nsxedge01</strong>。
  5. 单击<strong>保存</strong>。
     ![Configure the Tier-0 Gateway 02.PNG](img_032.webp)
  6. 当询问是否继续配置此 Tier-0 网关时，选择<strong>是</strong>。![Configure the Tier-0 Gateway 03.PNG](img_033.webp)
  7. 单击接口下的 <strong>设置</strong>。![Configure the Tier-0 Gateway 04.PNG](img_034.webp)
  8. 单击 <strong>添加接口</strong>。
     定义 <strong>名称</strong><strong>→</strong><strong>T0-Uplink1-Int</strong>、<strong>类型</strong><strong>→</strong><strong>外部</strong>、<strong>IP 地址/掩码</strong><strong>→</strong><strong>192.168.30.5/24</strong>、<strong>连接到（网段）</strong><strong>→</strong><strong>Seg-T0-Uplink1</strong>、<strong>Edge 节点</strong><strong>→ sl01wl01nsxedge01</strong>。
  9. 单击 <strong>保存</strong>。
     ![Configure the Tier-0 Gateway 05.PNG](img_035.webp)
  10. 单击<strong>为第二个 Edge VM 添加接口</strong>。
      定义 <strong>名称</strong><strong>→</strong><strong>T0-Uplink2-Int</strong>、<strong>类型</strong><strong>→</strong><strong>外部</strong>、<strong>IP 地址/掩码</strong><strong>→</strong><strong>192.168.30.6/24</strong>、<strong>连接到（网段）</strong><strong>→</strong><strong>Seg-T0-Uplink1</strong>、<strong>Edge 节点</strong><strong>→ sl01wl01nsxedge02</strong>。
  11. 单击 <strong>保存</strong>。![Configure the Tier-0 Gateway 06.PNG](img_036.webp)
      下图显示 Tier-0 网关的两个接口均已正确创建。![Configure the Tier-0 Gateway 06b.PNG](img_037.webp)
  12. 单击 <strong>HA VIP 配置</strong>下的 <strong>设置</strong>。![Configure the Tier-0 Gateway 07.PNG](img_038.webp)
  13. 单击 <strong>添加 HA VIP 配置</strong>。填写 <strong>IP 地址/掩码</strong><strong>→</strong><strong>192.168.30.4/24</strong>、<strong>接口</strong><strong>→</strong><strong>T0-Uplink1-Int1</strong>、<strong>T0-Uplink1-Int2</strong>。
  14. 单击 <strong>添加</strong>。
      ![Configure the Tier-0 Gateway 08.PNG](img_039.webp)
      下图显示 HA VIP 配置已成功创建。
      ![Configure the Tier-0 Gateway 08b.PNG](img_040.webp)
  15. 为确保 Tier-0 网关上行链路配置正确，我们应登录到下一跳设备（在我的案例中是 SN2010）执行 ping 测试。
      首先 ping 自身，即交换机上配置的 192.168.30.1，然后 ping Tier-0 网关上配置的 HA VIP。
      ![Configure the Tier-0 Gateway 8c.PNG](img_041.webp)
  16. 最后，我们需要配置一个出去的默认路由，以便容器能够与 NSX-T 域之外的 IP 地址通信。
      在<strong>路由</strong>选项下的<strong>静态路由</strong>中单击 <strong>设置</strong>。
      如果使用 BGP，则此步骤可能有所不同。
      ![Configure the Tier-0 Gateway 09.PNG](img_042.webp)
  17. 单击 <strong>添加静态路由</strong>。填写 <strong>名称</strong><strong>→</strong><strong>Default</strong>、<strong>网络</strong><strong>→</strong><strong>0.0.0.0/0</strong>。
  18. 单击<strong>下一跳</strong>选项下的 <strong>设置</strong><strong>。</strong>
      ![Configure the Tier-0 Gateway 10.PNG](img_043.webp)
  19. 单击 <strong>设置下一跳</strong>。<strong>IP 地址</strong><strong>→</strong><strong>192.168.30.1</strong>。
  20. 单击 <strong>添加</strong>。
      ![Configure the Tier-0 Gateway 11.PNG](img_044.webp)
  21. 单击 <strong>保存</strong>。![Configure the Tier-0 Gateway 12.PNG](img_045.webp)
  22. 单击 <strong>关闭</strong>。![Configure the Tier-0 Gateway 13.PNG](img_046.webp)
  23. 单击 <strong>保存</strong>。![Configure the Tier-0 Gateway 14.PNG](img_047.webp)
  24. 添加静态路由后，一种测试方法是从 NSX-T 域外部进行测试。在我们的案例中，我们有一台位于 NSX-T 域之外的 DG VM，且该 VM 的网关同样指向 SN2010。已从该 VM 向 Tier-0 网关 VIP 执行了 ping 测试。如果 ping 测试成功，则意味着我们添加到 Tier-0 网关的静态路由已成功配置。![Configure the Tier-0 Gateway 15.PNG](img_048.webp)

- <strong>验证 NSX-T 是否已针对 vSphere with Kubernetes 成功设置。</strong>
  由于 NSX-T、vSphere VDS 和物理网络上的所有配置均已设置完成，现在返回工作负载管理，查看是否可以部署工作负载管理集群。

#### 启用工作负载管理并创建 Supervisor Cluster。
启用工作负载管理并创建 Supervisor Cluster 的步骤：

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
2. 导航到 <strong>vCenter</strong><strong>→</strong><strong>菜单</strong><strong>→ 工作负载管理</strong><strong>。</strong>
3. 单击 <strong>开始使用</strong>。
   ![Enabling Workload Management 01.PNG](img_049.webp)
4. 在<strong>选择网络堆栈</strong>下选择 <strong>NSX</strong>。
   ![Enabling Workload Management 02.PNG](img_050.webp)
5. 选择 <strong>vSphere 集群</strong><strong>→ Sl-WL01-Cluster01</strong>。
6. 单击<strong>下一步</strong>。
   ![Enabling Workload Management 03.PNG](img_051.webp)
7. 选择存储策略 <strong>→ vSAN 默认存储策略</strong>。
8. 单击<strong>下一步</strong>。
   ![Enabling Workload Management 04.PNG](img_052.webp)
9. 配置<strong>管理网络</strong>。<strong>网络模式</strong><strong>→ DHCP，网络 → SL-WL01-MGMT-VLAN1</strong>。
10. 单击<strong>下一步</strong>。
    NTP 非常重要。因此，当您在 wcpsvc 日志中看到身份验证错误时，通常与 NTP 工作不正常有关。
    ![Enabling Workload Management 05a.PNG](img_053.webp)
11. 配置<strong>工作负载网络</strong>。
    <strong>vSphere Distributed Switch</strong>→ SL-WL01-DS01，
    <strong>Edge 集群</strong>→EdgeCluster1，
    <strong>DNS 服务器</strong>→ 192.168.1.21，
    <strong>Tier-0 网关</strong>→T0-EdgeCluster1，
    <strong>NAT 模式</strong>→<strong>已启用</strong><strong>（默认）</strong><strong>，</strong>
    <strong>子网前缀</strong>→ /28（默认），
    <strong>命名空间网络</strong>→ 10.244.0.0./20（默认），
    <strong>服务 CIDR</strong>→ 10.96.0.0./23（默认），
    <strong>Ingress CIDR</strong>→ 192.168.100.0/24，
    <strong>Egress CIDR</strong>→ 192.168.200.0/24。
12. 单击<strong>下一步</strong>。
    ![Enabling Workload Management 06.PNG](img_054.webp)
13. 单击 <strong>添加</strong> 选择<strong>内容库</strong>。![Enabling Workload Management 07.PNG](img_055.webp)
14. 选择 <strong>Tanzu</strong> 内容库。
15. 单击 <strong>确定</strong>。![Enabling Workload Management 08.PNG](img_056.webp)
16. 单击 <strong>下一步</strong>。![Enabling Workload Management 09.PNG](img_057.webp)
17. 单击 <strong>完成</strong>。![Enabling Workload Management 10.PNG](img_058.webp)
18. Supervisor Cluster 控制 VM 正在部署。![image2022-2-19_13-23-28.png](img_059.webp)
19. 大约 25 分钟后返回，查看 Supervisor Cluster 的部署情况。![Enabling Workload Management 11.PNG](img_060.webp)

您可以在此处查看网络配置。

![Enabling Workload Management 13.PNG](img_061.webp)

#### 创建新的 VM 类
创建包含第二个高速网络的新 VM 类的步骤：

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
2. 导航到 <strong>vCenter</strong><strong>→</strong><strong>菜单</strong><strong>→ 工作负载管理 → 服务</strong><strong>。</strong>
3. 单击 <strong>知道了</strong>。
4. <strong>单击</strong><strong>创建 VM 类</strong><strong>。</strong>
   ![Create VM Class 00.PNG](img_062.webp)
   填写以下数据：
   <strong>VM 类名称</strong>→ best-effort-2xlarge-pci
   <strong>vCPU 数量</strong>→ 8
   <strong>内存</strong>→ 64 GB
   <strong>添加高级配置</strong>→ 选择 PCI 设备。
   单击<strong>下一步</strong>。
   ![Create VM Class 01.PNG](img_063.webp)
5. 单击 <strong>添加 PCI 设备</strong>并<strong>选择</strong> <strong>Dynamic DirectPath IO</strong>。
   ![Create VM Class 05.PNG](img_064.webp)
6. 选择 <strong>ConnectX Family nmlx5Gen Virtual Function</strong>。如果您不想添加另一个 PCI 设备，请单击<strong>下一步和完成</strong>。
   ![Create new namespace 17.PNG](img_065.webp)
7. 单击 <strong>完成</strong>。
   ![Create new namespace 18.PNG](img_066.webp)

#### 创建命名空间、设置权限、存储，添加内容库和 VM 类
创建命名空间的步骤：

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
2. 导航到 <strong>vCenter</strong><strong>→</strong><strong>菜单</strong><strong>→ 工作负载管理</strong><strong>。</strong>
3. 单击 <strong>命名空间</strong>选项卡<strong>。</strong>
   ![Create new namespace 01.PNG](img_067.webp)
4. 单击 <strong>创建命名空间</strong>。
   ![Create new namespace 02.PNG](img_068.webp)
5. 选择要创建命名空间的 <strong>集群</strong><strong>→ SL-WL01-Cluster01</strong>，并为命名空间指定<strong>名称</strong><strong>→ sl-wl01-ns01</strong>。
6. 单击 <strong>创建</strong>。
   ![Create new namespace 03.PNG](img_069.webp)
7. 命名空间已成功创建。
8. 单击 <strong>添加权限</strong>。
   ![Create new namespace 04.PNG](img_070.webp)
9. 为 [<strong>Administrator@vsphere.local</strong>](mailto:Administrator@vsphere.local) 授予<strong>编辑</strong>角色权限。
   ![Create new namespace 04.PNG](img_070.webp)
10. 单击 <strong>添加存储</strong> 为命名空间添加存储<strong>。</strong>
    ![Create new namespace 06.PNG](img_071.webp)
11. 添加 <strong>存储策略</strong><strong>→ vSAN 默认存储策略</strong><strong>。</strong>
    ![Create new namespace 05.PNG](img_072.webp)
12. 单击 <strong>添加内容库</strong> 添加内容库。
    ![Create new namespace 08.PNG](img_073.webp)
13. 选择 <strong>Tanzu</strong> 内容库。
14. 单击 <strong>确定</strong>。
    ![Create new namespace 08.PNG](img_073.webp)
15. 单击 <strong>添加 VM 类</strong> 添加 VM 类<strong>。</strong>
    ![Create new namespace 10.PNG](img_074.webp)
16. 选择之前创建的 <strong>best-effort-2xlarge-pci</strong> VM 类。由于我们需要第二个高速网络，我们将使用该 VM 类作为 TKC 工作 VM 模板。
    此外，选择 <strong>best-effort-small</strong>。我们将使用该 VM 类作为 TKC 控制 VM 模板。
    ![Create new namespace 11.PNG](img_075.webp)

效果如下所示。

![Create new namespace 12.PNG](img_076.webp)

#### 下载并安装适用于 vSphere 的 Kubernetes CLI 工具
您可以使用适用于 vSphere 的 Kubernetes CLI 工具来查看和控制 vSphere with Tanzu 命名空间和集群。

Kubernetes CLI 工具下载包包含两个可执行文件：标准的开源 kubectl 和适用于 kubectl 的 vSphere Plugin。

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
2. 导航到 <strong>vCenter</strong><strong>→</strong><strong>菜单</strong><strong>→ 工作负载管理</strong><strong>。</strong>选择命名空间 ns-01。
3. 选择 <strong>摘要</strong>选项卡，找到此页面上的<strong>状态</strong>区域。
4. 在<strong>CLI 工具链接</strong>标题下选择 <strong>打开</strong>以打开下载页面。
   ![K8s CLI tools 01.PNG](img_077.webp)
5. 使用浏览器导航到您环境的 Kubernetes CLI 工具下载 URL。有关如何找到下载 URL 的指引，请参阅上面前提条件部分。
   ![K8s CLI tools 02.PNG](img_078.webp)
6. 选择操作系统，具体取决于您的 K8s CLI 客户端 VM 操作系统。
7. 下载 `vsphere-plugin.zip` 文件。
8. 将 ZIP 文件的内容解压到工作目录。
   vsphere-plugin.zip 包包含两个可执行文件：kubectl 和适用于 kubectl 的 vSphere Plugin。`kubectl` 是标准的 Kubernetes CLI。`kubectl-vsphere` 是适用于 kubectl 的 vSphere Plugin，可帮助您使用 vCenter Single Sign-On 凭据对 Supervisor Cluster 和 Tanzu Kubernetes 集群进行身份验证。
9. 将这两个可执行文件的位置添加到系统的 PATH 变量中。
10. 要验证 kubectl CLI 的安装，请启动 shell、终端或命令提示符会话并运行命令 `kubectl`。
    您将看到 kubectl 横幅消息以及 CLI 的命令行选项列表。![K8s CLI tools 03.PNG](img_079.webp)
11. 要验证适用于 kubectl 的 vSphere Plugin 的安装，请运行命令 `kubectl vsphere`。
    您将看到适用于 kubectl 的 vSphere Plugin 横幅消息以及该插件的命令行选项列表。![K8s CLI tools 04.PNG](img_080.webp)

#### 创建 TKG 集群
在 Kubernetes 客户端 VM 上启动 shell、终端或命令提示符会话。在我们的实验中，这是一台 Ubuntu 20.04 VM。

首先，我们登录到 Supervisor Cluster。

###### K8s CLI VM 控制台
获取节点列表、命名空间列表，并将上下文设置为我们之前创建的新命名空间。

###### K8s CLI VM 控制台
确保 StorageClass 可用，并且 TKG 客户集群虚拟机映像已同步并在内容库中可用。这些映像用于在 TKG 客户集群中创建控制平面 VM 和工作节点 VM。

###### K8s CLI VM 控制台
上述输出显示一切正常。我们已切换到新命名空间，并已验证存储类、虚拟机映像和 VM 类均可用。现在我们可以继续部署 TKG 客户集群。以下用于部署集群的清单文件。

我们创建了以下清单文件 <strong>sl-wl01-tkc01.yaml</strong>。在此清单中，我们请求了<strong>一个控制平面节点</strong>和<strong>3 个工作节点</strong>。

我们将使用 <strong>vsan-default-storage-policy</strong> 作为<strong>存储类</strong>，因为这是我们在该命名空间中配置的唯一一个存储类。

节点规模设置为：<strong>控制平面节点</strong>使用 <strong>best-effort-small</strong>，<strong>工作节点</strong>使用 <strong>best-effort-2xlarge-pci</strong>。

两者都将使用 <strong>v1.20.8---vmware.1-tkg.2 虚拟机映像</strong>。

将为每个工作节点添加两个卷，分别为 200GB 和 50GB。

将使用自定义 Antrea CNI。

有关更多信息，请参阅：https://docs.vmware.com/en/VMware-vSphere/7.0/vmware-vsphere-with-tanzu/GUID-B1034373-8C38-4FE2-9517-345BF7271A1E.html

要创建清单文件 <strong>sl-wl01-tkc01.yaml</strong>，请运行。

###### K8s CLI VM 控制台
<strong>sl-wl01-tkc01.yaml</strong> 示例：

###### K8s CLI VM 控制台
要构建 TKG 集群，请运行。

###### K8s CLI VM 控制台
要查看部署进度，首先让我们查看集群（5-10 分钟后）。

###### K8s CLI VM 控制台
查询作为控制平面和节点后端的 VM。

###### K8s CLI VM 控制台
非常有趣的是对集群执行 describe。

K8s CLI VM 控制台

从 UI 角度看，我们现在可以在 tkg-guest-01 命名空间中看到已部署的 TKG 集群。我们还可以看到控制平面节点和三个工作节点。

![Create new TKC 08.PNG](img_081.webp)

选择 <strong>sl-wl01-tkc01</strong> 命名空间。导航到 <strong>计算</strong>><strong>VMware 资源</strong>><strong>Tanzu Kubernetes 集群</strong>

在此处您可以查看有关 TKG 集群的更多详细信息。请注意，API Server 的负载均衡 IP 地址（<strong>192.168.100.3</strong>）来自由我们在<strong>启用工作负载管理并创建 Supervisor Cluster</strong>过程中提供的 <strong>Ingress</strong> 范围。

![Create new TKC 12.PNG](img_082.webp)

在 <strong>VMware 资源</strong>><strong>虚拟机</strong>中，您可以查看有关 TKG 集群节点 VM 的详细信息，包括 VM 类的清单。

![Create new TKC 13.PNG](img_083.webp)

可以查看 VM 类，以了解节点配置方式的详细信息，包括其资源保障。

![Create new TKC 14.PNG](img_084.webp)

![Create new TKC 15.PNG](img_085.webp)

#### 使用 Host Device Network 部署 Network Operator
Network Operator 部署包含：

- SR-IOV 设备插件，单个 SR-IOV 资源池
- 辅助网络
- Multus CNI
- Container networking-plugins CNI 插件
- Whereabouts IPAM CNI 插件

在此模式下，Network Operator 也可以部署在虚拟化环境中。它同时支持以太网和 InfiniBand 模式。从 Network Operator 的角度来看，两者的部署过程没有区别。要在 VM（虚拟机）上工作，必须为 SR-IOV 设备配置 PCI 直通。Network Operator 在 VM 内可同时配合 VF（虚拟功能）和 PF（物理功能）工作。

启动 shell、终端或命令提示符会话。

部署 Network Operator 时，切换上下文。我们不是使用命名空间上下文，而是将上下文切换到 TKG 集群。这使我们能够在客户集群的上下文中运行操作。为此，请注销并重新登录，在登录命令中指定 TKG 集群命名空间和集群名称。如您所见，登录命令相当长。

###### K8s CLI VM 控制台
要显示 TKG 的 K8s 节点，请运行。

###### K8s CLI VM 控制台
现在需要通过以下方式为工作节点手动添加“worker”角色。

###### K8s CLI VM 控制台
我们需要通过运行以下命令来安装 Helm。

###### K8s CLI VM 控制台
要使用 chart 默认值安装 Operator，请运行。

###### K8s CLI VM 控制台
创建 values.yaml 文件。

###### K8s CLI VM 控制台
###### K8s CLI VM 控制台
以下是部署示例，其中 <strong>values.yaml</strong> 文件在安装 Network Operator 期间提供给 Helm。这是通过运行以下命令实现的。

默认情况下，NVIDIA Network Operator 不会部署 Pod Security Policy。要部署它，请通过设置 `psp.enabled=true` 来覆盖 psp chart 参数。

###### K8s CLI VM 控制台
##### 验证部署
通过运行以下命令获取 Network Operator 部署的资源。需要等待安装完成约 10-15 分钟。

###### K8s CLI VM 控制台
要显示具有 <strong>nvidia.com/hostdev: 1</strong> 的 TKG K8s 工作节点，请运行。

###### K8s CLI VM 控制台
部署完成后，Network Operator 应已配置好，并且已部署 K8s 网络以便在 Pod 配置中使用。
<strong>host-device-net.yaml</strong> 是用于此类部署的配置文件。

###### K8s CLI VM 控制台
###### K8s CLI VM 控制台
并运行以下命令。

###### K8s CLI VM 控制台
##### 应用
现在我们可以部署一个示例 Pod。

###### K8s CLI VM 控制台
###### K8s CLI VM 控制台
并运行以下命令。

###### K8s CLI VM 控制台
<strong>检查 RDMA</strong>

要检查 RDMA，我们需要部署第二个 Pod。

###### K8s CLI VM 控制台
###### K8s CLI VM 控制台
并运行以下命令。

###### K8s CLI VM 控制台
验证两个 Pod 均正在运行。

###### K8s CLI VM 控制台
如您所见，第一个 <strong>hostdev-test-pod</strong> Pod 运行在工作节点 <strong>sl-wl01-tkc01-workercx6dx-jgfgf-7875fd7f9-rsz75</strong> 上，第二个 <strong>hostdev-test-pod-2</strong> Pod 运行在工作节点 <strong>sl-wl01-tkc01-workercx6dx-jgfgf-7875fd7f9-q2prv</strong> 上。

现在我们可以运行 <strong>ib_write_bw</strong>（InfiniBand 写入带宽）工具，它是 [Perftest Package](https://support.mellanox.com/s/article/perftest-package) 的一部分。请运行以下命令。

获取第一个正在运行容器的 shell。

###### K8s CLI VM 控制台
检查 POD 中可用的网络接口。

###### K8s CLI VM 控制台
并运行。

###### K8s CLI VM 控制台
打开另一个控制台窗口，获取第二个正在运行容器的 shell。

###### K8s CLI VM 控制台
检查 POD 中可用的网络接口。

###### K8s CLI VM 控制台
并运行。

###### K8s CLI VM 控制台
结果。

###### K8s CLI VM 控制台
要运行 DPDK 应用，请参阅以下文档 [RDG：在使用 NVIDIA Network Operator 的 SR-IOV 启用 Kubernetes 集群上运行 DPDK 应用。](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=54822401)

完成！

## 作者
