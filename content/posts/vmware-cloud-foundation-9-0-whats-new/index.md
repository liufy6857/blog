---
title: "VMware Cloud Foundation 9.0 —— 有哪些新特性？"
date: 2025-08-30T11:51:44
lastmod: 2026-02-02T20:24:35
categories:
  - "virtualization"
tags: ["VCF", "VMware", "虚拟化", "云平台"]
params:
aliases:
  - "/posts/VMwareCloudFoundation9.0——有哪些新特性？/"
---
今天我们来聊一次跨度巨大的升级，也就是从 **VMware Cloud Foundation (VCF) 5.2** 迁移到 **VCF 9.0**。这不仅仅是版本号的变化，而是一次基础架构层面的重构。Broadcom 将 VCF 从一个由松散耦合的产品（vSphere、vSAN、NSX、Aria）组成的集合，转变成了一个**统一的平台**，旨在让本地环境拥有公有云般的体验。

下面我们从技术角度聊聊到底有哪些变化。

###### 1. 统一管理：“Fleet” 革命

在 VCF 5.2 中，我们经常需要在各个标签页之间来回切换——用 SDDC Manager 做生命周期管理，用 vCenter 管理虚拟机，用 Aria 做运维。这多少有些像各种界面的混合体。

**VCF 9.0** 通过一个**统一控制台（Unified Console）**解决了这个问题。

- **Fleet 概念：** 你不再孤立地管理“实例”，而是管理一个 **VCF Fleet**。这是一个单一的管理平面（VCF Operations 与 VCF Automation），能够控制分布在不同位置的多个 VCF 部署。
- **SDDC Manager 集成：** SDDC Manager 的功能正在合并进 **VCF Operations**。这意味着许可、证书管理和密码轮换现在都集中在一处。

###### 2. 计算 – 内存分层

我们都知道 DRAM 价格昂贵，VCF 9.0 中的 **基于 NVMe 的高级内存分层（Advanced Memory Tiering with NVMe）** 绝对是一大缓解。VCF 9.0 允许你将高速 **NVMe 驱动器**用作内存的第二层级。通过这种方式，我们可以把“冷”内存页卸载到高速 NVMe 存储上，同时把“热”数据保留在 DRAM 中，VCF 9.0 最高可实现 40% 的服务器整合率提升。

###### 3. **网络：使用 VPC**

VCF 9.0 将**虚拟私有云（Virtual Private Cloud，VPC）**这一构造推广为使用网络的主要方式。

- **自助式网络：** 在 5.2 中，创建复杂的网络分段往往需要向网络管理员提交“工单”。在 9.0 中，用户可以通过 VCF Automation 门户自助配置隔离的 VPC，内置安全、路由和负载均衡能力。
- **增强数据路径（Enhanced Data Path，EDP）：** 9.0 版本默认启用增强数据路径，为对数据包处理要求高的应用带来最高 **3 倍性能提升**。

###### **4. 存储：全局去重** **与统一存储仪表板**

- **全局去重：** VCF 9.0 引入了跨集群的集成式全局去重，与旧配置相比，每 TB 最多可降低 **46%** 的存储成本。
- **统一存储仪表板：** 不必再在 vCenter 和 Aria 之间来回切换查看存储健康状况，9.0 为 vSAN、SAN 和 NAS 的性能及容量预测提供了一块统一的视图面板（single pane of glass）。

###### 5. 许可：不再被密钥搞晕

还记得在 VCF 5.2 中要为 vSphere、vSAN 和 NSX 管理 15 个不同的许可证密钥吗？管理这么多密钥实在麻烦。

- **单一解决方案许可：** VCF 9.0 转向**许可证文件（License File）**体系。一个文件覆盖整个技术栈。你只需将其一次性加载到 VCF Operations 控制台，剩下的交给它处理。这种方式更干净、更简单，也难出错得多。

以上就是今天讨论的全部内容，尽量讲得简短扼要，后续博客中会深入探讨，并附带实验演示。
