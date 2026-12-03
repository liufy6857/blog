---
title: "华为交换机常用命令"
date: 2025-09-17T10:31:44
lastmod: 2025-10-17T10:52:10
categories:
  - "network"
tags: ["网络", "交换机", "华为", "命令"]
params:
aliases:
  - "/posts/华为交换机常用命令/"
---
## 系统视图
1. `system-view` - 进入系统视图，这是配置设备的基础模式，可以进一步进入其他配置模式。
2. `quit` 或 `exit` - 退出当前视图，返回上一级视图或退出配置模式。
3. `save` - 保存当前配置到设备，确保设备重启后配置不会丢失。
4. `display version` - 显示设备的软件版本、硬件信息和启动配置文件等详细信息。
5. `display device` - 显示设备的基本信息，如设备型号、序列号等。

## 接口配置
1. `interface [interface-type][interface-number]` - 进入指定接口的配置视图，例如 interface GigabitEthernet 0/0/1。
2. `ip address [ip-address] [mask]` - 为接口配置 IP 地址和子网掩码，例如 ip address 192.168.1.1 24。
3. `undo ip address` - 取消接口的 IP 地址配置。
4. `shutdown` - 关闭指定接口，停止其转发数据包。
5. `undo shutdown` - 启用之前关闭的接口。
6. `display interface` - 显示接口的状态信息，如链路状态、IP 地址、MTU 等。

## 路由协议配置
1. `rip` - 进入 RIP（路由信息协议）配置视图。
2. `network [network-address]` - 将网络加入到 RIP 广播中，例如 network 192.168.1.0。
3. `ospf` - 进入 OSPF（开放最短路径优先）配置视图。
4. `area [area-id]` - 进入 OSPF 区域配置视图，例如 area 0。
5. `network [network-address] [mask]` - 在 OSPF 中配置网络，使其参与路由广播。
6. `bgp` - 进入 BGP（边界网关协议）配置视图。
7. `peer [ip-address]` - 配置 BGP 对等体，即与其他 BGP 路由器建立连接。
8. `ipv4-family unicast` - 进入 BGP IPv4 单播配置视图。
9. `network [network-address] [mask]` - 在 BGP 中发布网络，使其在 BGP 自治系统中广播。

## 网络安全配置
1. `user-interface [interface-number]` - 进入用户接口（如控制台、VTY 等）的配置视图。
2. `authentication-mode [mode]` - 设置用户接口的认证方式，如 authentication-mode password。
3. `set authentication password [password]` - 设置用户接口的认证密码。
4. `traffic-filter inbound` - 进入入站流量过滤配置视图。
5. `traffic-filter outbound` - 进入出站流量过滤配置视图。
6. `firewall interzone [zone1] [zone2]` - 配置防火墙区域间策略，用于控制不同安全区域间的流量。
7. `ipsec proposal [proposal-name]` - 进入 IPSec 加密提案配置视图。
8. `ike proposal [proposal-name]` - 进入 IKE（Internet 密钥交换）提案配置视图。

## 服务质量（QoS）配置
1. `qos` - 进入 QoS 配置视图。
2. `queue` - 进入队列配置视图，用于配置接口的队列策略。
3. `priority` - 设置队列的优先级，以确保关键业务流量的传输。
4. `car` - 进入流量监管（CAR）配置视图，用于限制流量的速率。
5. `mls qos map` - 进入 QoS 映射配置视图，用于定义流量的优先级和服务类型。
6. `mls qos police` - 进入 QoS 策略配置视图，用于对流量进行监管和标记。

## 系统监控和诊断
1. `display interface description` - 显示接口的描述信息，包括物理状态和配置状态。
2. `display interface brief` - 显示接口的简要信息，包括链路状态和协议状态。
3. `display transceiver` - 显示光模块的状态信息，如型号、温度、功率等。
4. `display link-aggregation summary` - 显示聚合链路的状态信息，如聚合成员和负载均衡情况。
5. `display logbuffer` - 显示设备的日志缓冲区内容，包括系统事件和错误信息。
6. `display version` - 重复显示设备的软件版本和硬件信息。

## 网络服务配置
1. `dhcp enable` - 启用设备的 DHCP 服务，为网络中的设备自动分配 IP 地址。
2. `dhcp server ip-pool [pool-name]` - 进入 DHCP 地址池配置视图，创建和管理 IP 地址池。
3. `network [network-address] [mask]` - 在 DHCP 服务中配置网络地址和子网掩码。
4. `gateway-list [ip-address]` - 为 DHCP 客户端配置默认网关。
5. `dns-list [ip-address]` - 为 DHCP 客户端配置 DNS 服务器地址。
6. `ntp-service unicast` - 进入 NTP 单播配置视图，用于同步网络设备的时钟。
7. `ntp-service server [ip-address]` - 配置 NTP 服务器地址，使设备能够同步时间。
8. `snmp-agent` - 进入 SNMP 代理配置视图，用于监控和管理网络设备。
9. `syslog-service` - 进入日志服务配置视图，用于配置日志服务器和日志级别。
10. `radius` - 进入 RADIUS 配置视图，用于集中管理用户认证和授权。