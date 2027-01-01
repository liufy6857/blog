---
title: "使用 VMware vDefend 将微分段扩展至非 VCF 裸机工作负载"
date: 2026-10-12T21:52:45Z
lastmod: 2026-10-12T21:52:45Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "微隔离", "NSX", "VCF"]
---

![图片](img_001.webp)

随着我们使用 VMware Cloud Foundation (VCF) 实现基础架构现代化并借助 VMware vDefend 保障其安全，一个常见的挑战随之浮现——如何保护仍托管在独立裸机服务器或非 VCF 环境中的应用程序工作负载。VMware vDefend 通过将其微隔离能力扩展到 VCF 边界之外，有效填补了这一空白。

从 5.1 版本开始，vDefend Security Services Platform 引入了裸机安全（Bare Metal Security），为物理基础架构带来了可扩展的第 2 至 4 层微隔离。借助此功能，我们能够针对非 VCF 裸机工作负载强制实施分布式防火墙 (DFW) 策略，并直接通过用于虚拟机和 VKS 工作负载的同一个 vDefend 控制台管理这些策略。请注意，此功能需要 VCF 9.0 或更高版本，且仅在部分受支持的操作系统版本上可用。

在本文中，我们将深入探讨高阶架构、分步部署过程以及裸机安全策略的配置。

让我们开始吧：

#### 裸机安全架构组件

下图展示了裸机安全所涉及组件的高阶架构图：

![图片](img_002.webp)

我们来讨论一下这些组件的作用：

- <strong>Bare Metal Orchestrator (BMO)：</strong> 该组件作为管理平面，负责裸机代理的生命周期管理。一个 Bare Metal Orchestrator 实例作为 Pod 部署在 SSP 中。
- <strong>Bare Metal Controller (BMC)：</strong> 该组件作为控制平面。它负责将裸机服务器清单与 SSP 和 NSX Manager 进行同步、向裸机服务器下发 DFW 策略，并接收策略实施和实现状态。Bare Metal Controller 在 SSP 中部署为一个 3 节点集群，每个控制器节点管理一定数量的裸机服务器，如下所示：

![图片](img_003.webp)

- <strong>Bare Metal Agent：</strong> 这是部署在裸机服务器上的 BMS 代理软件包。它负责接收来自 BMO 和 BMC 的配置、在数据平面中转换并实施安全策略，并将流统计信息及性能指标流式传输回 SSP。

#### 在 SSP 中激活裸机安全

在本次操作演示中，我复用了[上一篇关于恶意软件防护与沙箱（Malware Prevention & Sandboxing）的系列博客](https://vxplanet.com/2026/10/05/distributed-malware-prevention-sandboxing-for-vcf-with-vmware-vdefend-part-2-deployment/)中的实验环境。当前的实验环境是一个采用统一整合架构（同时承担管理和计算角色）部署的 4 节点 VCF 9.1.1 集群。集群上已安装 vDefend Security Services Platform 5.2，并且 NSX Manager 实例已成功接入。

![图片](img_004.webp)

![图片](img_005.webp)

为了支持裸机安全，SSP 实例至少需要部署 5 个规格不低于 Large 的工作节点。

![图片](img_006.webp)

要激活该功能，请导航至 System -> Platform & Features -> Features -> Bare Metal Security 并激活该卡片（tile）。

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

激活裸机安全功能后，我们应该可以在 nsxi-platform 命名空间下的 SSP 中看到已部署的 Bare Metal Orchestrator 和 Bare Metal Controller Pod。

![图片](img_011.webp)

SSP 会自动将 Bare Metal Controller 实例注册到关联的 NSX Manager。

![图片](img_012.webp)

最后，我们应该能看到 SSP 控制台中的裸机安全管理界面（Bare Metal Security Management UI）已变为可用状态。

![图片](img_013.webp)

#### 下载注册令牌和安装程序

要将裸机服务器接入 SSP，我们需要代理安装程序和注册令牌。这些内容可以从 SSP 内的裸机服务器管理界面（Bare Metal Servers Management UI）中下载。请记下口令短语（passphrase），因为在接入过程中需要用到它。

![图片](img_014.webp)

![图片](img_015.webp)

接下来，我们将把这些文件传输到裸机服务器上进行安装。

![图片](img_016.webp)

#### 在裸机服务器上安装 BMS 安装程序代理

<strong>注意：</strong>出于演示目的，本文中使用的“<strong>裸机（Bare Metal）</strong>”服务器实际上是模拟物理硬件的虚拟机，它运行在受支持的操作系统版本上，所在网络未针对 NSX 进行准备。

在安装 BMS 代理并将裸机服务器接入 SSP 之前，请务必查阅官方文档，以获取裸机服务器安全所支持的操作系统列表。

<strong>https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/supported-operating-systems.html</strong>

让我们解压 BMS Installer 的 tar 归档文件，进入 vdefend-cli 目录并安装 BMS Installer 代理。这将在裸机主机上安装管理代理。我们还会将 CLI 二进制文件位置添加到 PATH 环境变量中，以便于从任何目录执行该 CLI。

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

#### 将裸机服务器接入 SSP

现在，我们将在裸机主机上安装 BMS 代理。此过程会将服务器注册到 SSP，并激活网络安全策略。

![图片](img_020.webp)

![图片](img_021.webp)

代理安装成功后，我们将验证代理与 Bare Metal Orchestrator、Bare Metal Controller 和 Metrics Manager 组件的连接情况。

![图片](img_022.webp)

现在我们应该可以在 SSP 中看到裸机服务器已成功注册。请注意，该服务器由 Bare Metal Controller 集群内的特定实例管理——如下面突出显示的内容，本例中为 <strong>controller-1</strong>：

![图片](img_023.webp)

由于 Bare Metal Controller 会将裸机服务器清单与 NSX Manager 进行同步，因此我们还会在 NSX 中看到该裸机服务器作为清单对象列出。

![图片](img_024.webp)

#### 为裸机服务器创建 DFW 策略

当我们把第一台裸机服务器接入 SSP 时，系统会自动创建一个默认的裸机服务器组（<strong>System_AllBMSGroup</strong>）。它还会为裸机服务器生成一条默认的全局 DFW 规则。

![图片](img_025.webp)

我们看到这些规则已在裸机数据平面中生效。

![图片](img_026.webp)

<strong>您注意到什么有趣的现象了吗？</strong>我们在数据平面中只看到了规则 ID 9 和 10 生效。其他规则呢，特别是那些“应用到（Applied-To）”字段设置为 ANY 的规则？答案是：<strong>要使某条规则在裸机服务器的数据平面中生效，“应用到（Applied-To）”字段必须显式设置为裸机组。</strong>

要创建我们自己的策略，首先需要构建一个自定义组。让我们为裸机服务器分配一个标签，并为其创建一个基于标签的动态组。

![图片](img_027.webp)

![图片](img_028.webp)

接下来，我们将为这台服务器编写一些特定规则。放置在“基础架构（Infrastructure）”类别下的以下规则（ID 1001）允许裸机服务器通过所需端口与 SSP 进行通信。

![图片](img_029.webp)

我们还对该裸机服务器应用了自定义的、特定于应用程序的微隔离规则，采用了默认拒绝（default-deny）的应用策略。

![图片](img_030.webp)

我们看到这些规则已在数据平面中成功生效。

![图片](img_031.webp)

![图片](img_032.webp)

<strong>但是，下面突出显示的策略无法用于裸机安全，因为其“应用到（Applied-To）”字段未设置为裸机组。</strong>

![图片](img_033.webp)

![图片](img_034.webp)

#### 裸机安全不支持的功能

截至 vDefend SSP 5.2 版本，裸机安全目前支持 2-4 层 DFW 规则。目前不支持带有 L7 上下文配置文件（context profile）的深度数据包检测（DPI）以及 IDPS。

有关详细列表，请参阅以下关于裸机安全不支持功能的官方文档：

[<strong>https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/unsupported-features-for-bare-metal-security-in-security-services-platform.html</strong>](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/unsupported-features-for-bare-metal-security-in-security-services-platform.html)

以上就是全部内容了！！！本文到这里就结束了。

希望本文对您有所帮助。

感谢阅读，我们下篇博文见。

![图片](img_001.webp)
