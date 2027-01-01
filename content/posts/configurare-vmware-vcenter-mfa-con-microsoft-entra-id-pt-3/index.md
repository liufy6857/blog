---
title: "使用 Microsoft Entra ID 配置 VMware vCenter MFA（第 3 部分）"
date: 2026-11-10T09:00:36+01:00
lastmod: 2026-11-15T11:02:27+01:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Entra ID", "MFA", "单点登录", "安全"]
series: ["vCenter MFA 与 Entra ID"]
series_order: 3
---

![how-to-setup-vmware-vcenter-mfa-microsoft-entra-id-77](img_001.webp)

使用 Microsoft Entra ID 配置 VMware vCenter MFA 涉及将用户分配到 SCIM 应用，并在 vCenter 中授予权限，以<strong>保护登录过程</strong>。

请确认流程中前面的步骤均已无错误地完成，以<strong>避免在身份验证过程中出现意外问题</strong>。

## 博客系列

[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 1 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 2 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2/)
使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 3 部分
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 4 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4/)

## vCenter MFA：将用户分配到 SCIM 应用

在 [Entra ID](https://portal.azure.com/) 中，进入自有 On-premises SCIM 应用的 <strong>Manage > Users and groups</strong>，单击 <strong>Add user/group</strong>。

![vcenter mfa 1](img_002.webp)

单击 <strong>None Selected</strong>，选择要分配的用户。

![vcenter mfa 2](img_003.webp)

选择所需的用户，单击 <strong>Select</strong>。

![vcenter mfa 3](img_004.webp)

单击 <strong>Assign</strong>。

![vcenter mfa 4](img_005.webp)

选择 <strong>Provision on demand</strong>。

![vcenter mfa 5](img_006.webp)

选择要进行 provisioning 的用户。

![vcenter mfa 6](img_007.webp)

单击 <strong>Provision</strong>。

![vcenter mfa 7](img_008.webp)

所选用户的 provisioning 已成功完成。

![vcenter mfa 8](img_009.webp)

对所有需要 provisioning 的用户重复相同流程。单击 <strong>Provision another object</strong> 按钮。

![vcenter mfa 9](img_010.webp)

## 在 vCenter 中分配权限

登录 vCenter，进入 <strong>Settings > Administration</strong>，在 <strong>Single Sign On</strong> 下选择 <strong>Users and Groups</strong>。单击 <strong>Domain</strong> 下拉菜单，查看已配置的域及其中列出的已 provisioning 用户。

![vcenter mfa 10](img_011.webp)

进入 <strong>Access Control > Global Permissions</strong>，单击 <strong>Add</strong>。

![vcenter mfa 11](img_012.webp)

选择 <strong>Domain</strong>、<strong>User</strong> 以及分配的 <strong>Role</strong>，然后单击 <strong>OK</strong>。

![vcenter mfa 12](img_013.webp)

已配置的用户现在显示在 <strong>Global Permissions</strong> 下。

![vcenter mfa 13](img_014.webp)

## 将用户分配到 Entra ID 应用

最后一步是将已 provisioning 的用户分配到刚创建的 [Entra ID](https://nolabnoparty.com/backup-microsoft-entra-id-con-veeam/) 应用（示例中为 <em>vCenter Prod-VCSA</em>）。

在 Entra ID 中，进入 <strong>Enterprise Application</strong>，选择已创建的应用。展开 <strong>Manage</strong>，选择 <strong>Users and groups</strong>，然后单击 <strong>Add user/group</strong>。

![vcenter mfa 14](img_015.webp)

单击 <strong>None Selected</strong>。

![vcenter mfa 15](img_016.webp)

选择所需的用户，单击 <strong>Select</strong>。

![vcenter mfa 16](img_017.webp)

单击 <strong>Assign</strong>。

![vcenter mfa 17](img_018.webp)

## 测试 vCenter Server 访问

打开常用浏览器，访问自有 [vCenter Server](https://nolabnoparty.com/vmware-vcenter-vulnerabilita-cve-2025-41241/) 的 URL。

这一次，登录界面会略有不同，单击 <strong>Sign in with SSO</strong> 登录 vCenter。

![vcenter mfa 18](img_019.webp)

身份验证过程将重定向到 Entra ID。

![vcenter mfa 19](img_020.webp)

输入 <strong>Username</strong>，单击 <strong>Next</strong>。

![vcenter mfa 20](img_021.webp)

输入 <strong>Password</strong>，单击 <strong>Sign In</strong>。

![vcenter mfa 21](img_022.webp)

单击 <strong>Accept</strong> 授予所需的权限。

![vcenter mfa 22](img_023.webp)

用户通过身份验证，并成功获得 vCenter 的访问权限。

![vcenter mfa 23](img_024.webp)

现在，vCenter 服务器已配置 MFA，<strong>实现了安全的用户身份验证</strong>。

强烈建议在整个 vCenter Server 登录过程中添加<strong>第二重身份验证因素（2FA）</strong>，这一主题将在[第 4 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4/)中讨论。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3%2F&text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.3&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3%2F&title=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.3&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3%2F&schema=Array&description=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.3)[WhatsApp](https://wa.me/?text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.3%20https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
