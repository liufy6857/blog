---
title: "使用 Microsoft Entra ID 配置 VMware vCenter MFA（第 4 部分）"
date: 2026-11-12T09:00:33+01:00
lastmod: 2026-11-12T09:00:33+01:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Entra ID", "MFA", "单点登录", "安全"]
series: ["vCenter MFA 与 Entra ID"]
series_order: 4
---

![how-to-setup-vmware-vcenter-mfa-microsoft-entra-id-101](img_001.webp)

在 vCenter 中完成 MFA 部署后，<strong>可以通过添加第二重身份验证因素（2FA）进一步保护登录过程</strong>。

这需要在 Entra ID 中配置<strong>Conditional Access</strong>，要求用户在用户名和密码之外再提供验证码。

## 博客系列

[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 1 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 2 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 3 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3/)
使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 4 部分

## 启用 2FA 和 Conditional Access

在身份验证过程中添加<strong>第二重身份验证因素</strong>（2FA）是确保最佳安全性的推荐策略。

在 Entra ID 门户中，展开 <strong>Manage</strong>，选择 <strong>Groups</strong>。

![vCenter MFA 1](img_002.webp)

单击 <strong>New Group</strong>。

![vCenter MFA 2](img_003.webp)

输入 <strong>Group name</strong>、<strong>Description</strong>，单击 <strong>No members selected</strong> 链接以添加目标用户。

![vCenter MFA 3](img_004.webp)

选择所需的用户，单击 <strong>Select</strong>。

![vCenter MFA 4](img_005.webp)

单击 <strong>Create</strong>。

![vCenter MFA 5](img_006.webp)

#### 配置 Authentication Method

在 Entra ID 门户中，单击 <strong>Security</strong>。

![vCenter MFA 6](img_007.webp)

展开 <strong>Manage</strong>，选择 <strong>Authentication method</strong>。

![vCenter MFA 7](img_008.webp)

选择 <strong>Manage > Policies</strong>，单击 <strong>Microsoft Authenticator</strong>。Microsoft Authenticator 将作为 2FA 验证过程所使用的工具。

![vCenter MFA 8](img_009.webp)

打开 <strong>Enable</strong> 开关以启用此功能。选择 Target groups 选项，选择 <strong>Select groups</strong>，单击 <strong>Add groups</strong> 指定将使用 Microsoft Authenticator 的用户。

![vCenter MFA 9](img_010.webp)

选择之前创建的组（<em>vCenter Prod-VCSA 2FA</em>），单击 <strong>Select</strong>。

![vCenter MFA 10](img_011.webp)

单击 <strong>Save</strong>。

![vCenter MFA 11](img_012.webp)

#### 配置 Conditional Access policy

要强制用户在访问 vCenter Server 时使用 2FA，需要在 Entra ID 中配置专用的 <strong>Conditional Access policy</strong>。

在 Entra ID 主仪表板中，单击 <strong>Security</strong>。在新页面中，进入 <strong>Protect > Conditional Access</strong> 创建所需的 policy。

![vCenter MFA 12](img_013.webp)

有关配置 Conditional Access policies 的详细指南，请参考[这篇文章](https://nolabnoparty.com/proteggere-omnissa-horizon-con-microsoft-entra-id-2fa/)。

## 结论

通过实施此解决方案，vCenter Server 的登录过程<strong>得到了 MFA 的有力保护</strong>，从而大幅提升了基础设施的安全水平。

本流程主要步骤的功劳归于 [Edwin de Bruin](https://www.linkedin.com/in/edwin-de-bruin/) 及其优秀文档；本文基于对整个工作流程的测试与验证。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4%2F&text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.4&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4%2F&title=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.4&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4%2F&schema=Array&description=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.4)[WhatsApp](https://wa.me/?text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.4%20https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
