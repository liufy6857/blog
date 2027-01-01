---
title: "OpenStack - Neutron"
date: 2021-04-29T18:38:00+08:00
lastmod: 2021-07-01T22:55:00+08:00
categories:
  - "network"
tags: ["OpenStack", "Neutron", "网络虚拟化", "SDN"]
series: ["OpenStack 核心组件"]
series_order: 3
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/14719271.html"
---
## Neutron 在 OpenStack 中的位置

![图片](img_001.webp)

可以为虚拟机或者 OpenStack 组件提供网络服务，（由 Nova-network 独立出来的）随着需承载业务的能力的增长作为 Nova 子组件无法满足。

过程：neutron-server 接收网络请求，会将其记录到 DB 中，调用不同的 Agent，Agent 通过不同的驱动实现网络服务。

## Neutron 架构

![图片](img_002.webp)

![图片](img_003.webp)

| 网络结构 | 功能 |
| --- | --- |
| Management Network | 提供 OpenStack 组件间的内部通信，该网络内的 IP 地址只有数据中心内部可达。 |
| Data Network | 提供云内部 VM 间的数据通信，该网络内的 IP 地址取决于使用的网络插件程序。 |
| External Network | 提供 VM 与 Internet 的通信，Internet 上的任何人都可以访问该网络内的 IP 地址。 |
| API Network | 为租户提供包括 Networking API 在内的所有 OpenStack API，可被 Internet 上任何人访问。<br>与 External Network 基本一致，甚至可以创建一个 external network 子网作为该网络。 |

## Neutron 组件

![图片](img_004.webp)

| <strong>模块</strong> | <strong>功能</strong> | <strong>一般部署位置</strong> |
| --- | --- | --- |
| Neutron-server & plugin | 接收 REST 请求，向 keystone 鉴权，与数据库交互，提供 API 功能 | 控制节点 |
| Neutron database | Neutron 数据库，管理数据 | 控制节点 |
| L2 agent（ovs-agent） | 连接网络端口，处理数据包 | 计算节点 |
| Dhcp-agent | 提供 DHCP 服务 | 网络节点 |
| L3-agent | 为客户机访问外部网络提供 3 层转发服务 | 网络节点 |
| RPC（Message Queue） | 消息队列，用于 Plugin 与 agent 之间的通信 | 所有节点 |

- Neutron 本身是一套开放的 SDN 框架和接口，实现允许第三方的 SDN 接入 OpenStack。
- Neutron 同时他有一套默认的 SDN 实现（ML2 等）。

### Neutron Server 机制

![图片](img_005.webp)

- Neutron Server 包含两个部分：Neutron-common、Plugin。
- API —— Core
  - 插件功能的最小集合，即每个插件都必须有的功能，也就是对网络、子网、端口的 CRUD 操作。
- API —— API Extensions
  - 针对具体插件实现，租户可以利用这些插件的独特功能，如 ACL、QoS。
- Plugin
  - 存储当前逻辑网络的配置信息，判断和存储逻辑网络和物理网络的对应关系（比如为一个逻辑网络选择一个 vlan），并与一种或多种交换机通信来实现这种对应关系（一般通过宿主机上的插件代理来实现这种操作，或者远程登录到交换机上来配置）。

### Neutron Server - ML2/L2

![图片](img_006.webp)

- ML2 插件：通过 TypeManager 和 MechanismManager 实现二层的互通
- ML2：Module Layer 2
- 好处：
  - 抽象出 Plugin 中共性代码（例如：DB），减少厂家新增和维护 Plugin 的工作量，仅需实现 driver 即可。
  - 解决原结构中只支持一个 Plugin 的问题，同时支持多个 driver。
  - 通过 l2 population 减少 overlay 网络广播流量。
  - 实现异构部署：每个 hypervisor node 可使用不同的 driver

## Neutron L2 资源对象

### 网络虚拟化实现原理

![图片](img_007.webp)

- 在 Linux-br 上配置 iptable 规则，实现安全组。
- 在 OVS 网桥上配置流表规则，为不同端口配置不同的 Vlan Tag，实现 VLAN 隔离。
- 为网卡命名，Neutron 将虚拟网络的流量到处网卡。

### Neutron 服务与管理对象

![图片](img_008.webp)

- Neutron 是一种虚拟网络服务，为 OpenStack 计算提供网络连通和寻址服务。
- Neutron 管理对网络进行了抽象，有如下管理对象：
  - Network
  - Subnet
  - Port
  - Router
  - Floating IP

### Neutron 对象 - Network

- 基本资源对象：
- Network：
  - 一个隔离的虚拟二层广播域，所有报文从虚拟机发出会被添加一个 VLAN Tag，进入虚拟机会剥掉 Vlan Tag
  - 可以看作一个 Virtual Switch 或 Logical Switch
- 重要属性：
  - tenant_id：标识一个租户，不同的租户间网络隔离，不允许相互访问
- router:external：可以从外部访问该网络
  - provider:physical_network：虚拟网络上的流量将映射到物理网络，名称在安装部署时指定
  - provider:network_type：表示物理网络支持 VLAN 隔离的
  - provider:segmentation_id：表示 VLAN ID

### Neutron 对象 - Subnet

- 基本资源对象：
- Subnet:
  - 包含 IP 地址段（CIDR）
  - 必须与 Network 关联
  - VM 从 CIDR 取得 IP，也可指定 allocation_pool 作为 IP 地址资源池
  - 可选属性：DNS，网关 IP，静态路由等

### Neutron 对象 - Port

- 基本资源对象：
- Port:
  - 逻辑网络交换机上的虚拟交换端口
  - VM 通过逻辑端口到附着到 network 上
  - 定义了指派到该网络上虚拟机端口的 IP 地址和 Mac 地址等
  - 通过 vnic_type 区分网卡类型：normal（ovs）、direct（sr-iov)

### Neutron 对象 - Security Group

![图片](img_009.webp)

- 扩展资源对象：
- Security Group:
  - 关联到 Port 对象
  - 将多个虚拟机端口组成一个集合，流量符合自定义规则的允许通过

> - Security group 安全组
>   - Security Group 主要是通过 Iptables 实现，能够对进出的流量按照协议、端口进行限制，能防止不知名协议，端口流量的攻击；
>   - 安全组由 L2 agent 实现，如 neutron-openvswitch-agent 会将安全组规则转换成 IPTables 规则，一般发生在计算节点；
>   - 在 Compute 节点上引入了 qbr*这样的 Linux 传统 bridge（iptables 规则目前无法加载到直接挂在到 ovs 的 tap 设备上）

### Neutron 模块 - 安全组

![图片](img_010.webp)

### Neutron 模块 - OVS-agent

- Neutron-openvswitch-agent
  - 网桥管理：br-int、brcps、br-tun 等
  - 端口管理：监控网桥上端口，为端口打 tag，下发流表等
  - 刷新安全组
  - QoS 设置
- 主线程，主要处理 rpc_loop（1 个）；处理打 tag，加流表等 ovs-agent 主要操作
  - 上报心跳线程（1 个）
  - rpc 消息处理线程（多个）：主要处理 fdb 消息
  - 监听子进程输出线程（2 个）：判断是否有新增或删除端口

### Neutron 模块 - DHCP-agent

![图片](img_011.webp)

- 每一个 Network 对象对应一个 DHCP 服务（即一个命名空间）
- Neutron 在 Network 上创建 DHCP 端口
- 在命名空间内，使用 Dnsmasq 监听 DHCP 端口
- Neutron 配置 Dnsmasq 配置文件，将 mac、IP、路由、网关等信息保存

![图片](img_012.webp)

- Neutron-dhcp-agent
  - 用于创建和管理虚拟 DHCP Server，每个虚拟网络都会有一个 DHCP Server，这个 DHCP Server 为这个虚拟网络里面的虚拟机提供 IP。
  - 现在 FS 版本分集中式 DHCP 和分布式 DHCP 两种。
- Neutron-server 负责处理外部的 REST API 请求，将数据刷新到 DB 中。
- 当操作 network、subnet、port 等对象时，neutron-server 会发生 rpc 消息给 dhcp-agent，通知其做进一步处理。
- dhcp-agent 接收到 rpc 消息后，调用 driver 进行实施，包括创建 dhcp port、命名空间、tap 设备、路由信息，并启动 dnsmasq 进程提供 ip 地址分配服务。

> 分布式 DHCP 实现背景：
>
> - 级联层与被级联层的逻辑与物理分离。
> - 网络节点命名空间过多（性能问题）

> 集中式 DHCP 与分布式 DHCP 比较：
>
> - 集中式 DHCP 中 network 下的 mac,ip 信息在几个集中式的 dhcp-agent 下全量存有； 
>    分布式条件下 dhcp-agent 仅存有 network 下在当前 host 的 mac,ip 对应关系。
> - 集中式 DHCP 的 neutron port 与 tap 口一一对应； 
>    分布式条件下则为一对多。

### Neutron 模块 - Metadata

![图片](img_013.webp)

- Metadata：用于获取客户自己定义、我们又无法直接传送给虚拟机的数据，目前定义在 DHCP 上，每个网络有一个 metadata，数据只走二层，一个网络有一个 metadata_proxy，一个主机有一个 metadata_agent，meta_proxy 由 dhcp_agent 拉起

![图片](img_014.webp)

- 为租户虚拟机获取自己定义数据提供网络通道。
- 提供两种方式：DHCP 和 Router。

## Neutron L2 组网及二层特性

### Neutron 二层组网

![图片](img_015.webp)

### Neutron 模块 - EVS

![图片](img_016.webp)

- 用户态 EVS
- NFV 场景下的高速虚拟软交换
- 借助 DPDK 高速数据通道技术
- 使用多线程转发、vhost-user 和大页技术，通过减少内核切换和报文拷贝，提高软件交换能力

<strong>Neutron VLAN 网络隔离</strong>

![图片](img_017.webp)

- 物理网络使用 Vlan 隔离
- Neutron 通过配置 vSwitch，将一个虚拟网络映射到一个 Vlan 网络
- 虚拟机的报文，经过 vSwitch，添加上 Vlan Tag，发送到物理网络或 vSwitch 内部交换，到达虚拟网络隔离的效果

<strong>端口 QoS</strong>

![图片](img_018.webp)

- 网络 QoS 特性提供虚拟网卡和系统接口的流量整形和带宽优先级控制
- 保证网络平面和用户的虚拟机网络通信质量的场景

### Neutron 模块 - ServiceChain

![图片](img_019.webp)

- 当网络流量按照业务逻辑所要求的既定的顺序，经过既定的业务点，这就是服务链（Service Chain）。ServiceChain 技术是一种引导网络流量次序通过多个业务处理节点的转发技术。
- evs-agent 的处理逻辑：
  - 读取配置文件获取本接口上的 ebr-int 网桥，监控并判断 add delete update 的端口，并对 add delete update 的端口进行处理
- sc-agent 的处理逻辑：
  - 接收 portflow 信息，根据 portflow 中的端口信息判断出该端口在哪个 evs 类型的网桥上，并对网桥进行监控，如果端口存在则对其下发流表，并将下发的结果 rpc 通知给 server

### Neutron 模块 - SRIOV

![图片](img_020.webp)

- SR-IOV 直通网络是和 OVS 网络独立的通信模型，借助直通网卡虚拟出的 PCI 设备直接挂载到虚拟机，虚拟机利用这种通信方式可以达到硬件网卡的性能，所以叫硬直通，相对应的也有软直通技术，如 netmap。

### Neutron 部署模型

- Neutron 部署模型
  - Controller
    - neutron-server
  - DHCP
    - neutron-dhcp-agent
    - neutron-metadata-agent
  - Compute
    - neutron-openvswitch-agent
    - neutron-servicechain-agent
    - neutron-evs-agent
    - neutron-sriov-nic-agent
    - neutron-netmap-nic-agent
  - Router
    - neutron-l3-agent
    - neutron-metering-agent
- CPS 在 FS 版本中承担服务安装部署的任务。

## Neutron L2 典型操作

### 1. 创建网络

租户创建一个 network

```bash
neutron  net-create <net-name> --provider:network_type=vlan --provider:physical_network=physnet1 
```

### 2. 创建子网

租户通过指定网络关联一个子网，可以关联多个子网

```bash
neutron subnet-create < net-name > 100.100.100.0/24(CIDR)
```

### 3. 创建虚拟机并附着网络

租户启动虚拟机并且指定一个 vNIC 连接到网络。该步骤有两种方式
（1）租户创建 port，租户在创建虚拟机时指定 network 和 port

```bash
nova boot --image <image_id> --flavor 1 --nic net-id=<net_id> <VM_name>
```

（2）租户在创建虚拟机是仅指定 network, Nova 动态创建 port

```bash
nova boot --image <image_id> --flavor 1 --nic port-id=<port_id> <VM_name>
```

### 4. 删除虚拟机

租户删除虚拟机，Nova 连接到 Neutron 并删除端口，被分配的 IP 地址回收到有效 IP 地址池。

```bash
nova delete <vm-id>
```

### 5. 删除端口

如果是租户创建了 port，则需要删除该网络上的所有端口。虚拟机删除后，对应的端口也已经删除。

```bash
neutron port-delete <port_id>
```

### 6. 删除网络

租户删除网络，Neutron 同时会自动删除关联在该网络上的子网。

```bash
neutron net-delete <net_id>
```

## Neutron L3 基础概念

- Neutron L3 作用：
  - L3 即 vRouter
  - DC 内部 VM 通信：东西向流量，连接租户同一 network 或不同 network 之间的子网。
  - VM 与外部通信：南北向流量，连接内外网（Float IP/SNAT）。
- vRouter 分为两种模式：集中式、分布式
  - 集中式：指的是 vRouter 实例化在 network 节点，compute 节点不实例化 vRouter，当两个不同子网的 VM 通信的时候，流量需要在 network 节点上的 vRouter 做一次三层转发。
  - 分布式：指的是 vRouter 实例化在所有 compute 节点，三层转发的功能在本节点的 vRouter 实例中完成，从而只需要走一次隧道。

## Neutron L3 - 集中式路由

### 集中式路由——概念

![图片](img_021.webp)

- 集中式路由只和网络节点有关系，Router 所在节点即为网络节点，只有网络节点上部署 L3-agent，实现 3 层通信的功能。
- 所有 3 层流量必须经过网络节点。

### 集中式路由——流量走向（东西向）

![图片](img_022.webp)

### 集中式路由——流量走向（南北向）

![图片](img_023.webp)

## Neutron L3 - 分布式路由

### 分布式路由——概念

![图片](img_024.webp)

- 出现背景
  - 网络节点的可靠性，一旦网络节点挂了，那么三层功能就无法使用了。
  - 网络节点的性能瓶颈，所有的三层流量都经过网络节点，性能问题。
- 设计模型
  - vRouter 和计算节点（L3-agent）有绑定关系，一旦 vRouter 下有虚拟机创建在计算节点，则添加 vRouter 和该计算节点的绑定关系，使该虚拟机能够进行三层通信。

### 分布式路由——流量走向（同节点东西向）

![图片](img_025.webp)

### 分布式路由——流量走向（跨节点东西向）

![图片](img_026.webp)

### 分布式路由——流量走向（南北向）

![图片](img_027.webp)

## Neutron L3 - 浮动 IP

### 浮动 IP——概念

- NAT 原理（SNAT/DNAT）
  - 将私有地址和公网地址进行一个转换，可以解决 IP 地址不足的问题，还能避免来自外网的攻击，隐藏和保护内部的虚拟机。
- 浮动 IP 原理
  - 利用 NAT 原理给虚拟机配置一个外网 IP，虚拟机访问外网时将源地址转换成该外网 IP，外网访问该外网 IP 时转换成虚拟机 IP，实现通信。

> 访问外网：
> 1.绑定弹性 IP
> 2.启动 SNAT，路由器开启 SNAT

### 浮动 IP——公有云场景

为何公有云使用 NGFW 完成 Float IP 特性（两次 NAT）？：

1. 需要借用专业防火墙设备提升 Float IP 通信的性能和转换能力。
2. 在使用 Float IP 的同时，可以使用 NGFW 的防火墙特性。
