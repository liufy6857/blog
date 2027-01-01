---
title: "为 Horizon Cloud Service 配置 Microsoft Entra ID SSO"
date: 2026-04-22T08:08:08
lastmod: 2026-04-22T08:08:12
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Entra ID", "单点登录", "SSO"]
---

## <strong>概述</strong>

本文提供在 Omnissa Horizon Cloud Service 中为已加入 Entra ID 的桌面池和应用程序池配置 Microsoft Entra ID 单一登录（SSO）的完整要求和分步说明。

## <strong>简介</strong>

Omnissa Inc. 近期宣布，在基于 Azure provider 的 Edge 部署中，Horizon Cloud Service 支持为已加入 Entra ID 的桌面和应用程序池启用 Entra ID SSO。该功能可为虚拟桌面实现基于 Microsoft Entra ID 的端到端单一登录，从而简化身份验证并提升用户体验。

参考：https://community.omnissa.com/forums/topic/71925-entra-id-sso-for-horizon-cloud-services-on-azure-invite%E2%80%91only-roll-out/

## <strong>先决条件</strong>

<strong>Omnissa Horizon Client 要求</strong>

- Horizon Client 版本 2512.x 或更高（Windows 客户端）
- 客户端主机操作系统必须满足以下最低版本要求：
  - Windows 11 24H2 Enterprise 单会话，且已安装 2025 年 10 月安全累积更新或更高版本
  - Windows Server 2025，且已安装 2026 年 1 月安全累积更新或更高版本

<strong>Microsoft Entra ID 与 Azure 订阅要求</strong>

- Microsoft Entra ID 租户
- 与同一 Entra ID 租户关联的 Azure 订阅
- Microsoft Entra ID P1 许可证

<strong><em>许可说明：</em></strong>要创建并配置用于无密码 SSO（Seamless SSO）的可信设备组，Entra ID 租户需要 P1 许可证。如果不满足此要求，用户将在首次启动尝试时收到一次性同意提示。

<strong>服务主体与权限</strong>

- 可以沿用用于 Edge 部署的现有服务主体（应用注册）；不过建议新建一个。配置完成 Entra ID SSO 后，可以删除该服务主体或撤销其权限。
- 为用于 Entra ID SSO 配置的服务主体添加以下两个权限：
  - Application-RemoteDesktopConfig.ReadWrite.All
  - Application.Read.All

<strong>Azure provider 上的 Horizon Cloud Service</strong>

- 具有有效许可证的 Horizon Cloud Service Next-Gen 租户
- 在 HCS 管理门户中已配置 Microsoft Entra ID 用户身份
- Edge/Unified Access Gateway 已部署并运行（标准模式和高级模式的 UAG 均受支持）

<strong>重要说明：</strong>截至 2026 年 4 月，该功能尚未在所有 HCS 租户上默认启用。在继续配置之前，您需要联系 Omnissa Horizon Cloud Service 团队启用该功能标志。

<strong>Horizon Agent、池、池组及要求</strong>

- 单会话和多会话的 Windows 10/Windows 11 客户机操作系统
- 基于 Windows 10/Windows 11 客户机操作系统的已发布应用程序
- Omnissa Horizon Agent 版本 25.4.0 或更高
- 已使用配置为 Microsoft Entra ID 的计算机身份置备的池
- 已在池组（Pool Group）的 policies 部分中开启 TrueSSO

## <strong>任务列表：</strong>

1. 创建 Azure 服务主体
2. 创建可信设备组和用户组
3. 使用 Omnissa 提供的 PowerShell 脚本配置 Entra ID SSO
4. 验证 Entra ID SSO（<em>观看文章底部的视频片段</em>）
  - 连接到桌面池并验证 Entra ID SSO
  - 连接到已发布应用程序并验证 Entra ID SSO

假设基于 Azure Edge 的 Horizon Cloud Service 已部署完成，且 Entra ID 已在 Horizon Cloud Universal Console 中注册为用户身份。桌面池和已发布应用程序池已经使用受支持版本的 Horizon Agent 完成配置。

![图片](img_001.webp)

![图片](img_002.webp)

接下来，我们将准备一个单独的服务主体并配置 Entra ID SSO。

<strong>步骤 1：为 Entra ID SSO 配置创建 Azure 服务主体（应用注册）</strong>

1.1 使用具有相应权限的账户登录 Microsoft Entra ID 门户 https://entra.microsoft.com/#home，在左侧导航窗格中依次进入 [App registrations] > [New registration]。

![图片](img_003.webp)

1.2 在 [Name] 中填写您选择的名称 > 在支持的账户类型部分选择 [Single tenant only] > [Register]。

![图片](img_004.webp)

1.3 展开新建的服务主体 > 选择 [Certificate & Secrete] > [New Client Secrete] > 为客户端密码添加说明和过期日期 > [Add]。

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

1.4 复制并妥善保管 [Value] 列中显示的客户端密码。后续使用 PowerShell 脚本配置 SSO 客户端时将需要此密码。

重要：请立即复制并妥善保管客户端密码值。该值仅在创建时可见，之后无法检索。执行 SSO 配置脚本时将需要此值。

![图片](img_008.webp)

1.4 选择 [API permissions] > [Add permission] > [Microsoft Graph] > [Application permission] > 找到 [Application.ReadWrite.All] 和 [Application-RemoteDesktopConfig.ReadWrite.All] > [Add permission]。

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

1.5 为服务主体添加权限后，查看状态列会看到 [Not granted for Entra ID tenant]。此时需要授予权限。

![图片](img_014.webp)

1.6 选择 [Grant admin consent for Entra ID tenant]。在我的示例中 Entra ID 租户名称为 omniglobe > [Yes] > 确认权限状态已变为 [Granted] 并显示绿色对勾。

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

步骤 2：创建可信设备组和用户组

本步骤中我们将创建可信设备组和用户组。

2.1 如果您已从 Microsoft Entra ID 门户注销，请使用具有相应权限的账户在 https://entra.microsoft.com/#home 重新登录，在左侧导航窗格中依次进入 [App registrations] > [Groups] > [New Group]

![图片](img_018.webp)

2.2 在 Group type 下选择 [Security] > 定义 [Group name] > 在 [Membership typ] 下拉菜单中选择 [Dynamic Device] > [Add dynamic query] > 将 Property 设为 [device trust type]，运算符设为 [Equals] > 值设为 [AzureAD] > [Save] > [Create]，确认可信设备组已创建成功。

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

2.3 创建用户组

[Groups] > [New Group] > 在 Group type 下选择 [Security] > 定义 [Group name] > 在 Membership typ 下拉菜单中选择 [Assigned] > [Create]，确认用户组已创建成功。

![图片](img_023.webp)

![图片](img_024.webp)

将用户添加到用户组中。

![图片](img_025.webp)

为用户组分配 [Virtual machine user login] 角色。登录 Azure 门户 > [Access Control (IAM)] > [Add] > [Add role assignment]。

<em>说明</em>：Entra ID 用户若要登录 Azure 订阅中的 VM（HCS 桌面），“Virtual machine user login” 角色是必需的。

![图片](img_026.webp)

[Members] > [User, Group or Service Principal] > [select members]

![图片](img_027.webp)

选择您创建的用户组 > [Select] > [Review and assign]。

![图片](img_028.webp)

![图片](img_029.webp)

步骤 3：使用 Omnissa 提供的 PowerShell 脚本配置 Entra ID SSO

说明：如前所述，Omnissa Inc. 将负责在您的 HCS 租户上启用 Entra ID SSO 功能标志（截至 2026 年 4 月该功能尚未默认启用），并提供用于配置 SSO 的 PowerShell 脚本。

3.1 准备执行 PowerShell 脚本的语法。您总共需要执行 3 个脚本以完成 SSO 配置及验证。

3.1-a 使用您在步骤 2 中创建的服务主体生成访问令牌。

```
./EntraID-ConfigureSSO.ps1 -Action getGraphAccessToken -TenantId "<AZURE_TENANT_ID>" -ClientId "<AZURE_APP_CLIENT_ID>" -ClientSecret "<AZURE_APP_CLIENT_SECRET>"
```

<strong>TenantId</strong> = 您的租户 ID，可在服务主体中确认
<strong>ClientId</strong> = 服务主体的应用程序（客户端）ID
<strong>ClientSecret</strong> = 您在步骤 1.4 中创建的证书与密码

![图片](img_030.webp)

![图片](img_031.webp)

3.1-b 为资源应用程序和客户端应用程序配置 SSO。可选配置可信设备组

```
./EntraID-ConfigureSSO.ps1 -Action configureSso -ResourceAppClientId "<OMNISSA_RESOURCE_APP_ID>" -HorizonClientAppId "<HORIZON_CLIENT_APP_ID>" -Token $env:token -TrustedDeviceGroupObjectId "<DEVICE_SECURITY_GROUP_OBJECT_ID>"
```

```
ResourceAppClientId = 由 Omnissa 提供，使用以下值
"b3227489-6673-4623-b081-b805fb2f8009"

HorizonClientAppId = 由 Omnissa 提供，使用以下值
"d3a04047-d60c-48cf-b5e7-a3e2de053447"

TrustedDeviceGroupObjectId = 您在步骤 2.2 中创建的可信设备组的 ID（见下文）
```

![图片](img_032.webp)

3.1-c（可选）检查资源应用和客户端应用当前的 SSO 配置状态。可选验证可信设备组的配置。

```
./EntraID-ConfigureSSO.ps1 -Action checkSso -ResourceAppClientId "<OMNISSA_RESOURCE_APP_ID>" -HorizonClientAppId "<HORIZON_CLIENT_APP_ID>" -Token $env:token -TrustedDeviceGroupObjectId "<DEVICE_SECURITY_GROUP_OBJECT_ID>"
```

3.2 准备工作已全部就绪。现在开始配置 SSO 吧！

您可以从 Azure Cloud Shell 或 PowerShell 中执行该 PowerShell 脚本。在我的示例中，我将从 PowerShell 中执行。如果选择 PowerShell 方式，需要在您的 PC 上安装 Az 模块。

3.2.1 登录您的 Azure 账户，执行前面准备的 3 条命令（3.1-a-c），并验证 SSO 是否已成功配置。

在此演示中，我将 Omnissa 提供的 PowerShell 脚本文件“EntraID-ConfigureSSO.ps1”放在 Downloads 文件夹中，并将从该目录执行命令。您可以根据自己的环境和偏好调整文件路径。

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

3.2.2 导航到 Entra ID 门户 > [Enterprise apps] > [All applications] > 找到名为 [Horizon Cloud Service Client] 的应用，该应用是作为步骤 3.2.1 的一部分为 Entra ID SSO 创建的。

![图片](img_036.webp)

3.2.3 单击应用程序名称超链接，然后点击 [Grant admin consent for [Your Organization Name]] 按钮，仔细查看请求的权限，并点击 [Accept] 向应用程序授予所需权限。

![图片](img_037.webp)

![图片](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

如果一切顺利，您将在 Horizon Cloud Service Client 企业应用程序中看到 2 个管理员同意记录。

![图片](img_041.webp)

步骤 4：通过登录 HCS 桌面池和应用程序验证 Entra ID SSO

假设您已经有了一个已加入 Entra ID 的桌面池和应用程序池，并且已在池组策略中启用 TruSSO。

![图片](img_042.webp)

![图片](img_043.webp)

4.1 如先决条件部分所述，在兼容的客户端操作系统上启动受支持版本的 Horizon Client（版本 2512.x 或更高），点击 Horizon Client 应用程序右上角的 […] 菜单按钮，然后从下拉菜单中选择 [Microsoft Entra ID]。

![图片](img_044.webp)

![图片](img_045.webp)

4.2 在 Horizon Client 应用程序中输入 Horizon Cloud Service 代理 URL，使用您公司的域和有效的用户名/密码凭据进行身份验证，然后启动您有权使用的桌面或已发布应用程序，验证 Entra ID SSO 是否按预期工作。观看下方演示视频了解该流程的实际操作。
