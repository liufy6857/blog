---
title: "将 Azure Active Directory 作为第三方身份提供商集成到 VMware Workspace ONE Access"
date: 2020-04-26T04:24:00
lastmod: 2020-04-26T13:00:24
categories:
  - "virtual-desktop"
tags: ["Horizon", "Microsoft Azure", "Entra ID", "Workspace ONE Access", "单点登录"]
---

## 概述

在本文中，我将提供分步指导，介绍如何将 Azure Active Directory 与 VMware Workspace ONE Access 集成为第三方身份提供程序（IDP），并在 Azure 上的 Horizon Cloud Services（HCS）中启用 True SSO（true single sign on，真正的单一登录）功能，使用户能够访问桌面/应用程序而无需输入密码。

我的环境如下所示。

- ![图片](img_001.webp)

## 要求

- Microsoft Azure Active Directory 实例。
- 与 Azure 上的 HCS POD 集成的 VMware Workspace ONE Access 租户（SaaS 或本地部署）。请参阅 [docs.vmware.com](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-6F252F50-0304-47EF-A207-5D36FDF40FAC.html)
- 在 Azure 上的 VMware HCS POD 中启用 True SSO 功能。请参阅 [docs.vmware.com](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-451AF252-931C-418C-BD7F-288AE170F5A4.html)

1. 登录 Microsoft Azure 门户（https://portal.azure.com）> [Home] > [Azure Active Directory]。

![图片](img_002.webp)

2. 选择 [Enterprise Applications] > [New Application]

![图片](img_003.webp)

![图片](img_004.webp)

3. 选择 [Non-gallery application] 并为应用程序指定唯一名称。在本例中，我将其命名为 [HorizonCloudOnAzure]，然后选择 [Add]。

- ![图片](img_005.webp)

![图片](img_006.webp)

4. 确认应用程序已创建，然后在 Getting Started 下选择 [Set up single sing on]。

![图片](img_007.webp)

5. 在单一登录方法下选择 [SAML]。

![图片](img_008.webp)

6. 单击 [Basic SAML Configuration] 旁边的[铅笔图标]，根据以下 xml 中的信息配置 [Identifier] 和 [Reply URL]，然后[Save]配置。

![图片](img_009.webp)

注意：要查找 [Identifier] 和 [Reply URL] 信息，请在 Web 浏览器中打开以下 URL。
<em>https://[your tenant FQDN]/SAAS/API/1.0/GET/metadata/sp.xml</em>

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

7. 双击 [User Attributes and Claims] 下的 [Claim name]。

![图片](img_013.webp)

8. 展开 [Claim Conditions]，在 [User Type] 下拉列表下选择 [Any]。

![图片](img_014.webp)

9. 双击 [Scoped Group] 列下的 [Select groups]，选择已获得 Azure 上 HCS 桌面/应用程序权限的 AD 用户安全组 > [Select]。

![图片](img_015.webp)

10. 在 [Source] 列下选择 [Attribute] > 从下拉列表中选择 [user.mail] > [Save]。

![图片](img_016.webp)

![图片](img_017.webp)

11. 选择 [Assign the users and groups] > [Add user] > 选择需要允许其访问企业应用程序的用户/组 > [Select] > [Assign]。

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

12. 接下来，您需要在 Workspace ONE Access 管理控制台中将 Azure AD 配置为第三方 IDP，这需要企业应用程序联合元数据 XML 文件。从 [Enterprise Application] > [Single sing-on] > [3. SAML Signing certificate] 下载该 XML 文件。

![图片](img_022.webp)

13. 登录 VMware Workspace ONE Access 管理控制台。在 Web 浏览器中打开 https://[your tenant FQDN]/SAAS/login/0，选择 [Identity & Access Management] > [Identity Provider] > [Create Third Party IDP]。

![图片](img_023.webp)

14. 为您要创建的身份提供程序指定您选择的名称 > 在文本编辑器中打开(步骤 12 中下载的)企业应用程序元数据 XML 文件，并将所有内容粘贴到 SAML Metadata 字段中 > [Process IdP Metadata]。

![图片](img_024.webp)

添加 Name ID 格式映射。在本例中为 [email] 和 [userName]。

![图片](img_025.webp)

选择您已添加到 Workspace ONE Access 租户的目录。在本例中，目录为 [JPHLCM]，网络为 [ALL RANGES]，并按如下方式添加 [Authentication Methods]。

- urn<strong>:oasis:names:tc:SAML:2.0:ac:classes:unspecified</strong>
- <strong>urn:oasis:names:tc:SAML:2.0:ac:classes:Password</strong>

![图片](img_026.webp)

16. 确认身份提供程序已成功添加，状态显示为 [Enabled]。

![图片](img_027.webp)

17. 接下来，我们需要配置访问策略，允许 Azure AD 身份验证方法（在步骤 15 中配置）对应用程序（在本例中为 Azure 上的 HCS 桌面）进行身份验证。选择 [Identity & Access Management] > [Polices] > [default_access_policy_set] > Edit。

![图片](img_028.webp)

![图片](img_029.webp)

18. 按下文配置参数并 [Save]。

![图片](img_030.webp)

19. 现在配置已全部完成。在继续进行登录测试之前，让我们再次检查以下事项是否已经完成。

- 确认 Azure 上 HCS 管理控制台中的 True SSO 功能已配置并处于活动状态。[Settings] > [Active Directory] > [True SSO Configuration]。

![图片](img_031.webp)

- 确认 Workspace ONE Access 租户已在 Azure 上的 HCS POD 中注册。[Settings] > [Identity Management]。

![图片](img_032.webp)

- 确认 Workspace ONE Access 管理控制台中已启用 True SSO 功能。[Catalog] > [Virtual Apps Collection] > [HorizonCloud App]。

![图片](img_033.webp)

20. 现在让我们确认用户是否能够使用 Azure AD 单一登录登录 Azure 上的 HCS 桌面。

- 在 Web 浏览器中访问 https://myapps.microsoft.com，并使用 Azure AD 用户名/密码登录。

![图片](img_034.webp)

- 打开应用程序 [HorizonCloudOnAzure]。

![图片](img_035.webp)

- 启动 Horizon Cloud 桌面

![图片](img_036.webp)

- 如果一切配置正确，您应该能够进入桌面。

![图片](img_037.webp)

最后，让我们观看视频，了解用户如何使用 Azure Active Directory 作为第三方 IDP 登录 VMware Workspace ONE Access，以及 True SSO 功能在 Azure 上的 HCS 中如何工作。

[返回顶部](https://www.sharingforbetter.net/integrating-azure-active-directory-with-vmware-workspace-one-access-as-3rd-party-identity-provider/)
