---
title: "在 AWS 上以中心辐射（Hub-and-Spoke）架构部署 Horizon 8"
date: 2026-08-31T05:56:11
lastmod: 2026-08-31T05:56:13
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 8", "AWS", "网络", "架构设计"]
---

将虚拟桌面工作负载迁移到 AWS 的组织通常希望保留其现有的身份服务、安全策略和运维控制。本设计提出了一种可扩展的方法，用于在 AWS 上部署 Omnissa Horizon 8，同时将 Microsoft Active Directory 和 DNS 保留在客户数据中心作为权威来源。

该架构使用 AWS Direct Connect 实现私有混合连接，使用集中的 hub VPC 承载 Horizon 管理平面，并为桌面工作负载使用单独的 spoke VPC。AWS Transit Gateway 在 hub、spoke 与本地网络之间提供受控路由。每个 spoke VPC 中都部署了一个 AWS Directory Service AD Connector，供必须针对现有目录进行身份验证的兼容 AWS 服务使用。

![图片](img_001.webp)

## 架构概述

该设计将管理服务与桌面容量分离：

- <strong>客户数据中心</strong>仍是 Active Directory、DNS、用户、组、计算机帐户和组策略的记录系统。
- <strong>AWS Direct Connect</strong> 提供从客户网络到 AWS 的私有连接。
- <strong>Hub VPC</strong> 承载完整的 Horizon 管理平面和共享运维服务。
- <strong>Spoke VPC</strong> 承载 Horizon 虚拟桌面、应用主机以及跨两个可用区部署的 AD Connector。
- <strong>AWS Transit Gateway</strong> 连接 hub 和 spoke VPC，并提供集中式路由控制。

这种分离建立了清晰的安全边界，并使桌面容量能够独立于管理层进行扩展。

## 客户数据中心与混合连接

客户现有的 Active Directory 和 DNS 服务保留在本地。AWS 中的 Horizon 管理服务器和 Windows 桌面工作负载需要可靠、双向地访问域控制器，以进行 DNS、Kerberos、LDAP、域加入、组策略及其他 Active Directory 操作。

在本设计中，AWS Direct Connect 是主要的混合连接路径。对于生产环境，应根据所需的可用性目标，在 Direct Connect 位置、连接、虚拟接口和客户路由器层面设计冗余能力。

Direct Connect 网关可以通过传输虚拟接口与 Transit Gateway 关联，从而使本地网络能够访问所连接的 hub 和 spoke VPC。路由通告必须包含本地目录网络和所有相关的 VPC CIDR 范围。返回路由同样重要：本地网络必须具有返回每个需要访问目录的 hub 和 spoke 子网的路由。

## Hub VPC：Horizon 管理平面

Hub VPC 包含共享的 Horizon 和运维组件。这些服务应分布在至少两个可用区中：

- Horizon Connection Server
- Unified Access Gateway
- 内部和外部负载均衡器（根据需要）
- Route 53 Resolver 出站端点
- 监控、日志记录和管理服务

Connection Server 代理会话并管理 spoke VPC 中的桌面池。当需要此类访问模式时，Unified Access Gateway 为外部用户提供安全的边缘访问。负载均衡器将连接分发到冗余的服务实例。

Amazon Route 53 Resolver 出站端点将客户 Active Directory DNS 命名空间的查询转发到本地 DNS 服务器。Resolver 规则可以与 spoke VPC 共享，从而使桌面和支持工作负载一致地解析同一企业命名空间。

集中式监控应捕获系统健康状况、身份验证失败、网络流信息、Horizon 服务事件和基础设施指标。运维访问应使用受控的管理路径，而不是将管理服务直接暴露到互联网。

## Spoke VPC：桌面工作负载隔离

每个 spoke VPC 专用于桌面容量，并包含：

- Horizon 虚拟桌面
- 已发布应用程序或应用主机服务器
- 跨两个可用区部署的 AD Connector

Spoke 可以代表不同的业务部门、环境、安全分类或扩展域。此模型限制了路由或安全策略变更的影响，并使容量、归属和成本分配更易于管理。

默认情况下应禁用 spoke 到 spoke 的通信。Spoke 仅需要通往已批准 hub 服务和本地网络的路由。只有在存在有文档记录的工作负载依赖关系时，才应引入额外的连接。

## AD Connector 的作用

AD Connector 是一个目录网关，它将来自兼容 AWS 应用程序和服务的身份验证请求转发到客户现有的 Active Directory。目录数据保留在客户的域控制器上，不会复制到 AWS 中。

在此架构中，每个 spoke VPC 中都会创建一个单独的 AD Connector，并跨不同可用区中的两个子网进行部署。创建时会配置本地 DNS 或域控制器地址，连接器子网必须能够通过 Transit Gateway 和 Direct Connect 访问这些地址。

AD Connector <strong>不会</strong>取代 Horizon 所需的 Active Directory 连接。Horizon Connection Server、已加入域的桌面和应用主机仍直接与相应的域控制器和 DNS 服务器通信。连接器仅供明确支持 AWS Directory Service 集成的 AWS 服务使用。

## 流量

该架构包含三类主要流量：

1. <strong>网络连接：</strong>Direct Connect 在客户网络与 AWS 之间传输流量。Transit Gateway 在 hub、spoke 和本地前缀之间路由已批准的流量。
2. <strong>目录和 DNS 流量：</strong>Horizon 管理服务器、桌面、应用主机、Route 53 Resolver 端点和 AD Connector 访问本地 DNS 服务器和域控制器。
3. <strong>Horizon 控制流量：</strong>hub 中的 Connection Server 与 spoke VPC 中的 Horizon Agent 和工作负载通信。用户显示协议流量遵循为内部和外部访问所选的 Horizon 设计。

安全组、网络 ACL、本地防火墙和 Transit Gateway 路由表必须双向允许所需的流量。端口规则应基于实际使用的 Horizon 版本、显示协议、Active Directory 要求和管理工具，而不是宽泛的允许列表。

## Transit Gateway 路由与分段

AWS Transit Gateway 充当中央网络传输枢纽。单独的 Transit Gateway 路由表可以实施分段：

- <strong>Hub 路由表</strong>包含通往已批准 spoke CIDR 和本地网络的路由。
- 每个 <strong>spoke 路由表</strong>包含通往所需 hub 服务和本地目录网络的路由。
- 除非明确需要，否则省略 spoke 到 spoke 的直接路由。
- 通过 Direct Connect 学习或通告的路由会被过滤为最小必要前缀。

此模型避免了不断增长的 VPC 对等连接网状结构，并让网络团队可以在一处管理连接策略。

## 可用性与运维注意事项

生产实施应解决以下问题：

- 跨多个可用区部署 Horizon 管理组件和负载均衡器目标。
- 根据业务恢复目标，使用冗余的 Direct Connect 连接。
- 在推出之前验证延迟、数据包丢失、DNS 解析、Kerberos、LDAP、域加入和组策略处理。
- 在适当的 Active Directory 站点和服务站点中定义目录客户端使用的每个 AWS 子网。
- 使用专用的 AD Connector 服务帐户，并建立凭据轮换流程。
- 使用具有代表性的身份验证需求测试 AD Connector 容量。
- 监控 Transit Gateway 路由、Direct Connect BGP 会话、Resolver 健康状况、Horizon 服务和桌面代理可用性。
- 使用最小权限的安全规则，并防止桌面 spoke 之间未经批准的横向流量。

## 部署顺序

1. 为 hub、spoke 和本地网络规划不重叠的 CIDR 范围。
2. 建立具有弹性的 Direct Connect 连接并验证双向路由。
3. 创建 Transit Gateway 挂接和分段路由表。
4. 为 Active Directory DNS 命名空间配置 Route 53 Resolver 转发。
5. 从每个计划的 hub 和 spoke 子网验证目录和 DNS 连接。
6. 在 hub VPC 中跨两个可用区部署 Horizon 管理平面。
7. 在每个 spoke VPC 中跨两个可用区部署一个 AD Connector。
8. 部署桌面和应用主机工作负载并将其加入域。
9. 应用安全控制、监控、备份和运维流程。
10. 在生产发布之前运行身份验证、代理、故障转移、性能和恢复测试。

## 结论

这种 hub-and-spoke 设计为 AWS 上的 Horizon 8 奠定了坚实基础。集中化管理平面简化了管理和安全控制，而隔离的 spoke VPC 则允许桌面容量按组织或工作负载边界进行扩展。Direct Connect 和 Transit Gateway 提供通往客户现有 Active Directory 的私有、集中式连接，从而保留既有身份和策略。

最重要的设计原则是将 AD Connector 视为受支持 AWS 服务的集成点——而不是 Horizon 服务器和 Windows 桌面所需的直接 DNS 和 Active Directory 连接的替代品。通过具有弹性的混合网络、精心设计的路由、Multi-AZ 部署以及经过测试的目录依赖关系，该架构可以支持安全且可扩展的企业 Horizon 环境。

## 参考资料

- https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/
- https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-workspace-core-part-ii/
- [AWS Transit Gateway 文档](https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html)
- [AWS Direct Connect 网关](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways.html)
- [AWS Directory Service：AD Connector](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_ad_connector.html)
- [AD Connector 入门](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_connector_getting_started.html)
- [AWS Well-Architected：首选 hub-and-spoke 拓扑](https://docs.aws.amazon.com/wellarchitected/2023-10-03/framework/rel_planning_network_topology_prefer_hub_and_spoke.html)
