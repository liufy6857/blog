---
title: "使用 Microsoft 企业证书颁发机构配置 Horizon Cloud 下一代服务 TrueSSO"
date: 2023-11-27T07:39:07
lastmod: 2023-11-27T07:39:09
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "True SSO", "证书", "单点登录"]
---

VMware Horizon Cloud Service Next-gen（又称 Horizon Cloud Service v2）已在 2023 年 9 月版本中新增了基于 Microsoft Enterprise Certificate Authority (CA) 的 TrueSSO 功能。Horizon Cloud Service 第一代（又称 v1）中也提供类似功能。但这里的关键区别在于，第一代要求在客户环境中安装并配置 Horizon Enrollment Server，以在用户登录期间处理证书请求。在 Next-gen 中，不再需要 Horizon Enrollment Server。类似 Enrollment Server 的能力作为服务的一部分托管在 Horizon Cloud Next-gen 控制平面中。因此，这既减轻了管理员的负担，也降低了托管 Enrollment Server 所产生的成本。

在本文中，我将引导您完成使用 Microsoft CA 配置 TrueSSO 的步骤。

##### 先决条件：

- 您拥有 Horizon Cloud Next-gen 环境的访问权限。
- 验证您拥有 TrueSSO 功能所需的 Microsoft Enterprise Certificate Authority (AD CS) 实例。如果您没有，可以按照我之前博客[文章](https://www.sharingforbetter.net/true-single-sing-on-sso-with-vmware-horizon-cloud-universal-broker/)中的“Configuration of Certificate Authority”部分进行配置。
- 配置防火墙，允许已部署的 Horizon Edge 使用所需的协议和端口组合与 Certificate Authority 实例通信，具体如 [Horizon Cloud Port and Protocol Requirements for Your Horizon Cloud Deployment in Microsoft Azure](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-D2CCC8D9-791F-46D7-9396-B0B7EB064D34.html"%20\o%20"This%20page%20is%20a%20reference%20for%20all%20of%20the%20possible%20ports%20and%20protocols%20used%20for%20communication%20within%20a%20typical%20Horizon%20Cloud%20Service%20on%20Microsoft%20Azure%20deployment.%20Use%20these%20tables%20to%20ensure%20your%20network%20configuration%20and%20firewalls%20will%20allow%20the%20communication%20traffic%20that%20is%20required%20for%20a%20successful%20deployment%20and%20for%20day-to-day%20operations.) 所述。

##### 任务：

A. 注册域注册服务账户

B. 为 TrueSSO 创建 AD 安全组并注册域服务账户

C. 创建 TrueSSO 证书模板（Enrollment Agent 和 Smart Logon）

D. 颁发模板

E. 在 Horizon Cloud Universal Console 中配置使用 Microsoft CA 的 SSO

##### A. 注册域注册服务账户。

1. 登录 Horizon Cloud Universal Console，导航到左侧窗格中的 [Integration] 选项卡 > [Manage] > [Domains] > [Add]。

完成域绑定和域加入账户注册 > [Next] > 打开 [User Enrolment Service Account] 开关 > 定义主域注册服务账户和辅助域注册服务账户 > [Save]。

在我的情况下，我也将绑定账户用作域注册服务器账户。

![A screenshot of a computer Description automatically generated](img_001.webp)

![A screenshot of a computer Description automatically generated](img_002.webp)

![A screenshot of a computer Description automatically generated](img_003.webp)

![A screenshot of a computer Description automatically generated](img_004.webp)

![A screenshot of a computer Description automatically generated](img_005.webp)

![A screenshot of a computer Description automatically generated](img_006.webp)

![A screenshot of a computer Description automatically generated](img_007.webp)

##### B. 为 TrueSSO 创建 AD 安全组并注册域服务账户。

2. 在您的 AD 服务器中打开 [Active Directory Users and Group] 向导，创建一个组作用域为“Universal”、组类型为“Security”的安全组。您可以任意命名。在我的情况下，我将其命名为“TrueSSOEnrollmentAccounts”。

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

3. 将您在步骤 1 中添加为域服务账户的服务账户添加为安全组（在步骤 2 中创建）的成员。

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

![图片](img_014.webp) 。

##### C. 创建 TrueSSO 证书模板。

4. 打开 Certification Authority 控制台，并按照步骤创建证书模板。

![A screenshot of a computer Description automatically generated](img_015.webp)

右键单击 [Certificate Template] > 选择 [Manage]。

![A screenshot of a computer Description automatically generated](img_016.webp)

4.1 创建 Enrollment Agent 模板。

右键单击 [Enrollment Agent] > 选择 [Duplicate template]。

![图片](img_017.webp)

在属性窗口中，转到 [Security] 选项卡并单击 [Add] > 找到您在 Active Directory 服务器中为 TrueSSO 目的创建的安全组 > [OK]

![图片](img_018.webp)

![A screenshot of a computer Description automatically generated](img_019.webp)

选择您添加的组名，在权限部分勾选 [Read] 和 [Enroll] > 选择 [OK]。

![A screenshot of a computer Description automatically generated](img_020.webp)

确认您的 Enrollment Agent 模板现在已出现在列表中。

![A screenshot of a computer Description automatically generated](img_021.webp)

4.2 创建 Smart Logon 模板。

右键单击 [Smart Logon] 模板 > 选择 [Duplicate Template]。

![A screenshot of a computer Description automatically generated](img_022.webp)

导航到 [Compatibility] 选项卡 > 在兼容性设置中，选择 [Windows Server 2008 R2] 作为 Certification Authority，选择 [Windows7 / Server 2008 R2] 作为 Certificate recipient。

![A screenshot of a computer program Description automatically generated](img_023.webp)

在 [General] 选项卡中，为您的模板指定任意名称，并将有效期设置为 [1 hour]。

![图片](img_024.webp)

在 [Cryptography] 中，按如下方式配置

![A screenshot of a computer Description automatically generated](img_025.webp)

在 [Request Handling] 中，按如下方式配置

![A screenshot of a computer screen Description automatically generated](img_026.webp)

在 [Subject Name] 中，按如下方式配置

![A screenshot of a computer screen Description automatically generated](img_027.webp)

在 [Server] 选项卡中，按如下方式配置。

![A screenshot of a computer screen Description automatically generated](img_028.webp)

在 [Issuance Requirements] 中，按如下方式配置。

![A screenshot of a computer screen Description automatically generated](img_029.webp)

在 [Security] 选项卡中，按如下方式配置。

<em>注意：添加与 Enrollment Agent 模板相同的 AD 安全组并设置权限。</em>

![A screenshot of a computer Description automatically generated](img_030.webp)

![图片](img_031.webp)

![图片](img_032.webp)

确认用于 TrueSSO Smartcard Logon 的模板现在已出现在列表中。

![A screenshot of a computer Description automatically generated](img_033.webp)

D. 为 TrueSSO 颁发模板

5. 按照以下步骤配置要颁发的证书模板。需要同时为 Smartcard Logon 和 Enrollment Agent 模板执行此操作。

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

![图片](img_037.webp)

确认您已将两个模板都配置为颁发。

![图片](img_038.webp)

E. 在 Horizon Cloud Universal Console 中配置使用 Microsoft CA 的 SSO

6. 登录 Horizon Cloud Service Universal Console > 导航到 [Integrations] > [Manage]

![A screenshot of a computer Description automatically generated](img_039.webp)

选择 [SSO Configuration] > [Add] > [Microsoft CA]

![图片](img_040.webp)

![图片](img_041.webp)

![图片](img_042.webp)

为您选择的 TrueSSO 配置命名 > 选择要应用 TrueSSO 的适当 Horizon Edge > 如果您的环境中有多个域，选择适当的域，然后选择 [DISCOVER]。

![A screenshot of a computer Description automatically generated](img_043.webp)

如果您已正确配置模板，系统会自动找到模板并在 UI 中填充，如下所示。选择 [ADD]。

![A screenshot of a computer Description automatically generated](img_044.webp)

确认您已成功配置 TrueSSO。

[Identity & Access] > [SSO Configuration]

![图片](img_045.webp)

您还可以在容量中的 Edge 详细信息页面确认 SSO 状态。

导航到 [Capacity] > 单击 [Edge] 名称超链接 > [SSO Configuration] 部分，确认 SSO 状态为 [Ready] 并带绿色对勾。

![A screenshot of a computer Description automatically generated](img_046.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/horizon-cloud-next-gen-service-truesso-with-microsoft-enterprise-certificate-authority/)
