---
title: "NSX-T 安装系列 Step 9：配置主机传输节点"
date: 2020-01-09T21:28:32+00:00
lastmod: 2020-03-02T17:51:36+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "传输节点", "ESXi", "N-VDS", "Geneve"]
series: ["NSX-T 安装系列"]
series_order: 12
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)讨论了传输节点配置文件（Transport Node Profiles）、其注意事项以及如何创建的分步说明。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 9 步”，我们将在此讨论主机传输节点（Host Transport Nodes）、如何将 ESXi 主机配置为主机传输节点的分步说明、TEP IP 识别以及基本连通性验证。

—————————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，它们可能对这一步很有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. 前置步骤（前提条件）：
  - [第 2 步 – 添加计算管理器](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)
  - [第 5 步 – 创建 IP 池](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)
  - [第 6 步 – 创建传输区域](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)
  - [第 7 步 – 创建上行链路配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)
  - [第 8 步 – 创建传输节点配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)

<em>如果您是在家庭实验室中部署此环境，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速浏览我的博客</em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
——————————————————————————————————————————————————————</em>

当一台虚拟机管理程序主机准备好与 NSX-T Data Center 协同工作时，该主机被称为“Fabric Node”，负责承载覆盖网络流量。所有 Fabric 节点都安装了 NSX-T Data Center 模块，并已注册到 NSX-T Data Center 管理平面。

要让虚拟机管理程序主机或裸金属服务器成为 NSX-T Data Center 覆盖网络的一部分，必须首先将其添加到 NSX-T Data Center Fabric 中。

<strong>为 NSX-T Datacenter 准备主机有两种方法：</strong>

1. <strong>命令行（手动）：</strong>
  1. 在虚拟机管理程序上安装内核模块 – ESXi、KVM（Ubuntu、RHEL 和 CentOS）
  2. 将虚拟机管理程序主机加入管理平面
2. <strong>通过 NSX Manager UI（自动）：</strong>手动安装步骤（即安装内核模块和将主机加入管理平面）均可通过此方法自动完成。

<strong>注意：</strong>

- 裸金属服务器只能通过 NSX Manager UI 添加为 Fabric 节点，且无法通过命令行手动在其上安装 NSX-T Datacenter 内核模式模块<strong>。</strong>
- NSX-T Datacenter 内核模式模块也可以与 ESXi 映像一起打包，用于批量部署。
- 在 vSphere ESXi 上，这些模块以 VIB 形式打包。对于 KVM 或 RHEL/CentOS 及 Ubuntu 上的裸金属服务器，它们分别以 RPM 和 DEB 形式打包。

<strong>对于非 ESXi 主机，有几个前提条件：</strong>

- 在 KVM 主机或裸金属服务器上安装第三方软件包。
- 在 RHEL KVM 主机上使用 Openvswitch 版本 2.9.1.8614397-1。

在本系列中，我们将重点介绍如何通过 NSX-T Manager UI 将 ESXi 主机配置为主机传输节点。

<strong>我们开始吧…</strong>

1. 依次进入 System -> Fabric -> Nodes -> Host Transport Nodes -> 选择 Site A 的 vCenter Server，如下图所示：

![图片](img_001.webp)

2. 选择计算集群并点击“Configure NSX”：

![图片](img_002.webp)

3. 选择 <em>TNP-Compute-A-11</em> 作为部署配置文件（在[第 8 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)中创建）-> 点击 Save，如下图所示：

![图片](img_003.webp)

4. 等待几分钟，<em>Configuration State</em> 和 <em>Node Status</em> 将显示为 <em>Success</em> 和 <em>Up</em>：

![图片](img_004.webp)

要从 vCenter Server 查看 N-VDS – 登录 vCenter -> 点击“Hosts and Clusters” -> 选择主机 -> 点击 Configure -> 展开 Networking -> 点击 Virtual switches：

![图片](img_005.webp)

<strong>将 Site B 的 ESXi 主机配置为主机传输节点</strong>

1. 返回 Host Transport Node，从下拉菜单中选择 Site B 的 vCenter -> 选择 Site B 的计算集群 -> 点击 Configure NSX（如下图所示）：

![图片](img_006.webp)

2. 选择 <em>TNP-Compute-B-11</em> 作为部署配置文件（在[第 8 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)中创建）-> 点击 Save，如下图所示：

![图片](img_007.webp)

<strong>TEP IP 识别与基本连通性测试</strong>：

1. 依次进入 System -> Fabric -> Nodes -> Host Transport Nodes -> 选择 Site A 的 vCenter Server -> 选择主机。点击 Physical Adapters -> 查找 vmk10，然后点击 <em>Interface Details</em> 图标。此时将显示已配置的 TEP IP（如下图所示）：

![图片](img_008.webp)

<strong>注意：</strong> vmk10 和 vmk11 是为隧道端点（Tunnel Endpoints）创建的新 vmkernel 接口。

2. 按照相同的步骤识别第二台主机的其中一个 TEP IP：

![图片](img_009.webp)

也可以通过登录 ESXi 主机并运行以下命令来识别 TEP IP：

<em>esxcli network ip interface ipv4 get</em>

运行以下命令，使用 TEP 接口执行 ping 测试：

<em>vmkping ++netstack=vxlan 11.5.0.2</em>

<strong>注意</strong>：尽管 NSX-T 中使用的覆盖网络封装是 GENEVE，但由于使用 vxlan 协议栈，ESXi 命令仍然相同。

![图片](img_010.webp)

#### <strong>可选的移除步骤</strong>

<strong>从主机传输节点中移除 NSX-T 组件：</strong>有时我们可能希望从主机上移除/卸载 NSX-T 组件以进行维护或更换，如遇这种情况，“选择一个或多个主机 -> 点击 Actions > Remove NSX”。

<strong>注意：</strong>卸载可能需要两到三分钟。卸载 NSX-T Data Center 会移除主机上的传输节点配置，主机将与传输区域和 N-VDS 交换机分离。在将传输节点配置文件重新应用到集群之前，添加到 vCenter Server 集群的任何新主机都不会被自动配置。

<strong>从传输区域中移除传输节点。</strong>选择传输节点 -> 点击 Actions -> Remove from Transport Zone。

<strong>注意：</strong>如果传输节点配置文件已与集群分离，现有主机仍会附加到传输区域和 N-VDS 交换机，但添加到集群的任何新主机都不会配置 N-VDS。

至此，已成功完成配置两个站点的主机传输节点的这一步骤。

让我们继续本系列中的下一篇博客“安装 NSX-T Edge VM”，该步骤有两种选项（请随意点击下面任一链接）：

<strong>第 10 步（选项 1）–</strong> [使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)<strong>第 10 步（选项 2）–</strong> [使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)
