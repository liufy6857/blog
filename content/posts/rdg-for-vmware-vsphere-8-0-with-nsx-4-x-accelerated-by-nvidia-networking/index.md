---
title: "NVIDIA 网络加速的 VMware vSphere 8.0 与 NSX 4.x 参考设计指南（RDG）"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "NSX", "vSphere", "网络", "RDG"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 6
---

创建于 2022 年 12 月 12 日

## 适用范围
本文档详细介绍了在 VDS 交换机上配置增强型数据路径（Enhanced Data Path，EDP）模式的方法，通过使用 NVIDIA 网络架构（NVIDIA network fabric）实现高性能数据平面。

VMware ESXi、vSphere 集群、vCenter 以及 NSX 的安装与配置不在本文档的讨论范围内。

## 缩写与首字母缩略词
## 参考资料
- [适用于 VMware® ESXi Server 的 ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29)
- [操作指南：在 VMware ESXi 6.7/7.0 上安装 NVIDIA 固件工具（MFT）。](https://docs.mellanox.com/pages/viewpage.action?pageId=15049813)
- [操作指南：在 VMware ESXi 6.5 及更高版本上更新 NVIDIA ConnectX-5/6 适配器固件。](https://docs.mellanox.com/pages/viewpage.action?pageId=15051708)
- [NSX Data Center 安装指南](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.1/installation/GUID-3E0C4CEC-D593-4395-84C4-150CD6285963.html)
- [vSphere 命令行接口概念与示例](https://vdc-download.vmware.com/vmwb-repository/dcr-public/24be7af7-d9cd-48d9-bab8-8c91614be19d/ed3dcaae-2ec1-46fd-9b1a-b7048d837f52/vsphere-esxi-vcenter-server-67-command-line-interface-concepts-examples-guide.pdf)
- [NVIDIA® ConnectX®-6 Dx 网络适配器](https://www.nvidia.com/en-us/networking/ethernet/connectx-6-dx/)
- [数据中心以太网交换解决方案 | NVIDIA](https://www.nvidia.com/en-us/networking/ethernet-switching/)
- [Linux：开放式网络操作系统 | NVIDIA](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)
- [NVIDIA® 数据平面开发套件（DPDK）| 轮询模式驱动（PMD）](http://www.mellanox.com/page/products_dyn?product_family=209&mtag=pmd_for_)
- [针对数据平面密集型工作负载调优 vCloud NFV](https://docs.vmware.com/en/VMware-vCloud-NFV-OpenStack-Edition/3.3/vmwa-vcloud-nfv-performance-tuning-guide.pdf)
- [VMware NSX 文档](https://docs.vmware.com/en/VMware-NSX/index.html)

## 简介
本文档介绍了如何配置配备 NVIDIA ConnectX-6 DX 网络适配器的 VMware vSphere 8.0 集群和 VMware NSX 4.0.1.1。文中将配置在 ESXi 8.0 GA 原生驱动之上运行的 Ubuntu 20.04 虚拟机上的 DPDK 应用的 ENS Model 1 和 Model 0。

本指南假定以下软件和驱动均已安装：

- [VMware ESXi 8.0 GA](https://docs.vmware.com/en/VMware-vSphere/8.0/rn/vmware-vsphere-80-release-notes/index.html)
- [VMware vCenter Server 8.0 GA](https://docs.vmware.com/en/VMware-vSphere/8.0/rn/vsphere-vcenter-server-80a-release-notes/index.html)
- [VMware NSX 4.0.1.1](https://docs.vmware.com/en/VMware-NSX/4.0.1.1/rn/vmware-nsx-4011-release-notes/index.html)
- [NVIDIA® ConnectX®-6 Dx](https://www.nvidia.com/en-us/networking/ethernet/connectx-6-dx/)，ESXi 驱动版本为 4.23.0.36，驱动固件版本为 [22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)
- [DPDK 与 testpmd v20.05](http://doc.dpdk.org/guides-20.05/rel_notes/release_20_05.html)
- [TRex v2.87](https://github.com/cisco-system-traffic-generator/trex-core/blob/master/doc/release_notes.asciidoc#release-287)，用作数据包生成器

### ENS Model 0
在 Model 0 中不存在硬件卸载。所有处理都在软件（ENS）中执行。

Model 0 在 ESXi 版本 6.7 及以上版本的 NVIDIA ConnectX-4 及更新型号的网卡上受到支持，并支持以下特性：

- RSS（自 ESXi 版本 7.0u2 起）。
- 将内部和/或外部校验和验证卸载至 NVIDIA ConnectX 硬件。

### ENS Model 1
在 ENS Model 1 中，网卡卸载支持部分流处理，例如接收（Rx）端的报文分类和解封装。因此，即使流处理已卸载到硬件，VMkernel 网络栈仍必须看到这些数据包，并在 Rx 路径上完成处理，或是对其进行预处理以用于封装卸载。

ENS Model 1 可与 GENEVE 配合使用，但<strong>不能</strong>与 VXLAN 配合使用。

### EDP 模式
<strong>中断模式</strong>：在此模式下，网络接口卡（NIC）驱动通过中断信号接收数据包。虽然此模式的延迟相对较高，但不会消耗过多的 CPU 核心开销。

<strong>轮询模式</strong>：在此模式下，NIC 驱动会持续检查 NIC 硬件是否有传入的数据包。此模式可提供低延迟的数据包接收，但需要专用 CPU 核心持续轮询传入的数据包。

Model 1 同时支持两种模式——轮询模式和中断模式。

## 解决方案架构
### 关键组件与技术
- [<strong>NVIDIA Cumulus Linux</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)
  NVIDIA® Cumulus® Linux 是业界最具创新性的开放式网络操作系统，能够以无可比拟的方式对数据中心网络进行自动化、定制化和扩展。

- [<strong>NVIDIA Spectrum 以太网交换机</strong>](https://www.nvidia.com/en-us/networking/ethernet-switching/)
  灵活的形态规格，提供 16 至 128 个物理端口，支持 1GbE 至 400GbE 的速率。
  基于为高性能和可扩展性而优化的突破性芯片技术，NVIDIA Spectrum 交换机非常适合构建高性能、高性价比且高效能的云数据中心网络、以太网存储架构以及深度学习互连。
  NVIDIA 将基于业界领先的专用集成电路（ASIC）技术的 [NVIDIA Spectrum™](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn4000/) 交换机的优势，与多种现代网络操作系统选择相结合，包括 [NVIDIA Cumulus® Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/)、[SONiC](https://www.nvidia.com/en-us/networking/ethernet-switching/sonic/) 和 [NVIDIA Onyx®](https://www.nvidia.com/en-us/networking/ethernet-switching/onyx/)。

- [<strong>NVIDIA ConnectX SmartNIC</strong>](https://www.nvidia.com/en-us/networking/ethernet-adapters/)
  10/25/40/50/100/200 及 400G 以太网网络适配器
  业界领先的 NVIDIA® ConnectX® 系列智能网络接口卡（SmartNIC）提供先进的硬件卸载与加速能力。
  NVIDIA 以太网适配器为超大规模、公有云与私有云、存储、机器学习、AI、大数据以及电信平台带来最高的投资回报率和最低的总体拥有成本。

- [<strong>NVIDIA LinkX 线缆</strong>](https://www.nvidia.com/en-us/networking/interconnect/)
  NVIDIA® LinkX® 系列线缆与收发器产品线为云、HPC、超大规模、企业、电信、存储和人工智能数据中心应用提供业界最完整的 10、25、40、50、100、200 和 400GbE 以太网产品以及 100、200 和 400Gb/s InfiniBand 产品。

- [<strong>NSX Data Center</strong>](https://www.google.com/url?sa=t&rct=j&q=&esrc=s&source=web&cd=&cad=rja&uact=8&ved=2ahUKEwiR6sW43Jr0AhW3iv0HHc86DegQFnoECAYQAQ&url=https%3A%2F%2Fdocs.vmware.com%2Fen%2FVMware-NSX-T-Data-Center%2Findex.html&usg=AOvVaw0sEvEUBgMBT4c49i7EcyhV)
  NSX 是一个支持多种虚拟机监控程序的网络与安全平台。它是一个高度可扩展的平台，能够应对端点的异构性，包括容器、Kubernetes 支持、公有云、与 AWS 的跨云服务以及其他虚拟机监控程序。
- [<strong>DPDK</strong>](https://www.google.com/url?sa=t&rct=j&q=&esrc=s&source=web&cd=&cad=rja&uact=8&ved=2ahUKEwi5mP7f3Jr0AhWd8bsIHdb7DHUQFnoECAsQAQ&url=https%3A%2F%2Fwww.dpdk.org%2F&usg=AOvVaw29iVCqxc9oIlXeTZb1XzEz)
  DPDK 是一组库和驱动，为软件处理提供加速，以实现更高的吞吐量和可扩展性。
  与标准 Linux 内核网络栈所能实现的相比，DPDK 能够实现更高水平的数据包处理吞吐量。
  这一经过优化的库使应用开发者能够应对电信工作负载中典型出现的高难度数据平面处理需求。
- [<strong>增强型数据路径（EDP）</strong>](https://www.google.com/url?sa=t&rct=j&q=&esrc=s&source=web&cd=&cad=rja&uact=8&ved=2ahUKEwjFvYf13Jr0AhXYhf0HHSg7CFgQFnoECAUQAQ&url=https%3A%2F%2Fdocs.vmware.com%2Fen%2FVMware-NSX-T-Data-Center%2F2.5%2Fadministration%2FGUID-668EB7EF-3E39-46C8-AF2F-43B7DAB6D42E.html&usg=AOvVaw0QWFR0nqSPqEYttgQ7hpbq)
  增强型网络栈（也显示为 Enhanced Datapath）是一种网络栈模式，在配置并启用后可提供卓越的网络性能。它主要用于 NFV 工作负载，这些负载需要此模式所带来的性能优势。
  ENS 采用 DPDK 轮询模式驱动模型，可显著提升小消息尺寸下的数据包速率并降低延迟。
  - 增强型数据路径 - 标准：此模式是增强型数据路径模式的一种变体。它仅在 ESXi 虚拟机监控程序 7.0 及更高版本上可用。请咨询您的客户代表了解适用性。
  - 增强型数据路径 - 性能：这是 ESXi 主机传输节点的增强型数据路径交换模式。此模式提供加速的网络性能。它要求节点使用启用了 VMXNET3 vNIC 的网卡。它不支持在 NSX Edge 节点和公共网关上使用。受支持的虚拟机监控程序为 ESXi。建议运行 ESXi v6.7 U2 及更高版本。

- [<strong>TRex - 逼真流量生成器</strong>](https://trex-tgn.cisco.com/)
  TRex 是一个开源、低成本、有状态且无状态的流量生成器，由 DPDK 驱动。它基于 L7 流量模板的预处理和智能重放来生成 L4-7 流量。TRex 能够放大客户端和服务器端流量，并可通过一台 UCS 扩展至 200Gb/秒。

### 逻辑设计
此处使用的部署方案包括 4 台连接到一台 [NVIDIA® Spectrum®-2 SN3000 以太网交换机](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn3000/) 的 ESXi 服务器。

![Logical Design.png](img_001.webp)

#### 主机网络设计
![Host network design.png](img_002.webp)

### 物料清单（Bill of Materials）
<strong>vSphere 集群</strong>

![BoM.png](img_003.webp)

## 部署与配置
### 布线
![wiring.png](img_004.webp)

### 安装配置
<strong>本文档不涉及高可用 VMware vSphere 集群的部署。</strong>

在开始配置过程之前，请确保您熟悉 VMware vSphere、vCenter 和 NSX 的部署与管理流程。

本指南不涉及所需的 vSphere 和 vCenter 安装与配置，因为这些通常取决于客户的具体需求。

安装过程需要目标机器上的管理员权限。

此外，还需要以下组件：

1. ESXi 服务器平台，配备 [NVIDIA® ConnectX®-6 Dx](https://www.nvidia.com/en-us/networking/ethernet/connectx-6-dx/) 网络适配器，使用内置 ESXi 驱动，固件版本为 [22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)。

2. [NVIDIA® Spectrum®-2 SN3000 以太网交换机](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn3000/)。

3. 已安装并配置的 [VMware vSphere 8.0 集群](https://docs.vmware.com/en/VMware-vSphere/8.0/rn/vsphere-esxi-80a-release-notes/index.html)。

4. 已安装并配置的 [VMware vCenter 8.0a](https://docs.vmware.com/en/VMware-vSphere/8.0/rn/vsphere-vcenter-server-80a-release-notes/index.html)。

5. [VMware NSX 4.0.1.1](https://docs.vmware.com/en/VMware-NSX/4.0.1.1/rn/vmware-nsx-4011-release-notes/index.html)。

### 网络
#### 前提条件
<strong>交换机操作系统</strong>
NVIDIA Cumulus 5.1。

<strong>管理网络</strong>
需要 DHCP 和 DNS 服务。

本指南不涵盖这些组件的安装与配置。

#### 网络交换机配置
##### 交换机配置
在 <strong>vSphere 集群</strong>的两台 Leaf 交换机上运行以下命令以配置 VLAN。

###### 交换机控制台
### 主机准备
在将数据平面密集型工作负载连接到 VDS 增强型交换机之前，必须先对 vSphere 集群中的主机进行配置。

要准备主机以进行安装：

- 物理服务器配置
  所有 ESXi 服务器必须具有相同的 NIC PCIe 插槽位置，并暴露相同的接口名称。
- 至少包含 3 台 VMware vSphere ESXi 8.0 主机的 vSphere 集群
- vCenter 8.0 服务器
  vCenter、ESXi 主机的安装以及 vSphere 集群的配置超出了本文档的范围。
- 安装程序权限：安装需要目标机器上的<strong>管理员权限</strong>
- 可连接到 ESXi 主机管理接口
- 高速网络连接
- 确认您的环境中已配置 NTP，并且运行正常。![NTP on ESXi.PNG](img_005.webp) ![NTP on vCenter.PNG](img_006.webp)
- 请确保：
  - 在 BIOS 中禁用虚拟化（SR-IOV）（前提条件）。
  - 在固件和 MLNX_OFED 驱动中禁用 SR-IOV。更多信息请参阅以下文档。

为确保[最佳性能](https://docs.vmware.com/en/VMware-vCloud-NFV-OpenStack-Edition/3.3/vmwa-vcloud-nfv-performance-tuning-guide.pdf)：

- 为获得最佳性能配置 BIOS。
- 启用 CPU 超线程。
- 启用睿频加速（Turbo Boost）。
- 禁用 NUMA 节点交错（NUMA node interleaving）。

1. <strong>电源管理：</strong>将此设置设为“高”或“最高性能”（具体措辞取决于供应商），以确保 CPU 始终至少以基准频率运行，并采用最浅的空闲状态。VMworld 2019 的“极致性能系列：性能最佳实践（HBI2526BE）”演讲是了解电源管理技术的绝佳资料来源。然而，其主要结论并不适用于此工作负载，该工作负载可能无法从更高的最大睿频频率中获益，并且可能面临更高的抖动风险。
2. <strong>在 ESXi 服务器上启用超线程：</strong>
   在支持该功能的系统上启用此设置。超线程允许单个处理器核心同时运行两个独立线程。在支持超线程的处理器上，每个核心可以有两个逻辑线程，它们共享该核心的资源，例如内存缓存和功能单元。BIOS 供应商可能将超线程核心称为“逻辑处理器”。
3. <strong>睿频加速：</strong>在 BIOS 中启用此设置。它允许处理器在峰值负载时以高于额定频率的速度运行。有关睿频加速的更多信息，请参阅英特尔网站上的 Intel Turbo Boost Technology 常见问题页面。
4. <strong>NUMA 节点交错：</strong>确保禁用此设置。启用 NUMA 节点交错设置后，虚拟机监控程序会将可用内存视为一个连续区域。因此，将内存页面置于 CPU 本地的能力就会丧失，虚拟机监控程序会将主机上的所有资源都视为本地资源。

#### 网络适配器兼容性
要检查 NIC 型号，请转到 <strong>vSphere Client</strong>，并导航至：

<strong>ESXi 服务器 > "配置" > "网络" > "物理适配器"。</strong>

在右侧窗格中查找相关设备。
例如，在下图中显示的是 <strong>MCX623106AE-CDA</strong> 适配器卡的 OPN。

![nic compatibility 01.png](img_007.webp)

要检查 NIC 是否支持增强型数据路径，请访问 [VMware 兼容性指南](https://www.vmware.com/resources/compatibility/search.php)，并按照以下步骤操作：

1. 转到“Product Release Version”，选择 ESXi 版本。
2. 转到“Features”，选择“Enhanced Data Path - Interrupt Mode”和“Enhanced Data Path – Poll Mode”。
3. 在 Keyword 下输入 NIC OPN。
4. 在“I/O Device and Model Information”下的列表中查找您的 NIC OPN。![nic compatibility 02.png](img_008.webp)

点击型号链接以检查驱动和固件版本。

![nic compatibility 03.png](img_009.webp)

#### 网络适配器固件更新
要将固件更新至版本 [22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)，请参阅以下链接：[HowTo Install NVIDIA Firmware Tools (MFT) on VMware ESXi 6.7 and 7.0 - Solutions - NVIDIA Networking Docs](https://docs.nvidia.com/networking/display/public/SOL/HowTo+Install+NVIDIA+Firmware+Tools+%28MFT%29+on+VMware+ESXi+6.7+and+7.0)。

#### 主机网络配置
##### 前提条件
- 具有 VMware vSphere ESXi 8.0 或更高版本主机的 vSphere <strong>SL-WL01-Cluster</strong> 集群。
- vCenter 8.0a 或更高版本。
- 安装需要目标机器上的<strong>管理员权限</strong>。
- 可连接到 ESXi 主机管理接口。
- 高速网络连接。

此表详细列出了 <strong>SL-WL01-Cluster</strong> 集群中的 ESXi 服务器和交换机、系统名称及其网络配置。

### 为 DPDK 流量创建分布式交换机
要创建新的 vDS：

1. 启动 <strong>vSphere Web Client</strong>，并连接到 vCenter Server 实例。
   ![creating vds 01.png](img_010.webp)
2. 创建用于 vSAN 流量的分布式交换机。
   ![creating vds 02.png](img_011.webp)
3. 为新的<strong>分布式交换机</strong>提供名称，并选择您希望在 vCenter 清单中存储新 vDS 的<strong>位置</strong>（数据中心对象或文件夹）。
   点击<strong>下一步</strong>。
   ![creating vds 03.png](img_012.webp)
4. 选择要创建的 vDS 版本。
   点击<strong>下一步</strong>。
   ![creating vds 04.png](img_013.webp)
5. 将<strong>网络卸载兼容性</strong>指定为<strong>无</strong>，并将上行链路端口数设为<strong>2</strong>。取消勾选<strong>创建默认端口组</strong>复选框，并为该组输入名称。
   点击<strong>下一步</strong>。
   ![creating vds 05.png](img_014.webp)
6. 点击<strong>完成</strong>[。](#)
   ![creating vds 06.png](img_015.webp)
7. 为新创建的分布式交换机设置<strong>MTU</strong>。
   在对象列表中右键单击新的分布式交换机，然后从<strong>操作</strong>菜单中选择<strong>设置 → 编辑设置...</strong>。
   ![creating vds 07.png](img_016.webp)
8. 在<strong>Storage-DSwitch-编辑设置</strong>对话框中，将<strong>MTU</strong>设为<strong>9000</strong>，<strong>发现协议</strong>设为<strong>链路层发现协议</strong>，<strong>操作</strong>设为<strong>两者</strong>。
   点击<strong>确定</strong>。
   ![creating vds 08.png](img_017.webp)

#### 将主机添加到 vDS
要将 ESXi 主机添加到现有 vDS：

1. 启动 <strong>vSphere Web Client</strong>，并连接到 vCenter Server 实例。
2. 导航到 <strong>SL MGMT cluster</strong> 中的<strong>主机</strong>列表，并选择<strong>ESXi 主机。</strong>
3. 选择 <strong>配置 → 网络 → 物理适配器。</strong>
4. 勾选您将要使用的网络端口。在本例中，使用的是 <strong>vmnic4</strong> 和 <strong>vmnic5</strong>。![image2023-1-29_13-50-43.png](img_018.webp)
5. 导航到<strong>分布式交换机</strong>列表。
6. 在对象列表中<strong>右键单击</strong>新的分布式交换机，然后从<strong>操作</strong>菜单中选择<strong>添加和管理主机</strong>。
   ![adding host to vds 02.png](img_019.webp)
7. 选择<strong>添加主机</strong>按钮，然后点击<strong>下一步</strong>。
   ![adding host to vds 03.png](img_020.webp)
8. 在新主机列表中，勾选您希望添加到 <strong>VDS</strong> 的每台<strong>ESXi 主机</strong>名称前面的复选框。
   点击<strong>下一步</strong>。
   ![adding host to vds 04.png](img_021.webp)
9. 在接下来的<strong>管理物理适配器</strong>菜单中，点击“所有主机上的适配器”并配置适配器（在本例中为 <strong>vmnic4</strong> 和 <strong>vmnic5</strong>），将 <strong>ESXi</strong> 主机中的适配器配置为 VDS 的 <strong>上行链路 1</strong> 和 <strong>上行链路 2</strong>。
   ![adding host to vds 05.png](img_022.webp)
10. 在接下来的<strong>管理 VMkernel 适配器</strong>和<strong>迁移虚拟机网络</strong>菜单中，点击<strong>下一步</strong>继续。
11. 点击<strong>完成</strong>。
    ![adding host to vds 06.png](img_023.webp)

为 vMotion 流量添加端口组和 VMkernel 网络不在本文档的讨论范围内。

### VMware NSX Manager 安装与配置
<strong>前提条件</strong>

以下是部署 NSX Manager 的前提条件。

- 在 vCenter 上部署 NSX-Manager 设备所需的资源。
- 用于管理网络的端口组。最好保持与 vCenter 位于同一网络。
- 为 NSX Manager 分配 IP 地址。如果您计划扩展为 3 节点集群，请分配 4 个 IP。
  在本指南中，我们仅使用 1 个 NSX Manager。
- 从 VMware 网站下载的 NSX 许可证和介质 OVA 文件。
- 为 NSX-Manager 主机名创建 DNS A 记录。

<strong>网络延迟要求</strong>

NSX Manager 集群中 NSX Manager 之间的最大网络延迟为 10ms。

NSX Manager 与传输节点之间的最大网络延迟为 150ms。

<strong>存储要求</strong>

- 最大磁盘访问延迟低于 10ms。
- 建议将 NSX Manager 放置在共享存储上。
- 存储应具备高可用性，以避免发生存储故障事件时导致所有 NSX Manager 文件系统进入只读模式。
  请查阅您所用存储技术的相关文档，了解如何最优地设计高可用存储解决方案。

<strong>部署</strong>

1. 从 [my.vmware.com](https://my.vmware.com/en/group/vmware/downloads/info/slug/networking_security/vmware_nsx_t_data_center/3_x) 下载 NSX Manager OVA。![NSXT Install 00.png](img_024.webp)
2. 登录<strong>vCenter。</strong>
3. 创建一个新的<strong>虚拟机文件夹。</strong>![NSXT Install 00b.png](img_025.webp)
4. 点击<strong>虚拟机和模板</strong> -> <strong>右键单击</strong>适当的文件夹（您希望在此部署 NSX Manager 的位置）-> 点击<strong>部署 OVF 模板</strong>。![NSXT Install 01.png](img_026.webp)
5. 选择<strong>本地文件</strong>，然后点击<strong>上传文件。</strong>![NSXT Install 02.png](img_027.webp)
6. 浏览并选择 NSX 统一设备的 <strong>OVA 文件</strong>。点击<strong>打开</strong>并点击<strong>下一步</strong>。![NSXT Install 03.png](img_028.webp) ![NSXT Install 04.png](img_029.webp)
7. 指定<strong>虚拟机名称</strong>，并选择您希望放置 NSX Manager 的<strong>文件夹</strong>。点击<strong>下一步</strong>。![NSXT Install 05.png](img_030.webp)
8. 选择您希望放置 NSX Manager 的<strong>计算资源</strong>，即集群、资源池或主机。确认兼容性检查通过，然后点击<strong>下一步</strong>。![NSXT Install 06.png](img_031.webp)
9. 检查详细信息，然后点击<strong>下一步</strong>。![NSXT Install 07.png](img_032.webp)
10. 选择<strong>部署大小</strong>（中等），然后点击<strong>下一步。</strong>
    如果选择“小型”作为部署配置，某些服务将无法工作。请始终使用“中等”或“大型”。
    ![NSXT Install 08.png](img_033.webp)
11. 选择应放置 NSX Manager 的<strong>存储/数据存储</strong>。点击<strong>下一步</strong>。![NSXT Install 09.png](img_034.webp)
12. 选择<strong>管理网络</strong>，然后点击<strong>下一步</strong>进入“自定义模板”界面。
    ![NSXT Install 10.png](img_035.webp)
13. 指定 <strong>GRUB</strong> <strong>root</strong> 密码，然后<strong>向下滚动</strong>。
    需要满足密码复杂度要求（至少 12 个字符）。
    ![NSXT Install 11.png](img_036.webp)
14. 指定 <strong>root</strong> 密码，然后<strong>向下滚动。</strong>![NSXT Install 12.png](img_037.webp)
15. 指定 <strong>admin</strong> 密码，然后<strong>向下滚动</strong>。![NSXT Install 13.png](img_038.webp)
16. 指定<strong>审计账户</strong>密码，然后<strong>向下滚动</strong>。![NSXT Install 14.png](img_039.webp)
17. 提供<strong>主机名</strong>、<strong>角色名称</strong>（NSX Manager 有 3 种角色，如下所示）以及<strong>网络详细信息。</strong>然后<strong>向下滚动</strong>。
18. 填写 <strong>DNS</strong> 和 <strong>NTP</strong> 详细信息，并选择是否需要<strong>启用</strong> NSX Manager 上的 <strong>SSH</strong>。点击<strong>下一步</strong>。![NSXT Install 16.png](img_041.webp)
19. <strong>检查</strong>详细信息，然后点击<strong>完成</strong>以结束向导。等待 NSX Manager 设备成功部署。
    ![NSXT Install 17.png](img_042.webp)

如下所示，NSX Manager 最多将在 5-10 分钟内完成部署。

![NSXT Install fin.png](img_043.webp)

设备成功部署后，<strong>将其开机</strong>并<strong>等待至少 15 分钟</strong>，以便所有服务启动。

服务启动后，将显示登录提示。此时，<strong>再等待 10 分钟</strong>，因为后端服务必须启动与 Web 门户相关的服务。

<strong>部署后健康检查</strong>

完成后，打开<strong>控制台</strong>，使用 <strong>putty</strong> 以 <strong>admin</strong> 凭据<strong>登录</strong>。您将看到<strong>版本号</strong>和<strong>角色</strong>。

接下来，使用以下命令验证<strong>网络配置</strong>。

###### NSX-T Manager 控制台
![nsxt validation 01.png](img_044.webp)

运行以下命令检查服务状态。

###### NSX-T Manager 控制台
![nsxt validation 02a.png](img_045.webp)

Liagent、migration-coordinator 和 SNMP 服务默认不会启动。

#### 配置
在开始配置 NSX 之前，请确保此集群中的所有 ESXi 主机均符合要求。

![NSXT config 00.png](img_046.webp)

1. 使用以下 URL 从 NSX Manager UI 登录页面登录："[https://<fqdn or IP>](https://fqdn/)"。
   ![NSXT config 01.png](img_047.webp)
2. 接受 EULA 以登录您的首个 NSX Manager。![NSXT config 02.png](img_048.webp)
3. 在这里，您可以决定是否加入客户体验改进计划。![NSXT config 03.png](img_049.webp)
4. 您可以查看“新增功能”页面，如果希望继续，也可以跳过。
5. 最后，NSX Manager 界面应当会打开。![NSXT config 04.png](img_050.webp)
6. 要添加 NSX 许可证，请导航至<strong>系统</strong> -> <strong>许可证</strong>，然后点击<strong>+ 添加许可证</strong>。![NSXT config 05.png](img_051.webp)
7. 添加<strong>许可证</strong>，然后点击<strong>添加</strong>。
   ![NSXT config 06.png](img_052.webp)
   ![NSXT config 07.png](img_053.webp)

<strong>添加计算管理器</strong>

1. 要将 vCenter 添加为计算管理器，请导航至<strong>系统</strong> -> <strong>Fabric</strong> -> <strong>计算管理器</strong>，然后点击<strong>添加计算管理器</strong>。![Add Compute Manager 01.png](img_054.webp)
2. 填写 <strong>vCenter 详细信息</strong>，然后点击<strong>添加</strong>。![Add Compute Manager 02.png](img_055.webp)
3. 在 vCenter Server 指纹窗口中，点击<strong>添加</strong>。
   ![Add Compute Manager 03.png](img_056.webp)
4. 等待注册完成。您将看到状态变为<strong>已注册</strong>，并且连接状态设置为“<strong>Up</strong>”。
   ![Add Compute Manager 04.png](img_057.webp)
5. 等待注册完成。您将看到状态变为<strong>已注册</strong>，并且连接状态设置为“<strong>Up</strong>”。

![Add Compute Manager 04.png](img_057.webp)

<strong>可选</strong>

要部署额外的 NSX Manager 节点，请导航至<strong>系统 → 设备</strong>，然后点击<strong>添加 NSX 设备</strong>。

![Add NSX Appliance 01.png](img_058.webp)

填写额外的管理器详细信息，例如<strong>主机名</strong>、<strong>管理 IP/子网掩码</strong>、<strong>网关</strong>、<strong>DNS</strong> 和 <strong>NTP</strong>，并选择管理器的<strong>节点大小</strong>（大小应与首个管理器的大小相同）。点击<strong>下一步</strong>。

![Add NSX Appliance 02.png](img_059.webp)

![Add NSX Appliance 03.png](img_060.webp)

选择<strong>设备放置和网络配置</strong>，然后点击<strong>下一步</strong>。

![Add NSX Appliance 04.png](img_061.webp)

![Add NSX Appliance 05.png](img_062.webp)

完成 NSX Manager 用于访问的<strong>密码</strong>设置（使用与首个管理器相同的密码），并<strong>启用 SSH</strong> 访问。

点击<strong>安装设备</strong>。

![Add NSX Appliance 06.png](img_063.webp)

对<strong>部署第三个</strong> NSX Manager 节点<strong>重复</strong>相同的步骤。等待两个节点都完成部署，并且加入后的集群创建完成。

分配集群 VIP 以简化管理。确保集群 IP 不会引发负载均衡。

![Add NSX Appliance 07.png](img_064.webp)

![Add NSX Appliance 08.png](img_065.webp)

NSX Manager 和控制器集群的部署已完成。

### 增强型数据路径配置
在以增强型数据路径模式创建启用了 VDS 的传输区域之前，网络管理员必须使用受支持的 NIC 和驱动准备好网络。

#### 上行链路配置文件
上行链路配置文件定义了虚拟机监控程序主机到 NSX 逻辑交换机的链路策略。

这些配置文件定义的设置可能包括成组策略、活动/备用链路、传输 VLAN ID 和 MTU 设置。

上行链路配置文件能够确保跨多个主机和节点的网络适配器具有一致的能力配置。默认情况下，NSX 提供两个上行链路配置文件，但由于它们无法编辑，因此应为 Edge 上行链路以及主机上行链路创建新的配置文件。

更多详细信息，请参阅[创建上行链路配置文件](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.3/com.vmware.nsxt.install.doc/GUID-50FDFDFB-F660-4269-9503-39AE2BBA95B4.html)。

##### 创建主机上行链路配置文件
要在 <strong>NSX Manager</strong> 中创建主机上行链路配置文件，请导航至 <strong>系统 → Fabric → 配置文件 → 上行链路配置文件 → +添加</strong>。
![Create Host Uplink Profile 01.png](img_066.webp)

1. 为配置文件指定名称，并填写描述（可选）。
2. 在“成组”下，将成组策略设置为“故障切换顺序”。
3. 将<strong>活动上行链路</strong>设置为 <strong>uplink-1</strong>，将<strong>备用上行链路</strong>设置为 <strong>uplink-2</strong>。

<strong>传输 VLAN</strong> 将是一个<strong>覆盖 VLAN ID</strong>（在我们的示例中为 <strong>1624</strong>），因为这些上行链路直接连接到主机，必须相应地打上标签。

![Create Host Uplink Profile 02.PNG](img_067.webp)

![Create Host Uplink Profile 03.png](img_068.webp)

#### 传输区域
传输区域决定哪些主机（以及随之而来的哪些虚拟机）可以参与使用特定网络。传输区域有两种类型——覆盖（Overlay）和 VLAN。

1. 覆盖传输区域由主机传输节点和 NSX Edge 共同使用，负责通过覆盖网络进行通信。
2. VLAN 传输区域由 NSX Edge 用于其 VLAN 上行链路。

两种类型都会在主机或 Edge 上创建 VDS，通过将逻辑路由器的上行链路和下行链路绑定到物理 NIC，实现虚拟到物理的数据包流动。更多信息，请参阅[传输区域与配置文件](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.1/installation/GUID-7EA5F174-9D29-45DF-BDE8-94EAE57F9B62.html)[。](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.3/com.vmware.nsxt.install.doc/GUID-F739DC79-4358-49F4-9C58-812475F33A66.html)

##### 创建传输区域
要在 <strong>NSX Manager</strong> 中创建传输区域，请导航至<strong>系统 → Fabric → 传输区域 →</strong><strong>+添加</strong>。

![Create Transport Zone 01.PNG](img_069.webp)

<strong>流量类型为覆盖（Overlay）的传输区域</strong>

提供<strong>名称</strong>，并将<strong>流量类型</strong>选择为<strong>覆盖（Geneve）。</strong>点击<strong>添加</strong>。

![Create Transport Zone 02.PNG](img_070.webp)

![Create Transport Zone 03.png](img_071.webp)

<strong>流量类型为 VLAN</strong><strong>不在本文档的讨论范围内。</strong>

#### 创建 NSX IP 池
每个传输节点（即虚拟机监控程序）都会被分配一个用于 TEP 接口的 IP 地址。
您可以使用 DHCP、静态 IP 列表和 IP 地址池为 TEP（隧道端点）接口分配 IP 地址。
要将 ESXi 主机配置为传输节点，请创建一个 NSX IP 池来为 TEP 接口分配 IP 地址。

要在 <strong>NSX Manager</strong> 中创建 IP 池：

1. 导航至<strong>网络 → IP 地址池 → 添加 IP 地址池</strong>。![Create NSX-T IP Pool 01.png](img_072.webp)
2. 指定 IP 地址池的名称和描述，然后点击“<strong>设置</strong>”。![Create NSX-T IP Pool 02.png](img_073.webp)
3. 点击<strong>添加子网</strong> → 选择“<strong>IP 范围</strong>”。
   ![Create NSX-T IP Pool 03.png](img_074.webp)
4. 为指定的 IP 范围指定<strong>IP 地址范围</strong>、<strong>CIDR</strong> 和<strong>网关 IP 地址</strong>。点击“<strong>添加</strong>”。
   ![Create NSX-T IP Pool 04.png](img_075.webp)
5. 点击<strong>应用。</strong>![Create NSX-T IP Pool 05.png](img_076.webp)
6. 点击“<strong>保存</strong>”创建 IP 池。![Create NSX-T IP Pool 06.png](img_077.webp) 创建 IP 池后，状态会变为“<strong>成功</strong>”。![Create NSX-T IP Pool 07.png](img_078.webp)

#### 主机传输节点
主机传输节点是参与 NSX 覆盖网络或 VLAN 组网的节点。

<strong>VDS 模式：</strong>

- <strong>标准</strong>适用于所有受支持的主机。
- <strong>增强型数据路径 - 标准</strong>是增强型数据路径模式的中断驱动变体。
- <strong>增强型数据路径 - 性能</strong>是增强型数据路径交换模式。此模式提供加速的网络性能，但也引入了额外的前提条件。要从此模式中获益，工作负载必须使用 DPDK 编译，并为其 vNIC 使用 VMXNET3。

##### 在主机传输节点上安装 NSX 组件
要添加主机传输节点：

1. 确保至少有一个物理 NIC（pNIC）可供 NSX 使用。在以下示例中，主机配置了一块 ConnectX-6 Dx pNIC，位于 <strong>SL-WL01-Cluster</strong> 上的 <strong>vmnic0</strong>。

2. 确保 ConnectX-6 Dx 网卡运行的是固件版本 [22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)：

1.
   1. 为 ESXi 服务器[启用 SSH 访问](https://pubs.vmware.com/vsphere-6-5/index.jsp?topic=%2Fcom.vmware.vcli.getstart.doc%2FGUID-A8C87BC6-DEEA-4511-B562-E7C89C1387AB.html)。
   2. 以 root 权限登录 ESXi [vSphere 命令行接口](https://pubs.vmware.com/vsphere-6-5/topic/com.vmware.vsphere.scripting.doc/GUID-522DB42D-78C1-4DD3-8708-E0AAA22B82BC.html)。
   3. 确认主机配备了 NVIDIA 适配器卡。
      <strong>ESXi CLI</strong>

![Add Host Transport Node 01.png](img_079.webp)

3. 确认已安装驱动固件版本 [22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)。

###### ESXi CLI
![Add Host Transport Node 01b.png](img_080.webp)

如果上述驱动版本未安装，请参阅以下用户指南，了解如何将驱动升级至最新版本：[HowTo Install NVIDIA Firmware Tools (MFT) on VMware ESXi 6.7 and 7.0 - Solutions - NVIDIA Networking Docs](https://docs.nvidia.com/networking/display/public/SOL/HowTo+Install+NVIDIA+Firmware+Tools+%28MFT%29+on+VMware+ESXi+6.7+and+7.0)

4. 将必要的 NSX 组件推送到主机。

在 NSX Manager 中，导航至 <strong>系统 → Fabric → 节点 → 主机传输节点</strong>，然后在“管理模式”下拉菜单中，将<strong>管理模式</strong>从<strong>独立主机</strong>更改为您刚刚添加的 vCenter Server。
通过展开集群名称，您可以看到您的主机尚未处于已准备状态，并且未连接到 NSX Controller。

选择<strong>集群</strong>并点击<strong>配置 NSX</strong>。

![Add Host Transport Node 02.png](img_081.webp)

5. 点击<strong>创建新的传输节点配置文件</strong>。

![Add Node 02.PNG](img_082.webp)

6. 在<strong>添加传输节点配置文件</strong>窗口中提供以下详细信息

-
  - 提供配置文件<strong>名称</strong> <strong>（SL-WL01-TNP-EDP-STD）。</strong>
  - 在<strong>名称</strong>中选择 <strong>vCenter</strong> 和 <strong>VDS</strong>。
  - 从<strong>传输区域</strong>下拉菜单中，选择之前创建的 <strong>SL-WL01-Overlay-TZ</strong> - 覆盖传输区域。
  - 从<strong>上行链路配置文件</strong>下拉菜单中，选择之前创建的主机<strong>上行链路配置文件</strong>（<strong>Uplink-profile-01</strong>）。
  - 从<strong>IP 分配</strong>下拉菜单中，选择<strong>使用 IP 池。</strong>
  - 从<strong>IP 池</strong>下拉菜单中，选择之前创建的 <strong>SL-WL01-TEP-IPpoo</strong>l 隧道端点（TEP）IP 池。
  - 在<strong>成组策略上行链路映射</strong>中选择 <strong>uplink-1</strong> 和 <strong>uplink-2</strong>。
  - 从<strong>模式</strong>下拉菜单中，选择<strong>增强型数据路径 - 标准</strong>或<strong>增强型数据路径 - 性能。</strong>

![Add Host Transport Node 03.png](img_083.webp)

如果您选择了<strong>增强型数据路径 - 性能</strong>模式，则必须提供<strong>CPU 配置。</strong>

7. 要提供<strong>CPU 配置</strong>，请检查 NIC 连接到了哪个 NUMA 节点：

1.
   1. 为 ESXi 服务器[启用 SSH 访问](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.security.doc/GUID-DFA67697-232E-4F7D-860F-96C0819570A8.html)。
   2. 以 root 权限登录 ESXi [vSphere 命令行接口](https://code.vmware.com/docs/1094/vsphere-command-line-interface-concepts-and-examples)。
   3. 在 ESXi CLI 中运行以下命令：
   4. 要查明您主机上的 NUMA 节点数量，请运行“esxcli hardware memory get”命令。

###### ESXi 主机控制台
8. 要查明 NIC 的亲和性，请运行以下命令：

示例：

###### ESXi CLI
![Add Host Transport Node 01perf.png](img_084.webp)

9. 输入<strong>CPU 配置，</strong>选择<strong>NUMA 节点</strong>和<strong>CPU 逻辑核心数。</strong>

![Add Host Transport Node 04.png](img_085.webp)

10. 点击<strong>添加。</strong>

11. 在<strong>NSX 安装窗口</strong>中，勾选一个<strong>传输节点配置文件</strong>并点击<strong>应用。</strong>

![Add Host Transport Node 05.png](img_086.webp)

这会启动主机准备过程，因此请留出几分钟时间，以便在主机上安装 NSX VIB 并配置传输节点。

![Add Host Transport Node 07.png](img_087.webp)

在 vSphere 集群中：

![Add Host Transport Node 06.png](img_088.webp)

根据需要点击刷新按钮，直到看到状态为“<strong>成功</strong>”，并且状态指示符为“<strong>Up</strong>”。

![Add Host Transport Node 08.png](img_089.webp)

在 vSphere 集群中：

![Add Host Transport Node 09.png](img_090.webp)

#### 验证 FPO Model 1 Level 1 已启用
以 root 权限登录 ESXi [vSphere 命令行接口](https://pubs.vmware.com/vsphere-6-5/topic/com.vmware.vsphere.scripting.doc/GUID-522DB42D-78C1-4DD3-8708-E0AAA22B82BC.html)，并在 ESXi CLI 中运行以下命令，以获取有关新 VDS 交换机和 VMK 接口的详细信息：

###### ESXi CLI
![Add Host Transport Node 10.png](img_091.webp)

###### ESXi CLI
![Add Host Transport Node 11.png](img_092.webp)

检查 <strong>VDS（SL-WL01-DS01）</strong>上的 FPO 模型。

###### ESXi CLI
![FPO enabled.png](img_093.webp)

检查 <strong>vmnic4</strong>（在我们的环境中）上的 FPO 模型。

###### ESXi CLI
![FPO status.png](img_094.webp)

运行 <em><strong>nsxdp-cli</strong></em> 命令查看 ENS 交换机。

###### ESXi CLI
![Add Host Transport Node 12.png](img_095.webp)

检查 ENS 端口。

要在增强型数据路径 - 性能模式（原为轮询模式）下检查 ENS 端口，请运行以下命令：

###### ESXi CLI
###### ESXi CLI
要以增强型数据路径 - 标准模式（原为中断模式）检查 ENS 端口，请运行以下命令：

###### ESXi CLI
![Check ENS ports in interrupt mode.png](img_096.webp)

显示接口的 ENS 状态：确保 <strong>ENS driven</strong> 为 <strong>TRUE，</strong>并检查 <strong>vmnic4、5</strong> 上的<strong>增强型数据路径 - 标准</strong>模式是否<strong>已启用/已禁用</strong>。

###### ESXi CLI
![ENS status of interfaces.png](img_097.webp)

确保 <strong>vmnic4、5</strong> 为 <strong>UP</strong>。

###### ESXi CLI
![Port UP.png](img_098.webp)

#### 创建网段
NSX 网段（原为逻辑交换机）表示传输节点（ESXi 主机）之间的二层连接，各网段之间具有三层 IP 可达性。每个网段都会被分配一个 VNI（虚拟网络标识符），类似于 VLAN ID。

连接到同一网段的虚拟机可以相互通信，即使位于不同的物理主机上，也可通过 Geneve 隧道实现。

要创建网段：

1. 使用 URL <strong>"</strong>[<strong>https://<fqdn or IP></strong>](https://fqdn/)<strong>"</strong> 从 NSX Manager UI 登录页面登录。
2. 导航至<strong>网络 →</strong><strong>网段。</strong>![create segment 01.png](img_099.webp)
3. 点击<strong>添加网段。</strong>
   ![create segment 02.png](img_100.webp)
4. 填写<strong>网段名称</strong>、<strong>传输区域、子网</strong>和 <strong>VLAN</strong>。点击<strong>保存</strong>。![create segment 03a.png](img_101.webp)
5. 点击<strong>否</strong>。![create segment 04.png](img_102.webp)
   ![create segment 05.png](img_103.webp)
6. 如果您进入 vCenter 并导航至<strong>网络 →</strong><strong>VDS，</strong>现在就会看到这个新网段（分布式端口组），您可以将虚拟机连接到它。
   ![create segment 06.png](img_104.webp)

### 配置虚拟机
本节介绍如何在 ENS 流处理卸载（FPO）Model 1 Level 1 中运行 DPDK TestPMD 工作负载。

要配置 ENS 流处理卸载（FPO）Model 0，请参阅附录 A。

#### 为虚拟机添加网络适配器
1. 在 vSphere Web Client 中<strong>找到虚拟机</strong>。
   1. 选择数据中心、文件夹、集群、资源池或主机，然后点击“相关对象”选项卡。
   2. 点击“虚拟机”，然后从列表中选择虚拟机。
2. <strong>关闭虚拟机的客户机操作系统</strong>。该虚拟机使用 Ubuntu 20.04 操作系统。
3. 为了获得最佳性能并将<strong>虚拟机</strong>连接到之前创建的<strong>网段</strong>，<strong>选择该虚拟机</strong>，然后转到“<strong>编辑设置</strong>” → <strong>虚拟硬件。</strong>![VM configuration 01.png](img_105.webp)
4. 点击<strong>添加新设备 → 网络适配器</strong>。![VM configuration 02.png](img_106.webp)
5. 点击<strong>新网络</strong>下拉菜单，然后选择<strong>浏览...</strong>
   选择相关的<strong>网段</strong>。在本例中，该组为 <strong>SL-WL01-EDP-Seg01</strong>。点击<strong>确定</strong>。![VM configuration 03.png](img_107.webp)
6. 展开<strong>新网络</strong>部分。
   确认<strong>适配器类型</strong>为 <strong>VMXNET3</strong>，并将<strong>份额</strong>更改为<strong>高。</strong>
   ![VM configuration 04.png](img_108.webp)
7. 为了获得最佳性能，请为此虚拟机选择逻辑处理器亲和性。要检查逻辑处理器的范围，请运行以下命令。
   <strong>ESXi CLI</strong>
   ![VM configuration 01a.png](img_109.webp)
8. <strong>选择虚拟机</strong>，右键单击它，然后选择<strong>编辑设置</strong>。
   设置<strong>份额</strong>和<strong>调度亲和性</strong>。
   示例：![VM configuration 06.png](img_110.webp)
9. 选择<strong>虚拟机选项</strong>选项卡。展开<strong>CPU 拓扑</strong>部分。
   ![VM configuration 07.png](img_111.webp)
10. 为<strong>新网络</strong>选择<strong>每个插槽的核心数</strong>、<strong>NUMA 节点</strong>和<strong>设备分配</strong>。
    示例：
    ![VM configuration 08.png](img_112.webp)
11. 选择<strong>预留所有客户机内存</strong>，并将<strong>内存份额</strong>设置为<strong>高</strong>。
    ![VM configuration 09.png](img_113.webp)
12. 启用<strong>大页支持</strong>。
    虚拟基础架构支持使用 1GB 大页为内存密集型和大型内存 DPDK 应用托管客户机操作系统内存。
    要使用 1GB 大页托管 DPDK 应用的客户机操作系统内存，请为虚拟机设置 <strong>sched.mem.lpage.enable1GPage = TRUE</strong>。
    在启用大页之前，请考虑集群中其他工作负载的资源可用性，以及 HA 和 DRS 等集群操作的需要。
    要设置大页，请执行以下步骤：
  1. 点击<strong>虚拟机选项</strong>，然后选择<strong>高级</strong>。
  2. 向下滚动到<strong>配置参数</strong>，然后选择<strong>编辑设置</strong>。
  3. 点击<strong>添加配置参数</strong>，然后输入 <strong>sched.mem.lpage.enable1GPage = TRUE。</strong>点击确定。
     ![VM configuration 10.png](img_114.webp)
13. 将虚拟机<strong>开机</strong>。
14. 在第二台虚拟机的接口上设置静态 IP。
    ![set IP.png](img_115.webp)
15. 在 ESXi 服务器上检查 ENS 端口。
    <strong>ESXi CLI</strong>
    ![VM configuration 11.png](img_116.webp)
    在第二台 ESXi 主机上创建虚拟机，并重复<strong>为虚拟机添加网络适配器</strong>步骤。
16. 运行 Ping。![ping.png](img_117.webp)
17. 检查 ESXi 主机上运行的卸载流量：
    <strong>ESXi CLI</strong>

#### 为 DPDK 应用准备驱动
要为 DPDK 准备驱动，请在虚拟机操作系统中运行以下步骤：

##### 构建 DPDK v20.05
- <strong>克隆 DPDK：</strong>
  <strong>虚拟机控制台</strong>
- <strong>安装 meson：</strong>
  <strong>虚拟机控制台</strong>
- <strong>安装 ninja：</strong>
  <strong>虚拟机控制台</strong>
- <strong>构建 DPDK：</strong>
  <strong>虚拟机控制台</strong>
- <strong>准备驱动</strong>

在准备驱动之前，请获取第二个网络接口的名称和 ID。

要检查与管理 IP 不同的接口名称，请参考以下示例：

###### 虚拟机控制台
在我们的案例中，ens192 是第二个适配器。

检查驱动的 PCI ID。

示例：

###### 虚拟机控制台
在我们的案例中，它是 0b:00.0。

要准备驱动，请参考以下示例：

###### 虚拟机控制台
## 验证
为了进行验证，请使用兼容 DPDK 的驱动检查网络设备：

###### 虚拟机控制台
## 附录 A - 启用 FPO Model 0
要启用 FPO Model 0，请执行以下步骤：

1. 检查 FPO 模型。
   1. 以 root 权限登录 ESXi [vSphere 命令行接口](https://pubs.vmware.com/vsphere-6-5/topic/com.vmware.vsphere.scripting.doc/GUID-522DB42D-78C1-4DD3-8708-E0AAA22B82BC.html)，并在 ESXi CLI 中运行以下命令，以查看有关新 N-VDS 交换机和 VMK 接口的信息。
      <strong>ESXi CLI</strong>
      ![Add Host Transport Node 10.png](img_091.webp)
      <strong>ESXi 主机控制台</strong>

   2. 检查 VDS（SL-WL01-DS01）交换机上的 FPO 模型。
      <strong>ESXi CLI</strong>

   3. 检查 <strong>vmnic4</strong>（在我们的环境中）上正在运行的 FPO 模型。
      <strong>ESXi 主机控制台</strong>

2. 启用 FPO Model 0。
   1. 启用 Model 0。
      <strong>ESXi CLI</strong>
   2. 运行 <em><strong>nsxdp-cli</strong></em> 命令查看 ENS 交换机。
      <strong>ESXi CLI</strong>
   3. 运行以下命令禁用 ENS，并等待 5-10 秒。
      <strong>ESXi CLI</strong>
   4. 启用 ENS。
      要在增强型数据路径 - 性能模式（原为轮询模式）下启用 ENS，请运行以下命令。
      <strong>ESXi 主机控制台</strong>
      要在增强型数据路径 - 标准模式（原为中断模式）下启用 ENS，请运行以下命令。
      <strong>ESXi 主机控制台</strong>
3. 检查 FPO 模型。
   <strong>ESXi CLI</strong>
4. 检查 ENS 端口。
   要在增强型数据路径 - 标准模式（原为中断模式）下检查 ENS 端口，请运行以下命令。
   <strong>ESXi CLI</strong>
5. 显示接口的 ENS 状态。在 <em><strong>vmnic4</strong></em> 和 <em><strong>vmnic5</strong></em> 上，<em>ENS driven 为</em><em><strong>TRUE</strong></em>。
   <strong>ESXi CLI</strong>
   ![ENS status of interfaces.png](img_097.webp)
6. 检查 <strong>vmnic4</strong> 和 <strong>vmnic5</strong> 是否为 <strong>UP</strong>。
   <strong>ESXi CLI</strong>
   ![Port UP.png](img_098.webp)
7. <strong>转至“配置虚拟机”步骤。</strong>

## 附录 B - 性能测试
### 性能测试
免责声明：本文档中列出的性能结果仅供参考，不应被视为 NVIDIA 产品的正式性能指标。

#### 测试环境
![image2021-11-15_12-20-8.png](img_121.webp)

#### 环境规格：
- Intel(R) Xeon(R) Gold 6130 CPU @ 2.10GHz，16 核，2 个 NUMA 节点
- 内存 96 GB
- 网卡 ConnectX-6 Dx 双端口（但流量仅通过单个端口传输，速率为 100 Gb/s）
- 驱动 v4.23.0.36
- 固件 v[22.34.1002](https://network.nvidia.com/support/firmware/connectx6dx/)
- VMware ESXi 8.0.0 build-20513097
- VMware vCenter 8.0.0 build-20920323
- VMware NSX 4.0.1.1.0.20598726 4.0.1.1.0.20598726.0.1.1.0.20598726
- [DPDK 与 testpmd v21.05](https://doc.dpdk.org/guides/rel_notes/release_21_05.html)，使用 5tswap 转发模式
- [TRex v3.02](https://github.com/cisco-system-traffic-generator/trex-core/blob/master/doc/release_notes.asciidoc#release-302)，用作数据包生成器

该环境已根据此[文档](https://community.hpe.com/t5/proliant-servers-ml-dl-sl/dpdk-support/td-p/7134715#.Y-lHOMdBxD8)进行了优化。

### 命令
在 testpmd 端：

在测试实验中，4 个核心用于 testpmd，并使用 4 个 RX/TX 队列。

###### 虚拟机控制台
在 TRex 端：

###### 虚拟机控制台
<strong>udp_64_simple.py</strong> 文件：

###### 虚拟机控制台
### 覆盖网络结果
![results.png](img_122.webp)

## 结论
本性能研究中的基准测试结果表明，Model 1 配置在 MPPS 方面具有显著优势。

与 Model 0 相比，Model 1 的性能提升最高可达 16%。

ConnectX-6 Dx 网络适配器能够将整个数据路径卸载到 ConnectX 硬件。这使 CPU 摆脱了数据通信任务，并带来显著的性能提升，这在伴随着海量数据传输的加速计算新时代至关重要。

## 作者
