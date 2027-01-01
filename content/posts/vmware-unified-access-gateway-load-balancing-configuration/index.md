---
title: "VMware Unified Access Gateway 负载均衡配置"
date: 2019-07-06T19:55:50
lastmod: 2019-07-06T19:55:50
categories:
  - "virtual-desktop"
tags: ["UAG", "负载均衡", "配置"]
---

本文基于 VMware Cloud on AWS 上的 Horizon 部署。在本文中，我假设 UAG 和 Connection Server（CS）托管在 VMware Cloud on AWS SDDC 上，并利用原生 AWS Elastic Load Balancer（ELB）对 UAG 和 CS 会话进行负载均衡。

<strong>用户访问场景：</strong>外部用户通过 AWS IGW 访问 AWS 面向互联网的 ELB（2），访问请求被重定向到托管在 VMC SDDC 上的 UAG（3）。UAG 将请求转发到前端为托管在 VMC SDDC 上的 CS 的内部 ELB（4），内部 ELB 将请求转发到其中一个 CS（5）。最后，CS 对用户进行身份验证并分配桌面（6）。

![图片](img_001.webp)

注意：在上述场景中，Horizon 协议流量通过 AWS 网关路由。但是，桌面的互联网流量通过 VMware Cloud on AWS SDDC 互联网网关路由到公共互联网。

请按照 [Doc VMware 文档](https://docs.vmware.com/en/Unified-Access-Gateway/3.5/com.vmware.uag-35-deploy-config.doc/GUID-F5CE0D5E-BE85-4FA5-BBCF-0F86C9AB8A70.html)进行 UAG 部署，并参阅我的另一篇文章了解 [AWS Elastic Load Balancer（ELB）部署和配置](https://www.sharingforbetter.net/aws-elastic-load-balancer-for-horizon-on-vmc-deployment)。部署 UAG 和 ELB 后，请按照以下步骤操作。

1. 登录 UAG 管理控制台（admin/password），然后选择 Configure Manually。

![图片](img_002.webp)

2. 在 General Settings 部分，选择 <strong>show</strong>Edge service settings>，点击 Horizon Settings 右侧的齿轮图标，按如下所示进行配置，并 <strong>Save</strong> 配置。

![图片](img_003.webp)

在我的测试环境中，我使用面向互联网的 ELB DNS 名称作为 Blast 和 Tunnel External URL。对于生产环境，您可以使用 AWS Route 53 服务，并针对外部 ELB DNS 名称创建域 CNAME 记录，即 vdi.yourcompany.com。

3. 保存配置后，Edge <strong>Service settings</strong> 下的 <strong>Horizon Settings</strong> 状态将变为绿色，如下所示。

![图片](img_004.webp)

4. 面向互联网的 ELB 后面有 2 个 UAG。您应对环境中存在的所有 UAG 遵循与上述相同的步骤。

![图片](img_005.webp)

## 负载均衡测试

<strong>测试场景：</strong>2 个用户从公共互联网登录 Horizon 桌面。会话被分配给不同的 UAG 和 Connection Server。

<strong>UAG 会话：</strong>用户的会话位于 2 个不同的 UAG 中。

![图片](img_006.webp)

<strong>Connection Server 会话：</strong>用户的会话位于 2 个不同的 Connection Server 中。

![图片](img_007.webp)

![图片](img_008.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/vmware-unified-access-gateway-configuration/)
