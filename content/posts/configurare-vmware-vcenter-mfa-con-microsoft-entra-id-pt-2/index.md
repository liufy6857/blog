---
title: "使用 Microsoft Entra ID 配置 VMware vCenter MFA（第 2 部分）"
date: 2026-11-05T09:00:54+01:00
lastmod: 2026-11-15T11:01:14+01:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "Entra ID", "MFA", "单点登录", "安全"]
series: ["vCenter MFA 与 Entra ID"]
series_order: 2
---

![how-to-setup-vmware-vcenter-mfa-microsoft-entra-id-34](img_001.webp)

在配置好 vCenter 与 Microsoft Entra ID 之间的 federation 后，部署 VMware vCenter MFA 需要<strong>配置 SCIM 组件</strong>。

在继续之前，请确认 <em>第 1 部分</em>中描述的所有步骤<strong>均已完成</strong>。

## 博客系列

[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 1 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-1/)
使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 2 部分
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 3 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3/)
[使用 Microsoft Entra ID 配置 VMware vCenter MFA - 第 4 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-4/)

## vCenter MFA：安装 provisioning agent

[On-premises SCIM app](https://learn.microsoft.com/en-us/entra/architecture/sync-scim) 的 agent 可以<strong>安装在任何服务器</strong>上，但它必须能够通过 <strong>TCP 443 端口</strong><strong>访问 vCenter Server</strong>。

承载该 agent 的 Windows Server 还需要<strong>出站 Internet 访问</strong>，以连接 Microsoft 云服务进行 provisioning 轮询。请确认<strong>防火墙允许出站流量</strong>从该 Windows Server 指向：

- <em>*.microsoftonline.com</em>（TCP 443）
- <em>*.metic.microsoft.com</em> / Azure service endpoints（TCP 443）

将 <em>AadConnectProvisioningAgentSetup.exe</em> 文件移动到目标服务器上，双击该文件启动安装。接受 EULA，单击 <strong>Install</strong>。

![vCenter MFA 1](img_002.webp)

agent 正在安装到服务器上。

![vCenter MFA 2](img_003.webp)

取消勾选 <strong>Connect to your Active Directory domain(s)</strong> 选项，单击 <strong>Next</strong>。

![vCenter MFA 3](img_004.webp)

输入 <strong>Entra ID 管理员</strong>凭据，单击 <strong>Authenticate</strong>。

![vCenter MFA 4](img_005.webp)

输入 <strong>Password</strong>，单击 <strong>Sign in</strong>。

![vCenter MFA 5](img_006.webp)

完成验证码请求，<strong>输入验证码</strong>并单击 <strong>Verify</strong>。

![vCenter MFA 6](img_007.webp)

单击 <strong>Confirm</strong> 启动 agent 配置。

![vCenter MFA 7](img_008.webp)

agent 已注册到 Microsoft Entra ID。

![vCenter MFA 8](img_009.webp)

注册完成后，agent 将<strong>自动重启</strong>。

![vCenter MFA 9](img_010.webp)

单击 <strong>Exit</strong>。

![vCenter MFA 10](img_011.webp)

单击 <strong>Close</strong>。

![vCenter MFA 11](img_012.webp)

agent 必须<strong>信任 vCenter 的证书</strong>，否则<strong>连接将失败</strong>。如果 vCenter 使用<strong>自签名证书</strong>，请从 vCenter 下载 <strong>trusted root CA certificate</strong>，并将其导入 agent 服务器上的 <strong>Trusted Root Certification Authorities</strong> 存储区。

![vCenter MFA 12](img_013.webp)

已导入的证书。

![vCenter MFA 13](img_014.webp)

在 Entra ID 门户中，于 <strong>Step 2: Assign agents and agent groups to your applications</strong> 部分，从 <strong>Agent(s)</strong> 下拉菜单中选择已安装的 agent。

![vCenter MFA 14](img_015.webp)

单击 <strong>Assign Agent(s)</strong>。

![vCenter MFA 15](img_016.webp)

在服务器上重启 provisioning agent 服务。

![vCenter MFA 16](img_017.webp)

在 vCenter 中，进入 <strong>Settings > Administration > Single Sign On > Configuration</strong>，复制 <strong>Tenant URL</strong>。

![vCenter MFA 17](img_018.webp)

将该值粘贴到 Entra ID 门户的 <strong>Tenant URL</strong> 字段中。

![vCenter MFA 18](img_019.webp)

在 vCenter 中，找到 <strong>Secret Token</strong> 字段，单击 <strong>Generate</strong>。

![vCenter MFA 19](img_020.webp)

单击 <strong>Generate</strong>。

![vCenter MFA 20](img_021.webp)

单击 <strong>Copy to Clipboard</strong>。

![vCenter MFA 21](img_022.webp)

在 Entra ID 中，将 token 粘贴到 <strong>Secret Token</strong> 字段中，单击 <strong>Test Connection</strong> 验证一切是否按预期工作。

![vCenter MFA 22](img_023.webp)

Entra ID 与 [vCenter Server](https://nolabnoparty.com/vcenter-server-backup-best-practice/) 之间的连接已成功建立。

![vCenter MFA 23](img_024.webp)

成功完成后，单击顶部的 <strong>Save</strong>。

![vCenter MFA 24](img_025.webp)

应用现已保存。

![vCenter MFA 25](img_026.webp)

## 用户映射

由于我们要将 Entra ID 用户 provisioning 到 vCenter，需要将<strong>特定的 Entra ID 属性</strong>映射到 <strong>vCenter 可识别的属性</strong>。

在 On-premises SCIM app 中，展开 <strong>Mappings</strong>，单击 <strong>Provision Microsoft Entra ID Users</strong>。

![vCenter MFA 26](img_027.webp)

向下滚动到 <strong>Attribute Mapping</strong>，单击列表并删除不需要的条目。

![vCenter MFA 27](img_028.webp)

只保留以下属性：

- UserName
- active
- name.givenName
- name.FamilyName
- externalid

![vCenter MFA 28](img_029.webp)

勾选 <strong>Show advanced options</strong>，单击 <strong>Edit attribute list for AgentBasedScim</strong>。

![vCenter MFA 29](img_030.webp)

滚动到底部，添加以下 <strong>String</strong>：

> <em>urn:ietf:params:scim:schemas:extension:ws1b:2.0:User:domain</em>

完成后单击 <strong>Save</strong>。

![vCenter MFA 30](img_031.webp)

单击 <strong>Yes</strong> 确认更改。

![vCenter MFA 31](img_032.webp)

单击 <strong>mailNickname</strong> 旁边的 <strong>Edit</strong>。

![vCenter MFA 32](img_033.webp)

按如下方式配置设置：

- 将 <strong>Source attribute</strong> 设置为 <strong>objectid</strong>。
- 将 <strong>Match objects using this attribute</strong> 设置为 <strong>Yes</strong>。
- 将 <strong>Match precedence</strong> 设置为 <strong>2</strong>。

单击 <strong>OK</strong>。

![vCenter MFA 33](img_034.webp)

单击 <strong>userPrincipalName</strong> 旁边的 <strong>Edit</strong>。

![vCenter MFA 34](img_035.webp)

按如下方式配置设置：

- 将 <strong>Mapping type</strong> 设置为 <strong>Expression</strong>。
- 在 <strong>Expression</strong> 字段中，添加以下值以<strong>从 UPN 中提取用户名部分</strong>：

> <em>Item(Split([userPrincipalName], "@"), 1)</em>

- 将 <strong>Match objects using this attribute</strong> 设置为 <strong>No</strong>

单击 <strong>OK.</strong>

![vCenter MFA 35](img_036.webp)

再次修改 <strong>objectid</strong>，单击 <strong>Edit</strong>。

![vCenter MFA 36](img_037.webp)

将 <strong>Matching precedence</strong> 改为 <strong>1</strong>，单击 <strong>OK</strong>。

![vCenter MFA 37](img_038.webp)

单击 <strong>Add New Mapping.</strong>

![vCenter MFA 38](img_039.webp)

按如下方式配置设置：

- 将 <strong>Mapping type</strong> 设置为 <strong>Expression</strong>
- 在 <strong>Expression</strong> 字段中，添加以下值以<strong>提取域部分</strong>：

> <em>Item(Split([userPrincipalName], "@"), 2)</em>

- 将 <strong>Target attribute</strong> 设置为 <strong>urn:ietf:params:scim:schemas:extension:ws1b:2.0:User:domain</strong>，然后单击 <strong>OK</strong>。

![vCenter MFA 39](img_040.webp)

单击 <strong>Save</strong>。

![vCenter MFA 40](img_041.webp)

单击 <strong>Yes</strong> 确认。

![vCenter MFA 41](img_042.webp)

将 <strong>Provision Status</strong> 设置为 <strong>On</strong>，单击顶部的 <strong>Save</strong>。

![vCenter MFA 42](img_043.webp)

完成 user mapping 步骤后，需要<strong>将用户分配到 SCIM 配置</strong>，并在 vCenter 中授予<strong>必要的权限</strong>以允许其访问。

在[第 3 部分](https://nolabnoparty.com/configurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-3/)中，将通过启用额外的身份验证因素来完善 vCenter MFA 配置，进一步提升安全性。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2%2F&text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.2&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2%2F&title=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.2&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2%2F&schema=Array&description=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.2)[WhatsApp](https://wa.me/?text=Configurare%20VMware%20vCenter%20MFA%20con%20Microsoft%20Entra%20ID%20-%20pt.2%20https%3A%2F%2Fnolabnoparty.com%2Fconfigurare-vmware-vcenter-mfa-con-microsoft-entra-id-pt-2%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
