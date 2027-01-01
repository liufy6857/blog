---
title: "VMware vDefend License Hub 2.0——第 1 部分——架构与部署"
date: 2026-08-10T11:50:43Z
lastmod: 2026-08-10T11:50:43Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "许可"]
---

![图片](img_001.webp)

从 VCF 9.1 开始，激活 vDefend 组件不再接受 25 个字符的许可证密钥，而是需要基于订阅的许可证文件，并定期报告许可证使用情况信息。用于 vDefend 的 License Hub 5.1.2（又称 License Hub 1.0）早在 2026 年 5 月推出，旨在为 vDefend 和 AVI 基于订阅的许可证文件提供集中管理，并向集中式云许可门户（即 VMware Avi Cloud Console）报告使用情况。VMware Avi Cloud Console 是所有 License Hub 进行注册并检索基于订阅的许可证密钥的中央门户。请注意，vDefend 组件不是通过 VCF Operations 和 VCF Business Services Console 进行许可授权的。

此前，License Hub 5.1.2（1.0）是作为一个包含一个控制平面和一个计算节点双节点 K8S 集群部署的，其生命周期通过 SSP Installer 5.1.2 进行管理。

本周迎来了 <strong>vDefend License Hub 2.0</strong> 的正式发布（GA）。这个新版本经过了彻底的重新架构以简化安装。它现在部署为单个虚拟机，占用空间显著减少，并且完全消除了生命周期管理对 SSP 安装程序的依赖。随着该公告的发布，License Hub 5.1.2 已正式弃用。尽管由于重大的架构变化，从 License Hub 5.1.2（或 1.0）到 2.0 没有直接的升级路径，但对于已经部署并正在使用 License Hub 5.1.2（1.0）的客户，有一套过渡方案。

在这个由两部分组成的博客系列中，我们将介绍 License Hub 2.0 的架构与部署，以及从 License Hub 5.1.2（1.0）到 2.0 的过渡过程，内容规划如下：

[<strong>第 1 部分：</strong> 架构与部署](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/)
[<strong>第 2 部分：</strong> 从 License Hub 5.1.2 过渡到 2.0](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-2-transitioning-from-license-hub-5-1-2-to-2-0/)

让我们开始吧：

#### License Hub 架构

在两个版本的 License Hub 中（5.1.2 中的双节点 Kubernetes 集群和 2.0 中的单节点设备），该服务均采用微服务架构部署。在底层，Kubernetes 内部机制依赖于以下核心组件：

- License Manager 服务（处理许可操作的核心服务）
- Kafka 代理集群（用于流式数据摄取）
- Authelia（用于身份验证和授权）
- Metallb（负载均衡器）
- Contour（Ingress 控制器）
- PostgreSQL（关系型数据库）
- Fluentbit（日志处理和转发）
- Metrics 服务（遥测）
- Redis 和 Sentinel（内存数据库/缓存）

我们来讨论一下 License Hub 的部署选项。推荐的 License Hub 部署选项是在 VCF 机群（Fleet）中第一个 VCF 实例的管理域上。不过，部署选项非常灵活，具体取决于所选的 VCF 拓扑和下游端点的规模。这些端点包括 NSX (vDefend) Manager（9.1 及更高版本）、vDefend SSP 和 AVI（32.1.1 及更高版本）。单个 License Hub 实例最多支持管理 120 个端点的许可，超过该数量则需要额外的 License Hub。

- <strong>端点数 < 120 的机群级 License Hub：</strong> 为整个 VCF 机群部署单个 vDefend License Hub，位于该机群中第一个 VCF 实例的管理域上。
- <strong>端点数 > 120 的机群级 License Hub：</strong> 第一个 vDefend License Hub 部署在该机群中第一个 VCF 实例的管理域上。根据位置和延迟方面的考虑，额外的 License Hub 可部署在第一个 VCF 实例的管理域上，也可以部署在其他 VCF 实例上。
- <strong>实例级 License Hub：</strong> 在此模式下，按 VCF 机群中的每个 VCF 实例分别部署 License Hub。

下面是 License Hub 5.1.2 的架构，它以双节点规格形态部署，生命周期由 SSP Installer 管理。License Hub 5.1.2 与 SSP Installer 是一对一的关系，这意味着每次新增 License Hub 部署都会自带一套独立的 SSP Installer。

![图片](img_002.webp)

下面是基于设备简化版单节点 License Hub 2.0 的架构

![图片](img_003.webp)

#### License Hub 2.0 部署

现在，让我们将 License Hub 2.0 部署到 VCF 9.1 实例的管理域中。

我们将登录 Broadcom 支持门户，并下载适用于 vDefend 和 AVI 的 License Hub 2.0 ova

![图片](img_004.webp)

License Hub 2.0 部署需要在虚拟机管理 VLAN 上提供三个 IP 地址——一个用于 License Hub 设备及服务访问，另一个用于 Kafka 代理集群。我们将创建两条 DNS 记录：

- vxdc01-vdefend-lic02（License Hub 及服务）
- vxdc01-vdefend-lic02-stream（Kafka 代理集群）

![图片](img_005.webp)

我们将 License Hub 2.0 部署到管理域，该过程与任何其他 ova 部署类似。

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

设备/服务 FQDN 和 Kafka FQDN 来自我们之前创建的 DNS 记录。请注意，Kafka FQDN 需要指向所定义的 IP 池中的第二个 IP 地址。

![图片](img_010.webp)

![图片](img_011.webp)

在 License Hub 设备部署完成并开机后，我们将通过端口 5840 连接到设备管理界面（<strong>https://vxdc01-vdefend-lic02.vxplanet.int:5480</strong>）以查看部署状态。

![图片](img_012.webp)

#### 部署状态和诊断

License Hub 设备管理包含一个诊断部分，我们可以在其中查看组件状态和健康状况评分。

![图片](img_013.webp)

![图片](img_014.webp)

我们还将通过端口 443 连接到 License Hub 服务（<strong>https://vxdc01-vdefend-lic02.vxplanet.int</strong>），并检查平台和核心服务的健康状况。

![图片](img_015.webp)

![图片](img_016.webp)

此外，我们还可以通过 ssh 登录到 License Hub 设备，并查看 K8S 部署、pod 和服务的状态。

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

#### 向 AVI Cloud Console 注册 License Hub

License Hub 既可以部署在连接（在线）模式下，也可以部署在断开连接（离线）模式下（适用于无法访问互联网的环境）。

在<strong>连接模式</strong>下，每隔 15 分钟会从 Avi Cloud Console 轮询一次许可证到 License Hub。每隔 24 小时向 Avi Cloud Console 共享一次许可证使用情况报告。

在<strong>断开连接模式</strong>下，我们需要每 180 天手动将许可证使用情况报告上传到 Avi Cloud Console，并将刷新后的许可证文件导入到 License Hub，以防止许可证过期。

由于我们的 VCF 9.1 实验环境处于物理隔离（air-gapped）模式，因此我们将为 License Hub 选择断开连接模式。我们将从 License Hub 下载注册文件，上传到 Avi Cloud Console，然后下载激活文件并将其导入到 License Hub。

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

#### 接入端点并分配许可证

正如前面所讨论的，端点可以是 NSX (vDefend) Manager（9.1 及以上版本）、vDefend SSP 和 AVI（32.1.1 及以上版本）。我们导航至 Licensing -> Endpoint Management 来登记我们的 NSX Manager 端点。

![图片](img_023.webp)

在登记过程中，我们需要端点的 API / Ingress 证书详情，以便与 License Hub 建立信任关系。对于 NSX Manager 端点，这将是 Rest VIP / Cluster VIP 证书。

![图片](img_024.webp)

在登记过程中，我们还会将许可证分配给 NSX Manager 端点。

![图片](img_025.webp)

我们登录到 NSX Manager，确认许可证是否已更新。

![图片](img_026.webp)

#### 切换注册模式

在注册模式之间切换也是可行的。即从 Disconnected（断开连接）模式切换到 Connected（已连接）模式，反之亦然。

![图片](img_027.webp)

![图片](img_028.webp)

#### License Hub 备份与恢复

License Hub 2.0 支持对 License Hub 服务进行备份与恢复。这仅用于灾难恢复目的，这意味着我们可以将备份恢复到新的 License Hub，但不能在同一设备上恢复到过去的某个时间点。Avi Cloud 注册详情不会被备份，成功恢复后我们需要在 Avi Cloud Console 中重新注册新的 License Hub。

导航至 Lifecycle Management -> Backup and Restore

![图片](img_029.webp)

仅支持 SFTP / SCP 目标作为有效目的地。

![图片](img_030.webp)

![图片](img_031.webp)

如有需要，还可以配置定期计划。

好的，以上涵盖了 vDefend License Hub 2.0 的全新部署（Greenfield），但对于已运行 License Hub 5.1.2 (1.0) 并计划迁移到 License Hub 2.0（因为 5.1.2 已弃用）的现有环境（Brownfield）又该如何处理呢？

在<strong>[下一章](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-2-transitioning-from-license-hub-5-1-2-to-2-0/)</strong>中，我们将详细介绍从 5.1.2 版本过渡到 2.0 版本的逐步过程。敬请关注！

希望本文能对您有所帮助。感谢阅读！！！

继续阅读？本系列的其他章节如下：

<strong>第 2 部分：</strong> <strong>从 License Hub 5.1.2 过渡到 2.0</strong>
https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-2-transitioning-from-license-hub-5-1-2-to-2-0/

![图片](img_001.webp)
