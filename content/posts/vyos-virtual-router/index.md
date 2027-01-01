---
title: "VyOS 虚拟路由器"
date: 2020-04-30T14:34:04Z
lastmod: 2020-04-30T14:34:04Z
categories:
  - "network"
tags: ["VyOS", "路由", "网络", "vSphere"]
---

为 vSphere 实验环境配置和安装 VyOS 虚拟路由器

为了成功构建和测试 VMware vSphere 的各项功能/特性，我们需要准备好以下网络。这将使您能够测试像 vMotion、High Availability（高可用性）以及 VSAN 等功能。

管理网络（Management Network）
vMotion 网络
VSAN 网络
用于南北向通信的上行链路网络（Uplink Network）

由于我们没有可连接的物理路由器，因此我们将使用 VyOS 开源路由器。该路由器将充当我们 vSphere 环境的 TOR（柜顶交换机）。在这篇博客中，我们将逐步讨论 VMware 实验环境下的 VyOS 开源路由器配置。此路由器将用于我的所有 VMware 实验。首先，我有一台具有以下配置的单台物理 ESXi 主机……

2x Intel Xeon E5-2630 v4
内核：2x 10x 2.20 GHz（双路 10 核）
256 GB 内存
2x 1 TB SATA 7.2k RPM（硬件 RAID 0）
操作系统：VMware ESXi 6.7

让我们开始配置，

默认情况下，ESXi 会带有一个包含虚拟机和管理网络端口组的标准 vSwitch0。此处无需进行任何更改。
再创建一个名为“VyOS”且**无**上行链路的标准交换机。

![图片](img_001.webp)

按如下方式编辑交换机属性……

![图片](img_002.webp)

混杂模式（Promiscuous Mode）– 接受（Accept）
MAC 地址更改（MAC change）– 接受（Accept）
伪传输（Forged Transmits）– 接受（Accept）
MTU 可以保持 1500，也可以根据您的需求进行更改。

有关交换机属性的更多信息，请查阅 VMware 文档。

下一步是在新创建的标准交换机上创建虚拟机端口组。端口组的数量将取决于您在嵌套实验环境中所需的网络数量。我想搭建这个实验环境来运行 vCloud Foundation，因此我在 VyOS 路由器上创建了以下端口组。

![图片](img_003.webp)

在物理 ESXi 中显示如下。

![图片](img_004.webp)

还有一个名为“Trunk”的额外网络，其 VLAN ID 为 4095。这将作为我所有嵌套 ESXi 主机的 Trunk 端口。VLAN ID 4095 代表所有经过 Trunk 的 VLAN。这将允许所有出入嵌套 ESXi 的 VLAN 流量通行。

到这一阶段，我们就可以安装和配置 VyOS 路由器了。
从 https://downloads.VyOS.io/ 或其他受信任的来源下载 VyOS 路由器 ISO 镜像。

安装 VyOS 非常简单，就像在 ESXi 上创建任何其他虚拟机一样。
创建虚拟机 - 名称 - 操作系统类型 - 存储类型 - 挂载 ISO 镜像。

对于网络，我们需要根据嵌套实验环境中所需的网络数量添加多个网络接口。添加多个接口后的效果如下所示。我们在此无需为 Trunk 端口组添加接口，因为它将被我们的 ESXi 服务器使用。

![图片](img_005.webp)

开启虚拟机电源并打开控制台进行进一步配置。
使用默认用户名“VyOS”和默认密码“VyOS”登录。

![图片](img_006.webp)

将镜像安装到本地磁盘，以便在重启后不会丢失配置。

![图片](img_007.webp)

输入 Yes

![图片](img_008.webp)

输入 Auto 并继续

![图片](img_009.webp)

将映像安装到 SDA 上。

![图片](img_010.webp)

输入 Yes 并按 Enter 选择默认大小选项以开始安装。

![图片](img_011.webp)

为路由器命名，并在 Copy 选项处按 Enter。

![图片](img_012.webp)

输入此路由器的新密码并选择默认启动分区。

![图片](img_013.webp)

安装完成。关闭虚拟机电源。

从虚拟机中卸载 VyOS ISO 并重新开机。使用新凭据登录，即可开始配置路由器。

检查路由器上的接口：“show interfaces”

![图片](img_014.webp)

这与您在创建虚拟机时添加的网络接口数量一致。
我们需要配置这些接口。

注意：一旦配置完成，VyOS 就会立即开始在所有连接的接口之间进行路由。无需任何额外的配置。

使用 ‘config’ 命令进入配置模式并设置接口。

set interfaces ethernet eth0 address 172.16.31.253/24
set interfaces ethernet eth1 address 172.16.32.253/24
set interfaces ethernet eth2 address 172.16.33.253/24
set interfaces ethernet eth3 address 172.16.34.253/24
set interfaces ethernet eth4 address 172.27.11.253/24
set interfaces ethernet eth5 address 172.27.12.253/24
set interfaces ethernet eth6 address 172.27.13.253/24

设置接口的描述和 MTU。

set interfaces ethernet eth0 description VLAN-1631
set interfaces ethernet eth1 description VLAN-1632
set interfaces ethernet eth2 description VLAN-1633
set interfaces ethernet eth3 description VLAN-1634
set interfaces ethernet eth4 description VLAN-2711
set interfaces ethernet eth5 description VLAN-2712
set interfaces ethernet eth6 description VLAN-2713

set interfaces ethernet eth0 mtu 9000
set interfaces ethernet eth1 mtu 9000
set interfaces ethernet eth2 mtu 9000
set interfaces ethernet eth3 mtu 9000
set interfaces ethernet eth4 mtu 9000
set interfaces ethernet eth5 mtu 9000
set interfaces ethernet eth6 mtu 9000

请确保提交（commit）并保存（save）配置。

![图片](img_015.webp)

配置完成后检查接口。

![图片](img_016.webp)

我们在这里配置了 7 个网络，.253 将作为我们嵌套环境中各个子网的网关。至此，路由器的基本配置已完成。该路由器将充当我们 vSphere 环境的 TOR（机架顶层交换机/路由器）。

这些网络访问互联网所需的额外配置…

为 VyOS 再添加一个网络接口（eth7），该接口将连接到 ‘vSwitch0’ 上的 ‘VM Network’，而“不是”连接到我们创建的附加交换机上。我将为 eth7 分配 “151.100.100.100/29” 网络，因为我的物理 ESXi 配置了该网络并且具备互联网连接。并将 “151.100.100.233” 设置为网关，因为它是我的 ISP 以及物理 ESXi 的网关。

在 VyOS 上的配置步骤…

configure
set interfaces ethernet eth7 address 151.100.100.100/29
set interfaces ethernet eth7 description Internet
commit
save
set protocols static route 0.0.0.0/0 next-hop 151.100.100.233 distance 1
commit
save
set nat source rule 101 outbound-interface eth7
set nat source rule 101 source address ‘172.16.31.0/24’
set nat source rule 101 translation address masquerade
commit
save

这将为连接到 172.16.31.0 网络的所有虚拟机启用互联网访问。

我将在接下来的文章中发布更多配置命令。希望这对您有所帮助。如果您在配置过程中遇到任何困难，欢迎发表评论。

<strong>您是否正在寻找用于演练 VMware 产品的实验环境？[如果是，请点击此处了解更多关于我们实验室即服务（Lab-as-a-Service，LaaS）的信息。](https://virtualrove.com/2021/08/09/lab-as-a-service-laas/)</strong>

订阅以获取我的最新博客文章……
