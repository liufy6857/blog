---
title: "VMware NSX —— 二层 VPN"
date: 2024-11-17T14:49:23
lastmod: 2024-11-17T18:31:38
categories:
  - "network"
tags: ["NSX", "VPN", "网络", "二层网络"]
params:
aliases:
  - "/posts/VMwareNSX——二层VPN/"
---
欢迎回到新的博客，今天我们将讨论 NSX 中的 Layer 2 VPN 功能及其支持情况。

**要点——**

1. 顾名思义——Layer 2 VPN 用于将二层网络跨多个站点延伸或扩展到同一广播域中。
2. VPN 连接通过站点间基于路由的 IPSec 隧道实现安全传输，该隧道建立于 L2VPN 服务器与 L2VPN 客户端之间，其中 L2VPN 客户端服务运行在源站点，L2VPN 服务器服务运行在目标站点。
3. 通过 L2VPN 延伸的网络是单一广播域，因此 VM 在迁移时 IP 不会改变，并且在切换至目标站点之前，网关始终位于源站点。
4. 支持基于 VNI 和基于 VLAN 的两种网络类型在源站点与目标站点之间进行延伸。
    - 支持 VLAN 到 VLAN。
    - 支持 VNI 到 VNI。
    - 支持 VLAN 到 VNI。
    - **~~VNI 到 VLAN~~** 不是有效的用例。

- L2VPN 服务在 T0 和 T1 上均受支持，可以在单个 T0 或 T1 上配置 L2VPN 客户端或 L2VPN 服务器服务。
- 一个 L2VPN 会话最多可延伸 4094 个 L2 网段。

###### L2 VPN 服务在以下部署场景中受支持。

- 在 NSX L2 VPN 服务器与托管在由 NSX Data Center for vSphere 环境管理的 NSX Edge 上的 L2 VPN 客户端之间。<u>受管的 L2 VPN 客户端同时支持 VLAN 和 VNI。</u>
- 在 NSX L2 VPN 服务器与托管在独立或非受管 NSX Edge 上的 L2 VPN 客户端之间。<u>非受管的 L2 VPN 客户端仅支持 VLAN。</u>
- 在 NSX L2 VPN 服务器与托管在自治 NSX Edge 上的 L2 VPN 客户端之间。<u>自治 L2 VPN 客户端仅支持 VLAN。</u>

1.

在今天的博客中，我们只讨论使用自治 Edge 的用例，它将充当 L2VPN 客户端，而我们的 L2VPN 服务器服务将运行在目标 NSX 环境中。

**假设——** 目标环境中的 NSX 基础环境已搭建完成；我们将部署新的 Edge 节点和 Tier-0，用于 L2VPN 服务器服务；源站点已部署 NSX 自治 Edge 节点，但尚未配置。

NSX 自治 OVA 下载路径——[https://support.broadcom.com](https://support.broadcom.com)

![](img_001.webp)

下面是我们将用于讨论该用例的拓扑。

![](img_002.webp)

<sub> <u>上面的拓扑参考自 VMware 文档</u></sub>

在目标环境中部署 Edge 节点以运行 L2VPN 服务器服务。

![](img_003.webp)

![](img_004.webp)

![](img_005.webp)

![](img_006.webp)

创建 Edge 集群以在 Tier-0 中使用此 Edge 节点。

![](img_007.webp)

![](img_008.webp)

部署并配置新的 Tier-0 网关和网段，以进行 VPN 配置。

![](img_009.webp)

![](img_010.webp)

![](img_011.webp)

![](img_012.webp)

**创建 IPSec VPN 服务**

L2VPN 会话通过 L2VPN 客户端与 L2VPN 服务器之间的 IPSec 隧道进行保护，因此要创建 L2VPN，我们首先需要在 NSX 中创建 IPSec 服务。

![](img_013.webp)

![](img_014.webp)

**创建 L2VPN 服务器**

![](img_015.webp)

![](img_016.webp)

![](img_017.webp)

**添加 L2 VPN 会话**

这里我们将创建并配置本地端点、远程 IP、预共享密钥和隧道接口。

![](img_018.webp)

![](img_019.webp)

![](img_020.webp)

![](img_021.webp)

![](img_022.webp)

L2VPN 服务器配置完成后，我们需要下载此配置，以便通过预先部署的自治 Edge 节点在源站点配置 L2VPN 客户端。

![](img_023.webp)

![](img_024.webp)

![](img_025.webp)

另外，在将用于 L2 延伸的网段中添加 L2VPN 会话。

![](img_026.webp)

**将预先部署的自治 Edge 配置为 L2 VPN 客户端**

以下是配置 L2VPN 客户端需要遵循的步骤。

- 通过 [https://support.broadcom.com](https://support.broadcom.com) 下载 OVA
- 配置管理 IP 和 trunk 接口。
- 访问其 UI。

![](img_027.webp)

![](img_028.webp)

**配置端口**。

![](img_029.webp)

**配置 L2VPN 会话。**

![](img_030.webp)

确保选中自动换行（Wrap Text），并且只复制对端代码字符串，不要包含冒号。

![](img_031.webp)

**将端口附加到此 L2VPN 客户端。**

![](img_032.webp)

![](img_033.webp)

**隧道状态显示为 up 之后，就到了验证 VPN 设置的时候了。**

在 L2VPN 网段上附加测试 VM。

![](img_034.webp)

![](img_035.webp)

![](img_036.webp)

属于目标 NSX 环境的测试 VM 能够访问位于源侧的 VM T1-L2VPN-02，反之亦然。

这就是今天的博客内容，我们将在后续博客中讨论一些新话题，敬请期待……！！
