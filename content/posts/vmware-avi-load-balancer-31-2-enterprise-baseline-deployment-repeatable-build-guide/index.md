---
title: "VMware Avi Load Balancer 31.2 – 企业基准部署（可重复构建指南）"
date: 2026-02-25T14:52:30Z
lastmod: 2026-02-25T14:52:30Z
categories:
  - "network"
tags: ["VMware", "Avi", "负载均衡", "网络"]
---

## 概述

这是我针对 VMware Avi Load Balancer 31.2 的基线构建指南。
后续所有与 Avi 相关的文章均基于此部署模型。
本文档记录了在集群形成过程中遇到的确切构建顺序、非默认决策以及故障点。

> <strong>假定的部署模型</strong>
>
> - 与 vCenter 集成的云（vCenter-integrated Cloud）
> - 三节点 Controller 集群
> - 企业版许可证（Enterprise License）
> - 静态 IP 管理
> - 专用的 SE 管理网络

---

## 参阅手册（RTFM）

https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2.html

https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/preparing-for-installation/nsx-advanced-load-balancer-ipam-and-dns/configuring-nsx-advanced-load-balancer-ipam.html

---

## 关键注意事项

- Controller 集群配置必须使用管理 IP 地址（不能使用 FQDN）。
- Controller 管理接口配置为 IPv4 或 IPv6（不支持双栈）。
- 集群中的所有 Controller 节点必须具有相同的 CPU、内存和存储配置。
- 对于与 vCenter 集成的云，Service Engine (SE) 由 Controller 自动部署。
- 在 VCF 5.2 及更高版本环境中，全新安装 Avi Controller 必须通过 VCF 生命周期管理（VCF Lifecycle Management）执行。

---

## VMware Avi Load Balancer 架构

VMware Avi Load Balancer 是一款应用程序交付控制器（ADC），主要通过 REST 应用程序编程接口（API）和 Web UI 进行配置。它由<strong>控制平面（Control Plane）</strong>和<strong>数据平面（Data Plane）</strong>组成。

Avi Controller（控制平面）负责管理策略、基础架构发现以及 Service Engine (SE) 的生命周期。它通过 API 连接到 vCenter，既可以作为单实例部署，也可以部署为高可用性（HA）集群。Avi Service Engines（数据平面）Service Engine (SE) 负责处理应用流量、提供负载均衡并收集端到端指标。

在 VMware 环境中，Avi Controller 和 Service Engine 作为受 vCenter 管理的虚拟机（VM）运行。Controller 可以通过各自的 API 与 vCenter 集成（也可选择与 NSX 集成），以实现自动化基础架构发现、配置以及数据平面生命周期管理。

该部署包含两个阶段：

1. 安装 VMware Avi Controller。
2. 云配置（Cloud Configuration），包含以下四个选项：
  - VMware vCenter / vSphere ESX 云
  - NSX 云 – Overlay 区段
  - NSX 云 – VLAN 支持的区段
  - 无 Orchestrator 的云（No Orchestrator cloud）

---

## 部署

在开始部署之前，请确保已确认管理 IP 地址、DNS、NTP 和 vCenter 服务帐户凭据。

### 部署 OVA

从内容库（Content Library）部署 Avi Controller OVA。

![图片](img_001.webp)

提供<strong>虚拟机名称</strong>并为虚拟机选择位置。

![图片](img_002.webp)

选择<strong>计算资源</strong>。取消选中“自动开机”，以便在首次启动前调整虚拟机大小（推荐做法，对于集群尤其如此）。

![图片](img_003.webp)

查看模板详细信息。

![图片](img_004.webp)

选择适当的<strong>存储</strong>、磁盘格式以及可选的存储策略。

![图片](img_005.webp)

选择用于管理 Controller 节点的<strong>网络 (network)</strong>。

![图片](img_006.webp)

在 <strong>Customize template</strong> 界面上，您可以选择在管理接口上配置 IPv4 地址<em><strong>或</strong></em> IPv6 地址。遗憾的是，该设备目前不支持双栈兼容。

<em>唯一</em>需要填写的字段为：

- Default password
- 启用 IPv4（二选一）
  - Management Interface IP Address
  - Management Interface Subnet Mask
  - Default Gateway
- 或启用 IPv6
  - Management Interface IPv6 Address
  - Management Interface Subnet Mask（IPv6 前缀长度）
  - Default v6 Gateway

![图片](img_007.webp)

由于我在上面配置了 IPv4，因此将 <strong>Enable IPv6</strong> 设置为 False。

![图片](img_008.webp)

![图片](img_009.webp)

最后，检查 <strong>Ready to complete</strong> 中的详细信息。

![图片](img_010.webp)

如果要部署三节点 Controller 集群，请对其他两个 Controller 集群节点重复上述步骤。

> 为节省时间，如果您正在部署集群，请按照下一节的说明根据需要调整节点规格并启动节点电源。主节点需要 10 到 20 分钟来完成完整配置。该节点也是初始配置用于建立集群的节点。

### 调整 Controller 规格大小

参考下表中的建议规格，在 vCenter 中编辑虚拟机硬件配置。此外，我还提供了包含如何合理调整大小的详细信息链接。这将确保环境获得最佳性能。请注意，如果部署三节点集群，集群内的所有节点<strong>必须</strong>配置相同的 CPU、内存和存储。

[Avi Load Balancer Controller Sizing](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/preparing-for-installation/nsx-advanced-load-balancer-controller-sizing.html#GUID-6366FAA5-8FDF-4B0F-B170-1D846B6CAF86-en_GUID-5361495E-6481-43AB-B084-1ED1748D54FD)

部署的设备默认规格为 Small（小型）。

| Size | CPU | Memory | Storage |
| --- | --- | --- | --- |
| Small | 6 | 32 GB | 512 GB |
| Large | 16 | 48 GB | 1.4 TB |
| X-Large | 16 | 64 GB | 1.75 TB |

*配置建议*

![图片](img_011.webp)

### 开启 Controller 电源

开启虚拟机电源，等待 10 到 20 分钟以完成完整配置。

### 设置初始 Avi Controller

此时，Avi Controller 应该已联机。使用指定主节点的完全限定域名 (FQDN) 访问对应的 URL。

![图片](img_012.webp)

<strong>Deployment Password</strong> 是在 OVA 部署期间配置的标为 <strong>Default password</strong> 的密码。

在 <strong>Welcome Admin</strong> 页面上：

- 输入用于加密导出及定期备份的敏感字段的 <strong>Passphrase</strong>（密码短语）
- 提供 DNS 服务器（以逗号分隔）——请务必提供与已配置的 IP 版本相同的 DNS 服务器。IPv4 或 IPv6，二选一，不能混用。
- 提供 DNS 搜索域
- 选择是否加入 VMware 客户体验改善计划（CEIP）

![图片](img_013.webp)

如果有可用的 <strong>Email/SMTP</strong> 设置，请进行配置；否则，也可以稍后再配置。

![图片](img_014.webp)

在初始设置期间，我配置了多租户（Multi-Tenant），勾选了 <strong>Share IP route domain across tenants</strong>（跨租户共享 IP 路由域），Service Engine 在 <strong>Provider (Shared Across Tenants)</strong>（提供商（跨租户共享））内管理，并设置为 <strong>No Access</strong>（无访问权限）。该模型体现了集中式企业应用交付控制器（ADC）设计：基础设施组件（Service Engine 组、IPAM、DNS 配置文件和共享策略）由平台团队控制，而后续无需独立的路由域即可引入逻辑租户隔离。它简化了网络架构，避免了路由重复，并与大多数企业数据中心部署保持一致。

[Tenant Settings](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-administration-guide/tenant-settings.html#GUID-677CFEEE-FDB4-41A4-8540-7E76FEF2489A-en)

![图片](img_015.webp)

如需稍后再配置 <strong>Cloud</strong>，请选中 <strong>Setup Cloud After</strong> 复选框。

![图片](img_016.webp)

---

## 配置 Cloud Connector

为简便起见，我将配置 VMware vCenter/vSphere ESX 云。此外还有其他各种可配置的 <strong>Types</strong>。

![图片](img_017.webp)

[Configuring the Cloud Connector](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/installing-nsx-alb-in-vmware-vsphere-environments/avi-load-balancer-in-write-access-mode.html)

---

为此请使用 <strong>Get Started</strong>（开始使用）向导。在 <strong>Infrastructure</strong>（基础设施）选项卡上，选择左侧的 <strong>Get Started</strong> 菜单项。

![图片](img_018.webp)

在 <strong>[vCenter Cloud Quick Start Wizard](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/installing-nsx-alb-in-vmware-vsphere-environments/avi-load-balancer-in-write-access-mode/quick-start-wizards/vcenter-cloud-quick-start-wizard.html#GUID-e866d0af-a232-446e-b1ea-0f8c1977a585-en)</strong> 卡片下选择 <strong>Get Started</strong>。

检查 <strong>Prerequisites</strong>（先决条件）并选择 <strong>Completed Prerequisites</strong>（已完成先决条件）。

![图片](img_019.webp)

由于我只需配置单个云，因此我将使用 <strong>Default Cloud</strong>（默认云）。

![图片](img_020.webp)

提供 vCenter Server 的详细信息及凭据。在此我选择使用 vCenter 上的本地帐户。

![图片](img_021.webp)

选择 <strong>Datacenter</strong>（数据中心）和 <strong>Content Library</strong>（内容库）。

![图片](img_022.webp)

配置 <strong>Service Engine Management Networking</strong>（Service Engine 管理网络）。我选择了端口组，然后配置了网络详细信息。由于我未在此网络上使用 DHCP，因此还需要配置一个地址池。VMware Avi Load Balancer 内置了可供使用的 IP 地址管理（IPAM）功能。

![图片](img_023.webp)

系统将执行同步。在此期间，内容库中将填入 Service Engine 的 OVA 文件，大小约为 4.0 GB。

![图片](img_024.webp)

您可以通过查看左侧 vCenter 清单树顶层 > 监视（Monitor） > 任务和事件（Tasks and Events）：会话（Sessions），来检查服务帐户是否已登录到 vCenter。

![图片](img_025.webp)

同步完成后，将显示 <strong>Review and Confirm</strong>（检查并确认）界面。

![图片](img_026.webp)

IP 地址管理（IPAM）——我没有独立的 IPAM 解决方案，但我计划实现自动分配 VIP。为此，我仍将使用 Service Engine (SE) 网络，仅使用其更大范围的 IP 地址。

![图片](img_027.webp)

接下来的界面允许您配置其他附加设置。在 <strong>Additional Configuration Items</strong>（其他配置项）部分中，我将向我们在向导期间创建的子网中添加其他 IPv6 网络。

![图片](img_028.webp)

至此 <strong>vCenter Cloud Quick Start Wizard</strong> 已完成，接下来在此点击 <strong>Finish</strong>，然后细化一些额外的配置项。

---

## 其他配置项

### Service Engine 地址池 IP

我在实验环境中使用 IPv6，因此想要向 Service Engine (SE) 管理子网中添加一个 IPv6 地址池。需要注意的是，Service Engine 支持双栈，而 Controller 或 Controller 集群仅支持单栈。

依次前往 <strong>Infrastructure</strong> > <strong>Cloud Resources: Networks</strong> > <strong>VLAN166 – Service Engines</strong>，然后选择 <strong>edit</strong>。

由于我打算分配静态 IP 地址，因此取消勾选 <strong>Enable DHCP</strong> 和 <strong>Enable IPv6 Auto Configuration</strong> 选项。

![图片](img_029.webp)

选择 <strong>Add</strong> 添加更多网络。配置子网前缀（Subnet Prefix）并添加 IP 地址范围（IP Address Range）。我想掌控子网各部分的具体用途，因此决定取消勾选 <strong>Use Static IP Address for VIPs and SE</strong> 选项。这并非必须步骤，我本可以保持勾选该选项让 Avi IPAM 自行处理，但我想把这种拆分方式作为一个备选方案记录下来。

> 我将根据最后一段数字为每种用途匹配相应的 IPv4 地址范围，但我知道在 IPv6 中实际会有 154 个可用 IP 地址，而 IPv4 只有 100 个可用。该 IPv6 子网提供的可用地址比对应的 IPv4 范围更多。

- 100 – 199 用于 Service Engine (SE) 管理
- 200 – 254 用于虚拟 IP (VIP)

![图片](img_030.webp)

现在我们可以验证指定 Service Engine (SE) 管理子网的网络设置了。

![图片](img_031.webp)

### 配置 NTP

时间是企业级系统正常运行的关键要素，也是确保系统安全的核心组件。默认情况下，Avi Controller 会配置 <strong>NTP Servers</strong>，但它们可能不是理想的时间源，或者不符合组织的安全规范。

![图片](img_032.webp)

依次前往 <strong>Administration</strong> > <strong>System Settings</strong> > <strong>Edit</strong> > <strong>DNS/NTP</strong>

根据需要修改这些条目。在我的环境中，我运行了两台提供 NTP 服务的 Rocky Linux 服务器，因此使用它们作为基础架构的时间源。

![图片](img_033.webp)

### 许可授权（Licensing）

如果未配置许可证，我们将无法进行太多操作。前往 <strong>Administration</strong> > <strong>Licensing</strong> 并点击齿轮图标。

![图片](img_034.webp)

我将选择 <strong>Enterprise Tier</strong>，然后保存对话框。

![图片](img_035.webp)

在我的情况下，我正在对 VMware Avi Load Balancer 进行评估测试，因此将使用可用 <strong>Licenses</strong> 中列出的 <strong>Eval</strong> 许可证。无需做任何选择。只要存在尚未过期的许可证，Service Engine 就能正常部署。如果您拥有 <strong>License Key</strong> 或 <strong>License File</strong>，请添加它们并确认它们显示在可用 <strong>Licenses</strong> 列表中。

![图片](img_036.webp)

### Service Engine 组

默认情况下，所有 Service Engine (SE) 都会部署到 <strong>Default-Group</strong> 中。这对于快速测试可能足够了，但更好的做法是配置明确且可控的专用组。

<strong>Infrastructure</strong> > <strong>Service Engine Group</strong> > Create

我打算创建两个组，一个用于 <strong>L4 直通（L4 Pass-through）</strong>，另一个用于 <strong>L7 终止与检查（L7 Break-and-Inspect）</strong>。在这些菜单中我没有看到可配置反亲和性规则（anti-affinity rules）的地方。根据官方文档，如果 SE 组设置为 Active/Active，Controller 会将其部署到不同的 ESXi 主机上。

因此，在它们部署之后可能仍有必要创建反亲和性规则。请注意，SE 是临时性的（ephemeral），这意味着在发生重大配置更改时，它们很可能会被拆除并重建。此外，如果最后一个或唯一的虚拟服务被移除或禁用，SE 也可能会被销毁。

#### 1. “Standard-L4” 组

<strong>使用场景：</strong>L4 直通、DNS 以及基本负载均衡。

- General > Name: <strong>Standard-L4</strong>
- Placement > High Availability Mode: <strong>N+M (buffer)</strong>
- Placement > Virtual Service Placement Across Service Engines: <strong>Compact</strong>（将多个小服务打包到同一个 SE 上以节省资源）。
- Resource > Service Engine Folder: <strong>AviSeFolder</strong>
- Resource > Service Engine Name Prefix: <strong>Avi</strong>
- Resource > vCPU per Service Engine: 1
- Resource > Memory per Service Engine: 2 GB

#### 2. “Secure-L7” 组

<strong>使用场景：</strong>SSL 终止、WAF 以及“终止与检查（Break-and-Inspect）”。

- General > Name: <strong>Secure-L7</strong>
- Placement > High Availability Mode: <strong>Active/Active</strong>
- Placement > Virtual Service Placement Across Service Engines: <strong>Distributed</strong>（将虚拟服务分散到各个 SE 上，以确保不会有单个 SE 成为瓶颈）。
- Resource > Service Engine Folder: <strong>AviSeFolder</strong>
- Resource > Service Engine Name Prefix: <strong>Avi</strong>
- Resource > vCPU per Service Engine: 2
- Resource > Memory per Service Engine: 4 GB

---

## 配置集群

现在我们可以配置 [Avi Load Balancer Controller 集群](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-administration-guide/controller-cluster.html#GUID-53291097-5C31-4734-BA19-8FA3AF7BD114-en_GUID-01197009-BCB0-4B6C-AEA4-7743ECC20FBE)了。

> <strong>集群注意事项：</strong>Controller 集群配置必须使用<em>管理 IP 地址</em>来执行。在集群组建期间尝试使用 FQDN 可能会导致服务初始化失败，并在所有节点上持续返回 HTTP 503 响应。如果在全新部署中发生这种情况，建议重新部署作为恢复途径。

在组建集群之前，请验证：

- 所有三个 Controller 均可通过 HTTPS 单独访问。
- 用于 UI 访问的 DNS 解析正常工作。
- 已配置 NTP 且各节点间时间已同步。
- 节点规格（Sizing）完全相同。
- 已确认管理 IPv4 地址且节点间互通。

导航至 <strong>Administration</strong> > <strong>Controller</strong>: <strong>Nodes</strong>，然后点击 <strong>Edit</strong>。

添加 <strong>Name</strong>、<strong>Controller Cluster IPv4</strong> 或 <strong>IPv6</strong> 地址，并添加 <strong>Cluster Nodes</strong>。添加 <strong>Cluster Nodes</strong> 时，即使界面提示可以填 FQDN，也<em>只</em>能使用 IPv4 或 IPv6 地址。对于主机名（hostname），建议在此处使用完全限定域名（FQDN）。

![图片](img_037.webp)

根据官方文档：

> 完成这些步骤后，当前 Controller 成为集群的 leader，并邀请其他 Controller 作为 follower 成员加入集群。然后 Avi Load Balancer 会对集群执行热重启（warm reboot）。此过程可能需要 2-3 分钟。当集群在重启后恢复联机时，leader Avi Load Balancer Controller 节点的配置将同步到新的 follower 节点。

几分钟后，我收到了这个弹窗。

![图片](img_038.webp)

主节点开始显示 <strong>Inactive</strong> 状态。

![图片](img_039.webp)

当 Controller 正在重启时，也可能会显示此网页。

![图片](img_040.webp)

但是，如果此屏幕显示超过 30 分钟，则集群启动（bring-up）很可能已失败。

刷新浏览器，并在收到提示时重新登录。当我重新登录时，我的其中一个节点启动得稍微有点慢。

![图片](img_041.webp)

又过了几分钟后，我再次刷新了浏览器，这次所有节点都显示为 <strong>Active</strong>。

![图片](img_042.webp)

---

## 故障排除 – 集群启动失败

以下场景是在最初的实验室部署期间观察到的，记录在此以防止重复出现故障。

### 症状

- 集群化后 Web UI 不可用
- 所有节点均出现 HTTP 503
- UI 卡在重启状态超过 30 分钟

### 快速验证

通过 SSH 连接到一个节点：

```
systemctl list-units --type=service --failed
```

如果多个 `redis-server@xxxx` 服务处于失败状态，则表明集群引导（bootstrap）未完成。

```
systemctl list-units --type=service --failed
  UNIT                      LOAD   ACTIVE SUB    DESCRIPTION
● db_cache@5055.service     loaded failed failed DB Cache Redis Server 5055
● motd-news.service         loaded failed failed Message of the Day
● redis-server@5001.service loaded failed failed Redis Server 5001
● redis-server@5035.service loaded failed failed Redis Server 5035
● redis-server@5036.service loaded failed failed Redis Server 5036
● redis-server@5037.service loaded failed failed Redis Server 5037
● redis-server@5038.service loaded failed failed Redis Server 5038
● redis-server@5058.service loaded failed failed Redis Server 5058

Legend: LOAD   → Reflects whether the unit definition was properly loaded.
        ACTIVE → The high-level unit activation state, i.e. generalization of SUB.
        SUB    → The low-level unit activation state, values depend on unit type.

8 loaded units listed.
```

### 证据

检查 `/etc/hosts`：

- 存在 `nodeX.controller.local`
- 环回 (127.x.x.x) 绑定
- 集群元数据不一致

```
cat /etc/hosts
127.0.0.1       localhost

127.0.0.1    avic-v164-104
#used by zk_servers: node1.controller.local {127.0.0.1, avic-v164-104.lab.aaronrombaut.com}
127.0.0.1  node1.controller.local
#used by zk_servers: node3.controller.local {127.0.0.7, avic-v164-105.lab.aaronrombaut.com}
127.0.0.7  node3.controller.local
#used by zk_servers: node2.controller.local {127.0.0.8, avic-v164-106.lab.aaronrombaut.com}
127.0.0.8  node2.controller.local
```

### 根本原因（实验室场景）

集群是使用 FQDN 而不是管理 IP 地址初始化的。

内部 ZooKeeper (ZK) 集群元数据是使用主机名映射生成的，导致服务发现不一致以及 Redis 启动失败。

### 解决方案

对于全新部署：

- 销毁 Controller 节点。
- 重新进行干净部署。
- 仅使用 IPv4 管理地址组建集群。
- 不要混用 IP 版本。
- 组建集群期间不要使用 FQDN。

在非生产环境中，不建议尝试修复已损坏的集群状态。

---

## 结论

该基线部署现已作为后续所有 Avi Load Balancer 配置文章的参考模型。未来的主题均默认采用三节点 Controller 集群、集成 vCenter 的云、已定义的 Service Engine 组以及正常运行的 IPAM 配置。
