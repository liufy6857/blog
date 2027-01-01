---
title: "如何部署配备 NVIDIA 网络的 NSX-T 裸金属 Edge"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "NSX-T", "Edge", "裸金属", "网络"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 3
---

<em>创建于 2022 年 3 月 8 日</em>

## 简介
本快速入门指南介绍了如何在 VMware vSphere 集群 7.0.3c 版本上，使用 NVIDIA® ConnectX®-5 卡和 VMware ESXi 原生驱动，在裸机服务器上安装并准备 VMware NSX Edge，以及如何执行基本的初始配置步骤。

## 缩写与首字母缩略词
## 参考资料
- [VMware® ESXi Server 的 ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29)
- [在裸机上安装 NSX Edge（vmware.com）](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-21E4C80B-5900-433A-BEA2-EA41FBE690FE.html)

## 关键组件与技术
## VMware NSX-T Edge
- [<strong>VMware NSX-T Edge</strong>](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-5EF2998C-4867-4DA6-B1C6-8A6F8EBCC411.html)
  Edge 节点是带有容量池的服务设备，专用于运行无法分发到虚拟化管理程序的网络和安全服务。
  NSX-T Edge 节点用于运行无法在 NSX-T 所用分布式路由器上运行的安全和网关服务。这些 Edge 节点负责南北向路由、负载均衡、DHCP、VPN、NAT 等功能。如果您想使用 Tier0 或 Tier1 路由器，则至少需要部署 1 个 Edge 节点。

- [<strong>NVIDIA ConnectX SmartNIC</strong>](https://www.nvidia.com/en-us/networking/ethernet-adapters/)
  10/25/40/50/100/200 和 400G 以太网网络适配器
  业界领先的 NVIDIA® ConnectX® 系列智能网络接口卡（SmartNIC）提供先进的硬件卸载和加速功能。
  NVIDIA 以太网适配器为超大规模、公有云和私有云、存储、机器学习、AI、大数据以及电信平台带来最高的投资回报率和最低的总拥有成本。

## 硬件和软件要求
- 服务器平台满足[受支持的要求](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-11417AA2-5EBC-49C7-8A86-EB94604261A6.html)，并已安装 [NVIDIA ConnectX®-5](https://www.nvidia.com/en-us/networking/ethernet/connectx-5/) 适配器卡（或更高版本）
- 目标机器上具备用于安装的控制台连接
- 在配置 NSX Edge 裸机之前，环境满足[受支持的要求](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-14C3F618-AB8D-427E-AC88-F05D1A04DE40.html)
- 有关 NSX Edge 网络要求，请参阅 [NSX Edge 安装要求](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-11417AA2-5EBC-49C7-8A86-EB94604261A6.html)

## 操作步骤
要在裸机服务器上安装 NSX Edge，您可以使用 PXE 服务器进行自动安装，也可以使用 ISO 文件。

本文档演示如何使用 ISO 文件在裸机上手动安装 NSX Edge 节点。这包括配置网络设置，例如 IP 地址、网关、网络掩码、NTP 和 DNS。

### 在裸机上安装 NSX Edge
要在裸机服务器上安装新的 NSX Edge：

1. 从 [my.vmware.com](https://my.vmware.com/en/group/vmware/downloads/info/slug/networking_security/vmware_nsx_t_data_center/3_x) 下载 NSX Manager OVA。
   ![NSX-T Edge Install 01.PNG](img_001.webp)
2. 登录到裸机的带外管理接口（例如 HP 服务器上的 Integrated Lights-Out（ILO））。
3. 开始安装之前，选择 NSX Edge 节点的启动模式。
  1. 访问<strong>系统设置</strong>屏幕并选择<strong>系统 BIOS</strong>。
  2. 在<strong>系统 BIOS 设置</strong>屏幕上，选择<strong>启动设置</strong>。
  3. 在<strong>启动设置</strong>屏幕上，将<strong>启动模式</strong>设置为 <strong>Legacy</strong> 或 <strong>UEFI</strong>。
  4. 单击<strong>返回</strong>和<strong>完成</strong>。
4. 单击<strong>虚拟介质</strong>图标，然后选择<strong>选择 CD/DVD</strong> → <strong>本地 *.iso 文件</strong>。
   ![NSX-T Edge Install 02.PNG](img_002.webp)
5. <strong>选择</strong>下载的文件并单击<strong>打开</strong>以连接到虚拟介质。![3NSX-T Edge Install 02.PNG](img_003.webp)
   等待几秒钟，让虚拟介质完成连接。
6. 选择<strong>交互式安装</strong>。可能会暂停 10 秒，之后按<strong>回车键</strong>。
   ![NSX-T Edge Install 04interactive.PNG](img_004.webp)
7. 在<strong>配置键盘</strong>窗口中，选择<strong>否</strong>。
   ![NSX-T Edge Install 05interactive.PNG](img_005.webp)
8. 选择 English US 作为语言。单击<strong>回车键</strong>。
   ![NSX-T Edge Install 06interactive.PNG](img_006.webp)
9. 等待附加组件加载。
   ![NSX-T Edge Install 07interactive.PNG](img_007.webp)
10. 选择适用的主网络接口。这是用于管理网络接口的。
    ![NSX-T Edge Install 08interactive.PNG](img_008.webp)
11. 如果要指定 VLAN ID 以连接到带标记的接口，请选择<strong>是</strong>；如果要连接到不带标记的接口，请选择<strong>否</strong>。
    ![NSX-T Edge Install 09interactive.PNG](img_009.webp)
12. 在我们的案例中，网络配置使用 DHCP。
    ![NSX-T Edge Install 10interactive.PNG](img_010.webp)
13. 单击<strong>继续</strong>。在此案例中未使用 kick start。
    ![NSX-T Edge Install 11interactive.PNG](img_011.webp)
14. 选择满足[系统要求](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-22F87CA8-01A9-4F2E-B7DB-9350CA60EA4E.html#GUID-22F87CA8-01A9-4F2E-B7DB-9350CA60EA4E)的磁盘大小。
15. 在“分区磁盘”窗口中，选择以下选项之一。
  - <strong>是</strong> - 如果您想要卸载现有分区以便在磁盘上创建新分区。
  - <strong>否</strong> - 如果您想要使用现有分区。
16. NSX Edge 节点启动后，使用 <strong>admin</strong> 凭据登录 CLI。
    默认情况下，<strong>root</strong> 登录密码为 <strong>vmware</strong>，<strong>admin</strong> 登录密码为 <strong>default</strong>。

    首次登录时，请务必更改默认密码。
    ![NSX-T Edge Install 08.PNG](img_012.webp)
    NSX Edge 节点启动后，如果您未首次使用 admin 凭据登录，则数据平面服务将不会在 NSX Edge 节点上自动启动。
17. 运行 <em><strong>get interface eth2</strong></em>（在我们的案例中，无 VLAN）或 <em><strong>get interface ethX.<vlan_ID></strong></em>（带 VLAN）命令，验证 IP 地址是否已按预期应用。
    ![NSX-T Edge Install 09.PNG](img_013.webp)
18. 等待系统重启，然后使用 admin 凭据登录。
19. 默认情况下，NSX Edge 节点数据平面会认领所有虚拟机网卡，但管理网卡（拥有 IP 地址和默认路由的那一个）除外。
    要从可用 PCI 设备列表中查看将由 NSX-T Data Center 数据平面使用的物理网卡，请运行以下命令。
    ![NSX-T Edge Install 15interactive.PNG](img_014.webp)
20. （<strong>可选</strong>）要为数据平面配置自定义网卡，请运行以下命令。
    <strong>NSX-T Edge 控制台</strong>
21. 验证 NSX Edge 节点具有所需的连接性。
    如果您启用了 SSH，请确保能够通过 SSH 连接到您的 NSX Edge 节点，并验证以下内容：
  - 您可以 ping 通 NSX Edge 节点的管理接口。
  - 从 NSX Edge 节点，您可以 ping 通该节点的默认网关。
  - 从 NSX Edge 节点，您可以 ping 通位于同一网络或可通过路由到达的网络中的虚拟化管理程序主机。
  - 从 NSX Edge 节点，您可以 ping 通 DNS 服务器和 NTP 服务器的 IP 或 FQDN。![verification.PNG](img_015.webp)
22. 要在 NSX Edge 与 NSX Manager 或 NSX Manager 集群之间建立通信，请将 NSX Edge 加入 NSX Manager。您只需将 NSX Edge 注册到一个 NSX Manager，即可确保与管理平面的通信。
    打开到其中一个 NSX Manager 设备的 SSH 会话或控制台会话。
    要检索 NSX Manager 设备的指纹，请在 NSX Manager 设备控制台运行 get certificate API thumbprint 命令。
    命令输出是一串对该 NSX Manager 唯一的字母数字字符串。
    例如：![Join the Bare-Metal NSX-T Edge 01.PNG](img_016.webp)
23. 要将 NSX Manager 设备加入 NSX Edge 节点 VM，请运行 `join management-plane` 命令。
    <em><strong>join management-plane <Manager-IP> thumbprint <Manager-thumbprint> username admin</strong></em>
    提供以下信息：
  - NSX Manager 的主机名或 IP 地址，可带可选的端口号
  - NSX Manager 的用户名
  - NSX Manager 的证书指纹
  - NSX Manager 的密码

![Join the Bare-Metal NSX-T Edge 02.PNG](img_017.webp)

### 验证
要验证结果，请在您的 NSX Edge 节点 VM 上运行 <em><strong>get managers</strong></em> 命令。
![verification 3.PNG](img_018.webp)

或者在 NSX Manager UI 中，导航到<strong>系统 → Fabric → 节点 → Edge 传输节点</strong>。
![Join the Bare-Metal NSX-T Edge 03.PNG](img_019.webp)

在“Edge 传输节点”页面上：

- <strong>配置状态</strong>列显示 `Pending`。单击 `Configure NSX` 开始在节点上进行配置。如果<strong>NSX 版本</strong>列未显示节点上安装的版本号，请尝试刷新浏览器窗口。
- 在 NSX Edge 节点上配置 NSX 之前，<strong>节点状态</strong>和<strong>隧道状态</strong>列显示状态 <strong>Not Available</strong>。<strong>传输区域</strong>和 <strong>N-VDS</strong> 交换机列显示值 `0`，表示 NSX Edge 节点上未附加传输区域或未配置 N-VDS 交换机。

### 将 NSX Edge 配置为传输节点
手动安装 NSX Edge 裸机版后，请在 NSX-T Data Center 中将 NSX Edge 配置为传输节点。

传输节点是能够参与 NSX-T Data Center 覆盖网络或 NSX-T Data Center VLAN 网络的节点。任何包含 N-VDS 的节点都可以作为传输节点，此类节点包括但不限于 NSX Edge。

一个 NSX Edge 可以属于一个覆盖传输区域和多个 VLAN 传输区域。如果 VM 需要访问外部世界，则 NSX Edge 必须属于该 VM 的逻辑交换机所属的同一传输区域。通常，NSX Edge 至少属于一个 VLAN 传输区域以提供上行链路访问。

#### 前提条件
- 必须配置传输区域。
- 验证已配置计算管理器。请参阅[添加计算管理器](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-D225CAFC-04D4-44A7-9A09-7C365AAFCA0E.html#GUID-D225CAFC-04D4-44A7-9A09-7C365AAFCA0E)。
- 必须配置上行链路配置文件，或者您可以为裸机 NSX Edge 节点使用默认上行链路配置文件。
- 必须配置 IP 池，或者它必须在网络部署中可用。
- 主机或 NSX Edge 节点上必须至少有一个未使用的物理网卡。

访问[此文档](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=71022743#id-(DRAFT)Howto:InstallandConfigureanNSXTwithNVIDIANetworkFabric.-CreateTransportNodesProfilesforESXiHosts.)以执行所有需要的配置。

#### 操作步骤
1. 从浏览器使用管理员权限登录位于 https://<nsx-manager-ip-address> 的 NSX Manager。
2. 选择<strong>系统 → Fabric → 节点 → Edge 传输节点</strong>。
3. <strong>选择</strong> <strong>Edge</strong> 节点并单击<strong>编辑</strong>。
   ![image2022-3-8_11-36-48.png](img_020.webp)
4. 在对话窗口中，指定 <strong>Edge 交换机名称</strong>→<strong>nvds3，</strong>选择<strong>传输区域 → SL-WL01-Overlay-TZ</strong>和 <strong>SL-WL01-VLAN-TZ</strong>、<strong>上行链路配置文件 → Edge-BM-Uplink-profile</strong>，以及 <strong>LLDP 配置文件 → LLDP [Send Packet Enabled]</strong>。<strong>向下</strong>滚动。
   ![Configure the Bare-Metal NSX-T Edge 02.PNG](img_021.webp)
   <strong>IP 分配（TEP）→ 使用 IP 池，IP 池 → SL-WL01-TEP-Edge-IPpool（用于 Edge 的 TEP）。在</strong> <strong>Team Policy 上行链路映射 uplink-1</strong> 中，单击<strong>选择接口</strong>。
   单击<strong>保存</strong>。
   ![Configure the Bare-Metal NSX-T Edge 03.PNG](img_022.webp)
5. 在“传输节点”页面上查看连接状态。
   ![Configure the Bare-Metal NSX-T Edge 04.PNG](img_023.webp)
6. 要在 NSX Edge 节点上成功配置防火墙规则，请在传输节点上启用服务核心。
   <strong>NSX-T Edge 控制台</strong>
7. （<strong>可选</strong>）使用 GET https://<nsx-manager>/api/v1/transport-nodes/<transport-node-id> API 调用查看传输节点。
8. （<strong>可选</strong>）有关状态信息，请使用 GET https://<nsx-mgr>/api/v1/transport-nodes/<transport-node-id>/status API 调用。
9. 使用 vCenter Server 将 NSX Edge 节点迁移到新主机后，您可能会发现 NSX Manager UI 报告 NSX Edge 的过期配置详细信息（计算、数据存储、网络、SSH、NTP、DNS、搜索域）。要获取 NSX Edge 在新主机上的最新配置详细信息，请运行 API 命令 `POST api/v1/transport-nodes/<transport-node-id>?action=refresh_node_configuration&resource_type=EdgeNode`

#### 后续操作
将 NSX Edge 节点添加到 NSX Edge 集群。请参阅[创建 NSX Edge 集群](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-898099FC-4ED2-4553-809D-B81B494B67E7.html#GUID-898099FC-4ED2-4553-809D-B81B494B67E7)。

完成！

## 作者
