---
title: "NSX-T 安装系列 Step 10（方案二）：通过 NSX-T Manager UI 在 ESXi 上安装 Edge 虚拟机"
date: 2020-02-04T07:15:49+00:00
lastmod: 2020-03-02T17:49:08+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Edge", "ESXi", "NSX Manager", "部署"]
series: ["NSX-T 安装系列"]
series_order: 14
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-9-configure-host-transport-node/)讨论了主机传输节点、如何将 ESXi 主机配置为主机传输节点的分步说明、TEP IP 识别以及基本连通性验证。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 10 步（选项 2）”，我们将在此讨论 NSX-T Edge 节点、Edge 传输节点设计，以及如何使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge VM 的分步说明。

—————————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，它们可能对这一步很有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前提条件：[NSX-T 安装系列：第 2 步 – 添加计算管理器](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)
4. [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)
5. [小贴士：启用/禁用某项服务（例如 SSH/SNMP），使其在 NSX-T EDGE VM 重启后保持生效](https://shuttletitan.com/nsx-t/quick-tip-enable-disable-a-service-e-g-ssh-snmp-to-persist-on-nsx-t-edge-vm-reboots/)

<em>如果您是在家庭实验室中部署此环境，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速浏览我的博客</em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

与 NSX-V Edge 不同，NSX-T Edge 是一个空的容器设备，在您创建逻辑路由器之前不会执行任何操作。每个逻辑路由器都包含一个服务路由器（SR）和一个分布式路由器（DR）。DR 分布在同一传输区域内的所有传输节点上，而 SR 则集中实例化在 Edge 设备上。对于无法分布的服务（例如物理连接、NAT、DHCP、负载均衡器等），需要 SR 实例。

<strong>通过 UI 安装 NSX Edge VM 有两种方式：</strong>

<strong>选项 1 –</strong> [使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)
<strong>选项 2 –</strong> 使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge VM<strong>– <em>本篇博客</em></strong>

<strong>注意：</strong>选项 2（本篇博客）会自动将 NSX-T Edge VM 加入管理平面并配置 N-VDS – 这在本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)中是单独的[第 11 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)。

我强烈建议您阅读 [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)，以做出明智的决定。

好的，如果您的 ESXi 主机（位于管理/Edge vSphere 集群中，具有 4 个 pnic）与物理计算主机分开，那么 NSX-T Edge 上行链路设计可能如下所示：

![图片](img_001.webp)

但是，如果您是在家庭实验室中部署此环境或进行 PoC，并遵循我的博客 [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)，则 NSX-T Edge 设计将如下所示，因为我在管理/Edge ESXi 主机上只使用了<strong>一个</strong> pnic，且所有计算 Edge ESXi 主机都是嵌套的：

![图片](img_002.webp)

<strong>那么，我们开始吧…</strong>

1. 依次进入 System -> Fabric -> Nodes -> Edge Transport Nodes -> Add Edge VM

![图片](img_003.webp)

2. 输入名称、FQDN 并选择“form factor”。点击 Next：
<strong><em>注意：</em></strong><em>对于生产环境，仅支持 medium 和 large 大小。</em>

![图片](img_004.webp)

3. 输入“admin”、“root”和“audit”密码，然后点击 Next：

![图片](img_005.webp)

4. 选择计算管理器、集群、主机和数据存储，点击 Next：
<em>在本例中，计算管理器为 Site A 的，即 vCSApsc-a-11。</em>

![图片](img_006.webp)

5. 选择 Static，输入 IP、DG 以及作为管理接口的“Port Group”（我使用的是“VM Network”）。指定域名、DNS 和 NTP 服务器：

![图片](img_007.webp)

6. 选择 Overlay 和两个 ToR 传输区域。从下拉菜单中选择 Overlay N-VDS，选择上行链路配置文件、IP 池，将 DPDK fastpath 接口设为“NSXt-Overlay”，然后点击 ADD N-VDS，如下图所示：

![图片](img_008.webp)

7. 从下拉菜单中选择第一个 ToR N-VDS，选择上行链路配置文件，将 DPDK fastpath 接口设为“PG-ToR-A-11”，然后点击 ADD N-VDS，如下图所示：

![图片](img_009.webp)

8. 从下拉菜单中选择第二个 ToR N-VDS，选择上行链路配置文件，将 DPDK fastpath 接口设为“PG-ToR-A-12”，然后点击 ADD N-VDS，如下图所示：

![图片](img_010.webp)

9. 也可以通过登录 vCenter ->“Recent Tasks”来监控 Edge VM 的部署进度：

![图片](img_011.webp)

10. 监控“Configuration Status”选项卡，完成后“Configuration Status”将显示“Success”

对第二个 ESG 执行相同的步骤：

![图片](img_012.webp)

最后，如果您打算保持 SNMP/SSH 启用 – 请按照 [小贴士：启用/禁用某项服务（例如 SSH/SNMP），使其在 NSX-T EDGE VM 重启后保持生效](https://shuttletitan.com/nsx-t/quick-tip-enable-disable-a-service-e-g-ssh-snmp-to-persist-on-nsx-t-edge-vm-reboots/) 中的步骤操作。

至此，已成功完成部署和配置 Edge 传输节点的这一步骤。

如果您遵循的是本篇博客而不是[第 10 步（选项 1）– 使用 vSphere UI 在 ESXi 上安装 NSX Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)<strong>，</strong>则可以跳过[第 11 步 – 配置 Edge 传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)，直接前往[第 12 步 – 创建 NSX Edge 集群](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-12-create-an-nsx-edge-cluster/)。
