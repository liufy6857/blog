---
title: "在 Amazon AWS WorkSpace Core 上的 Omnissa Horizon 8（第 1 部分）"
date: 2025-03-26T05:15:48
lastmod: 2025-03-26T05:15:54
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 8", "Omnissa", "AWS", "部署"]
series: ["Horizon 8 on AWS WorkSpaces Core"]
series_order: 1
---

## 概述

Horizon on Amazon WorkSpaces Core 是指将虚拟桌面基础设施（VDI）解决方案 Omnissa Horizon 8 与 AWS 上完全托管的 VDI 基础设施服务 Amazon WorkSpaces Core 集成。

在本文中，我将说明 Horizon 8 on Amazon WorkSpaces Core 的先决条件和部署步骤。为便于阅读，我将本文分为第一部分和第二部分。第一部分将涵盖 Amazon VPC、网络、目录服务、IAM 角色、Omnissa Horizon 8 和统一访问网关（UAG）等的配置与安装。我还将介绍部署过程中可能遇到的一些问题及其解决方法，作为故障排除提示。在第二部分中，我将介绍如何导入映像/捆绑包以及部署桌面池。

在安装之前，正确配置 Amazon VPC、网络、IAM 角色/权限和安全规则始终至关重要，以便部署能够顺利进行。

## 架构设计

![图片](img_001.webp)

## Amazon VPC 和网络

在我的测试部署中，我按下图所示配置了 AWS VPC 和网络。我创建了 4 个子网，其中 Subnet01 用于 UAG DMZ，Subnet02 用于 DNS/域控制器等实用程序服务器，Subnet03 用于 Horizon 8 管理，Subnet04 用于 VDI 桌面池。

Subnet01-DMZ 指向互联网网关（iGW），因为它需要暴露于公共互联网，以便从外部网络访问 VDI 桌面。将安装 Horizon 8 Connection Server 的 subnet03 指向 NAT 网关，因为 Horizon CS 需要通过 NAT 网关与 [Amazon Workspace Gateways](https://docs.aws.amazon.com/workspaces/latest/adminguide/workspaces-port-requirements.html)（面向互联网但使用 AWS 骨干网络）通信，以获取 WorkSpaces Core 容量（即提供商）的映像/捆绑包和桌面工作负载。由于 VDI 池桌面需要访问互联网，我将 Subnet04-desktops 指向 NAT 网关。

![图片](img_002.webp)

## EC2 实例

我创建了 2 个具有静态私有 IP 的 EC2 实例。我强烈建议为用于 DNS、DC、CS、UAG 等管理组件的 EC2 实例配置静态 IP，这样以后就不会出现 DNS/网络相关的问题。其中一个 EC2 实例将用于 Horizon 8 Connection Server，另一个用于 DNS 和域控制器。我将域配置为“eucworld.net”。

域控制器 IP – 10.10.2.22

Connection Server IP – 10.10.3.22

![图片](img_003.webp)

## 开始部署

<strong>为 Amazon WorkSpaces 创建目录</strong>

1. 登录 AWS 控制台，导航到 WorkSpaces > [Directories] > [Create Directory]。

![图片](img_004.webp)

2. 选择 [Personal] 作为工作区类型，选择 [AWS Directory Service] 作为工作区设备管理方式。

![图片](img_005.webp)

3. 在“Unregistered directories in AWS Directory Service”部分选择 [Create Directory]。

![图片](img_006.webp)

4. 选择 [AD connector] 作为目录类型，然后选择 [Next]

![图片](img_007.webp)

5. 选择目录大小为 [Small]，然后选择 [Next]。

![图片](img_008.webp)

6. 选择适当的 VPC 和子网 > [Next]

![图片](img_009.webp)

7. 为 [organization name]、[Directory DNS name]、[Directory NetBIOS name]、[DNS IP addresses]、[Service account username and password] 指定您选择的名称/值 > [Next]。

![图片](img_010.webp)

![图片](img_011.webp)

8. 再次确认您的参数，然后选择 [Create Directory]

![图片](img_012.webp)

9. 已请求创建目录。它可能需要 8-10 分钟才能变为活跃状态。

![图片](img_013.webp)

10. 确认目录状态为 [Active]。

![图片](img_014.webp)

11. 选择您在上方创建的目录 > 注册您 VPC 的 [Subnets] > [Register]。

![图片](img_015.webp)

12. 确认目录状态现在为 [Registered]。目录设置已全部完成。

![图片](img_016.webp)

<strong><em>目录设置提示：</em></strong>

创建目录时，如果未允许 TCP/UDP 端口 53（DNS）、TCP 端口 389（LDAP）和端口 88 上的 TCP/UDP（Kerberos 身份验证）入站访问 DNS/AD 服务器，您可能会收到如下错误消息。您可以在 [doc.amazon.com](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_connector_getting_started.html#prereq_connector) 中找到更多详细信息。

”Configuration issues detected: DNS lookup for realm name failed for IP: 10.10.2.22, SRV record for LDAP does not exist for IP: 10.10.2.22, SRV record for Kerberos does not exist for IP: 10.10.2.22. Please verify existing configuration and retry the”。

![图片](img_017.webp)

<strong>创建 IAM 角色。此 IAM 角色将由 Connection Server 用于使用 Amazon WorkSpace API。</strong>

13. 在 AWS 控制台中，导航到 [IAM] > [Role] > [Create Role]。

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

14. 在受信实体部分，选择 [AWS Service] > [EC2] > [Next]

![图片](img_021.webp)

![图片](img_022.webp)

15. 导航到 [Add permissions] > 搜索 [AmazonWorkSpacesAdmin] 并勾选，对 [AmazonSSMDirectoryServiceAccess] 和 [AmazonSSMManagedInstanceCore] 执行相同操作 > [Next]。

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

16. 为 [Role name] 指定您选择的名称。就我而言，我指定了 [Horizon-CS-IAM] > 选择 [Create role]，并确认您已创建具有 3 项权限的角色。

![图片](img_026.webp)

![图片](img_027.webp)

![图片](img_028.webp)

17. 选择 [Add permissions] > [Create inline policy]。

![图片](img_029.webp)

18. 选择 [Jason] > 按如下所示将“Action”编辑为“workspace:DescribeWorkspaceimages”，将“Resource”编辑为“*” > [Next]。

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Action": "workspaces:DescribeWorkspaceimages",
            "Resource": "*"
        }
    ]
}
```

![图片](img_030.webp)

19. 为内联策略定义 [Policy name] > [Create policy]。我将名称定义为“workspacesDescribeWorkspaceimages”，但名称可以是您选择的任何名称 > [Create policy]。

![图片](img_031.webp)

<em>注意：您可以查阅 Omnissa [KB 文章](https://kb.omnissa.com/s/article/6000799)了解详细信息。</em>

20. 确认您已创建具有 4 项权限的 IAM，如下所示。

![图片](img_032.webp)

<strong>安装 Omnissa Horizon Connection Server</strong>

在安装 Connection Server 之前，请确保已将上述创建的 IAM 角色附加到 EC2 实例，并为计算机配置静态 IP。同时确保已将本地管理员密码设置为“Never Expire”，且 CS 计算机已加入域。

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

21. 运行 Omnissa Horizon Connection Server 安装程序，并按照屏幕说明操作。选择部署类型为 [AWS] > [Finish]。

![图片](img_037.webp)

![图片](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

![图片](img_041.webp)

![图片](img_042.webp)

![图片](img_043.webp)

![图片](img_044.webp)

<strong>通过 Omnissa Horizon Cloud Next-gen Service 激活许可证</strong>

激活 Horizon 许可证主要有两种方式：SAAS 订阅许可证和定期-永久许可证。在我的测试环境中，我使用 SAAS 订阅进行激活。要激活 SAAS 订阅有两种方法：部署 Horizon Edge 或无 Edge 激活。由于这是我的测试环境，我选择无 Edge 激活，其有效期为 90 天。如果您是生产环境部署，我建议使用 Horizon Edge 激活，它可以提供永久激活。使用 Horizon Edge，您还可以受益于 Horizon 基础设施监控以及 Omnissa Workspace One Intelligence 功能，例如 Intelligence Dashboard、DEX 等。

22. 使用“https://<CS FQDN\admin”访问 Horizon Connection Server 管理门户，并使用 Horizon 管理员用户名和密码登录。

![图片](img_045.webp)

23. 您将看到“许可和使用情况”页面 > 选择 [ACTIVATE] > [SAAS subscription license]

![图片](img_046.webp)

![图片](img_047.webp)

24. 确认您已登录 Horizon Universal Console，且使用的是用于许可的正确组织 > [Next] > [START ACTIVATION]

![图片](img_048.webp)

![图片](img_049.webp)

25. 您将被重定向到 Omnissa Workspace One Cloud 门户。使用您的 Omnissa customer connect 凭据登录。

![图片](img_050.webp)

![图片](img_051.webp)

26. 在 Horizon Cloud Universal Console 页面左侧窗格中选择 [Subscriptions] > [Activate License]。如果许可证激活成功，您将看到绿色横幅。

![图片](img_052.webp)

![图片](img_053.webp)

27. 许可证成功激活后，您将自动重定向回 Horizon Connection Server 管理控制台。同时确认许可证已在 Horizon 管理控制台中成功激活。

![图片](img_054.webp)

注册 Amazon WorkSpaces Core 作为容量提供商

28. 导航到 Horizon 管理控制台左侧窗格中的 [Servers] > [Capacity Providers] > [ADD]。

![图片](img_055.webp)

29. 在提供商类型中，从下拉列表选择 [Amazon WorkSpaces Core] > 为您的提供商指定 [Display Name] > 从下拉列表选择 AWS [Region] > [OK]。

![图片](img_056.webp)

注意：如果 Connection Server 安装在 EC2 实例之外，则必须使用 IAM 用户提供带有访问密钥的长期凭据。

![图片](img_057.webp)

30. 确认您的提供商已成功添加。

![图片](img_058.webp)

容量提供商注册提示：

在添加 Amazon WorkSpaces Core 作为容量提供商时，您可能会看到错误“Invalid access to the capacity provider”。可能有两个原因：Connection Server EC2 计算机没有适当的 IAM 角色，或者没有互联网出站访问。正如我在本文开头 VPC/网络部分所提到的，我们需要在 Connection Server EC2 计算机所在的子网前方放置 NAT 网关。另一种方法是为 Connection Server EC2 计算机本身分配公共 IP，但从安全角度来看，这不是最佳实践。

![图片](img_059.webp)

<strong>统一访问网关（UAG）部署</strong>

有关在原生 AWS 云上部署 UAG 的步骤，请参阅我之前的[博客文章](https://www.sharingforbetter.net/deploying-unified-access-gateway-in-aws-ec2-instance/)。

[RETURN TO TOP](https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/)
