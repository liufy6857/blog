---
title: "使用 VMware NSX-T 2.4 为 RDSH 实现基于身份的防火墙"
date: 2019-11-20T14:45:00.000-05:00
lastmod: 2019-11-20T16:32:49.097-05:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "分布式防火墙", "身份防火墙", "RDSH", "安全"]
---

在博客停更很长一段时间之后，我回来分享我对 VMware NSX Datacenter 的实践经验。今天，我们来讨论上下文感知的微分段（Context-Aware Micro-Segmentation），具体是通过实施 NSX 基于身份的防火墙（NSX Identify-based Firewall，IDFW）功能来实现。IDFW 允许管理员创建基于 Active Directory 用户的分布式防火墙（DFW）规则。它可用于虚拟桌面（VDI）或远程桌面会话（支持 RDSH）。

本文介绍如何配置 NSX Datacenter 与 IDFW，以允许用户通过远程桌面会话主机（RDSH）系统访问特定应用。

###

## 拓扑

首先，让我们看一下实验拓扑。

![图片](img_001.webp)

- 我们有两（2）个用户：来自 HR 团队的 Bob 和来自 DevOps 团队的 Charlie。两人都使用同一台远程桌面主机，通过 HTTP 和 HTTPS 访问各自的应用 IceHRM 和 Planespotter。
- 在网络方面，我们有一个 NSX Tier0 Gateway，连接到：

## IDFW 流程

下图展示了各组件之间的交互。

![图片](img_002.webp)

1. 首先，NSX Management 必须与 AD 域控制器同步，以便访问 AD 组：HR 和 DevOps 组。
2. 用户登录到 RDSH 虚拟机。
3. 用户通过打开浏览器并访问应用 URL 来发起网络连接。
4. 每次用户登录 RDSH 时，thin agent vmtool 都会向 ESXi 虚拟机监控程序中的 Context Engine 发送一个事件，包含连接信息和身份信息。
5. Context Engine 将这些信息转发给驻留在虚拟机监控程序中的 NSX 分布式防火墙（DFW），以执行任何适用的规则。
6. 对于首次连接，Context Engine 将连接信息和身份信息发送给 NSX Manager。

## 技术要求

- 实验环境中我们使用 NSX-T 2.4。
- Microsoft Active Directory Windows Server 可以是 2008/2012/2012R2 —— 这里我使用 2012 R2。
- Microsoft Remote Desktop Windows Server 可以是 2012R2/2016 —— 这里我使用 2012 R2。
- 在 Microsoft Remote Desktop Windows Server 上完整安装 VMware Tools 10.3.10 或更高版本（包括 NSX File Introspection driver、NSX Network Introspection driver、VMCI driver）。
- 在 Remote Desktop Windows Server 上安装 Remote Desktop Service 角色。
- 在 NSX Manager、AD 域控制器和 RDSH 上配置相同的 NTP 服务器。

## 配置

现在让我们在 NSX Manager 上进行配置。

### 1. 启用 IDFW

下图展示了如何在特定集群上启用 IDFW 功能。请确保在应用和 RDSH 所在的计算集群上启用 IDFW。

### ![图片](img_003.webp)

### 2. 添加 AD 域控制器

为了允许用户根据其 Active Directory 配置文件访问特定应用，NSX Manager 必须与 AD 域控制器通信。

![图片](img_004.webp)

注意：

- 第 6 步 —— <strong>Base Distinguished Name</strong> 的格式必须为 "DC=ovn,DC=local"
- 第 8 步 —— 无需更改默认的 LDAP 端口，并使用 AD 凭据。

### 3. 检查 AD 连接与同步

要验证 NSX Manager 与 AD 域控制器之间的通信，你可以检查：

1. 网络侧（network side）的连接状态。
2. 应用侧（application side）的同步状态。

![图片](img_005.webp)

###

### 4. 创建 AD 安全组

完成 AD 同步后，你现在可以基于 AD 组信息创建安全组。在下图中，你可以看到 "DEVOPS" 组已经可用。

![图片](img_006.webp)

在我的案例中，我创建了：

- 基于 AD 组的两（2）个安全组：<strong>DevOps-Users-SG</strong> 和 <strong>HR-Users-SG</strong>。
- 基于虚拟机名称以标识应用的两（2）个安全组：<strong>DevOps-Apps-SG</strong> 和 <strong>HR-Apps-SG</strong>。
- 基于 NSX 标签（Tag）和范围（Scope）以标识 RDSH 的一个（1）安全组：<strong>RDSH-Machine-SG</strong>
- 可选 —— 基于 NSX 范围以标识环境的两（2）个安全组：<strong>Prod-Environment</strong> 和 <strong>Dev-Environment</strong>（下图未显示 —— 其目的是阻止 Dev 与 Prod 环境之间的任何通信）

### 5. 创建防火墙规则

最后，是时候基于上一步创建的安全组来创建防火墙规则了。

![图片](img_007.webp)

对于这两个应用，这些防火墙规则背后的逻辑如下：

1. 允许从 AD Users 组访问特定应用。这里我们使用了 IDFW 功能。我将其应用于 RDSH-Machine-SG 和 X-Apps-SG。
2. 允许从 RDSH 访问特定应用。这是从 X-Apps-SG 获取响应所必需的。此防火墙规则仅应用于 X-Apps-SG，否则所有用户都将能够访问 X-Apps-SG。
3. 允许特定应用向外部通信。应用于 X-Apps-SG。
4. 丢弃所有未指定的流量。应用于 RDSH-Machine-SG 和 X-Apps-SG。

## 验证

如预期所示，HR 团队的用户 Bob 只能访问 HR 应用（172.16.100.100）。用户 Charlie 也只能访问 DevOps 应用（172.16.100.101）。我们通过 RDSH 用例演示了 IDFW 的能力。

![图片](img_008.webp)

## 排障

为了深入排查，以下是一些用于排障的命令。

### 控制平面：

1. 登录 NSX Manager，进入 Security 和 Distributed Firewall 部分，在特定防火墙规则上启用日志。
2. 在 Advanced UI 中，进入 Security 和 Distributed Firewall 部分，打开特定部分，你应该能够看到防火墙规则 ID。该防火墙规则 ID 在数据平面中用于识别被命中的防火墙规则。

![图片](img_009.webp)

### 数据平面：

下面，你可以看到 AD 域控制器与 ESXi 虚拟机监控程序之间的对应关系。它们使用相同的安全标识符（SID）来标识 AD 用户组。

![图片](img_010.webp)

此外，如果你想查看实时日志并验证命中了哪条防火墙规则，可以在 ESXi 服务器上使用命令：<strong>tail -f /var/log/dfwpktlogs.log</strong>。

我要感谢我们的 NSX/EUC 专家 Geoff Wilmington 在排障部分给予的帮助，以及 Erik Hinderer 就同一主题所写的精彩博文，其中包含更多 NSX 部署细节。请参阅下面的参考资料。

如果你有任何问题或意见，欢迎随时联系我。

## 参考资料

- NSX-T 2.4 关于 IDFW 的官方文档：https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.4/administration/GUID-281FD887-8AB2-4D4D-841E-DF02065F3E97.html
- 开源 HR 应用 IceHRM： [https://icehrm.com](https://icehrm.com/)
- 开源 DevOps 应用 PlaneSpotter： https://github.com/yfauser/planespotter
- Erik 的博客： http://virtuallyread.com/deploying-vmware-nsx-t-identity-firewall-on-vlan-backed-networking-without-an-overlay/
