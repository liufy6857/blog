---
title: "VMware vSphere 8.0 上基于 NVIDIA RoCE 的 VMware vSAN ESA 参考设计指南（RDG）"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "vSAN ESA", "RoCE", "vSphere", "RDG", "存储"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 5
---

<em>创建于 2022 年 1 月 12 日，作者 Boris Kovalev</em>

<strong>本页内容</strong>

## 范围
本文档描述了在 VMware vSphere 8.0 中，基于 NVIDIA® 融合以太网上的 RDMA（RoCE）配置 VMware vSAN 快速存储架构（Express Storage Architecture，ESA）的过程，以及 NVIDIA® 端到端 100 Gb/s 以太网解决方案。

## 缩写与首字母缩略词
## 简介
混合云已成为企业的主流架构。企业借此利用公有云扩展其计算能力，同时保留能够与云服务提供商完全互操作的本地集群。

为满足需求、提供服务并高效分配资源，企业 IT 团队部署了将计算与存储运行在同一批服务器上的超融合架构。这些架构包含三项核心技术：软件定义计算（或服务器虚拟化）、软件定义网络和软件定义存储（SDS）。这三者共同构成了软件定义数据中心。此外，这些超融合架构还广泛采用高性能以太网进行服务器到服务器以及服务器到存储的通信。

vSAN 是 VMware 面向 SDS 的企业级存储解决方案，支持超融合基础设施系统，并作为 ESXi hypervisor 内的分布式软件层与 VMware vSphere 完全集成。vSAN 消除了对外部共享存储的需求，并通过基于存储策略的管理简化了存储配置。借助虚拟机存储策略，用户可以定义存储需求和能力。

vSAN 汇聚本地直连的存储设备，在超融合集群的所有主机之间创建并共享单一存储池，利用速度更快的闪存 SSD 作为缓存，并使用成本较低的 HDD 来最大化容量。

RDMA（远程直接内存访问）是一项创新的网络技术，可提升数据通信性能与效率。RDMA 使数据传输更高效，并支持服务器与存储之间的快速数据迁移，而无需使用操作系统或加重服务器 CPU 的负担。吞吐量得以提高，延迟得以降低，CPU 也被释放出来用于运行应用程序。

融合以太网上的 RDMA（RoCE）是一种允许在[以太网](https://en.wikipedia.org/wiki/Ethernet)上运行 RDMA 的网络协议。RoCE 有两个版本：RoCE v1 和 RoCE v2。RoCE v1 是以太网[链路层](https://en.wikipedia.org/wiki/Link_layer)协议，因此允许同一以太网广播域中的任意两台主机进行通信。RoCE v2 是[互联网层](https://en.wikipedia.org/wiki/Internet_layer)协议，这意味着 RoCE v2 数据包可以被路由。尽管 RoCE 协议受益于[融合以太网网络](https://en.wikipedia.org/wiki/Data_center_bridging)的特性，但该协议同样可用于传统或非融合以太网网络。

RDMA 技术已被广泛用于大型云部署中的高效数据传输，例如高性能计算（HPC）、人工智能（AI）与机器学习（ML）、基于 NVMe over Fabrics（NVME-oF）和基于 iSCSI RDMA 扩展（iSER）的存储、[NFSoRDMA](https://blog.mellanox.com/2018/06/double-your-network-file-system-performance-rdma-networking/)，以及 Oracle RAC（Exadata）、IBM DB2 pureScale、Microsoft SQL 解决方案、Teradata 等关键任务 SQL 数据库。

在过去的几年里，VMware 一直在为 ESXi 添加 RDMA 支持，包括用于加速虚拟服务器之间数据传输的 PVRDMA（半虚拟化 RDMA），以及用于远程存储加速的 [iSER](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.storage.doc/GUID-4F2C10BB-3705-4040-BFDE-A190FE273060.html) 和 [NVMe-oF](https://www.storagereview.com/review/nvidia-drives-nvme-of-performance-for-vsphere-7-environments)。

VMware 的 [vSAN over RDMA](https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-network-design-guide/GUID-6E3EEA25-E77D-4E6B-BDC8-488672FFC41B.html) 自 ESXi 7.0 U3d 版本起已通过完整认证并可用，可投入部署。

VMware vSAN 快速存储架构（Express Storage Architecture™，简称 ESA）的发布，标志着该解决方案能力的一次重大飞跃。这是 vSAN 8 中同样提供的 vSAN 原始存储架构（OSA）之外的一种可选替代存储架构。

理解 vSAN 快速存储架构的最佳方式是将其视为处理和存储数据的一种全新方式。它是 vSAN 中的一种可选替代架构，旨在实现全新水平的效率、可扩展性和性能。ESA 经过优化，可充分发挥最新硬件的全部潜力，并解锁新的能力。

本文档提供了在 VMware vSphere 8.0 中、基于 NVIDIA 端到端 100 Gb/s 以太网解决方案，通过 RDMA 配置位于本地 NVMe 磁盘上的 vSAN ESA 数据存储的说明。

HCI Bench v2.8.0 将用于基准测试，以展示在相同硬件上 vSAN over RDMA 与 vSAN over TCP 协议之间的性能提升。

## 参考资料
- [What is RDMA?](https://en.wikipedia.org/wiki/Remote_direct_memory_access)
- [RDMA over Converged Ethernet (RoCE)](https://en.wikipedia.org/wiki/RDMA_over_Converged_Ethernet)
- [ConnectX® Ethernet Driver for VMware® ESXi Server](https://network.nvidia.com/products/ethernet-drivers/vmware/esxi-server/)
- [NVIDIA Cumulus](https://www.nvidia.com/en-eu/networking/ethernet-switching/cumulus-linux/)
- [VMware vSAN 8 Design Guide](https://core.vmware.com/resource/vmware-vsan-design-guide)
- [vSAN Network Design](https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-network-design-guide/GUID-9BC5367C-41A6-4CE5-90A6-A77760D8601F.html#GUID-9BC5367C-41A6-4CE5-90A6-A77760D8601F)
- [HCIBench | VMware Flings](https://github.com/vmware-labs/hci-benchmark-appliance)

## 解决方案架构
### 关键组件与技术
- [<strong>vSAN over RDMA Support for VMware</strong>](https://core.vmware.com/blog/vsan-7-update-2-rdma-support)
  vSAN over RDMA 为 vSAN 提供更高的性能。
  每台 vSAN 主机都必须配备通过 vSAN 认证的支持 RDMA 的网卡，具体列于 VMware Compatibility Guide 的 vSAN 章节。
  集群中的所有主机都必须支持 RDMA。如果任何一台主机失去 RDMA 支持，整个 vSAN 集群将切换为 TCP。
  vSAN over RDMA 支持网卡故障切换（NIC failover），但不支持 LACP 或基于 IP 哈希的网卡组合。

- [<strong>NVIDIA Cumulus Linux</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)
  NVIDIA® Cumulus® Linux 是业界最具创新性的开放网络操作系统，让您能够以无可比拟的方式自动化、定制和扩展数据中心网络。

- [<strong>NVIDIA ConnectX SmartNIC</strong>](https://www.nvidia.com/en-us/networking/ethernet-adapters/)
  10/25/40/50/100/200 和 400G 以太网网络适配器
  业界领先的 NVIDIA® ConnectX® 系列智能网络接口卡（SmartNIC）提供先进的硬件卸载与加速能力。
  NVIDIA 以太网适配器为超大规模、公有云与私有云、存储、机器学习、AI、大数据和电信平台带来最高的投资回报率与最低的总拥有成本。

- [<strong>NVIDIA Spectrum 以太网交换机</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/)
  灵活的外形规格，提供 16 至 128 个物理端口，支持 1GbE 至 400GbE 速率。
  NVIDIA Spectrum 交换机基于针对性能和可扩展性优化的突破性芯片技术，是构建高性能、高性价比且高效的云数据中心网络、以太网存储矩阵和深度学习互连的理想选择。
  NVIDIA 将基于业界领先的专用集成电路（ASIC）技术的 [NVIDIA Spectrum™](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn4000/) 交换机的优势，与多种现代网络操作系统选项相结合，包括 [NVIDIA Cumulus® Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)、[SONiC](https://www.nvidia.com/en-us/networking/ethernet-switching/sonic/) 和 [NVIDIA Onyx®](https://www.nvidia.com/en-us/networking/ethernet-switching/onyx/)。

- [<strong>NVIDIA LinkX 线缆</strong>](https://www.nvidia.com/en-us/networking/interconnect/)
  NVIDIA® LinkX® 线缆和收发器产品系列提供业界最全面的产品线，涵盖面向云、HPC、超大规模、企业、电信、存储和人工智能数据中心应用的 10、25、40、50、100、200 和 400GbE 以太网产品，以及 100、200 和 400Gb/s InfiniBand 产品。

### 逻辑设计
![image2022-5-22_11-11-5.png](img_001.webp)

### 软件栈组件
本指南假设已安装以下软件和驱动：

- VMware ESXi 8.0，build 20513097
- VMware vCenter 8.0，build 20519528
- Distributed Switch 8.0.0
- NVIDIA® ConnectX® Driver for VMware ESXi Server v4.23.0.36
- NVIDIA® ConnectX®-6DX FW 版本 22.34.1002
- 网络操作系统（NOS）：NVIDIA Cumulus™ v5.1
- HCIBench 版本 2.8.0

### 物料清单
本指南所描述的 vSphere 环境采用以下硬件配置。

<strong>管理集群：</strong>

![image2022-6-26_19-1-38.png](img_002.webp)

<strong>工作负载集群：</strong>

![image2022-6-26_18-59-48.png](img_003.webp)

## 部署与配置
### 布线
本文档涵盖高可用的 VMware vSphere 集群部署。

<strong>管理集群：</strong>

![image2022-5-24_10-43-45.png](img_004.webp)

<strong>工作负载集群：</strong>

![WL01 Physical Network.png](img_005.webp)

### 网络
#### 先决条件
- <strong>交换机操作系统</strong>
  NVIDIA Cumulus 5.1
- <strong>网络适配器</strong>
  2 张 ConnectX-6 Dx 或 LX。连接两端必须仅使用来自同一厂商的相同型号网络适配器。
- <strong>管理网络</strong>
  需要 DHCP 和 DNS 服务。各组件的安装与配置不在本指南范围内。

#### vSphere 交换机设计
##### 管理集群主机
![MGMT-Cluster-Network.png](img_006.webp)

##### 工作负载集群主机
![Vl-Cluster-Network.png](img_007.webp)

#### 主机网络配置
下表提供了 ESXi 服务器、交换机和存储系统的详细信息，包括其名称和网络配置。

每个集群需要一个分布式端口组（DPG：vSAN-VLAN1630-DPG、vSAN-VLAN30-DPG），以支持 Active/Passive vSAN 连接。

<strong>SL MGMT 集群</strong>

<strong>SL WL01 集群</strong>

#### 网络交换机配置
##### 端口通道与 VLAN 配置
在 <strong>管理集群</strong>中的两台 Leaf 交换机上运行以下命令，以配置端口通道和 VLAN。

###### 交换机控制台
在 <strong>工作负载集群</strong>中的两台 Leaf 交换机上运行以下命令，以配置端口通道和 VLAN。

###### 交换机控制台
##### 启用无损融合以太网 RDMA（使用 PFC 和 ETS）
RoCE 传输用于加速 vSAN 网络。为获得尽可能高的结果，网络配置为<strong>无损</strong>（lossless）。

在所有 Leaf 交换机上运行以下命令，为 NVIDIA Cumulus 配置<strong>无损</strong>网络。

###### 交换机控制台
要检查 RoCE 配置，请运行以下命令：

###### 交换机控制台
## 创建 vSAN 集群
### VMware vSAN 要求
在部署 VMware vSAN 软件定义存储解决方案时，从需求角度需要考虑诸多因素。

请参阅官方 [VMware vSAN 8 Design Guide](https://core.vmware.com/resource/vmware-vsan-design-guide) 第 5 章 "Requirements for Enabling vSAN"。

#### 启用 RDMA 的 vSAN 要求
vSAN 8.0 及更高版本支持 RDMA 通信。要使用该功能：

- 每台 vSAN 主机都必须配备通过 vSAN 认证的支持 RDMA 的网卡，具体列于 [VMware Compatibility Guide 的 vSAN 章节](https://www.vmware.com/resources/compatibility/search.php?deviceCategory=rdmanic&details=1&vsan_type=rdmanic&page=1&display_interval=10&sortColumn=Partner&sortOrder=Asc)
- 连接两端只能使用来自同一厂商的相同型号网络适配器
- 集群中的所有主机都必须支持 RDMA。如果任何一台主机失去 RDMA 支持，整个 vSAN 集群将切换为 TCP

### 为 vSAN 准备 vSphere 集群
#### 先决条件
- 物理服务器配置
  所有 ESXi 服务器必须具有相同的网卡 PCIe 插槽位置，并暴露相同的接口名称。
- 至少包含 3 台 VMware vSphere ESXi 8.0 主机的 vSphere 集群
- vCenter 8.0
- 安装程序权限：安装需要在目标计算机上具有<strong>管理员权限</strong>
- 能够连接到 ESXi 主机管理接口
- 高速网络连接
- 确认环境中已配置 NTP 且运行正常。 ![NTP on ESXi.PNG](img_008.webp) ![NTP on vCenter.PNG](img_009.webp)

要创建 vSAN 集群，请先创建一个 vSphere 主机集群。

vCenter、ESXi 主机的安装以及 vSphere 集群（DRS、HA）的配置均超出本文档范围。

![Cluster.png](img_010.webp)

要启用 vSAN 集群内的数据交换，必须在每台 ESXi 主机上为 vSAN 流量提供一个 VMkernel 网络适配器。

首先，请确保在 vSphere 集群上创建一个<strong>vSphere Distributed Switch（vDS）</strong>及一个<strong>分布式端口组</strong>，其中包含一个 <strong>Active</strong> 上行链路和一个 <strong>Standby</strong> 上行链路。

vSAN with RDMA 支持网卡故障切换，但不支持 LACP 或基于 IP 哈希的网卡组合。

#### 为 <strong>vSAN 流量</strong>创建 <strong>分布式交换机</strong>
要创建新的 vDS：

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
   ![creating vds 01.png](img_011.webp)
2. 在 vSphere Web Client 主界面中，从左侧列表中选择 <strong>vCenter</strong> 对象。
   在 Inventory Lists 区域将鼠标悬停在 <strong>Distributed Switches</strong> 上，然后单击 <strong>New Distributed Switch</strong>（见下图）以启动新建 vDS 向导：
   ![creating vds 02.png](img_012.webp)
3. 为新的<strong>分布式交换机</strong>指定名称，并选择用于存放新 vDS 的 vCenter 清单<strong>位置</strong>（数据中心对象或文件夹）。
   单击 <strong>NEXT</strong>。
   ![creating vds 03.png](img_013.webp)
4. 选择要创建的 vDS 版本。
   单击 <strong>NEXT</strong>。
   ![creating vds 04.png](img_014.webp)
5. 将<strong>网络卸载兼容性</strong>指定为 <strong>None</strong>，上行链路端口数指定为 <strong>2</strong>。取消勾选<strong>Create a default port group</strong> 复选框，并为该组输入名称。
   单击 <strong>NEXT</strong>。
   ![creating vds 05.png](img_015.webp)
6. 单击 <strong>Finish</strong>[.](#)
   ![creating vds 06.png](img_016.webp)
7. 为新创建的分布式交换机设置 <strong>MTU</strong>。
   在对象列表中右键单击新的分布式交换机，然后从 <strong>Actions</strong> 菜单中选择 <strong>Settings → Edit Settings...</strong>。
   ![creating vds 07.png](img_017.webp)
8. 在 <strong>Storage-DSwitch-Edit Settings</strong> 对话框中，将 <strong>MTU</strong> 设置为 <strong>9000</strong>，<strong>Discovery protocol</strong> 设置为 <strong>Link Layer Discovery Protocol</strong>，<strong>Operation</strong> 设置为 <strong>Both</strong>。
   单击 <strong>OK</strong>。
   ![creating vds 08.png](img_018.webp)

#### 向 vDS 添加主机
要将 ESXi 主机添加到现有 vDS：

1. 启动 <strong>vSphere Web Client</strong> 并连接到 vCenter Server 实例。
2. 导航至 <strong>SL MGMT 集群</strong>中的<strong>主机</strong>列表，并选择<strong>ESXi 主机</strong>。
3. 选择 <strong>Configure → Networking → Physical adapters.</strong>
4. 勾选将要使用的网络端口。在本例中，使用 <strong>vmnic2</strong> 和 <strong>vmnic3</strong>。
   ![Adding Hosts to vDS 01.png](img_019.webp)
5. 导航至<strong>分布式交换机</strong>列表。
6. 在对象列表中<strong>右键单击</strong>新的分布式交换机，然后从 <strong>Actions</strong> 菜单中选择 <strong>Add and Manage Hosts</strong>。
   ![Adding Hosts to vDS 02.png](img_020.webp)
7. 选择<strong>Add hosts</strong> 按钮并单击 <strong>NEXT</strong>。
   ![Adding Hosts to vDS 03.png](img_021.webp)
   在主机列表中，勾选你要添加到 <strong>VDS</strong> 的每台<strong>ESXi 主机</strong>名称对应的复选框。
   单击 <strong>NEXT</strong>。
   ![Adding Hosts to vDS 04.png](img_022.webp)
8. 在接下来的<strong>Manage physical adapters</strong> 菜单中，单击 "Adapters on all hosts"，并在 <strong>ESXi</strong> 主机上将适配器（在本例中为 <strong>vmnic2</strong> 和 <strong>vmnic3</strong>）配置为 VDS 的 <strong>Uplink 1</strong> 和 <strong>Uplink 2</strong>。
   ![Adding Hosts to vDS 05.png](img_023.webp)
9. 在接下来的<strong>Manage VMkernel adapters</strong> 和 <strong>Migrate VM networking</strong> 菜单中，单击 <strong>NEXT</strong> 继续。
   ![Adding Hosts to vDS 06.png](img_024.webp)
   ![Adding Hosts to vDS 07.png](img_025.webp)
10. 单击 <strong>FINISH</strong>。
    ![Adding Hosts to vDS 08.png](img_026.webp)
11. 对工作负载集群<strong>重复执行分布式交换机 vSAN 流量的配置步骤。</strong>

#### 为存储流量创建分布式端口组
本节列出了创建两个<strong>分布式端口组</strong>所需的步骤，每个端口组包含一个 <strong>Active</strong> 上行链路和一个 <strong>Standby</strong> 上行链路。

1. 右键单击 <strong>Distributed switch</strong>，选择 <strong>Distributed Port Group>New Distributed Port Group.</strong>，为分布式端口组添加 VMkernel 适配器。
   ![Creating DPG for Storage Traffic 01.png](img_027.webp)
2. 在 <strong>New Distributed Port Group</strong> 对话框中，输入<strong>名称</strong>，例如 <strong><vSAN-VLAN1630-DPG</strong><em><strong>></strong></em>，然后单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 02.png](img_028.webp)
3. 在 <strong>VLAN type</strong> 字段中选择 <strong>VLAN</strong>，并将 <strong>VLAN ID</strong> 设置为你的 VLAN（本示例中为 1630）。勾选 <strong>Customize default policies configuration</strong> 复选框，然后单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 03.png](img_029.webp)
4. 在 <strong>Security</strong> 对话框中，单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 04.png](img_030.webp)
5. 在 <strong>Traffic shaping</strong> 对话框中，单击 <strong>NEXT</strong>。 ![Creating DPG for Storage Traffic 05.png](img_031.webp)
6. <strong>带 RDMA 的网卡组合（NIC Teaming with RDMA）</strong>
   用于 vSAN 的 RDMA 支持虚拟交换机的以下组合策略：
   <strong>• 基于源虚拟端口的路由</strong>
   <strong>• 基于源 MAC 哈希的路由</strong>
   <strong>• 使用明确的故障切换顺序</strong>
7. 在 <strong>Teaming and failover</strong> 对话框中，选择 <strong>Uplink 1</strong> 作为<strong>活动</strong>上行链路，并将 <strong>Uplink 2</strong> 设置为<strong>待机</strong>上行链路。单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 06.png](img_032.webp)
8. 在 <strong>Monitoring</strong> 对话框中，将 <strong>NetFlow</strong> 设置为 <strong>Disabled</strong>，然后单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 07.png](img_033.webp)
9. 在 <strong>Miscellaneous</strong> 对话框中，将 <strong>Block All Ports</strong> 设置为 <strong>No</strong>，然后单击 <strong>NEXT.</strong>
   ![Creating DPG for Storage Traffic 08.png](img_034.webp)
10. 在 <strong>Ready to complete</strong> 对话框中，查看所有更改，然后单击 <strong>FINISH</strong>。 ![Creating DPG for Storage Traffic 09.png](img_035.webp)

<strong>重复</strong>执行<strong>为 vMotion 流量创建分布式端口组</strong>的步骤。

在 <strong>VLAN type</strong> 的 <strong>VLAN</strong> 字段中，将 <strong>VLAN ID</strong> 设置为你的 VLAN（本示例中为 1620）。

在 <strong>Teaming and failover</strong> 对话框中，选择 <strong>Uplink 2</strong> 作为<strong>活动</strong>上行链路，并将 <strong>Uplink 1</strong> 设置为<strong>待机</strong>上行链路。

![Adding a VMkernel Network for vMotion 01.png](img_036.webp)

![Adding a VMkernel Network for vMotion 04.png](img_037.webp)

#### 为 vSAN 添加 VMkernel 网络
要为分布式端口组添加 VMkernel 适配器，请按照以下步骤操作。

1. 右键单击<strong>分布式端口组</strong>，然后选择 <strong>Add VMkernel Adapters.</strong>
   ![Adding a VMkernel Network for vSAN 01.png](img_038.webp)
2. 选择 <strong>Attached Hosts</strong>，然后单击 <strong>NEXT.</strong>
   ![Adding a VMkernel Network for vSAN 02.png](img_039.webp)
3. 在 <strong>Available services</strong> 中选择 <strong>vSAN</strong>（本示例中），然后单击 <strong>NEXT.</strong>
   ![Adding a VMkernel Network for vSAN 03.png](img_040.webp)
4. 输入<strong>网络设置</strong>和<strong>网关</strong>详细信息，然后单击 <strong>NEXT.</strong>
   ![Adding a VMkernel Network for vSAN 04.png](img_041.webp)
5. 单击 <strong>FINISH.</strong>
   ![Adding a VMkernel Network for vSAN 05.png](img_042.webp)

主机的 vSAN 网络已启用。

针对 vMotion 及任何其他所需的端口组，重复<strong>添加 VMkernel 网络</strong>的步骤。
![Adding a VMkernel Network for vMotion 02.png](img_043.webp)

![Adding a VMkernel Network for vMotion 03.png](img_044.webp)

ESXi 集群网络配置完成后，可以在 <strong>Distributed Switch>Configure>Topology</strong> 选项卡下进行验证<strong>。</strong>

![Adding a VMkernel Network for vMotion 04.png](img_037.webp)

#### 手动启用 vSAN
使用基于 HTML5 的 vSphere Client 配置 vSAN 集群。

你可以使用 Quickstart 快速创建和配置 vSAN 集群。有关更多信息，请参阅[使用 Quickstart 配置和扩展 vSAN 集群](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vsan-planning.doc/GUID-CF9767B6-B3F5-4787-9AF3-D661987AE525.html#GUID-CF9767B6-B3F5-4787-9AF3-D661987AE525)。

要启用并配置 vSAN，请按照以下步骤操作。

1. 导航至现有主机集群。在本示例中为 <strong>SL-WL01-DS01 Cluster</strong>。
2. 选择 <strong>Configure</strong> → <strong>vSAN</strong> → <strong>Services</strong>。选择 <strong>Standard vSAN cluster</strong>，然后单击 <strong>Configure</strong>。 ![Create vSAN datastore 01.png](img_045.webp)
3. 选择 <strong>vSAN ESA</strong>，然后单击 <strong>Next</strong>。
   ![Create vSAN datastore 02.png](img_046.webp)
4. 配置数据管理功能，包括 <strong>Data-At-Rest encryption</strong>、<strong>Data-In-Transit encryption</strong> 和 <strong>RDMA support</strong>。单击 <strong>NEXT</strong>。
   ![Create vSAN datastore 03RDMAonly.png](img_047.webp)
5. 为 vSAN 集群<strong>认领磁盘</strong>，然后单击 <strong>NEXT</strong>。
   每台主机至少需要在缓存层中有一个闪存设备，并在容量层中有一个或多个设备。 ![Create vSAN datastore 04.png](img_048.webp)
6. 如需故障域，请创建一个，然后单击 <strong>NEXT</strong>。
   ![Create vSAN datastore 05.png](img_049.webp)
7. 查看配置，然后单击 <strong>FINISH</strong>。
   ![Create vSAN datastore 06.png](img_050.webp)

#### 配置 vSAN 数据存储存储策略
要配置存储策略，请按照以下步骤操作。

1. 导航至你的 <strong>vSAN 数据存储</strong>，并在 <strong>Configure</strong> 下选择 <strong>General</strong>。
2. 单击 <strong>Edit Default Storage Policy.</strong>
   ![Storage policy 01.png](img_051.webp)
3. 选择 <strong>vSAN ESA Default Plicy - RAID5</strong> 并单击 <strong>OK</strong>。
   ![Storage policy 02.png](img_052.webp)

#### 为 vSAN 集群配置许可证设置
必须在 vSAN 集群的评估期到期或当前分配的许可证到期之前，为 vSAN 集群分配许可证。

某些高级功能（例如全闪存配置和延伸集群）需要指定的许可证计划。

<strong>先决条件</strong>

- 要查看和管理 vSAN 许可证，你必须在 vCenter Server 系统上启用 Global.Licenses 权限。

要为 vSAN 集群分配许可证，请按照以下步骤操作。

1. 导航至你的 <strong>vSAN 集群</strong>。
2. 右键单击该集群，然后从 <strong>Actions</strong> 菜单中选择 <strong>Assign vSAN Cluster License...</strong>。
   ![Assign License 01.png](img_053.webp)
3. 选择现有许可证，然后单击 <strong>OK</strong>。
   ![Assign License 02.png](img_054.webp)
4. 通过以下方式验证已分配的许可证：
  1. 导航至你的 <strong>vSAN 集群</strong>。
  2. 单击 <strong>Configure</strong> 选项卡。
  3. 在 <strong>Licensing</strong> 下选择 <strong>vSAN Cluster</strong>。
     ![vSAN lic.PNG](img_055.webp)
5. 启用 vSAN 后，将创建一个数据存储。
   你可以查看 Skyline Health、Physical Disks、Resyncing Objects、Capacity 和 Performance。
   ![image2021-4-18_17-4-36.png](img_056.webp)

   此外，你还可以对 vSAN 数据存储运行主动测试（Proactive Tests）。
   ![image2021-4-18_17-2-8.png](img_057.webp)

完成！

## 附录
### 测试环境
#### 硬件与软件组件
<strong>被测主机：</strong>

- 服务器：Dell PowerEdge R750 vSAN Ready Node，配备 2 颗 Intel(R) Xeon(R) Gold 6326 CPU @ 2.90GHz，16 核，384GB 内存。
- NVIDIA ConnectX-6 Dx EN 网卡；100GbE；双端口 QSFP56；PCIe4.0 x16；（MCX623106AN-CDA），驱动版本 4.23.0.36-8vmw.800.1.0.20513097，固件版本 22.34.10.02。
- 4 块 Dell Ent NVMe P5600 MU U.2 1.6TB（<strong>vSAN ESA Default Plicy - RAID5</strong>）
- VMware ESXi™ 8.0 GA

<strong>网络：</strong>
• NVIDIA Spectrum® SN3700 开放以太网交换机
NVIDIA® Cumulus® Linux v5.1 网络操作系统
• NVIDIA MCP1650-H001E30 无源铜缆 InfiniBand HDR，最高 200Gb/s QSFP56 LSZH 1m 黑色拉环 30AWG

#### 虚拟机与基准测试配置
我们使用 HCI Bench v2.8.0 FIO 基准工作负载，采用以下参数配置来测量性能：

### 性能结果
HCI Bench 使用随机读和随机写 IO 模式，IO 大小从 4 KB 到 1024 KB 不等。

我们比较集群上 vSAN over RDMA 与 TCP 之间的 IOPS、吞吐量和 CPU 使用率。

存储策略 - vSAN ESA Default Plicy - RAID5。

基准测试运行的虚拟磁盘位于：

Essential Storage Architecture：

- vSAN 数据：4 块 Dell Ent NVMe P5600 MU U.2 1.6TB

原始存储架构（OSA）的磁盘组 1：

- vSAN 缓存：Dell Ent NVMe P5600 MU U.2 1.6TB
- vSAN 数据：3 块 Dell Ent NVMe P5600 MU U.2 1.6TB

本文档中列出的性能结果仅供参考，不应视为 NVIDIA 产品的正式性能指标。

![0read.png](img_058.webp)

![30read.png](img_059.webp)

![70read.png](img_060.webp)

![100read.png](img_061.webp)

## 结论
本性能研究中的基准测试结果表明，与 vSAN ESA over TCP 或 vSAN OSA 相比，vSAN ESA over RDMA 始终具有明显优势：

- vSAN ESA over RDMA 的 IOPS 比 ESA TCP 最高高出 86%，比 OSA over RDMA 最高高出 165%。 ![IOPs.png](img_062.webp)
- vSAN ESA over RDMA 的吞吐量比 ESA TCP 最高高出 86%，比 OSA over RDMA 最高高出 165%。 ![Throughput.png](img_063.webp)
- vSAN ESA over RDMA 的读延迟比 ESA TCP 最高降低 74%、写延迟最高降低 11.6%，并且读延迟比 OSA over RDMA 最高降低 79%、写延迟最高降低 11.6%。 ![read latency.png](img_064.webp) ![write latency.png](img_065.webp)
- vSAN ESA over RDMA 的物理 CPU 使用率比 ESA TCP 最高降低 33.6%。 ![CPU usage.png](img_066.webp)

<strong>注意：</strong>在我们的环境中使用的是读密集型磁盘，这可以解释读与写结果之间的差异。

此外，本性能研究中的基准测试结果表明，vSAN ESA over RDMA 始终保持明显优势。

因此，vSAN ESA over RDMA 能够在相同硬件上运行更多虚拟机，同时提供更高性能和更低延迟。

运行 vSAN ESA over RDMA 可将 CPU 从数据通信任务中卸载出来，从而带来显著的性能提升，这在与海量数据传输相关的加速计算新时代至关重要。

预计 vSAN ESA over RDMA 最终将取代 vSAN ESA over TCP 和 vSAN OSA over RDMA，成为支持 vSphere 的数据中心中的领先传输技术。

## 作者
