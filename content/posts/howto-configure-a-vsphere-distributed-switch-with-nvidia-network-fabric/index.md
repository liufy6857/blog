---
title: "如何使用 NVIDIA Network Fabric 配置 vSphere Distributed Switch"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "网络", "vDS", "VMware", "RoCE", "网卡"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 1
---

## 简介
本文介绍如何在 VMware vSphere 集群 7.0.3c 版本上，使用 NVIDIA ConnectX-6 网卡和 VMware ESXi 原生驱动配置 VMware vSphere 分布式交换机（VDS），并通过 ESXi CLI 接口执行基本的初始配置步骤以启用该驱动。

VMware ESXi、vSphere 集群以及 vCenter 的安装与配置不在本文的讨论范围内。

## 缩写与首字母缩略词
## 参考资料
- [适用于 VMware® ESXi Server 的 ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29)
- [操作指南：在 VMware ESXi 6.7/7.0 上安装 NVIDIA 固件工具（MFT）。](https://docs.mellanox.com/pages/viewpage.action?pageId=15049813)
- [操作指南：在 VMware ESXi 6.7/7.0 及更高版本上升级 NVIDIA ConnectX 驱动。](https://docs.mellanox.com/pages/viewpage.action?pageId=15051785)
- [操作指南：在 VMware ESXi 6.5 及更高版本上更新 NVIDIA ConnectX-5/6 适配器固件。](https://docs.mellanox.com/pages/viewpage.action?pageId=15051708)

## VMware vSphere 分布式交换机
VMware vSphere 分布式交换机（VDS）提供了一个集中式接口，您可以通过它配置、监控和管理整个数据中心的虚拟机访问交换。VDS 提供了简化的虚拟机网络配置，以及增强的网络监控与故障排除能力。

## NVIDIA® Mellanox® ConnectX®-6 Dx
NVIDIA® Mellanox® ConnectX®-6 Dx 是全球一流、屡获殊荣的 ConnectX 系列网络适配器的成员。ConnectX-6 Dx 提供双端口 10/25/40/50/100Gb/s 或单端口 200Gb/s 的以太网连接，并配备同类最佳的硬件能力，可加速并保护云和数据中心工作负载。

## 硬件与软件要求
- 配备 [NVIDIA ConnectX®-6 Dx](https://www.nvidia.com/en-us/networking/ethernet/connectx-6-dx/) 适配器卡的服务器平台。
- 安装程序权限：安装需要目标机器上的管理员权限。
- 设备 ID：要获取最新的设备 ID 列表，请访问 [NVIDIA 网站](https://network.nvidia.com/support/firmware/identification/)。
- [VMware ESXi](https://docs.vmware.com/en/VMware-vSphere/6.7/rn/vsphere-esxi-67u2-release-notes.html)[VMware ESXi 7.0 Update 3c](https://docs.vmware.com/en/VMware-vSphere/7.0/rn/vsphere-esxi-70u3a-release-notes.html)
- [VMware vCenter Server 7.0 Update 3c](https://docs.vmware.com/en/VMware-vSphere/7.0/rn/vsphere-vcenter-server-70u3a-release-notes.html)
- 在 ESXi 服务器上安装 NVIDIA 固件工具（MFT）。请参阅[操作指南：在 VMware ESXi 6.7/7.0 上安装 NVIDIA 固件工具（MFT）。](https://docs.mellanox.com/pages/viewpage.action?pageId=15049813)
- 确保虚拟机监控程序上安装了最新的 nmlx5_core 原生驱动。
  请参阅 [适用于 VMware® ESXi Server 的 NVIDIA ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29&mtag=vmware_driver) 以及[操作指南：在 VMware ESXi 6.7/7.0 及更高版本上升级 NVIDIA ConnectX 驱动。](https://docs.mellanox.com/pages/viewpage.action?pageId=15051785)
- 确保固件版本受支持。
  请参阅 [适用于 VMware® ESXi Server 的 NVIDIA ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29&mtag=vmware_driver) 以及[操作指南：在 VMware ESXi 6.5 及更高版本上更新 NVIDIA ConnectX-5/6 适配器固件](https://docs.mellanox.com/pages/viewpage.action?pageId=15051708)。

## 操作步骤
### 配置 VDS
要配置新的 VDS，请使用以下步骤。

#### 在 vCenter 中创建 VDS
要创建新的 VDS：

1. 启动 <strong>vSphere Web Client</strong>，并连接到 vCenter Server 实例。
   ![image2020-11-23_14-4-4.png](img_001.webp)

1. 在 vSphere Web Client 主界面中，从左侧列表中选择 <strong>vCenter</strong> 对象。
   将鼠标悬停在“清单列表”区域的 <strong>分布式交换机</strong> 上，然后点击 <strong>新建分布式交换机</strong>（见下图）以启动新建 VDS 向导。
   ![VDS Config 01.PNG](img_002.webp)
2. 为新的<strong>分布式交换机</strong>提供名称，并选择您希望在 vCenter 清单中存储新 VDS 的<strong>位置</strong>（数据中心对象或文件夹）。
   点击<strong>下一步</strong>。
   ![image2021-8-30_14-48-3.png](img_003.webp)
3. 选择要创建的 VDS 版本。
   点击<strong>下一步</strong>。
   ![VDS creating 04.PNG](img_004.webp)
4. 将上行链路端口数指定为<strong>2</strong>，取消勾选<strong>创建默认端口组</strong>复选框，并为该组指定名称。
   点击<strong>下一步</strong>。
   ![CreateDS04.PNG](img_005.webp)
5. 点击<strong>完成</strong>[。](#)
   ![VDS creating 06.PNG](img_006.webp)
6. 为新创建的分布式交换机设置<strong>MTU</strong>。
   在对象列表中右键单击新的分布式交换机，然后从<strong>操作</strong>菜单中选择<strong>设置 → 编辑设置...</strong>。
   ![VDS creating 02.PNG](img_007.webp)
7. 在<strong>SL_W01-DS01 分布式交换机 - 编辑设置</strong>对话框的<strong>高级</strong>选项卡中，设置：
   <strong>MTU</strong> 为 <strong>9000</strong>
   <strong>发现协议</strong> 为 <strong>链路层发现协议</strong>
   <strong>操作</strong> 为 <strong>两者</strong>。
   点击<strong>确定</strong>。
   ![Set MTU 02.PNG](img_008.webp)

#### 将主机添加到 VDS
要将 ESXi 主机添加到现有 VDS：

1. <strong>启动</strong> <strong>vSphere Web Client</strong>，并连接到 vCenter Server 实例。
2. 导航到 <strong>SL-WL01-cluster</strong> 中的<strong>主机</strong>列表，并选择<strong>ESXi 主机。</strong>
3. 选择 <strong>配置 → 网络 → 物理适配器。</strong>
4. 勾选您将要使用的网络端口。在本例中，使用的是 <strong>vmnic4</strong> 和 <strong>vmnic5</strong>。![VDS creating 07.PNG](img_009.webp)
5. 导航到<strong>分布式交换机</strong>列表。
6. 在对象列表中右键单击新的分布式交换机，然后从<strong>操作</strong>菜单中选择<strong>添加和管理主机</strong>。
7. 选择<strong>添加主机</strong>按钮，然后点击<strong>下一步</strong>。
   ![Add host to VDS 02.PNG](img_010.webp)
8. 在新主机列表中，勾选您希望添加到 <strong>VDS</strong> 的每台 <strong>ESXi 主机</strong>名称前面的复选框。
   点击<strong>下一步</strong>。
   ![VDS creating 08.PNG](img_011.webp)
9. 在接下来的<strong>管理物理适配器</strong>菜单中，点击“所有主机上的适配器”，并将 <strong>ESXi</strong> 主机中的 <strong>vmnic4</strong> 和 <strong>vmnic5（示例）</strong> 配置为 VDS 的<strong>上行链路 1</strong>和<strong>上行链路 2</strong>。
   ![VDS creating 09.PNG](img_012.webp)
10. 在接下来的<strong>管理 VMkernel 适配器</strong>和<strong>迁移虚拟机网络</strong>菜单中，点击<strong>下一步</strong>继续。
    ![VDS creating 10.PNG](img_013.webp)
11. 点击<strong>完成</strong>。
    ![VDS creating 11.png](img_014.webp)

#### 为存储流量创建分布式端口组
本节列出了创建两个<strong>分布式端口组</strong>所需的步骤，每个端口组具有一个<strong>活动</strong>和一个<strong>备用</strong>上行链路。

1. 通过右键单击<strong>分布式交换机</strong>，然后选择<strong>分布式端口组 > 新建分布式端口组</strong>，为分布式端口组添加 VMkernel 适配器。
   ![VDS creating 12.PNG](img_015.webp)
2. 在<strong>新建分布式端口组</strong>对话框中，将<strong>名称</strong>输入为 <strong><NSX-VLAN1624-DPG</strong><em><strong>></strong></em>，然后<strong>点击</strong> <strong>下一步。</strong>
   ![Create Distributed Port Group 02.PNG](img_016.webp)
3. 将 <strong>VLAN 类型</strong>设置为<strong>VLAN 中继</strong>，勾选<strong>自定义默认策略配置</strong>复选框，然后<strong>点击下一步。</strong>
   ![Create Distributed Port Group 03.PNG](img_017.webp)
4. 在<strong>安全</strong>对话框中，<strong>点击下一步。</strong>
   ![PGconfig04.PNG](img_018.webp)
5. 在<strong>流量调整</strong>对话框中，<strong>点击下一步</strong>。![PGconfig05.PNG](img_019.webp)
6. <strong>网卡成组</strong>
   在<strong>成组和故障切换</strong>对话框中，将 <strong>上行链路 1</strong> 设置为<strong>活动</strong>上行链路，将 <strong>上行链路 2</strong> 设置为<strong>备用</strong>上行链路。点击<strong>下一步。</strong>
   ![PGconfig06.PNG](img_020.webp)
7. 在<strong>监控</strong>对话框中，将 <strong>NetFlow</strong> 设置为<strong>已禁用</strong>，然后<strong>点击下一步。</strong>
   ![PGconfig07.PNG](img_021.webp)
8. 在<strong>其他</strong>对话框中，将<strong>阻止所有端口</strong>设置为<strong>否</strong>，然后<strong>点击下一步。</strong>
   ![PGconfig08.PNG](img_022.webp)
9. 在<strong>即将完成</strong>对话框中，检查所有更改，然后<strong>点击完成</strong>。![Create Distributed Port Group 04.PNG](img_023.webp)

#### 为 vSAN 端口组添加 VMkernel 网络
要为分布式端口组添加 VMkernel 适配器，请按照以下步骤操作。

1. 右键单击<strong>分布式端口组</strong>，然后选择<strong>添加 VMkernel 适配器。</strong>
   ![addVMkernel01.PNG](img_024.webp)
2. 点击 <strong>已连接的主机...</strong>
   ![Adding a VMkernel Network for vSAN PG 02.PNG](img_025.webp)
3. 选择主机，然后点击<strong>确定。</strong>
   ![Adding a VMkernel Network for vSAN PG 03.PNG](img_026.webp)
4. 在“选择主机”对话框中点击<strong>下一步</strong>。![Adding a VMkernel Network for vSAN PG 04.PNG](img_027.webp)
5. 在<strong>可用服务</strong>中选择 <strong>vSAN（示例）</strong>，然后<strong>点击</strong> <strong>下一步。</strong>
   ![Adding a VMkernel Network for vSAN PG 05.PNG](img_028.webp)
6. 输入<strong>网络设置</strong>和<strong>网关</strong>详细信息，然后<strong>点击下一步。</strong>
   ![addVMkernel06.PNG](img_029.webp)
7. 点击<strong>完成。</strong>
   ![addVMkernel07.PNG](img_030.webp)

<strong>完成！</strong>

## 作者
