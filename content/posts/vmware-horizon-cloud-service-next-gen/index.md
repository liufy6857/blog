---
title: "VMware Horizon Cloud Service 下一代"
date: 2022-08-11T16:34:31
lastmod: 2022-08-11T16:34:33
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Microsoft Azure", "架构"]
---

## 简介

VMware 于 2021 年底左右发布了全新的 Horizon Cloud Service Next-gen（又名 Titan、Horizon Cloud V2），以[有限](https://blogs.vmware.com/euc/2021/10/vmworld-2021-next-generation-horizon.html)[可用](https://blogs.vmware.com/euc/2022/02/vmware-horizon-next-generation-now-in-limited-availability.html)（LA）形式提供。如今，它已于 2022 年 8 月 11 日正式全面可用（GA）。Next-gen 完全由 API 驱动，采用无 POD 架构，具备先进的自动化能力、改进的可视化与故障排查能力、前所未有的可扩展性，并且相比当前的 Horizon Cloud Service（V1），其管理组件的基础设施成本更低。

## 发行说明

请访问 Horizon Cloud Next-gen 发行说明[页面](https://docs.omnissa.com/bundle/HorizonCloudService-next-gen-ReleaseNotes/page/HorizonCloudService-nextgen-ReleaseNotes.html)，了解后续更新和管理员指南。

## 架构

![图片](img_001.webp)

## Horizon Edge Gateway

在 Next-gen 架构中，POD manager 的功能已完全迁移至控制平面（Control Plane），因此不会在客户 Azure 订阅中部署 POD manager VM（2 台）。系统引入了名为“Horizon Edge Gateway”的新管理组件，它使用 Azure Kubernetes Service（AKS）托管 Horizon Edge Gateway，从而提供高可用性。Horizon Edge Gateway 负责从代理（agent）收集监控数据、部署 Unified Access Gateway（UAG）以及提供单一登录（SSO）功能。

## 入门先决条件

从高层来看，入门（onboarding）的先决条件与 Horizon Cloud Service V1 类似。但除此之外，Next-gen 强制要求为用户身份验证提供身份提供程序（IdP），可以是 Azure Active Directory、VMware Workspace ONE Access SaaS 或本地部署版本。以下是入门所需的先决条件。有关 Next-gen 新部署的详细要求清单，请访问 [doc.vmware.com](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html) 页面。

- 用于登录 VMware Cloud Services Platform（CSP）的 My VMware 账户
- Microsoft [Azure 订阅](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html#microsoft-azure-subscription-requirements-1) / 服务主体账户（[应用注册](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.getstarted15/GUID-DC011997-CE9E-4B38-9C4F-57104226218C.html#creating-the-horizon-cloud-app-registration-4)）
- 用于 Horizon Edge 和 Unified Access Gateway 的 Azure [容量要求](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html#microsoft-azure-capacity-requirements-2)
- 用于 Horizon Edge AKS 部署的用户托管标识（User Managed Identity）
- Azure vNET / 子网 / DNS（[网络要求](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html#network-requirements-3)）
- 用于 AKS 群集的 Azure NAT 网关（[网络要求](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html)）
- 用于用户身份的身份提供程序（Azure AD 或 Workspace ONE Access）
- 用于计算机身份的 Windows Active Directory 域服务
- 具有适当[权限](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-63AB2398-E82F-4EF2-BC7F-145D79E28769.html#active-directory-requirements-7)的域绑定和域加入账户（每种账户各需 2 个）
- 用于 SSO 的 Active Directory 证书服务（证书颁发机构，可选）
- 用于 Unified Access Gateway（UAG）的公网/私网 FQDN 和证书
- [DNS/端口](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-DC7475F1-51DB-41F0-97F1-E96B1DF995A6.html)要求

<strong>Horizon Edge AKS 的用户托管标识要求：</strong>

使用 AKS 群集的 Horizon Edge 需要一个用户托管标识，需在管理 VNet 的资源组范围具有 Network Contributor 角色，并在 Microsoft Azure 订阅范围具有 Managed Identity Operator 角色。请按照以下步骤配置用户托管标识。

i) 登录 https://portal.azure.com，在搜索栏中搜索关键字 “User Assigned Managed Identity”。

![图片](img_002.webp)

![图片](img_003.webp)

ii) 指定您的 [Subscription] 和 [Resource Group]，即部署 Azure 部署所用 vNET 的位置。选择 Azure [Region]，并为“User Assigned Managed Identity”取一个您选择的名称。

![图片](img_004.webp)

iii) 确认您已成功创建“User Assigned Managed Identity”。后续需要在 Horizon Edge 部署向导中指定该标识，因此请记下其名称。

![图片](img_005.webp)

iv) 导航到您计划部署 Horizon Edge 的 Azure 订阅。

![图片](img_006.webp)

v) 在订阅页面的左侧窗格中导航到 [Access Control (IAM)] > [Add] > [Add Role Assignment] > 搜索关键字 [Network Contributor] 并选择它 > [Next] > 在 Members 下选择 [Managed Identity] > 点击 [Member] 旁的 [+select member] 超链接 >

vi) 屏幕右侧将显示新的“Select manage identity”窗格。指定您的 [Subscription]，将 [Managed identity] 设为 user assigned managed identity > 在 Select 中选择您在步骤 iii) 中创建的用户托管标识 > 点击窗格底部的 [Select] > 选择 [Review + Assign]。

vii) 对 “Managed Identity Operator” 角色重复步骤 v) 和 vi)。

vii) 确认角色已按如下所示完成分配。

![图片](img_007.webp)

## Next-gen 引入的新参数

Next-gen 引入了几个 Horizon Cloud v1 中没有的新参数。

- Horizon Edge – 负责监控和 SSO 的管理组件
- Provider – Azure 订阅
- Pool template – 桌面组
- Pool – 池模板的逻辑分组
- SSO - 单一登录

## 入门工作流及预估时间

如果满足上述所有先决条件，入门的工作流及所需预估时间如下。

1. 初始 CSP 入门 – 3~5 分钟（仅首次入门时需执行一次）
2. 域注册和身份提供程序 – 2~3 分钟
3. Horizon Edge 和 Unified Access Gateway 入门 – 15 分钟
4. SSO 配置 – 5 分钟（可选）
5. 映像导入 – 5 分钟
6. 映像发布 – 20 分钟
7. 池模板 / 池 / 授权 – 5~7 分钟
8. 访问桌面 – 1 分钟

## 让我们完成第一个 Horizon Cloud Next-gen 环境的入门

在本节中，我将展示从零开始完成 Horizon Cloud Next-gen 入门的步骤。工作流 #1 我会通过截图和说明进行介绍，工作流 #2-8 则通过视频片段展示。

在开始入门之前，您必须购买 Horizon Cloud Service Universal 许可证，或者注册 Horizon Cloud Next-gen 评估计划。

<em>说明：本工作流中不包含 WS1 Access、Active Directory、证书颁发机构以及 Azure vNET/子网的配置。这些视为已预先配置。</em>

<strong>工作流 #1：初始 CSP 入门</strong>

1. 1 访问 [https://console.cloud.vmware.com]，并使用与 Horizon Cloud Next-gen 租户关联的 myvmware 账户/密码登录。

![图片](img_008.webp)

1.2 系统将提示进入 [Select or Create Organization] 页面。您将在此 CSP 账户下创建您的组织。选择 [+Create Organization]，然后选择 [Continue]。

![图片](img_009.webp)

1.3 输入您选择的名称，勾选 VMware Cloud Services 服务条款，然后选择 [Create Organization and Complete Sign-up]。

![图片](img_010.webp)

1.4 在下一页中，展开 [Identity & Access Management] 下的 [Active Users] > 选择您的用户账户 > [Edit Roles]。

![图片](img_011.webp)

1.5 根据需要选择 [Organization Owner] 或 [Organization Member]。我的示例中选择 [Organization Owner]。在“Assign Service Roles”部分，选择 [Workspace ONE] > 点击 “with roles” 旁的下拉菜单 > 选择 [Admin] > 在 “Horizon Cloud Service” 下选择 [Administrator] > [SELECT] > [Save]。

<strong>重要</strong>：在 “Horizon Cloud Service” 部分下，至少需要选择 administrator 角色才能继续进行 Next-gen 入门。当然，您可以根据需要选择多个角色。

![图片](img_012.webp)

1.6 在下一页的 [Services] 部分下，您将看到 “Workspace One” 磁贴。如果您的 Horizon Cloud 租户来自有限可用（Limited Availability）阶段，且该租户未与 Workspace ONE Intelligence 集成，则会在 [Services] 下看到 “Horizon Cloud Service” 磁贴。

![图片](img_013.webp)

![图片](img_014.webp)

1.7 点击服务磁贴底部的 [Launch Service]。您将被重定向到 Horizon Cloud 区域选择页面。根据您所在位置选择区域（我的示例中为日本）。勾选服务条款，然后选择 [Save and Continue]。

![图片](img_015.webp)

1.8 接下来您将看到 Horizon Universal Console 欢迎页面。至此，工作流 #1 已完成！！！

![图片](img_016.webp)

<strong>工作流 #2 至 8：Horizon Edge 入门</strong>

*视频片段*

## 访问 Next-gen 桌面

根据初始 GA 公告，要访问 Next-gen 桌面/应用程序，您需要通过 URL https://cloud.vmwarehorizon.com 进行访问。该 URL 对所有 Next-gen 客户都是通用的。输入您的公司域（在我的示例中公司域为 “EUC”）后，您将被重定向到身份提供程序（iDP）。输入用户名和密码进行用户身份验证。通过 iDP 完成身份验证后，您可以使用 Horizon Client 或浏览器启动桌面/应用程序。

<strong>说明：</strong><em>Blast 协议是 Horizon Next-gen 中的行业标准协议。不再支持 PCoIP 协议。</em>

1. 访问 https://cloud.vmwarehorizon.com，并输入您在入门期间于身份提供程序中配置的公司域。

![图片](img_017.webp)

通过原生 Horizon Client 访问时，将 https://cloud.vmwarehorizon.com 定义为 [Connection Server Name] > 选择 [Connect]。随后您将被重定向到 Sign in with SSO 页面。

![图片](img_018.webp)

输入 [Company Domain] > [Select Continue]。

![图片](img_019.webp)

2. 您将被重定向到 iDP 页面，输入用户名和密码并选择 [Sign In]。

![图片](img_020.webp)

3. 您将看到您有权使用的桌面和应用程序。

![图片](img_021.webp)

4. 使用 Horizon Client 或浏览器启动桌面。

![图片](img_022.webp)

5. 现在您已登录到桌面！

说明：如果您未配置 SSO，则在启动桌面时会提示您再次输入用户名和密码。

![图片](img_023.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/vmware-horizon-cloud-service-next-gen)
