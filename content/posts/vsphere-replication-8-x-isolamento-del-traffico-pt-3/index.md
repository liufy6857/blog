---
title: "vSphere Replication 8.x：流量隔离（第 3 部分）"
date: 2019-09-10T09:00:56+02:00
lastmod: 2023-04-12T10:56:35+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "网络", "流量"]
series: ["vSphere Replication 8.x 运维"]
series_order: 3
---

![vmware-vsphere-replication-traffic-isolation-01](img_001.webp)

在 vSphere Replication 中，可能需要进行流量隔离设计，以将复制数据流与管理网络（默认使用）<strong>分离</strong>，从而避免网络性能问题。

如果不隔离流量，在复制过程中，该 appliance 会使用管理网络，<strong>限制其他应用的可用带宽</strong>并影响其整体性能。为了优化流量，可以将 vSphere Replication 配置为拆分<strong>从源主机到 appliance</strong>以及<strong>从 appliance 到目标主机</strong>的流量。

## 博客系列

[vSphere Replication 8.x 安装 - 第 1 部分](https://nolabnoparty.com/vsphere-replication-8-x-installazione-pt-1/)
[vSphere Replication 8.x 故障切换流程 - 第 2 部分](https://nolabnoparty.com/vsphere-replication-8-x-procedura-di-failover-pt-2/)
vSphere Replication 8.x 流量隔离 - 第 3 部分
[vSphere Replication 8.x 配置 seeding - 第 4 部分](https://nolabnoparty.com/vsphere-replication-8-x-configurare-il-seeding-pt-4/)

## 流量隔离拓扑

要将 VM 从生产环境复制到 DR 站点，可以使用多种拓扑：

- 单个 vCenter Server
- 多个 vCenter Server

在预算有限的情况下，采用单个 [vCenter Server](https://nolabnoparty.com/vcenter-server-6-7-converge-tool-convergere-una-psc-esterna-nella-vcsa/) 的方案可能是一个不错的折中。

除了典型的 DR 站点场景之外，vSphere Replication 还可用于执行<strong>VM 迁移</strong>，将一个数据中心迁移到另一个数据中心。

![vmware-vsphere-replication-traffic-isolation-02](img_002.webp)

## 配置源主机

配置的第一步是在源主机网络中创建一个<strong>专用端口组</strong>。示例中的网络配置使用了 [distributed switch](https://www.vmware.com/at/products/vsphere/distributed-switch.html)。如果使用的是 vStandard Switch（vSS），<strong>概念保持不变</strong>，同样需要创建一个新的端口组。

#### 创建新端口组

右键单击所使用的 Distributed Switch，选择 <strong>Add new Port Group</strong>。完成 <strong>New Port Group</strong> 配置后，新的端口组就会显示在 Distributed Switch 中。

![vmware-vsphere-replication-traffic-isolation-03](img_003.webp)

#### 创建新 VMKernel

为了分离复制流量，需要在源主机上创建一个新的 VMKernel adapter。在集群中选择第一台源主机，进入 <strong>Configure</strong> 部分。在 <strong>Networking</strong> 下选择 <strong>VMkernel adapters</strong> 选项，然后单击 <strong>Add Networking</strong>。

![vmware-vsphere-replication-traffic-isolation-04](img_004.webp)

选择 <strong>VMkernel Network Adapter</strong> 选项，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-05](img_005.webp)

由于使用的是 Distributed Switch，选择 <strong>Select an existing network</strong> 选项，并通过 <strong>Browse</strong> 按钮选择之前创建的端口组。单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-06](img_006.webp)

选择 <strong>vSphere Replication</strong> 作为要在主机上启用的服务，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-07](img_007.webp)

在 <strong>IPv4 Settings</strong> 中，选择 <strong>Use static IPv4 settings</strong> 选项，为 VMkernel 分配 IP 地址。指定 <strong>Port address</strong> 和 <strong>Subnet mask</strong>（示例中为 192.168.100.10/24）。单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-08](img_008.webp)

单击 <strong>Finish</strong> 创建新的 VMkernel adapter。

![vmware-vsphere-replication-traffic-isolation-09](img_009.webp)

新的 VMkernel adapter 已成功创建。

![vmware-vsphere-replication-traffic-isolation-10](img_010.webp)

现在，按照相同的步骤，在属于集群的<strong>第二台源主机</strong>上创建新的 VMkernel。示例中该 VMkernel 配置的地址为 192.168.100.20/24。

![vmware-vsphere-replication-traffic-isolation-11](img_011.webp)

继续为集群成员中的<strong>第三台源主机</strong>创建新的 VMkernel adapter。在这种情况下，VMkernel 配置的地址为 192.168.100.30/24。

![vmware-vsphere-replication-traffic-isolation-12](img_012.webp)

集群中的所有成员都已配置了符合要求参数的新 VMkernel adapter。

## 配置目标主机

目标主机上同样需要创建新的 VMkernel adapter，以将流量与管理网络分离。进入 <strong>Networking</strong> 区域并选择 <strong>VMkernel</strong> 部分。单击 <strong>Add networking</strong> 创建新的 VMkernel。在配置向导中选择 <strong>VMkernel Network Adapter</strong> 选项，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-13](img_013.webp)

由于示例中的目标主机使用的是 Standard Switch，选择 <strong>Select an existing standard switch</strong>，并通过 <strong>Browse</strong> 按钮选择要使用的 switch。单击 <strong>Next</strong>。

![vmware-vsphere-replication-traffic-isolation-14](img_014.webp)

指定 <strong>Network label</strong> 和所使用的 <strong>VLAN ID</strong>。启用 <strong>vSphere Replication NFC</strong> 服务，然后单击 <strong>Next</strong>。Network File Copy（NFC）服务用于<strong>接收复制数据</strong>，数据来自源主机。

![vmware-vsphere-replication-traffic-isolation-15](img_015.webp)

为 VMkernel 指定 <strong>IPv4 address</strong> 和 <strong>Subnet mask</strong>，然后单击 <strong>Next</strong>。该 VMkernel 配置的地址为 192.168.101.50/24。

![vmware-vsphere-replication-traffic-isolation-16](img_016.webp)

单击 <strong>Finish</strong> 创建新的 VMkernel adapter。

![vmware-vsphere-replication-traffic-isolation-17](img_017.webp)

目标主机上的 VMkernel 已成功创建。

![vmware-vsphere-replication-traffic-isolation-18](img_018.webp)

## 配置 vSphere Replication 的 NIC

VMKernel adapter 创建完成后，需要适当地配置 appliance 的网络。为了将流量与管理网络分离，需要为 VM 配置<strong>两个额外的 NIC</strong>。右键单击 vSphere Replication appliance，选择 <strong>Edit settings</strong>。

![vmware-vsphere-replication-traffic-isolation-19](img_019.webp)

单击 <strong>Yes</strong> 继续。

![vmware-vsphere-replication-traffic-isolation-20](img_020.webp)

单击 <strong>Add New Device</strong>，选择 <strong>Network Adapter</strong>。

![vmware-vsphere-replication-traffic-isolation-21](img_021.webp)

将一个 <strong>New Network</strong> adapter 分配给为传输<strong>从源主机到 appliance</strong>数据而创建的网络。

![vmware-vsphere-replication-traffic-isolation-22](img_022.webp)

启用 <strong>Connect</strong> 选项，将新 NIC 连接到 appliance。

![vmware-vsphere-replication-traffic-isolation-23](img_023.webp)

添加第二个 Network Adapter，它应连接到用于传输<strong>从 appliance 到目标主机</strong>数据的网络。确认两个 NIC 均已启用 <strong>Connected</strong> 选项，然后单击 <strong>OK</strong>。

![vmware-vsphere-replication-traffic-isolation-24](img_024.webp)

## 配置 vSphere Replication 网络

为了将<strong>流量重定向</strong>到源主机和目标主机，需要为 appliance <strong>分配正确的网络</strong>；如果源网络或目标网络的路由配置不正确，可能还需要添加<strong>静态路由</strong>。

右键单击 appliance，选择 <strong>Power > Power On</strong>。

![vmware-vsphere-replication-traffic-isolation-25](img_025.webp)

单击 <strong>Yes</strong> 继续。

![vmware-vsphere-replication-traffic-isolation-26](img_026.webp)

在常用浏览器中，输入 https://IP_appliance:5480 访问 appliance 的 UI。输入 <strong>Username</strong> 和 <strong>Password</strong>，然后单击 <strong>Login</strong>。

![vmware-vsphere-replication-traffic-isolation-27](img_027.webp)

进入 <strong>Network > Adapters</strong> 区域，为添加的两个 NIC 指定网络参数：

- <strong>eth1</strong>：入站流量（从源主机到 appliance）
- <strong>eth2</strong>：出站流量（从 appliance 到目标主机）

完成后单击 <strong>Save Settings</strong>。

![vmware-vsphere-replication-traffic-isolation-28](img_028.webp)

进入 <strong>VR > Configuration</strong> 区域，在 <strong>IP address for Incoming Storage Traffic</strong> 字段中填入分配给 <strong>eth1</strong> 网卡的 IP 地址。这告诉系统入站流量（来自源主机）将<strong>到达 eth1</strong>。单击 <strong>Apply Network Settings</strong> 保存配置。

![vmware-vsphere-replication-traffic-isolation-29](img_029.webp)

配置已成功应用。

![vmware-vsphere-replication-traffic-isolation-30](img_030.webp)

#### 添加静态路由

如果 appliance 无法<strong>访问源网络或目标网络</strong>（取决于 appliance 的部署位置），则需要添加<strong>静态路由</strong>。要向 vSphere Replication 添加静态路由，必须在 appliance 中启用 <strong>SSH 服务</strong>。默认情况下 SSH 服务处于禁用状态，必须在 <strong>vRA 中启用</strong>。

通过 vSphere Client 访问 vSphere Replication 控制台，并以 <em>root</em> 身份登录。

![vmware-vsphere-replication-traffic-isolation-31](img_031.webp)

在控制台中执行以下命令，以在 appliance 中启用 SSH 服务：

# /usr/bin/enable-sshd.sh

![vmware-vsphere-replication-traffic-isolation-32](img_032.webp)

在下面的文件中添加<strong>路由详情</strong>，使其在重启后仍然保留。

# vi /etc/systemd/network/10-eth2.network

![vmware-vsphere-replication-traffic-isolation-33](img_033.webp)

<strong>在文件末尾添加一个新段落</strong>，并加入以下<strong>路由详情</strong>。

```
[Route]
Gateway=192.168.210.1
Destination=192.168.210.0/24
```

![vmware-vsphere-replication-traffic-isolation-34](img_034.webp)

重启网络服务以使更改生效。
# systemctl restart systemd-networkd

![vmware-vsphere-replication-traffic-isolation-35](img_035.webp)

使用以下命令验证配置是否已正确应用到<strong>路由表</strong>：
# netstat -r

![vmware-vsphere-replication-traffic-isolation-36](img_036.webp)

静态路由已成功添加。

## 验证 appliance 网络

要验证源主机和目标主机能否访问 appliance，我们可以使用 <strong>vmkping 命令</strong>。

通过 SSH 连接到源主机，执行以下命令，验证源主机是否能够访问 vSphere Replication appliance：

> vmkping -I <VMkernel_assigned_to_replication> <IP_Address_vSphere_Replication_appliance>

# vmkping -I vmk5 192.168.100.77

![vmware-vsphere-replication-traffic-isolation-37](img_037.webp)

现在执行以下命令，验证<strong>目标主机是否能够访问 appliance</strong>：

# vmkping -I vmk2 192.168.101.77

![vmware-vsphere-replication-traffic-isolation-38](img_038.webp)

如果在 appliance 中添加了静态路由，请使用 <strong>ping 命令</strong>测试<strong>与目标主机的连通性</strong>：

# ping 192.168.101.50

![vmware-vsphere-replication-traffic-isolation-39](img_039.webp)

源主机、目标主机以及 appliance 的网络现已正确配置。

#### 在 Distributed Switch 中配置 NIOC

为了<strong>限制/提供</strong>分配给复制的带宽，可以使用 Distributed Switch 中提供的 NIOC 功能，并配置适当的 <strong>Shares Value</strong>。

![vmware-vsphere-replication-traffic-isolation-40](img_040.webp)

## 使用隔离流量执行复制任务

流量隔离配置完成后，执行一次复制任务，验证一切是否按预期运行。成功的结果表明复制工作正常，数据通过<strong>专用网络</strong>传输，而不会对生产网络产生负面影响。

![vmware-vsphere-replication-traffic-isolation-41](img_041.webp)

如果复制过程影响生产网络的性能，流量隔离应该是正确的应对方式。在[第 4 部分](https://nolabnoparty.com/vsphere-replication-8-x-configurare-il-seeding-pt-4/)中，将介绍 seeding 流程，它有助于减少需要通过网络传输的数据量以及操作所需的时间。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-isolamento-del-traffico-pt-3%2F&text=vSphere%20Replication%208.x:%20isolamento%20del%20traffico%20-%20pt.3&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-isolamento-del-traffico-pt-3%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-isolamento-del-traffico-pt-3%2F&title=vSphere%20Replication%208.x:%20isolamento%20del%20traffico%20-%20pt.3&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-isolamento-del-traffico-pt-3%2F&schema=Array&description=vSphere%20Replication%208.x:%20isolamento%20del%20traffico%20-%20pt.3)[WhatsApp](https://wa.me/?text=vSphere%20Replication%208.x:%20isolamento%20del%20traffico%20-%20pt.3%20https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-isolamento-del-traffico-pt-3%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
