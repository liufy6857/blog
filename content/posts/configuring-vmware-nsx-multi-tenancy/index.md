---
title: "配置 VMware NSX 多租户"
date: 2023-05-16T17:20:04Z
lastmod: 2023-05-16T17:20:04Z
categories:
  - "network"
tags: ["VMware", "NSX", "多租户"]
---

## 概述

多租户（Multi-tenancy）是指向彼此完全隔离的多个租户提供 NSX 网络和安全服务的能力。每个租户还将拥有自己的 RBAC 配置，并且可以分配配额以限制租户内可创建的对象数量。多租户是 NSX 中一项期待已久的功能，它不仅使服务提供商，而且使最终客户能够在同一个 NSX 实例上提供针对部门/团队级别量身定制和限定范围的 NSX 服务，而以往这只能通过为每个租户/部门部署不同的 NSX 实例来实现。

NSX 中的多租户是通过创建 NSX 项目（Project）来实现的，其中每个项目代表一个网络和安全资源的逻辑容器（租户），每个项目都可以拥有自己的一组用户、分配的权限和配额。多租户具有不同的用例，例如提供网络即服务（Networking as a Service）、防火墙即服务（Firewall as a Service）等。

多租户功能自 VMware NSX 4.1 开始在 NSX UI 中引入，它使用两层数据模型：第一层称为 Infra 层（称为 Default 空间），Default 空间包含非隔离对象，Enterprise 管理员和其他非项目成员的系统级用户可以访问。简而言之，Default 视图包含不属于任何项目的 NSX 对象。另一个数据模型称为 Org 模型（分支），项目（租户）在其下配置其资源，这意味着每个租户（项目）也将拥有一个子 Infra 分支，其中仅包含为该项目（租户）创建并对其可用的对象。

下图是本博文中使用的实验室环境的参考架构

![图片](img_001.webp)

## 实验清单

对于软件版本，我使用了以下配置：

- VMware ESXi 8.0
- vCenter Server 版本 8.0
- VMware NSX 4.1.0
- VMware Antrea 1.6.0
- 用于 Ingress 配置的 VMware NSX ALB (Avi) AKO。
- 作为后端存储系统的 TrueNAS 12.0-U7。
- 用作实验室骨干路由器、NTP 和 DHCP 服务器的 VyOS 1.3。
- 作为 Linux 跳板机的 Ubuntu 20.04 LTS。
- 作为 DNS 服务器的 Windows Server 2019 R2 Standard。
- 作为 UI 跳板机的 Windows 10 Pro。
- 3 台 Ubuntu 18.04 虚拟机，分别充当 1 个 Kubernetes 控制器和 2 个节点。

对于虚拟主机和一体机规格，我使用了以下配置：

- 3 台虚拟化 ESXi 主机，每台配备 12 个 vCPU、2 块网卡和 128 GB 内存。
- 配备 2 个 vCPU 和 24 GB 内存的 vCenter Server Appliance。
- NSX Manager 中型一体机（medium appliance）

## 部署工作流程

在这篇文章中，我将部署一个包含两个租户（项目）Prod 和 Dev 的 NSX 多租户环境，并最终向这两个租户演示 DFW 即服务（DFW as a Service）方案。部署工作流程如下列步骤所示：

- 添加项目 Web 和 Dev，为这两个项目创建并分配两名管理员用户。
- 在两个项目上定义并应用配额限制，以限制 DFW 资源消耗。
- 为 prod 和 dev 项目下的虚拟机创建网段（Segments）、安全组。
- 在两个租户（项目）内创建并验证 DFW 规则。

### 添加项目 Web 和 Dev 并创建项目级管理员

在 NSX UI 中，我们将添加两个项目 p-prod 和 p-dev。为此，请登录 NSX UI，在标有“<strong>Default</strong>”的项目切换下拉菜单中点击它并选择 <strong>Manage</strong>

![图片](img_002.webp)

![图片](img_003.webp)

<strong>注 I：</strong>在选择 Edge 集群时，连接到这些 Edge 的 Overlay 传输区域必须是 NSX 实例中定义的默认传输区域，因此需要确保所使用的 Overlay TZ 标记为默认值（default）

![图片](img_004.webp)

<strong>注 II</strong>：短日志标识符（short log identifier）在排错过程中非常重要，因为它将被添加为与该项目相关的所有日志的标签。

点击 <strong>SAVE</strong> 创建 p-prod 项目，接着我们需要将 p-prod-admin 用户创建为本地用户（Local User），然后将其作为项目管理员分配给 p-prod 项目。在 NSX UI 中导航至 <strong>System</strong> > <strong>User</strong> <strong>Management</strong> > <strong>Local Users</strong> 并点击 <strong>ADD</strong>，随后您需要添加并激活要在项目中使用的用户（在本例中名为 p-prod-admin）

![图片](img_005.webp)

返回至 Manage projects 视图，点击项目旁边的 3 个点并选择 edit，然后点击 set 开始向项目中添加用户

![图片](img_006.webp)

在下一个窗口中，点击 <strong>ADD ROLE ASSIGNMENT</strong> 并选择 Local User（忽略我下方截图中的蓝色警告）

![图片](img_007.webp)

指定我们在前几步中添加的本地用户名 (p-prod-admin)，然后点击 <strong>Set</strong> 为该用户分配项目管理员角色

![图片](img_008.webp)

选择 Project Admin 角色，然后点击 <strong>Apply</strong>

![图片](img_009.webp)

重复上述步骤以创建用户 p-dev-admin、项目 p-dev，并将项目管理员角色分配给 p-dev-admin。最终的项目视图如下所示

![图片](img_010.webp)

### 为项目分配 DFW 配额限制

在接下来的步骤中，我们将为这两个项目分配配额限制，以便任何用户都无法创建超过 10 条 DFW 规则。在项目下拉菜单中点击 <strong>Manage</strong> 并选择 <strong>Quotas</strong>，然后点击 <strong>ADD</strong> <strong>QUOTA</strong>

![图片](img_011.webp)

定义配额名称以及分配给哪个项目，然后点击 <strong>Set</strong> 设置配额限制

![图片](img_012.webp)

在 objects 下选择 <strong>Distributed Firewall Rules</strong> 并将上限设置为 10，点击 <strong>ADD</strong>，然后点击 <strong>APPLY</strong>

![图片](img_013.webp)

重复相同操作为 p-dev 分配 DFW 规则配额

![图片](img_014.webp)

### 为 prod 与 dev 项目下的虚拟机创建分段和安全组

在本节中，除安全资源（安全组）外，我们还将创建项目级网络资源（T1 和逻辑分段）。使用我们之前创建的用户 p-prod-admin 登录 NSX Manager UI：

![图片](img_015.webp)

在上方截图中，您可以看到用户 p-prod-admin 只能看到项目范围内的受限视图，现在我们导航到 Networking，看看 p-prod-admin 可以创建和修改哪些可用对象

![图片](img_016.webp)

从上方截图中可以看出，项目管理员只能在每个项目中创建 T1 和逻辑分段，无法创建 T0 或 VRF（这些由所有项目共享并由企业管理员管理）。

现在我们创建一个名为 p-prod-T1 的 T1 和一个名为 p-prod-LS 的逻辑分段

![图片](img_017.webp)

点击 <strong>SAVE</strong>，然后导航至 <strong>Segments</strong>，创建 p-prod-LS 并将其连接至 p-prod-T1

![图片](img_018.webp)

现在，我切换到 vCenter 并将 prod 虚拟机连接到 p-prod-LS，请注意下方截图中基于项目的逻辑分段与“默认”空间逻辑分段的 NSX 端口组 ID：

![图片](img_019.webp)

基于项目的对象在其对象路径中会包含 <strong>/orgs/default/projects/</strong><em><project name></em>，而非项目对象（全局）将具有默认引用路径 <strong>/infra</strong>。

以 p-prod-admin 身份返回 NSX UI，在 <strong>Inventory</strong> 窗格中点击 Groups 并点击 <strong>ADD GROUP</strong> 添加一个名为 Prod-VMs 的通用安全组，我基于包含“prod”的虚拟机名称设置了组成员资格标准

![图片](img_020.webp)

![图片](img_021.webp)

对项目（租户）p-dev 重复相同操作

### 在两个租户（项目）内创建并验证 DFW 规则

最后一步，我创建了一个名为 prod-dfw-policy 的 DFW 策略，该策略仅允许通过 SSH 访问生产项目中的虚拟机，并且仅允许这些虚拟机之间进行 HTTP 通信。以下是 p-prod 项目视图下该 DFW 策略的外观

![图片](img_022.webp)

为了验证上述 DFW 策略，我通过 SSH 连接到 ProdVM（IP 172.160.120.20），并尝试 ping 我的 WebProd 虚拟机（172.160.120.10）。由于上述 DFW 不允许 ICMP，此操作应该会失败；然后我通过 HTTP 访问同一台虚拟机，此操作应该成功并显示欢迎页面：

![图片](img_023.webp)

如果需要，对 Dev 项目重复相同的操作。

希望这篇博文对您有所帮助！
