---
title: "VMware Horizon Universal Console 登录的 Azure Active Directory 单点登录（SSO）"
date: 2021-08-15T15:35:35
lastmod: 2021-08-25T17:21:10
categories:
  - "virtual-desktop"
tags: ["Horizon", "Microsoft Azure", "Entra ID", "单点登录", "SSO"]
---

## 简介

默认情况下，Horizon Universal Console 采用两步身份验证。第一步验证基于 myvmware 账户，第二步验证基于已在 Horizon Cloud POD 中注册的 Active Directory（AD）。

根据 2020 年 7 月 9 日的更新，Horizon Cloud 同时支持单点登录（SSO）和多因素身份验证（MFA），为访问 Horizon Universal Console 的管理员提供增强的安全性。该身份验证通过 VMware Cloud Services 联合身份管理（也称为企业联合）启用。观看下方视频，了解启用和不启用企业联合时身份验证的差异。

根据您的需求，您可以同时使用传统的两步身份验证和联合身份验证。不过，也可以完全阻止传统身份验证。

<em>注意：截至 2021 年 8 月，联合身份管理功能处于限量可用（Limited Availability）状态。VMware 根据请求为 Horizon Cloud 租户启用该功能。</em>

## 逻辑架构

![图片](img_001.webp)

## 先决条件

- Horizon Cloud 租户/POD 版本 20.3（清单 2298.0）或更高版本
- 用于 Workspace ONE Connector 的 Windows 计算机
  - Connector 计算机需要能够访问互联网
  - Connector 计算机需要加入域
- 公共域
  - 作为联合的一部分，需要在域中添加 TXT 记录
  - 与公共域关联的电子邮件地址，该地址需要注册为 myvmware 账户。
- 用于单点登录的第三方身份提供程序，例如 Azure AD、Okta 等（可选）

有关企业联合的先决条件和步骤的更多详细信息，请参见[此处](https://docs.vmware.com/en/VMware-Cloud-services/services/setting-up-enterprise-federation-cloud-services/GUID-76FAECB3-CFAA-461E-B9C9-2A49C39CD17F.html)。

为您的企业域设置企业联合现在是一个自助流程，涉及多个步骤、用户和角色。设置成功完成后，企业联合将对来自贵企业域的所有组/用户（已同步到 CSP 联合目录）可用，并适用于所有组织中的所有服务。

！重要提示：如果您已经将 VMware Cloud Service 用于 Horizon Cloud 以外的其他服务，新配置可能会影响现有服务。在这种情况下，请事先咨询 VMware 代表。

接下来，我将提供在 Azure AD 单点登录和 Azure 上的 Horizon Cloud POD 环境下配置企业联合的分步指南。

1. 一旦 VMware 为 Horizon Cloud 租户启用企业联合功能，Horizon Universal Console 顶部就会出现一条横幅：“Onboard VMware Cloud Services Platform (CSP) to unlock more capability! ONBOARD”。启用“Horizon Infrastructure Monitoring”也需要 CSP。

点击 [ONBOARD] 超链接。

![图片](img_002.webp)

2. 弹出新的“Cloud Services Engagement Platform”入门窗口。点击 [ONBOARD] > [NEXT]。

![图片](img_003.webp)

![图片](img_004.webp)

3. 您将被重定向到 VMware Cloud Services 页面，使用您登录 Horizon Universal Console 的 myvmware 凭据进行 [SIGN IN]。

![图片](img_005.webp)

4. 为您选择名称作为组织名称 > 接受 [Terms of Service] > 点击 [CREATE ORGANIZATION AND COMPLETE SING-UP]。

![图片](img_006.webp)

5. 在“服务”部分的“我的服务”下确认“Horizon Cloud Service”磁贴。

![图片](img_007.webp)

在 Horizon Universal Console 中，在 [Settings] > [General Settings] 下确认 Cloud Service Provider 显示为 [Completed]。

![图片](img_008.webp)

注意：<em>至此，您已注册 VMware Cloud Service Provider。现在您可以从 Horizon Universal Console > [Settings] > [General Settings] 启用 Horizon 基础设施监控。以下后续步骤用于为 Horizon Universal Console 登录启用 Azure AD 单点登录。</em>

6. 选择组织名称旁边的下拉菜单 > [View Organization]。

![图片](img_009.webp)

7. 在组织下，选择 [Enterprise Federation] > [SET UP]。

![图片](img_010.webp)

8. 定义企业管理员名称 > 接受 [Terms of Service] > [SUBMIT]，并按照下方所示后续页面中的屏幕说明操作。

（使用您登录 CSP 控制台所用的同一账户）

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

9. 在“验证域”页面点击 [START]。在下一页中，您可以添加其他域和子域（如果有）> [NEXT]。

![图片](img_014.webp)

![图片](img_015.webp)

10. 从“验证域”页面复制 TXT 记录详细信息，并在您的域中添加新的 TXT 记录 > [NEXT]。

![图片](img_016.webp)

下面是我的域。我在底部添加 TXT 记录。

![图片](img_017.webp)

![图片](img_018.webp)

11. 验证域状态显示为“verified with small green ticked mark” > [Continue]。

注意：<em>在您的域中添加 TXT 记录后，域验证可能需要 5-10 分钟。但根据您的域环境，更新 TXT 记录最多可能需要 72 小时。</em>

![图片](img_019.webp)

12. 在 Workspace ONE Connector 安装部分 > 点击 [START]。

![图片](img_020.webp)

CSP 会在后台发起 Workspace ONE SaaS 租户创建。此任务可能需要长达 5 分钟。

![图片](img_021.webp)

13. 选择 [Auto-generated] 选项，或为下一页中要下载的配置文件定义密码 > [NEXT]。

![图片](img_022.webp)

14. 从 myvmware 下载页面复制 Workspace ONE Connector 的下载链接，并下载安装 Connector 时所需的配置文件 > [NEXT]。

![图片](img_023.webp)

15. 在第 16 步完成安装之前，Connector 状态显示为“not installed”。

![图片](img_024.webp)

16. 请确保您的计算机上已准备好 Connector 配置文件和 20.10.x 版安装程序以便安装。Connector 会将企业 Active Directory（AD）用户/组信息同步到 Workspace ONE 目录。密码信息不会被同步。

![图片](img_025.webp)

17. 以管理员用户权限启动 Connector 安装，并按照屏幕说明操作。

![图片](img_026.webp)

![图片](img_027.webp)

![图片](img_028.webp)

![图片](img_029.webp)

下面使用的 Configuration.json 文件是您在第 14 步下载的文件。

![图片](img_030.webp)

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

18. 在第 17 步完成 Connector 安装后，在 CSP 控制台中确认 Connector 状态，然后点击 [CONTINUE]。

![图片](img_035.webp)

19. 在“同步组和用户”部分选择 [START] > 在下一页中，为目录指定名称 > 定义域的数量和访问类型 TLS/SSL > [NEXT]。

![图片](img_036.webp)

![图片](img_037.webp)

20. 定义 [Bind user DN] 和密码、[Base DN] > [NEXT]。

![图片](img_038.webp)

如果您不知道 DN，请转到 Active Directory 用户和计算机 > 选择您用于绑定的用户 > 属性 > 属性编辑器 > 可分辨名称。

![图片](img_039.webp)

21. 定义需要访问 Horizon Universal Console 的用户所属的 Group DN > [NEXT]。

请确保此联合仅用于 Universal Console 访问，而 NOT 用于 Horizon 用户门户访问。

![图片](img_040.webp)

22. 确认组和用户已同步到 Workspace ONE 目录 > [CONTINUE]。

如果您有大量用户和组，同步可能需要长达 1-2 分钟。如果用户和组数量长时间未显示，请点击 [RESYNC]。

![图片](img_041.webp)

23. 在身份提供程序配置部分选择 [START]。

![图片](img_042.webp)

24. 选择您使用第三方 IdP 还是 Connector（AD 身份验证）> [NEXT]。

在此示例中，我利用 Azure AD 单点登录作为第三方 IdP。

![图片](img_043.webp)

25. 将 [IDENTIFIER] 和 [REPLY URL] 链接复制到文本编辑器中。在 Azure AD 中配置单点登录时需要此信息。

![图片](img_044.webp)

26. 在 Azure AD 中配置单点登录。

注意：就我而言，我已经安装了 Azure AD Connect，并将需要使用单点登录访问 Horizon Universal Console 的 Active Directory 组/用户同步到了 Azure Active Directory。如果您尚未执行 AD 同步，请在进行以下步骤之前先执行同步。

登录您的 Azure 门户（https://portal.azure.com）> [Azure Active Directory] > [Enterprise application] > [Create your own application] > 为应用程序指定您选择的名称 > [Create]。

![图片](img_045.webp)

选择 [2. Set up single sing on] 磁贴 > [SAML]

![图片](img_046.webp)

![图片](img_047.webp)

点击铅笔图标以配置 SAML 单点登录。

![图片](img_048.webp)

粘贴您在第 25 步复制到文本编辑器中的 IDENTIFIER 和 REPLY URL > [Save]。

![图片](img_049.webp)

下载 SAML Signing Certificate 并在文本编辑器中打开它，下一步在 CSP 中配置身份提供程序时需要用到它。

![图片](img_050.webp)

27. 定义 IdP 名称 > 在元数据类型中选择 [XML] > 粘贴上一步下载的 SAML 签名证书文本 > 将 [Name ID Formate] 定义为“<strong>urn:oasis:names:tc:SAML:1.0:nameid-format:email</strong>”，将 [Name ID Value] 定义为“emails” > 将 [SAML Context] 定义为“<strong>urn:oasis:names:tc:SAML:2.0:ac:classes:Password</strong>” > [NEXT]。

![图片](img_051.webp)

选择 [Email] 作为用户标识首选项 > [CONFIGURE]。

![图片](img_052.webp)

28. 在完成设置部分，选择 [START]。

![图片](img_053.webp)

点击 [VALIDATE LOGIN]。

![图片](img_054.webp)

您将被重定向到 Workspace ONE，并提示进行 Azure AD 身份验证。如果您使用不同的身份验证方法，情况可能有所不同。

![图片](img_055.webp)

如果您已正确配置所有内容，您应该能够验证配置。您将看到以下消息。

![图片](img_056.webp)

选择 [NEXT]。

![图片](img_057.webp)

选择 [NEXT]。

![图片](img_058.webp)

勾选全部 3 个复选框 > [ENABLE]。

![图片](img_059.webp)

确认企业联合启用已完成。

![图片](img_060.webp)

29. 关联 VMware ID。

选择 [LINK VMWARE ID]。

![图片](img_061.webp)

定义您的 VMware ID > [NEXT]。

![图片](img_062.webp)

您将被重定向到 myvmware 登录页面，提供 VMware 账户/密码 > [SIGN IN]。

![图片](img_063.webp)

30. 确认。

确认 VMware ID 已成功关联 > [CONTINUE]。

![图片](img_064.webp)

确认您的账户配置文件。

![图片](img_065.webp)

确认活跃用户。如有必要，您可以从此处添加其他用户。

![图片](img_066.webp)

转到您的组织 > Enterprise Federation > [LAUNCH]。

![图片](img_067.webp)

确认企业联合的详细状态。

![图片](img_068.webp)

31. 添加 Horizon Universal Console 用户。

使用传统身份验证方法登录 Horizon Universal Console > [Settings] > [General Settings] > My VMware Accounts。只有在此处添加的账户才能使用单点登录。此处添加的其他账户不必是 myvmware 注册账户，也不一定是公共（域）电子邮件地址。以 UPN 格式添加 Active Directory 用户。但该用户必须是 Group DN（第 22 步）的一部分，或者该用户必须单独添加到 Workspace ONE 目录中。

![图片](img_069.webp)

## 借助企业联合实现基于角色的访问控制

如果您需要使用基于角色的访问控制（RBAC），例如 Helpdesk Administrator、Demo Administrator 等，则需要在将账户（电子邮件地址）添加到 HCS 租户时定义该角色。

32. 导航到 [Settings] > [General Settings] > [My VMware Accounts] > Edit，并在 [Current Role] 列下添加具有适当角色的账户（电子邮件地址）。就我而言，我选择了“Customer Helpdesk”。

![图片](img_070.webp)

<strong>注意：</strong><em>如果帮助台用户账户（电子邮件地址）注册为客户管理员，那么即使您在下一步的“Role and permissions”中将该用户账户（AD 用户组）注册为 Helpdesk Administrator，系统也不允许您登录 Horizon Universal Console。</em>

33. 在“Role and permissions”下将用户账户（帮助台管理员的 AD 用户组）注册为“Help Desk Administrator”。

![图片](img_071.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/azure-active-directory-single-sign-on-sso-for-vmware-horizon-universal-console-login/)
