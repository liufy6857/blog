---
title: "深入了解 HCX+ 移动性优化网络 (MON)"
date: 2023-10-19T15:49:21Z
lastmod: 2023-10-19T15:49:21Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "HCX"]
---

创建网络扩展（Network Extension）时，你可以选择启用移动性优化网络（Mobility Optimized Networking，MON）。MON 有助于降低已迁移到扩展网络的虚拟机与该扩展所在目标站点的其他网络资源之间的网络延迟。默认情况下，迁移到扩展网络的虚拟机仍会将其流量路由回迁移前源站点的默认网关。这可能会导致流量仅仅为了访问位于同一站点的网络资源，就不得不两次穿过源站点和目标站点 NE 设备之间的隧道。

通过 MON，已迁移虚拟机的默认网关可以由目标站点的 T1 网关接管。如果大部分流量发生在已迁移虚拟机与目标站点的其他资源之间，这将有助于显著降低延迟。

在我之前的文章 [HCX+ Network Extension](https://little-stuff.com/2023/09/21/hcx-network-extension/) 中，已将多个网络从源站点扩展到目标站点。这导致在目标站点的 NSX 中创建了新的网段（Segments）。在本例中，我们将使用 cda-db-seg 和 cda-app-seg 网段。你可以在以下截图中查看它们在目标站点的外观：

![图片](img_001.webp)

![图片](img_002.webp)

![图片](img_003.webp)

![图片](img_004.webp)

请注意，对于这两个网段，<strong>Gateway Connectivity</strong>（网关连接）选项均设置为 Off。

在迁移任何 app 或 db 虚拟机之前，我们将查看它们各自的一些基本网络配置，并测试它们之间的延迟。

```bash
root@cda-db-01 [ ~ ]# ip route
default via 172.31.2.1 dev eth0 proto static
172.31.2.0/24 dev eth0 proto kernel scope link src 172.31.2.2
```

```bash
root@cda-db-01 [ ~ ]# ping 172.31.1.2 -c 10
PING 172.31.1.2 (172.31.1.2) 56(84) bytes of data.
64 bytes from 172.31.1.2: icmp_seq=1 ttl=63 time=4.05 ms
64 bytes from 172.31.1.2: icmp_seq=2 ttl=63 time=2.49 ms
64 bytes from 172.31.1.2: icmp_seq=3 ttl=63 time=2.90 ms
64 bytes from 172.31.1.2: icmp_seq=4 ttl=63 time=2.91 ms
64 bytes from 172.31.1.2: icmp_seq=5 ttl=63 time=2.43 ms
64 bytes from 172.31.1.2: icmp_seq=6 ttl=63 time=2.14 ms
64 bytes from 172.31.1.2: icmp_seq=7 ttl=63 time=2.61 ms
64 bytes from 172.31.1.2: icmp_seq=8 ttl=63 time=4.69 ms
64 bytes from 172.31.1.2: icmp_seq=9 ttl=63 time=2.23 ms
64 bytes from 172.31.1.2: icmp_seq=10 ttl=63 time=2.62 ms
 
--- 172.31.1.2 ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 24ms
rtt min/avg/max/mdev = 2.138/2.907/4.691/0.785 ms
```

我正在 ping cda-app-01 虚拟机，它与 cda-db-01 虚拟机位于不同的网段上，但处于相同的 NSX 基础架构下。你可以看到两台虚拟机之间的平均延迟为 2.907 毫秒。

```bash
root@cda-db-01 [ ~ ]# arp -a
_gateway (172.31.2.1) at 02:50:56:00:14:00 [ether] on eth0
```

在此你可以看到，默认网关（源站点 NSX 中 T1 服务路由器上的一个接口）的 MAC 地址为 02:50:56:00:14:00。

在 cda-app-01 虚拟机上也观察到了类似的统计信息。唯一的主要区别是网关的 MAC 地址，这是因为该网关位于同一 T1 服务路由器的不同接口上。

```bash
root@cda-app-01 [ ~ ]# arp -a
_gateway (172.31.1.1) at 02:50:56:00:54:00 [ether] on eth0
```

接下来，我们将查看源端的 T1 服务路由器。

```bash
nsx-edge-01a> get logical-router
Thu Oct 19 2023 UTC 10:29:37.473
Logical Router
UUID                                   VRF    LR-ID  Name                              Type                        Ports   Neighbors
4de651b3-0bff-4fcf-acad-87ba55047ce0   0      5      SR-TIER-1_CDA                     SERVICE_ROUTER_TIER1        9       2/50000
ccb64b08-dbcd-4fbd-a32b-739250a736ee   1      1      DR-Tier-0_CDA                     DISTRIBUTED_ROUTER_TIER0    5       2/50000
c6e38920-568f-4e22-9556-ffae71f8076e   2      2      SR-Tier-0_CDA                     SERVICE_ROUTER_TIER0        5       1/50000
736a80e3-23f6-5a2d-81d6-bbefb2786666   4      0                                        TUNNEL                      3       1/5000
```

T1 服务路由器位于 VRF 0 上，因此我们将切换到该 VRF。

```bash
nsx-edge-01a> vrf 0
```

如果我们查看接口，会发现其中两个接口对应于前面为每个虚拟机记录的网关地址（此输出已被截断）。

```bash
nsx-edge-01a(tier1_sr[2])> get interface
 
    Interface     : 6a9c6229-578d-4197-a3a9-073af162aee3
    Ifuid         : 272
    Name          : t1-TIER-1_CDA-default-cda-db-int-svclrp
    Fwd-mode      : IPV4_ONLY
    Mode          : lif
    Port-type     : service
    IP/Mask       : 172.31.2.1/24
    MAC           : 02:50:56:00:14:00
    VNI           : 73728
    Access-VLAN   : untagged
    LS port       : 84cf9c05-dd50-4541-b2cc-995903f5b98c
    Urpf-mode     : STRICT_MODE
    DAD-mode      : LOOSE
    RA-mode       : SLAAC_DNS_THROUGH_RA(M=0, O=0)
    Admin         : up
    Op_state      : up
    Enable-mcast  : False
    MTU           : 7900
    arp_proxy     :
 
    Interface     : 702b67bf-158d-425e-8f5f-96d55bcb9905
    Ifuid         : 281
    Name          : t1-TIER-1_CDA-default-cda-app-int-svclrp
    Fwd-mode      : IPV4_ONLY
    Mode          : lif
    Port-type     : service
    IP/Mask       : 172.31.1.1/24
    MAC           : 02:50:56:00:54:00
    VNI           : 69632
    Access-VLAN   : untagged
    LS port       : b44b2d83-29b6-456b-b75d-84689c39cacf
    Urpf-mode     : STRICT_MODE
    DAD-mode      : LOOSE
    RA-mode       : SLAAC_DNS_THROUGH_RA(M=0, O=0)
    Admin         : up
    Op_state      : up
    Enable-mcast  : False
    MTU           : 7900
    arp_proxy     :
```

你还可以查看转发规则，以确认记录的网段已经配置了一些基本路由。

```bash
nsx-edge-01a(tier1_sr)> get forwarding
Thu Oct 19 2023 UTC 10:34:10.846
Logical Router
UUID                                   VRF    LR-ID  Name                              Type
4de651b3-0bff-4fcf-acad-87ba55047ce0   0      5      SR-TIER-1_CDA                     SERVICE_ROUTER_TIER1
IPv4 Forwarding Table
IP Prefix          Gateway IP                                Type        UUID                                   Gateway MAC
0.0.0.0/0          100.64.0.0                                route       39884f86-6d3a-4306-8773-ddf82b4b6820   02:50:56:56:44:52
100.64.0.0/31                                                route       39884f86-6d3a-4306-8773-ddf82b4b6820
100.64.0.1/32                                                route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
127.0.0.1/32                                                 route       0ccac78e-a425-40e4-8937-71587f051295
172.31.0.0/24                                                route       b56dda13-053f-493d-8b1f-c78d58108d27
172.31.0.1/32                                                route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
172.31.1.0/24                                                route       702b67bf-158d-425e-8f5f-96d55bcb9905
172.31.1.1/32                                                route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
172.31.2.0/24                                                route       6a9c6229-578d-4197-a3a9-073af162aee3
172.31.2.1/32                                                route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
172.31.3.0/24                                                route       cd30e216-6f88-46b2-a08f-4ba40efe8694
172.31.3.1/32                                                route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
IPv6 Forwarding Table
IP Prefix                                     Gateway IP                                Type        UUID                                   Gateway MAC
::/0                                          fc87:b009:4806:4c00::1                    route       39884f86-6d3a-4306-8773-ddf82b4b6820
::1/128                                                                                 route       0ccac78e-a425-40e4-8937-71587f051295
fc87:b009:4806:4c00::/64                                                                route       39884f86-6d3a-4306-8773-ddf82b4b6820
fc87:b009:4806:4c00::2/128                                                              route       ee5dd71d-43c6-52ae-b003-c57104ce8cd1
```

我们还可以查看目标站点的 T1 服务路由器，并观察该位置网段的类似配置（当我们稍后修改配置时，它将充当“修改前”的视图）。

```bash
nsx-edge-01b> get logical-router
Thu Oct 19 2023 UTC 10:35:23.892
Logical Router
UUID                                   VRF    LR-ID  Name                              Type                        Ports   Neighbors
736a80e3-23f6-5a2d-81d6-bbefb2786666   0      0                                        TUNNEL                      3       1/5000 
32a7f5f1-6809-45f3-b622-5528d84633c8   1      1      DR-Tier-0_CDA                     DISTRIBUTED_ROUTER_TIER0    5       2/50000
17d39607-c2be-4206-8830-97ece6114f4b   2      5      SR-TIER-1_CDA                     SERVICE_ROUTER_TIER1        9       2/50000
d575e6a2-d144-44cf-8774-894d24d6683f   3      2      SR-Tier-0_CDA                     SERVICE_ROUTER_TIER0        5       1/50000
 
nsx-edge-01b> vrf 2
 
nsx-edge-01b(tier1_sr)> get forwarding
Thu Oct 19 2023 UTC 10:35:46.276
Logical Router
UUID                                   VRF    LR-ID  Name                              Type
17d39607-c2be-4206-8830-97ece6114f4b   2      5      SR-TIER-1_CDA                     SERVICE_ROUTER_TIER1
IPv4 Forwarding Table
IP Prefix          Gateway IP                                Type        UUID                                   Gateway MAC
0.0.0.0/0          100.64.0.0                                route       86a845e4-75fe-413b-b61a-1196469d2f2c   02:50:56:56:44:52
100.64.0.0/31                                                route       86a845e4-75fe-413b-b61a-1196469d2f2c
100.64.0.1/32                                                route       e1b2291f-770c-5d5a-ba9e-3f5e5bc39d06
127.0.0.1/32                                                 route       225ad34c-7786-40ae-ae07-46f729b9967a
172.32.0.0/24                                                route       e92d85d5-a193-4dde-b0e8-13e774d8c702
172.32.0.1/32                                                route       e1b2291f-770c-5d5a-ba9e-3f5e5bc39d06
172.32.1.0/24                                                route       2015a02c-692d-462c-a860-f24c83197ea3
172.32.1.1/32                                                route       e1b2291f-770c-5d5a-ba9e-3f5e5bc39d06
172.32.2.0/24                                                route       5ffdee88-6b6f-435f-b050-955259b9eac2
172.32.2.1/32                                                route       e1b2291f-770c-5d5a-ba9e-3f5e5bc39d06
172.32.3.0/24                                                route       eb4c7384-5161-4f35-ae93-a079cff01b8c
172.32.3.1/32                                                route       e1b2291f-770c-5d5a-ba9e-3f5e5bc39d06
IPv6 Forwarding Table
IP Prefix                                     Gateway IP                                Type        UUID                                   Gateway MAC
::/0                                          fcea:81ca:3ac3:e000::1                    route       86a845e4-75fe-413b-b61a-1196469d2f2c
::1/128                                                                                 route       225ad34c-7786-40ae-ae07-46f729b9967a
fcea:81ca:3ac3:e000::/64                                                                route       86a845e4-75fe-413b-b61a-1196469d2f2c
```

既然我们已经了解了两个站点的配置，就可以将 app 和 db 虚拟机从源站点迁移到目标站点了。

![图片](img_005.webp)

点击 <strong>New Mobility Group</strong> 按钮。相应地设置源站点和目标站点。在本例中，源站点是 Palo Alto，目标站点是 Denver。

![图片](img_006.webp)

为 Mobility Group 设置一个有意义的名称，然后点击 <strong>Next</strong> 按钮。

选择要迁移的虚拟机。在本例中，它们是 cda-app-01 和 cda-db-01 虚拟机。

![图片](img_007.webp)

点击 <strong>Next</strong> 按钮。

![图片](img_008.webp)

系统会向你呈现一个采用默认设置进行迁移的过程摘要。

- 将使用复制辅助 vMotion（Replication Assisted vMotion，RAV）作为迁移机制。
- 虚拟机将被放置到 RegionB01-Compute 集群和 vol2 数据存储中（这些是目标站点的唯一选择）。
- 目标站点要使用的网络是与源站点网段关联的网络扩展网段。

对于本示例，这些选项没有问题，但您可以根据需要进行更改，或者单击 <strong>Advanced Mode</strong>（高级模式）开关以获取更多选项。

单击 <strong>Next</strong> 按钮。

![图片](img_009.webp)

如果一切正常，请单击 <strong>Start Migration</strong> 按钮。

不久之后，迁移即可完成。

![图片](img_010.webp)

我们来查看一些与迁移前看过的相同的网络信息和性能数据。

首先，我们将清除网关的 ARP 表项，以确保我们查看的是当前数据。

```bash
root@cda-db-01 [ ~ ]# arp -d _gateway
```

```bash
root@cda-db-01 [ ~ ]# ping 172.31.1.2 -c 10
PING 172.31.1.2 (172.31.1.2) 56(84) bytes of data.
64 bytes from 172.31.1.2: icmp_seq=1 ttl=63 time=11.7 ms
64 bytes from 172.31.1.2: icmp_seq=2 ttl=63 time=9.98 ms
64 bytes from 172.31.1.2: icmp_seq=3 ttl=63 time=9.67 ms
64 bytes from 172.31.1.2: icmp_seq=4 ttl=63 time=8.96 ms
64 bytes from 172.31.1.2: icmp_seq=5 ttl=63 time=8.65 ms
64 bytes from 172.31.1.2: icmp_seq=6 ttl=63 time=8.08 ms
64 bytes from 172.31.1.2: icmp_seq=7 ttl=63 time=8.54 ms
64 bytes from 172.31.1.2: icmp_seq=8 ttl=63 time=9.65 ms
64 bytes from 172.31.1.2: icmp_seq=9 ttl=63 time=9.09 ms
64 bytes from 172.31.1.2: icmp_seq=10 ttl=63 time=8.18 ms
 
--- 172.31.1.2 ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 25ms
rtt min/avg/max/mdev = 8.082/9.253/11.731/1.032 ms
```

您可以看到，db 和 app 虚拟机之间的平均网络延迟已从迁移前的 2.907 毫秒增加到 9.253 毫秒。这些数据包所必须经过的路径——穿过 NE 设备之间的隧道，通过源站点的网关，然后再通过该隧道返回——带来了巨大的开销。

我们还可以验证这两个已迁移的虚拟机是否仍在使用迁移前所用的同一网关设备。

```bash
root@cda-db-01 [ ~ ]# arp -a
_gateway (172.31.2.1) at 02:50:56:00:14:00 [ether] on eth0
 
root@cda-app-01 [ ~ ]# arp -a
_gateway (172.31.1.1) at 02:50:56:00:54:00 [ether] on eth0
```

这时，MON 就可以派上用场来解决这个问题。回到 HCX+ 界面中，如果单击扩展网络旁边的三个纵向圆点，您将看到 <strong>Activate Mobility Optimized Networking</strong>（激活移动性优化网络）选项。

![图片](img_011.webp)

![图片](img_012.webp)

单击 <strong>Activate</strong> 按钮。

![图片](img_013.webp)

在极短的时间内，您会看到网络扩展的状态显示为“In Progress”（进行中）。

完成后，您可以看到目标站点 NSX 中的网络扩展网段发生了变化。

![图片](img_014.webp)

请注意，<strong>Gateway Connectivity</strong>（网关连接）选项现在已设置为“On”（开启）。

您可能认为这样就已经完成了所有所需配置，但实际上目前还没有任何能够影响迁出/迁入已迁移虚拟机流量路径的改动。

```bash
root@cda-db-01 [ ~ ]# arp -d _gateway
 
root@cda-db-01 [ ~ ]# ping 172.31.1.2 -c 10
PING 172.31.1.2 (172.31.1.2) 56(84) bytes of data.
64 bytes from 172.31.1.2: icmp_seq=1 ttl=63 time=9.42 ms
64 bytes from 172.31.1.2: icmp_seq=2 ttl=63 time=8.71 ms
64 bytes from 172.31.1.2: icmp_seq=3 ttl=63 time=9.32 ms
64 bytes from 172.31.1.2: icmp_seq=4 ttl=63 time=10.3 ms
64 bytes from 172.31.1.2: icmp_seq=5 ttl=63 time=9.99 ms
64 bytes from 172.31.1.2: icmp_seq=6 ttl=63 time=9.59 ms
64 bytes from 172.31.1.2: icmp_seq=7 ttl=63 time=9.44 ms
64 bytes from 172.31.1.2: icmp_seq=8 ttl=63 time=11.6 ms
64 bytes from 172.31.1.2: icmp_seq=9 ttl=63 time=10.6 ms
64 bytes from 172.31.1.2: icmp_seq=10 ttl=63 time=9.62 ms
 
--- 172.31.1.2 ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 25ms
rtt min/avg/max/mdev = 8.712/9.862/11.602/0.771 ms

 
root@cda-db-01 [ ~ ]# arp -a
_gateway (172.31.2.1) at 02:50:56:00:14:00 [ether] on eth0
```

我们仍然会看到 cda-db-01 和 cda-app-01 虚拟机之间的网络延迟有所增加，且网关设备保持不变（MAC 地址相同）。

回到 HCX+ 中的“Network Extensions”（网络扩展）页面，单击 <strong>Member Virtual Machines</strong>（成员虚拟机）选项卡。

![图片](img_015.webp)

您可以看到 VM Location（虚拟机位置）为 clittle-Denver，而 Router Location（路由器位置）为 clittle-Palo Alto。

![图片](img_016.webp)

选择 cda-db-01 虚拟机，然后单击 <strong>Modify Router Location</strong>（修改路由器位置）按钮。

![图片](img_017.webp)

<strong>注意：</strong>应重视此警告，因为每次进行此更改时，我都会观察到该网段上的虚拟机出现一到两秒的网络流量中断。

![图片](img_018.webp)

选择适当的 <strong>Target Router Location</strong>（目标路由器位置，本例中为 clittle-Denver），然后单击 <strong>Modify</strong> 按钮。

![图片](img_019.webp)

请注意，<strong>Router Location</strong>现已变为 clittle-Denver。

对 cda-app-01 Network Extension 重复此操作。

现在，我们可以在 cda-db-01 和 cda-app-01 虚拟机上再次执行相同的测试。

```bash
root@cda-db-01 [ ~ ]# arp -d _gateway
 
root@cda-db-01 [ ~ ]# ping 172.31.1.2 -c 10
PING 172.31.1.2 (172.31.1.2) 56(84) bytes of data.
64 bytes from 172.31.1.2: icmp_seq=1 ttl=63 time=2.39 ms
64 bytes from 172.31.1.2: icmp_seq=2 ttl=63 time=0.864 ms
64 bytes from 172.31.1.2: icmp_seq=3 ttl=63 time=0.567 ms
64 bytes from 172.31.1.2: icmp_seq=4 ttl=63 time=1.00 ms
64 bytes from 172.31.1.2: icmp_seq=5 ttl=63 time=0.604 ms
64 bytes from 172.31.1.2: icmp_seq=6 ttl=63 time=0.931 ms
64 bytes from 172.31.1.2: icmp_seq=7 ttl=63 time=0.419 ms
64 bytes from 172.31.1.2: icmp_seq=8 ttl=63 time=0.792 ms
64 bytes from 172.31.1.2: icmp_seq=9 ttl=63 time=0.525 ms
64 bytes from 172.31.1.2: icmp_seq=10 ttl=63 time=0.812 ms
 
--- 172.31.1.2 ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 71ms
rtt min/avg/max/mdev = 0.419/0.890/2.388/0.531 ms
 
root@cda-db-01 [ ~ ]# arp -a
_gateway (172.31.2.1) at 02:50:56:56:44:52 [ether] on eth0
```

这两台虚拟机之间的平均网络延迟现在已降至 0.89 毫秒，甚至优于在源站点记录的数值。

此外，网关设备报告了一个不同的 MAC。此前，它是 02:50:56:00:14:00，即源站点 T1 服务路由器上的一个接口。现在它变成了 02:50:56:56:44:52。您可以看到 cda-app-01 虚拟机的网关 MAC 也已发生更改。

```bash
root@cda-app-01 [ ~ ]# arp -a
_gateway (172.31.1.1) at 02:50:56:56:44:52 [ether] on eth0
```

我们来看看目标站点的 NSX 配置。

```bash
nsx-edge-01b> get logical-router
Thu Oct 19 2023 UTC 12:59:41.343
Logical Router
UUID                                   VRF    LR-ID  Name                              Type                        Ports   Neighbors
736a80e3-23f6-5a2d-81d6-bbefb2786666   0      0                                        TUNNEL                      3       1/5000 
32a7f5f1-6809-45f3-b622-5528d84633c8   1      1      DR-Tier-0_CDA                     DISTRIBUTED_ROUTER_TIER0    5       2/50000
17d39607-c2be-4206-8830-97ece6114f4b   2      5      SR-TIER-1_CDA                     SERVICE_ROUTER_TIER1        9       2/50000
d575e6a2-d144-44cf-8774-894d24d6683f   3      2      SR-Tier-0_CDA                     SERVICE_ROUTER_TIER0        5       1/50000
1e63f95d-ece9-40da-8e58-c14f9460bc9c   5      4      DR-TIER-1_CDA                     DISTRIBUTED_ROUTER_TIER1    5       0/50000
```

您可以立刻看到一个新的逻辑路由器 (Logical Router)：DR-TIER-1_CDA。

切换到这个新的 T1 分布式路由器。

```bash
nsx-edge-01b> vrf 5
```

检查这些接口，看看我们是否能找到网关地址。

```bash
nsx-edge-01b(vrf[5])> get interfaces
 
    Interface     : a8bbd9ec-6b08-427e-929b-f4a5dfa059af
    Ifuid         : 308
    Name          : infra-hcx-ne-4aa4d4be-6aad-4550-9766-6ff6c1fd5b0f-dlrp
    Fwd-mode      : IPV4_ONLY
    Mode          : lif
    Port-type     : downlink
    IP/Mask       : 172.31.1.1/32
    MAC           : 02:50:56:56:44:52
    VNI           : 65536
    Access-VLAN   : untagged
    LS port       : f9c2ad66-d848-4369-a24c-e1aada6ea1bd
    Urpf-mode     : STRICT_MODE
    DAD-mode      : LOOSE
    RA-mode       : SLAAC_DNS_THROUGH_RA(M=0, O=0)
    Admin         : up
    Op_state      : up
    Enable-mcast  : True
    MTU           : 7900
    arp_proxy     :
 
 
    Interface     : 895ffbff-9244-46dd-aa9b-13321bcfba29
    Ifuid         : 303
    Name          : infra-hcx-ne-4c8a91ed-7d48-413e-b203-144cd4469c6a-dlrp
    Fwd-mode      : IPV4_ONLY
    Mode          : lif
    Port-type     : downlink
    IP/Mask       : 172.31.2.1/32
    MAC           : 02:50:56:56:44:52
    VNI           : 73728
    Access-VLAN   : untagged
    LS port       : bb221969-d421-4e40-bf7d-c7e1ca84787e
    Urpf-mode     : STRICT_MODE
    DAD-mode      : LOOSE
    RA-mode       : SLAAC_DNS_THROUGH_RA(M=0, O=0)
    Admin         : up
    Op_state      : up
    Enable-mcast  : True
    MTU           : 7900
    arp_proxy     :
```

它们就在这里。您也可以在 NSX UI 中看到此信息。

打开该 T1 并展开 <strong>Static Routes</strong> 部分。

![图片](img_020.webp)

点击 <strong>Static Routes</strong> 部分中的 <strong>2</strong>。

![图片](img_021.webp)

最后，您可以看到已迁移的虚拟机与仍位于源站点的虚拟机之间的通信流量基本未受影响。

```bash
root@cda-db-01 [ ~ ]# ping 172.31.0.2 -c 10
PING 172.31.0.2 (172.31.0.2) 56(84) bytes of data.
64 bytes from 172.31.0.2: icmp_seq=1 ttl=63 time=7.75 ms
64 bytes from 172.31.0.2: icmp_seq=2 ttl=63 time=6.14 ms
64 bytes from 172.31.0.2: icmp_seq=3 ttl=63 time=6.17 ms
64 bytes from 172.31.0.2: icmp_seq=4 ttl=63 time=5.36 ms
64 bytes from 172.31.0.2: icmp_seq=5 ttl=63 time=6.17 ms
64 bytes from 172.31.0.2: icmp_seq=6 ttl=63 time=5.93 ms
64 bytes from 172.31.0.2: icmp_seq=7 ttl=63 time=7.90 ms
64 bytes from 172.31.0.2: icmp_seq=8 ttl=63 time=5.97 ms
64 bytes from 172.31.0.2: icmp_seq=9 ttl=63 time=6.55 ms
64 bytes from 172.31.0.2: icmp_seq=10 ttl=63 time=5.64 ms
 
--- 172.31.0.2 ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 22ms
rtt min/avg/max/mdev = 5.362/6.358/7.895/0.796 ms
```
