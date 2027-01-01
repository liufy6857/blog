---
title: "如何安装和配置使用 NVIDIA Network Fabric 的 NSX-T"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "NSX-T", "网络", "安装部署", "RoCE"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 2
---

## 简介
本文介绍如何安装和配置 NSX-T Data Center 组件，例如设置传输节点（Transport Nodes）、Edge VM、配置二层网段（Layer 2 Segments）、Tier-0 上行链路，以及为 vSphere with Tanzu 做准备的所需路由。

本指南假设已安装以下硬件和软件：

- [VMware ESXi 7.0 Update 3d](https://docs.vmware.com/en/VMware-vSphere/6.7/rn/vsphere-esxi-67u2-release-notes.html)
- [VMware vCenter Server 7.0 Update 3d](https://docs.vmware.com/en/VMware-vSphere/7.0/rn/vsphere-vcenter-server-70u3a-release-notes.html)
- [VMware NSX-T Data Center 3.2.1](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/rn/vmware-nsxt-data-center-32-release-notes/index.html)
- [NVIDIA Mellanox ConnectX-6 Lx SmartNIC Adapter](https://www.nvidia.com/en-us/networking/ethernet/connectx-6-lx/)，使用 NATIVE ESXi 驱动版本 [4.21.71.101](http://www.mellanox.com/page/products_dyn?product_family=29&mtag=vmware_driver)，驱动固件版本为 [26.33.1048](https://network.nvidia.com/support/firmware/connectx6lx/)

VMware ESXi、vSphere 集群和 vCenter 的安装与配置不在本文范围内。

## 缩写与首字母缩略词
## 参考资料
- [ConnectX® Ethernet Driver for VMware® ESXi Server](http://www.mellanox.com/page/products_dyn?product_family=29)
- [How-to: Install NVIDIA Firmware Tools (MFT) on VMware ESXi 6.7/7.0.](https://docs.mellanox.com/pages/viewpage.action?pageId=15049813)
- [How-to: NVIDIA ConnectX driver upgrade on VMware ESXi 6.7/7.0 and above.](https://docs.mellanox.com/pages/viewpage.action?pageId=15051785)
- [How-to: Firmware update for NVIDIA ConnectX-5/6 adapter on VMware ESXi 6.5 and above.](https://docs.mellanox.com/pages/viewpage.action?pageId=15051708)
- [NSX-T Data Center Installation Guide](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.1/installation/GUID-3E0C4CEC-D593-4395-84C4-150CD6285963.html)
- [NSX-T Reference Design Guide 3-0](https://nsx.techzone.vmware.com/resource/nsx-t-reference-design-guide-3-0)
- [vSphere Command-Line Interface Concepts and Examples](https://vdc-download.vmware.com/vmwb-repository/dcr-public/24be7af7-d9cd-48d9-bab8-8c91614be19d/ed3dcaae-2ec1-46fd-9b1a-b7048d837f52/vsphere-esxi-vcenter-server-67-command-line-interface-concepts-examples-guide.pdf)
- [NVIDIA® Onyx® For Next-Generation Data Centers | NVIDIA](https://www.nvidia.com/en-us/networking/ethernet-switching/onyx/)

### VMware vSphere Distributed Switch
VMware vSphere Distributed Switch（VDS）提供了一个集中式接口，通过它可以在整个数据中心范围内配置、监控和管理虚拟机接入交换。VDS 简化了虚拟机网络配置，并增强了网络监控与故障排除能力。

### VMware NSX-T Data Center
VMware NSX-T™ Data Center 提供敏捷的软件定义基础设施，用于构建云原生应用环境。

NSX-T Data Center 专注于为具有异构端点环境和技术栈的新兴应用框架与架构提供网络、安全、自动化和运维简洁性。NSX-T Data Center 支持云原生应用、裸机工作负载、多 hypervisor 环境、公有云以及多云环境。

NSX-T Data Center 专为开发组织的管理、运营和消费而设计。NSX-T Data Center 让 IT 团队和开发团队能够选择最适合其应用的技术。

## 解决方案架构
### 逻辑设计
此处采用最简单的配置：4 台 ESXi 服务器连接到https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn3000/[NVIDIA® Spectrum® SN2010 Ethernet switch](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum-sn2000/)。

![image2022-2-13_9-34-39.png](img_001.webp)

### 网络物理连接
![image2022-2-28_10-42-47.png](img_002.webp)

在我们的环境中，ESXi 上 ConnectX-6 Lx 网卡的端口 0 和 1 被识别为 <strong>vmnic6</strong> 和 <strong>vmnic7</strong>。

### 网络配置与连接
![image2022-3-15_8-55-37.png](img_003.webp)

### vSphere 交换机设计
![image2022-6-30_8-54-13.png](img_004.webp)

## 操作步骤
### 网络
#### 先决条件
- <strong>交换机操作系统</strong>
  NVIDIA Cumulus 5.1
- <strong>管理网络</strong>
  需要 DHCP 和 DNS 服务。

各组件自身的安装与配置不在本指南范围内。

<strong>网络交换机配置</strong>

<strong>ESXi 到 Leaf 交换机的连接</strong>

![Switches01.png](img_005.webp)

##### 端口通道与 VLAN 配置
在<strong>Supervisor Cluster</strong> 中的两台<strong>Leaf</strong><strong>NVIDIA SN2010</strong> 交换机上运行以下命令，以配置端口通道和 VLAN。
以<strong>clx-swx-033</strong> 交换机为例：

###### 交换机控制台
以下配置应用于 <strong>Supervisor Cluster</strong> 中的两台<strong>Leaf</strong><strong>NVIDIA SN2010</strong> 交换机，用于配置端口通道和 VLAN。

以<strong>clx-swx-033</strong> 交换机为例：

交换机控制台

### 主机准备
在为 VDS 交换机挂载密集型数据平面工作负载之前，必须先配置工作负载集群中的主机。

为确保获得最佳性能，请执行以下操作：

- 针对最佳性能配置 BIOS
- 启用 CPU 超线程
- 启用 Turbo Boost
- 禁用 NUMA 节点交错（NUMA node interleaving）

1. <strong>电源管理：</strong>将此设置设为 "High" 或 "Maximum Performance"（具体措辞因厂商而异），以确保 CPU 始终至少运行在基础频率，并采用最浅的空闲状态。
2. <strong>在 ESXi 服务器上启用超线程</strong>：在支持该功能的系统上启用此设置。超线程允许单个处理器核心同时运行两个独立线程。在支持超线程的处理器上，每个核心可以有两个逻辑线程，它们共享该核心的资源，例如内存缓存和功能单元。BIOS 厂商可能将超线程核心称为"逻辑处理器"（Logical Processor）。
3. <strong>Turbo Boost：</strong>在 BIOS 中启用此设置。它允许处理器在峰值负载时以高于标称频率的速度运行。有关 Turbo Boost 的更多信息，请参阅 Intel Turbo Boost Technology 页面上的常见问题解答（发布于 Intel 网站）。
4. <strong>NUMA 节点交错：</strong>确保禁用此设置。启用 NUMA 节点交错后，hypervisor 会将可用内存视为一整块连续区域。因此，将内存页放置在 CPU 本地的能力将丧失，hypervisor 会将主机上的所有资源都视为本地资源。

#### 网络适配器驱动与固件更新
要将固件更新至版本 [26.33.1048](https://network.nvidia.com/support/firmware/connectx6lx/)、驱动更新至版本 [4.21.71.101](http://www.mellanox.com/page/products_dyn?product_family=29&mtag=vmware_driver)，请参考以下链接：

- [How-to: Firmware update for NVIDIA ConnectX-5/6 adapter on VMware ESXi 6.5 and above](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=15051708)
- [How-to: NVIDIA ConnectX driver upgrade on VMware ESXi 6.7/7.0 and above](https://docs.mellanox.com/pages/viewpage.action?pageId=15051785)

#### 主机网络配置
##### 先决条件
- 已安装并配置 vSphere <strong>WL01-Cluster01</strong> 集群（运行 VMware vSphere ESXi 7.0.3d）。该集群将用于承载所有工作负载。
- vCenter 7.0.3d 或更高版本
- 安装需要在目标计算机上具有<strong>管理员权限</strong>
- 能够连接到 ESXi 主机管理接口
- 高速网络连接 ![image2022-2-13_22-0-5.png](img_006.webp)

vCenter、ESXi 主机的安装，虚拟数据中心、集群的配置以及向集群添加主机均不在本文档范围内。

##### SL-WL01-Cluster01
<strong>网络</strong>

在本文档中，我将使用以下网络。

- <strong>管理网络</strong>（VLAN 1 – 192.168.1.0/24）– 用于放置 ESXi VMkernel 接口和管理虚拟机，例如 NSX-T Manager 和 vCenter。
- <strong>vMotion 网络</strong>（VLAN 16 – 192.168.11.0/24）– 用于放置 ESXi vMotion VMkernel 接口。
- <strong>面向 ESXi 主机的 NSX-T Geneve 覆盖网络</strong>（VLAN 1624 - 192.168.24.0/24）– 该网络将由 ESXi 主机上作为 Geneve 覆盖隧道端点的 VMkernel 接口（即 vmk10）使用。
- <strong>面向 Edge VM 的 NSX-T Geneve 覆盖网络</strong>（VLAN 1625 – 192.168.25.0/24）– 该网络将由 Edge VM 中运行的 Geneve 覆盖隧道端点接口使用。

下表提供了 <strong>SL-WL01-Cluster01</strong> 中 ESXi 服务器和交换机的详细信息、系统名称及其网络配置。

#### 配置 VDS
要配置新的 VDS（示例：<strong>SL-WL01-DS01</strong>），并包含 2 个分布式端口组（示例：<strong>SL-WL01-MGMT-VLAN1</strong> 和 <strong>SL-WL01-vMotion-VLAN611</strong>），请使用以下[文档](https://docs.nvidia.com/networking/pages/editpage.action?pageId=58754901)。

MTU 大小已增大至 1600 或 1600 以上。建议的 MTU 为 9000。

### VMware NSX-T Manager 的安装与配置
<strong>先决条件</strong>

以下是部署 NSX Manager 的先决条件。

- 集群上具备部署 NSX-Manager 虚拟设备所需的资源
- 用于管理网络的端口组（最好与 vCenter 位于同一网络）
- 管理网络中为 NSX Manager 预留 4 个空闲 IP（本指南仅部署一台虚拟设备）
- 从 VMware 网站下载的 NSX 许可证和介质 OVA 文件
- 为 NSX-Manager 主机名创建 DNS A 记录

<strong>网络延迟要求</strong>

- NSX Manager 集群中 NSX Manager 之间的最大网络延迟为 10ms
- NSX Manager 与传输节点之间的最大网络延迟为 150ms

<strong>存储要求</strong>

- 最大磁盘访问延迟低于 10ms
- 建议将 NSX Manager 放置在共享存储上
- 存储应具备高可用性，以避免发生存储故障事件时所有 NSX Manager 文件系统被置为只读模式
  有关如何最优设计高可用存储解决方案，请参阅你所使用存储技术的相关文档。

<strong>部署</strong>

1. 从 [my.vmware.com](https://my.vmware.com/en/group/vmware/downloads/info/slug/networking_security/vmware_nsx_t_data_center/3_x) 下载 NSX Manager OVA。
   ![NSX321 download.PNG](img_007.webp)
2. 登录 <strong>vCenter</strong>。
3. 单击 <strong>VMs and Templates</strong> → 在数据中心文件夹<strong>（SL-Datacenter）</strong>上<strong>右键单击</strong> → 单击 <strong>New Folder</strong> → 单击 <strong>New VM and Template Folder...</strong> ![NSX T manager install 01.PNG](img_008.webp)
4. 指定<strong>文件夹名称</strong>
   ![NSX T manager install 02.PNG](img_009.webp)
5. 单击 <strong>VMs and Templates</strong> → 在希望部署 NSX-T Manager 的文件夹（NSX-T）上<strong>右键单击</strong> → 单击 <strong>Deploy OVF Template</strong>。
   ![NSX T manager install 03.PNG](img_010.webp)
6. 选择 <strong>Local file</strong> → 浏览选择 NSX Unified 虚拟设备的 <strong>OVA 文件</strong> → 单击 <strong>NEXT</strong>。
   ![NSXt depl 02.PNG](img_011.webp)
   ![NSX321 install.PNG](img_012.webp)
7. 指定<strong>虚拟机名称</strong> → 选择用于放置 NSX Manager 的<strong>文件夹</strong> → 单击 <strong>NEXT</strong>。
   ![NSX T manager install 06.PNG](img_013.webp)
8. 选择要放置 NSX Manager 的<strong>计算资源</strong>（即集群、资源池或主机） → 确认兼容性检查已通过 → 单击 <strong>NEXT</strong>。
   ![NSX T manager install 07.PNG](img_014.webp)
9. 查看详细信息 → 单击 <strong>NEXT</strong>。
   ![NSX321 OVF Deploy.PNG](img_015.webp)
10. 选择<strong>部署规模</strong>（Medium） → 单击 <strong>NEXT</strong>。
    如果选择 "Small" 作为部署配置，部分服务将无法正常工作。请始终使用 "Medium" 或 "Large"。
    ![NSX T manager install 09.PNG](img_016.webp)
11. 选择用于放置 NSX-T Manager 的<strong>存储/数据存储</strong> → 单击 <strong>NEXT</strong>。
    ![NSX T manager install 10.PNG](img_017.webp)
12. 选择<strong>管理网络</strong> → 单击 <strong>NEXT</strong> 进入 "Customize Template" 界面。
    ![NSX T manager install 11.PNG](img_018.webp)
13. 指定 <strong>root</strong>、<strong>admin</strong> 和 <strong>audit 账户</strong>的密码 → <strong>向下滚动</strong>。
    需要使用强密码。
    ![NSXt depl 10a.PNG](img_019.webp)
14. 填写<strong>主机名</strong>、<strong>角色名称</strong>（NSX Manager 有 3 种角色，如下图所示）以及<strong>网络详细信息</strong> → <strong>向下滚动</strong>。
    ![NSX321 OVF Deploy 02.PNG](img_020.webp)
15. 指定 <strong>DNS</strong> 和 <strong>NTP</strong> 详细信息，并选择是否在 NSX-T Manager 上<strong>启用 SSH</strong> → 单击 <strong>NEXT</strong>。
    ![NSX T manager install 14.PNG](img_021.webp)
16. 完成向导。查看详细信息并单击 <strong>FINISH</strong>。等待 NSX Manager 虚拟设备成功部署。
    ![NSX321 OVF Deploy 03.PNG](img_022.webp)
    如下所示，NSX Manager 最多将在<strong>5-10 分钟</strong>内部署完成。
    ![NSX321 OVF Deploy 04.PNG](img_023.webp)
17. 虚拟设备成功部署后，<strong>打开电源</strong>并<strong>至少等待 15 分钟</strong>，以便所有服务启动。
    ![NSX T manager install 17.PNG](img_024.webp)
18. 服务启动后会显示登录提示。此时请<strong>再等待 10 分钟</strong>，因为后端服务需要启动与 Web 门户相关的服务。
    ![NSXt depl 15.PNG](img_025.webp)

#### 部署后健康检查
完成后，请执行以下部署后步骤：

1. 打开<strong>控制台</strong>，尝试使用 <strong>putty</strong> 以 <strong>admin</strong> 凭据<strong>登录</strong>。你将看到<strong>版本号</strong>和<strong>角色</strong>。
   ![NSX T manager install 19.PNG](img_026.webp)
2. 使用以下命令验证<strong>网络配置</strong>。
   <strong>NSX-T Manager 控制台</strong>
   ![NSX T manager install 20.PNG](img_027.webp)
3. 运行以下命令检查服务状态。
   <strong>NSX-T Manager 控制台</strong>
   ![NSX T manager install 21.PNG](img_028.webp)

Liagent、migration-coordinator 和 SNMP 服务默认不会启动。

#### 配置
1. 使用 URL "[https://<fqdn or IP>](https://fqdn/)" 登录 NSX Manager UI 登录页面。
   ![image.png](img_029.webp)
2. 首次以深色主题登录 NSX Manager 时接受 EULA。
   ![NSX321 EULA.PNG](img_030.webp)
3. 决定是否加入客户体验改进计划（Customer Experience Improvement Program）。

4. 如有需要，可进行快速导览。
5. 随后，NSX-T Manager 界面即会呈现。
6. 导航至 Licenses 并添加 NSX-T 许可证（<strong>System</strong> → <strong>Licenses</strong>，然后单击 <strong>+ADD LICENSE</strong>）。
7. 添加<strong>许可证</strong>并单击 <strong>ADD</strong>。
   ![image2021-8-16_17-0-32.png](img_032.webp)

##### 添加计算管理器
1. 要添加计算管理器，请导航至 <strong>System</strong> → <strong>Fabric</strong> → <strong>Compute Managers</strong> → 单击 <strong>ADD COMPUTE MANAGER</strong>，将 vCenter 添加为计算管理器。
   ![Add compute manager 01.PNG](img_033.webp)
2. 填写 <strong>vCenter 详细信息</strong> → 单击 <strong>ADD</strong>。
   ![Add compute manager 02.PNG](img_034.webp)
3. 出现 vCenter Server 指纹窗口时，单击 <strong>ADD</strong>。
   ![Add compute manager 03.PNG](img_035.webp)
4. 等待注册完成。状态将变为已注册（registered），连接状态变为 "<strong>Up</strong>"。
   ![Add compute manager 04.PNG](img_036.webp)

##### 可选操作
1. 要部署额外的 NSX-T Manager 节点，请导航至 <strong>System</strong> → <strong>Appliances</strong> → 单击 <strong>ADD NSX APPLIANCE</strong>。 ![NSXt Deploy additional manager nodes 10.PNG](img_037.webp)
2. 填写额外管理器的详细信息，例如<strong>主机名</strong>、<strong>管理 IP/子网掩码</strong>、<strong>网关</strong>、<strong>DNS</strong> 或 <strong>NTP</strong>，并选择管理器的<strong>节点规模</strong>（应与第一台管理器相同） → 单击 <strong>NEXT</strong>。
   ![NSXt Deploy additional manager nodes 11.PNG](img_038.webp)
3. 选择<strong>虚拟设备放置配置</strong> → 单击 <strong>NEXT</strong>。
   ![NSXt Deploy additional manager nodes 12.PNG](img_039.webp)
4. 完成 NSX Manager 的访问<strong>密码</strong>设置（使用与第一台管理器相同的密码）并<strong>启用 SSH</strong> 访问 → 单击 <strong>INSTALL APPLIANCE</strong>。
   ![NSXt Deploy additional manager nodes 13.PNG](img_040.webp)
5. 重复相同步骤<strong>部署第三台</strong> NSX-T Manager 节点，等待这两个节点均完成部署并加入集群。
6. 分配集群 VIP 以简化管理。请注意，集群 IP 不执行负载均衡，仅用于简化管理。 ![NSXt Deploy additional manager nodes 14.PNG](img_041.webp)

NSX-T Manager 与控制器集群的部署已完成。

### NSX-T 配置
网络管理员在创建启用 VDS 的传输区域之前，必须使用受支持的网卡和驱动准备好网络。

#### 上行链路配置文件（Uplink Profiles）
上行链路配置文件定义了从 hypervisor 主机到 NSX-T 逻辑交换机，或从 NSX Edge 节点到机架顶部交换机的链路策略。这些配置文件所定义的设置可能包括组合策略（teaming policies）、活动/待机链路、传输 VLAN ID 以及 MTU 设置。

上行链路配置文件使多个主机和节点上的网络适配器能够以一致的方式配置相同的功能。默认情况下，NSX-T 提供两个无法编辑的上行链路配置文件，因此应为 Edge 上行链路创建新的配置文件（主机上行链路也同样如此）。

有关更详细的信息，请参阅[创建上行链路配置文件（Create an Uplink Profile）](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.3/com.vmware.nsxt.install.doc/GUID-50FDFDFB-F660-4269-9503-39AE2BBA95B4.html)。

##### 创建主机上行链路配置文件
要在 <strong>NSX-T Manager</strong> 中创建主机上行链路配置文件，请执行以下操作：

1. 导航至 <strong>System →</strong> <strong>Fabric → Profiles → Uplink Profiles → +ADD</strong>。 ![image2021-8-30_15-44-18.png](img_042.webp)
2. 为配置文件指定名称并填写描述。
3. 在 "Teamings" 下，将 Teaming Policy 设置为 "Failover Order"。
4. 将 <strong>Active Uplinks</strong> 设置为 <strong>uplink-1</strong>，将 <strong>Standby Uplinks</strong> 设置为 <strong>uplink-2</strong>。

由于这些上行链路直接连接到主机，需要相应地打上标签，因此 <strong>Transport VLAN</strong> 将是一个<strong>覆盖 VLAN ID</strong>（在本文示例中为 <strong>1624</strong>）。

默认 <strong>MTU</strong> 设置为 1600。你可以将其设置为你的巨型帧（Jumbo Frames）配置所支持的更高值，然后单击 <strong>ADD</strong>。

MTU 未填写。

![Add ESXi Uplink profile 01.PNG](img_043.webp)

##### 为 Edge VM 传输节点创建上行链路配置文件
要在 <strong>NSX-T Manager</strong> 中创建主机上行链路配置文件，请执行以下操作：

1. 导航至 <strong>System →</strong><strong>Fabric → Profiles → Uplink Profiles → +ADD</strong>。 ![Add Edge VM Uplink profile 01.PNG](img_044.webp)
2. 为配置文件指定名称并填写描述。
3. 在 "Teamings" 下，将 Teaming Policy 设置为 "Failover Order"。
4. 将 <strong>Active Uplinks</strong> 设置为 <strong>uplink-2</strong>。
5. 由于这些上行链路直接连接到主机，需要相应地打上标签，因此 <strong>Transport VLAN</strong> 将是一个<strong>覆盖 VLAN ID</strong>（在本文示例中为 <strong>1625</strong>）。
   默认 <strong>MTU</strong> 设置为 1600。你可以将其设置为你的巨型帧配置所支持的更高值，然后单击 <strong>ADD</strong>。
   在此设置中，我们将 MTU 设置为 <strong>9000</strong>。

![Add Edge VM Uplink profile 02.PNG](img_045.webp)

![image2022-6-30_10-54-42.png](img_046.webp)

![image2022-6-30_14-15-59.png](img_047.webp)

成功创建 2 个新的上行链路配置文件后，界面将如下所示。

#### 传输区域（Transport Zones）
传输区域决定了哪些主机（以及相应地哪些虚拟机）可以参与使用某个特定网络。传输区域有两种类型：Overlay 和 VLAN。

1. Overlay 传输区域由主机传输节点和 NSX Edge 共同使用，负责通过覆盖网络进行通信。
2. VLAN 传输区域由 NSX Edge 用于其 VLAN 上行链路。

这两种类型都会在主机或 Edge 上创建 N-VDS，通过将逻辑路由器的上行链路和下行链路绑定到物理网卡，实现虚拟到物理的报文流。有关更多信息，请参阅 [Transport Zones and Profiles](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.1/installation/GUID-7EA5F174-9D29-45DF-BDE8-94EAE57F9B62.html)[.](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.3/com.vmware.nsxt.install.doc/GUID-F739DC79-4358-49F4-9C58-812475F33A66.html)

##### 创建传输区域
要在 <strong>NSX-T Manager</strong> 中创建传输区域，请导航至 <strong>System → Fabric → Transport Zones →</strong><strong>+ADD</strong>。

![Create Transport Zone 01.PNG](img_048.webp)

<strong>Overlay 流量类型的传输区域</strong>

填写<strong>名称</strong>，选择<strong>流量类型</strong>为 <strong>Overlay (Geneve)</strong>，然后单击 <strong>ADD</strong>。

![Create Transport Zone 02.PNG](img_049.webp)

<strong>VLAN 流量类型的传输区域</strong>

填写<strong>名称</strong>，选择<strong>流量类型</strong>为 <strong>VLAN</strong>，然后单击 <strong>ADD</strong>。

![Add VLAN TZ.PNG](img_050.webp)

#### 创建 NSX-T TEP IP 池
每个传输节点（即 hypervisor）都会被分配一个用于 TEP 接口的 IP 地址。DHCP、静态 IP 列表和 IP 地址池均可用于为 TEP（隧道端点）接口分配 IP 地址。
要将 ESXi 主机配置为传输节点，需要创建 NSX-T IP 池来为 TEP 接口分配 IP 地址。

要在 <strong>NSX-T Manager</strong> 中创建 IP 池，请执行以下操作：

1. 导航至 <strong>Networking → IP Address Pools → ADD IP ADDRESS POOL</strong>。 ![Create IP Pool 01.PNG](img_051.webp)
2. 指定 IP 地址池的名称和描述 → 单击 <strong>Set.</strong>
   ![Create IP Pool 02.PNG](img_052.webp)
3. 单击 <strong>ADD SUBNET</strong> → 选择 <strong>IP Ranges</strong>。
   ![Create IP Pool 03.PNG](img_053.webp)
4. 指定<strong>IP 地址范围</strong>，以及所指定 IP 范围的 <strong>CIDR</strong> 和<strong>网关 IP 地址</strong> → 单击 <strong>ADD</strong>。
   ![Create IP Pool 04.PNG](img_054.webp)
5. 单击 <strong>Apply</strong>。
   ![Create IP Pool 05.PNG](img_055.webp)
6. 单击 <strong>SAVE</strong> 创建 IP 池。
   ![Create IP Pool 06.PNG](img_056.webp)
7. IP 池创建完成后，状态将变为 <strong>Success</strong>。
   ![Create IP Pool 07.PNG](img_057.webp)

#### 创建 NSX-T Edge VM TEP IP 池
每个 NSX Edge VM 都会被分配一个用于 TEP 接口的 IP 地址。DHCP、静态 IP 列表和 IP 地址池均可用于为 TEP（隧道端点）接口分配 IP 地址。
要将 ESXi 主机配置为传输节点，需要创建 NSX-T IP 池来为 Edge VM 的 TEP 接口分配 IP 地址。

要在 <strong>NSX-T Manager</strong> 中创建 IP 池，请执行以下操作：

1. 导航至 <strong>Networking → IP Address Pools → ADD IP ADDRESS POOL</strong>。 ![Create IP Pool 01.PNG](img_051.webp)
2. 指定 IP 地址池的名称和描述 → 单击 <strong>Set.</strong>
   ![Add Edge IPpool 01.PNG](img_058.webp)
3. 单击 <strong>ADD SUBNET</strong> → 选择 <strong>IP Ranges</strong>。
   ![Create IP Pool 03.PNG](img_053.webp)
4. 指定<strong>IP 地址范围</strong>，以及所指定 IP 范围的 <strong>CIDR</strong> 和<strong>网关 IP 地址</strong> → 单击 <strong>ADD</strong>。
   ![Add Edge IPpool 03.PNG](img_059.webp)
5. 单击 <strong>Apply</strong>。
   ![Add Edge IPpool 04.PNG](img_060.webp)
6. 单击 <strong>SAVE</strong> 创建 IP 池。
   ![Add Edge IPpool 05.PNG](img_061.webp)
7. IP 池创建完成后，状态将变为 <strong>Success</strong>。
   ![Add Edge IPpool 06.PNG](img_062.webp)

#### 为 ESXi 主机创建传输节点配置文件
要创建传输节点配置文件，请执行以下操作。

1. 导航至 <strong>System</strong> → <strong>Fabric</strong> → <strong>Profiles → Transport Node Profiles</strong> → 单击 <strong>Add</strong>。
   ![NSX321 Create Transport Nodes Profiles for ESXi Hosts.PNG](img_063.webp)
2. 在打开的窗口中：
  1. 指定<strong>传输节点配置文件</strong>的<strong>名称</strong> → <strong>SL-WL01-TNP-VDSSTD</strong> 和<strong>描述</strong>。
  2. 选择 <strong>Type</strong> → <strong>VDS</strong>。
  3. 选择 <strong>Mode</strong> → <strong>Standard</strong>。
  4. 选择 <strong>vCenter</strong> 的<strong>名称</strong> → <strong>sl01wl01vc01</strong>，以及 <strong>VDS</strong> → <strong>SL-WL01-DS01.</strong>
  5. 选择之前创建的传输区域 → <strong>SL-WL01-Overlay-TZ</strong> 和 <strong>SL-WL01-VLAN-TZ.</strong>
  6. 向下滚动。 ![Add Host Transport Node 02.PNG](img_064.webp)
  7. 选择<strong>上行链路配置文件</strong> → <strong>ESXi-TN-Uplink-profile.</strong>
  8. 选择<strong>IP 分配（TEP）</strong> → <strong>Use IP Pool.</strong>
  9. 选择 <strong>IP 池</strong> → <strong>SL-WL01-TEP-IPpool.</strong>
  10. 在 <strong>Team Policy Uplink Mapping</strong> 中选择 <strong>uplink-1</strong> → <strong>Uplink 1</strong>，以及 <strong>uplink-2</strong> → <strong>Uplink 2.</strong>
  11. 单击 <strong>Add.</strong> ![NSX321 Create Transport Nodes Profiles for ESXi Hosts 02.PNG](img_065.webp)

<strong>将 ESXi 启用为 NSX 传输节点</strong>

要将 ESXi 启用为 NSX 传输节点，请执行以下操作。

1. 导航至 <strong>System</strong> → <strong>Fabric</strong> → <strong>Nodes</strong> → <strong>Host Transport Nodes</strong>
2. 选择 <strong>Managed by → sl01wl01vc01.</strong>
3. 选择 <strong>SL-WL01-Cluster01(4)</strong>
4. 单击 <strong>Configure NSX</strong>。
   ![Add Host Transport Node 01.PNG](img_066.webp)
5. 在打开的窗口中选择我们创建的<strong>传输节点配置文件名称</strong> → <strong>SL-WL01-TNP-VDSSTD</strong>，然后单击 <strong>Apply</strong>。

![Add Host Transport Node 03.PNG](img_067.webp)

可以看到安装正在进行中。

![Add Host Transport Node 04.PNG](img_068.webp)

等待直至以下主机成功安装 NSX。

![Add Host Transport Node 05.PNG](img_069.webp)

<strong>部署 Edge</strong>

要部署 Edge，请执行以下操作。

1. 导航至 <strong>System</strong> -> <strong>Fabric</strong> -> <strong>Nodes</strong> -> <strong>Edge Transport Nodes</strong>。单击 <strong>ADD EDGE VM.</strong>
   ![Deploying Edge 01.PNG](img_070.webp)
2. 在打开的窗口中填写<strong>名称 → sl01wl01nsxedge01</strong>、<strong>主机名/FQDN</strong> → <strong>sl01wl01nsxedge01.vwd.clx</strong>，并选择<strong>规模</strong>。
   对于 vSphere with Kubernetes，至少需要部署 <strong>Large Edge VM</strong> 虚拟设备。
   单击 <strong>NEXT</strong>。
   ![Deploying Edge 02.PNG](img_071.webp)
3. 填写<strong>凭据</strong>。单击 <strong>NEXT</strong>。
   ![Deploying Edge 03.PNG](img_072.webp)
4. 选择<strong>计算管理器</strong> -> <strong>sl01wl01vc01</strong>，<strong>集群</strong> -> <strong>SL-WL01-Cluster01</strong>，以及<strong>数据存储</strong> -> <strong>vsanDatastore.</strong> ![Deploying Edge 04.PNG](img_073.webp)
5. 配置<strong>管理 IP</strong> -> <strong>192.168.1.28/24</strong> 和<strong>默认网关</strong> -> <strong>192.168.1.21.</strong>
   ![NSX321 add Edge node 5.PNG](img_074.webp)
6. 单击 <strong>Select Interface</strong> 选择<strong>管理接口</strong>。
7. 为<strong>管理接口</strong>选择<strong>端口组</strong> → <strong>SL-WL01-MGMT-VLAN1.</strong>
8. 单击 <strong>SAVE.</strong>
   ![image2022-2-19_10-44-27.png](img_075.webp)
9. 指定<strong>搜索域名、DNS 服务器和 NTP 服务器。</strong>
10. 单击 <strong>NEXT.</strong>
    ![NSX321 add Edge node 10.PNG](img_076.webp)
11. 指定<strong>Edge 交换机名称</strong> → <strong>nvds1，</strong>选择<strong>传输区域 → SL-WL01-Overlay-TZ</strong>，<strong>上行链路配置文件 → Edge-VM-Uplink-profile.</strong>
    向下滚动。
    我们保持命名约定：nvds1 用于 Overlay 传输区域，nvds2 用于 VLAN 传输区域。
    ![NSX321 add first switch Edge node 11.PNG](img_077.webp)
12. 在 <strong>Team Policy Uplink Mapping uplink-2</strong> 中单击 <strong>Select Interface.</strong>
    选择我们之前创建的 <strong>VDS 端口组</strong> – <strong>SL-WL01-Trunk-PG</strong>。
13. 单击 <strong>SAVE.</strong>
    ![Deploying Edge 10.PNG](img_078.webp)
    选择并填写完所有必填字段后，界面将如下所示。
    ![NSX321 add Edge node 13.PNG](img_079.webp)
14. 单击 <strong>ADD SWITCH</strong> 添加另一台交换机。**你可能需要向上滚动页面才能看到该按钮。
    ![NSX321 add Edge node 14.PNG](img_080.webp)
15. 再次指定<strong>Edge 交换机名称</strong> → <strong>nvds2，</strong>选择<strong>传输区域 → SL-WL01-VLAN-TZ</strong>，<strong>上行链路配置文件 → Edge-VM-Uplink-profile</strong>，用于 Edge VM 的 TEP。
    在 <strong>Team Policy Uplink Mapping uplink-2</strong> 中单击 <strong>Select Interface.</strong> 选择我们之前创建的 <strong>VDS 端口组</strong> – <strong>SL-WL01-Trunk-PG</strong>。
    ![NSX321 add Edge node 15.PNG](img_081.webp)
16. 单击 <strong>FINISH.</strong>

<strong>对 Edge VM02 重复上述步骤，其中</strong><strong>名称 → sl01wl01nsxedge02</strong>、<strong>主机名/FQDN</strong> → <strong>sl01wl01nsxedge02.vwd.clx</strong>，以及<strong>管理 IP</strong> -> <strong>192.168.1.29/24</strong>

两台 Edge VM 均成功部署后，界面将如下所示。安装过程可能需要数分钟。

![Deploying Edge 14.PNG](img_082.webp)

<strong>测试 Edge VM</strong>

![Deploying Edge 15.PNG](img_083.webp) ![Deploying Edge 16.PNG](img_084.webp)

<strong>配置 Edge 集群</strong>

要配置 Edge 集群，请执行以下操作。

1. 导航至 <strong>System</strong> → <strong>Fabric</strong> → <strong>Nodes</strong> → <strong>Host Transport Nodes</strong>。
2. 单击 <strong>ADD EDGE CLUSTER</strong>。 ![Configure the Edge Cluster 01.PNG](img_085.webp)
3. 填写<strong>Edge 集群名称</strong> → <strong>EdgeCluster1。</strong> 选择 Edge 集群配置文件。 ![Configure the Edge Cluster 02.PNG](img_086.webp)
4. 选择我们在上一步刚刚创建的两个 Edge 节点。 ![Configure the Edge Cluster 03.PNG](img_087.webp)

如下所示，<strong>Edge 集群</strong> → <strong>EdgeCluster1</strong> 已成功创建。

![Configure the Edge Cluster 04.PNG](img_088.webp)

完成！

### 作者
