---
title: "使用 Microsoft Entra ID 配置 VMware vCenter MFA（第 1 部分）"
date: 2026-11-03T09:00:06+01:00
lastmod: 2026-11-15T11:00:17+01:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Entra ID", "MFA", "单点登录", "安全"]
series: ["vCenter MFA 与 Entra ID"]
series_order: 1
---

![how-to-setup-vmware-vcenter-mfa-microsoft-entra-id-01](img_001.webp)

使用 Microsoft Entra ID 配置 [VMware vCenter](https://nolabnoparty.com/security-advisory-vmware-vmsa-2026-0006/) MFA 是增强虚拟基础设施安全的有效方式。

仅使用用户名和密码登录 vCenter Server<strong>已不再安全</strong>，如果身份验证过程缺少 Multi-Factor Authentication（MFA）等额外验证方法，凭据很容易被窃取或因暴力破解攻击而泄露。

为了建立对 vCenter 的安全访问，将 vCenter 的 Single Sign-On（SSO）与 [Microsoft Entra ID](https://nolabnoparty.com/backup-microsoft-entra-id-con-veeam/)（MFA + 2FA）结合使用，可提供额外且必要的安全层级。

## 博客系列

使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 1 部分
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 2 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 3 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 4 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4/)

## 前提条件

在开始配置 Microsoft Entra ID 2FA 之前，请确认<strong>满足以下要求</strong>：

- <strong>vCenter Server</strong> - 运行正常的 vSphere 虚拟平台（<strong>vSphere 8.0 Update 2</strong> 及更高版本），并已安装和配置 vCenter Server。
- <strong>Microsoft Entra ID</strong> - 已为组织激活并配置。
- <strong>有效的 Entra ID 许可证</strong> - 至少需要 <strong>Microsoft Entra ID P1</strong> 许可证才能启用和自定义双重身份验证（2FA）功能。

## 配置 Identity Source

在常用浏览器中登录 vCenter Server，进入 <strong>Settings > Administration</strong>。

![vCenter MFA 1](img_002.webp)

在 <strong>Single Sign-On</strong> 中，进入 <strong>Configuration</strong> 区域。在 <strong>Identity Provider</strong> 选项卡中选择 <strong>Identity Source</strong>，单击右上角的 <strong>Change Provider</strong>。选择 <strong>Microsoft Entra ID</strong>。

![vCenter MFA 2](img_003.webp)

单击 <strong>Run Prechecks</strong> 验证系统能否顺利切换 provider。

![vCenter MFA 3](img_004.webp)

通过初步检查后，勾选 <strong>I confirm the prerequisites are met and acknowledge all warnings</strong> 复选框，然后单击 <strong>Next</strong>。

![vCenter MFA 4](img_005.webp)

输入 <strong>Directory Name</strong> 并指定 <strong>Domain Name(s)</strong>。单击<strong>加号图标</strong>添加指定的域。

![vCenter MFA 5](img_006.webp)

单击 <strong>Next</strong>。

![vCenter MFA 6](img_007.webp)

通过单击右侧的复制按钮复制 <strong>Redirect URI</strong> 的值。这将用于 Entra ID 的配置。

![vCenter MFA 7](img_008.webp)

访问 [Azure 门户](https://portal.azure.com)，单击 <strong>View</strong> 管理 Microsoft Entra ID。

![vCenter MFA 8](img_009.webp)

进入 <strong>Manage > App registrations</strong>，单击 <strong>New registration</strong>。

![vCenter MFA 9](img_010.webp)

为应用输入 <strong>Name</strong>。在 <strong>Supported account types</strong> 中选择 <strong>Single tenant only</strong>。在 <strong>Redirect URI</strong> 中选择 <strong>Web</strong>，并粘贴之前从 vCenter Server 的 <strong>Redirect URI</strong> 字段复制的 URI。单击 <strong>Register</strong>。

![vCenter MFA 10](img_011.webp)

复制 <strong>Application (client) ID</strong>。

![vCenter MFA 11](img_012.webp)

返回 vCenter Server，将 <strong>Application (client) ID</strong> 粘贴到 <strong>Client Identifier</strong> 字段中。

![vCenter MFA 12](img_013.webp)

回到 Entra ID 门户，展开已创建应用的 <strong>Manage</strong>，选择 <strong>Certificates & secrets</strong>。

![vCenter MFA 13](img_014.webp)

单击 <strong>New client secret</strong> 生成新的 secret。

![vCenter MFA 14](img_015.webp)

输入 <strong>Description</strong>，保留默认的 <strong>Expires</strong> 值。单击 <strong>Add</strong>。

![vCenter MFA 15](img_016.webp)

使用复制图标复制生成的 secret <strong>Value</strong>。

![vCenter MFA 16](img_017.webp)

在 vCenter Server 中，将 secret 粘贴到 <strong>Shared secret</strong> 字段中。

![vCenter MFA 17](img_018.webp)

回到 Entra ID 门户，进入 <strong>Overview</strong>，单击 <strong>Endpoints</strong>。

![vCenter MFA 18](img_019.webp)

向下滚动，复制 <strong>OpenID Connect metadata document</strong> URL。

![vCenter MFA 19](img_020.webp)

将此值粘贴到 vCenter 的 <strong>OpenID Address</strong> 字段中，单击 <strong>Next</strong>。

![vCenter MFA 20](img_021.webp)

检查配置，单击 <strong>Finish</strong>。

![vCenter MFA 21](img_022.webp)

Microsoft Entra ID provider 现已成功创建。

![vCenter MFA 22](img_023.webp)

## 使用 SCIM 配置用户 provisioning

为增强安全性，将使用 <strong>Entra ID SCIM</strong>（System for Cross-domain Identity Management）应用在 <strong>vCenter 上执行用户 provisioning</strong>。SCIM 使基于云的身份系统能够<strong>自动在私有网络内运行的本地软件中执行用户账户的 provisioning、更新和移除</strong>。

这种方式<strong>避免将 vCenter 暴露到 Internet</strong> 或配置复杂隧道，而是依赖<strong>安全的本地 agent</strong>。

- <strong>SCIM agent 方式</strong> - 通过在本地部署 SCIM provisioning agent（如 Microsoft 的本地 SCIM 应用），该 agent 可以安全地部署在企业网络内部。它仅向云端身份提供商（IdP）发起出站连接以检查变更，并通过 443 端口在本地与 vCenter 通信。
- <strong>直接使用云应用的风险</strong> - 仅依赖云到本地的直接 SaaS 模式，往往会迫使管理员将 vCenter 的 Web 端点或 API 直接暴露到公共 Internet（通过 DNAT 或反向代理），以便云端 IdP 能够访问。将 hypervisor 的管理平面暴露到公共 Internet 会显著扩大攻击面。SCIM 消除了这一需求。

在 Entra ID 门户中，进入 <strong>Enterprise applications</strong>。

![vCenter MFA 23](img_024.webp)

单击 <strong>New application</strong>。

![vCenter MFA 24](img_025.webp)

选择 <strong>On-premises SCIM app</strong>。

![vCenter MFA 25](img_026.webp)

为应用输入 <strong>Name</strong>，单击 <strong>Create</strong>。

![vCenter MFA 26](img_027.webp)

在已创建的应用中，展开 <strong>Manage</strong> 并选择 <strong>Provisioning</strong>。

![vCenter MFA 27](img_028.webp)

在已创建的应用中，展开 <strong>Manage</strong> 并选择 <strong>Provisioning</strong>。

![vCenter MFA 28](img_029.webp)

将 <strong>Provisioning Mode</strong> 设置为 <strong>Automatic</strong>。展开 <strong>On-Premises Connectivity</strong>，单击 <strong>Download and install</strong> 获取 provisioning agent。

![vCenter MFA 29](img_030.webp)

单击 <strong>Accept terms & download</strong>。

![vCenter MFA 30](img_031.webp)

agent 正在下载到计算机。

![vCenter MFA 31](img_032.webp)

vCenter MFA 配置的第一部分现已完成。流程的[第 2 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2/)将涉及<strong>安装 agent 和映射用户</strong>。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1%2F&text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.1&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1%2F&title=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.1&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1%2F&schema=Array&description=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.1)[WhatsApp](https://wa.me/?text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.1%20https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
