---
title: "在 VMC 上部署 Horizon 时使用 AWS Elastic Load Balancer"
date: 2019-06-30T11:35:23
lastmod: 2019-06-30T11:39:44
categories:
  - "virtual-desktop"
tags: ["Horizon", "AWS", "负载均衡", "网络"]
---

VMC 上的 VMware Horizon 客户可以利用 AWS Elastic Load Balancer（ELB）对 Unified Access Gateway、Connection Server 和 App Volumes Manager 等进行负载均衡。要将 Horizon VMC 环境与 AWS ELB 集成，VMC SDDC 需要通过 xENI 与 AWS VPC 连接，并且 AWS VPC 与 VMC SDDC 子网之间需要在 Horizon 所需的端口/协议上实现双向网络可达。

![图片](img_001.webp)

在本文中，我将提供分步指导，介绍如何在 Horizon on VMC 环境中配置并集成 AWS ELB。

任务 #1：在 AWS VPC 上创建安全组

创建一个安全组，允许在协议/端口上所有必要的入站和出站流量。本文中的截图仅用于测试目的，因此生产环境的端口要求可能有所不同。有关 Horizon on VMC 部署的端口要求详情，请访问 VMware 网站。

![图片](img_002.webp)

![图片](img_003.webp)

任务 #2：为 ELB 创建目标组（TG）

在创建 ELB 之前，您必须创建一个 ELB 将指向的目标组。

![图片](img_004.webp)

![图片](img_005.webp)

注意：注册的目标 IP 是 Horizon Unified Access Gateway IP，Internet ELB 将指向这些 IP。

![图片](img_006.webp)

![图片](img_007.webp)

任务 #3：创建 AWS Application Load Balancer：

配置安全设置：您的 AWS 环境中至少应有 2 个公有子网。

![图片](img_008.webp)

对于面向互联网的 ALB，您必须应用证书。您可以使用 ACM 创建证书，或者如果已有证书则直接上传。

![图片](img_009.webp)

选择您在任务 #1 中创建的安全组

![图片](img_010.webp)

选择您在任务 #2 中创建的目标组

![图片](img_011.webp)

以下是您在创建目标组时先前注册的目标服务器 IP（UAG）。如果您在上一步中选择了现有目标组，这些 IP 将自动填充。

![图片](img_012.webp)

![图片](img_013.webp)

验证您的 ALB 已成功创建且状态为“active”。

![图片](img_014.webp)

任务 #4：Unified Access Gateway 配置：

转到您的 VMware Cloud on AWS vCenter 并打开 UAG 管理控制台。

![图片](img_015.webp)

将 ALB DNS 名称添加到 Blast external URL 和 Tunnel External URL，即 https://alb-dns-name:443。

![图片](img_016.webp)

确认 Edge Service Setting 下的 Horizon Settings 状态为绿色。

![图片](img_017.webp)

在此阶段：如果您已正确配置安全组、ELB、UAG 和 Connection Server，您应该能够使用 ALB 公有 DNS 名称从公共互联网访问 Horizon appblast portal。

![图片](img_018.webp)

[返回顶部](https://www.sharingforbetter.net/aws-elastic-load-balancer-for-horizon-on-vmc-deployment/)
