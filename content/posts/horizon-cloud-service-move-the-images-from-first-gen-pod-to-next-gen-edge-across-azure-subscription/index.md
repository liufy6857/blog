---
title: "Horizon Cloud Service：跨 Azure 订阅将镜像从第一代 POD 迁移到下一代 Edge"
date: 2024-05-26T13:52:29
lastmod: 2024-05-26T13:52:31
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Microsoft Azure", "Edge", "镜像", "迁移"]
---

#### 简介

由于 VMware by Broadcom（截至本文发布时）已宣布 Horizon Cloud Service (HCS) First Gen 的服务终止 (EOS)，现有客户正在迁移到 HCS – Next Gen。VMware 提供了[自助迁移工具](https://docs.omnissa.com/bundle/nextgen-HCS-migration/page/Self-ServiceMigrationofFirst-GenerationHorizonCloudonMicrosoftAzureDeploymentstoHorizonCloudService-next-gen.html)以实现无缝迁移，它会处理所有现有镜像和桌面池，包括用户授权的迁移。然而，部分客户出于合理原因不希望使用自助迁移工具，而是手动并行部署 Next Gen Edge，但希望继续使用当前在 First Gen 中使用的镜像。

本文将介绍这样一种客户场景：客户在新的 Azure 订阅中手动部署 Next Gen Edge，并将与 First Gen POD/Azure 订阅关联的现有镜像迁移到 Next Gen Edge。镜像需要跨 Azure 订阅迁移。

#### 前提条件

1) 对 HCS – Next Gen 中特定于提供程序（Azure 订阅）的资源组（<strong>即</strong> <strong>vmw-hcs-<provider-id>-base-vms></strong>）具有读写访问权限（即 contributor 访问权限），以便在其中创建虚拟机；该资源组位于 HCS First Gen 订阅的 Microsoft Azure SIG 中。

2) 虚拟机所在的 Azure 区域应与 HCS – Next Gen (v2) 提供程序的区域相同。

#### <strong>工作流程</strong>

我们将执行以下步骤。

1) 将 First Gen 已发布的镜像捕获并上传到 Microsoft Azure Shared Image Gallery (SIG)。

2) 从 SIG 镜像在 HCS – Next Gen Azure 订阅中创建虚拟机，并将其放在用于 Next Gen 镜像的特定资源组中。Next Gen 镜像资源组的名称格式应类似于 < vmw-hcs-xxxxx-base-vms >

3) 删除与 First Gen 相关的 Windows 注册表项。

4) 将在步骤 2 中创建的虚拟机作为 Microsoft Azure Custom VM 导入 HCS – Next Gen。

5) 在 HCS – Next Gen 中发布该镜像。

#### <strong>让我们开始吧…</strong>

步骤 1：登录您的 Horizon Cloud on Azure First Gen 管理控制台，确定需要迁移到 Next Gen Azure 订阅的镜像名称、版本和镜像副本名称。在 HCS Next Gen 中，Azure 订阅也被称为 "Provider"。仅供了解 🙂

在我的示例中，镜像名称 = mp-image5，版本 = 1.0，镜像副本名称 = mp-image5-1-0

![图片](img_001.webp)

![图片](img_002.webp)

![图片](img_003.webp)

步骤 2：登录您的 First Gen Azure 订阅 > 导航到 [Virtual Machine] > 找到镜像虚拟机名称 > 点击 [Virtual Machine] 名称 > 选择 [Captuer]。

![A screenshot of a computer Description automatically generated](img_004.webp)

![A screenshot of a computer Description automatically generated](img_005.webp)

在下一页 > 导航到 [Basics] 菜单 > 为 [Target Azure Compute Gallery] 指定名称 > Operating System State= <strong>Specialized</strong>（这是必须的）> 为 [Target VM Image Definition] 指定名称 > 填写 [Version Number] > Default replica count =1 > Storage sku = Standard HDD LRS > 选择 [Verify] 和 [Create]。

![图片](img_006.webp)

![图片](img_007.webp)

"Target VM Image Definition" 应类似如下所示。

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

确认部署已成功完成，然后选择 [Go to resource]。

![图片](img_011.webp)

步骤 3：点击 [Create VM]

![图片](img_012.webp)

在 Project details 部分，选择用于 Next Gen Edge 的 Azure 订阅，并选择 Next Gen 镜像所在的资源组名称。资源组名称以 "vmw-hcs" 开头，以 "base-vms" 结尾。

填写 [Virtual machine name]、[Region] 的详细信息，[Availability options] 为可选项，选择您在步骤 2 中创建的 SIG 镜像、虚拟机大小，并允许 RDP。

![图片](img_013.webp)

![图片](img_014.webp)

导航到 [Networking] 选项卡 > 选择用于 Next Gen 的 [Virtual Network] > 选择桌面 [Subnet] > 允许 RDP > 点击 [Review + Create]。

![A screenshot of a computer Description automatically generated](img_015.webp)

![图片](img_016.webp)

确认虚拟机创建已成功完成。

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

步骤 4：通过 RDP 连接到步骤 3 中新建的虚拟机，并在 Guest OS 上删除以下注册表项。如果您在 V1 镜像中指定的本地管理员账户无法使用，可以使用 "administrator" 账户进行 RDP。

注意：如果忘记清理注册表，Next Gen 中的桌面池部署将会失败！

HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Agent\Configuration\Broker
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Agent\Identity\Bootstrap
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Agent\Identity\LastMachineId
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Agent\Identity\MachineId
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Node Manager\Broker Public Key
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Node Manager\Broker SSL Certificate Thumbprint
HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware VDM\Node Manager\MS Transport

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

![图片](img_026.webp)

步骤 5：登录 Next Gen Horizon Universal Console > 导航到 [Image] > [Add] > 填写 [Image Name] 和 [Marker]，然后点击 [Next]。

![图片](img_027.webp)

在 [Image Source] 部分，选择 [Microsoft Azure Custom VM] > [Next]。

![图片](img_028.webp)

在 [Image Details] 中，指定 [Site]、[Horizon Edge]、[Provider]；在 [Select VM] 部分，您应该能看到新建的镜像虚拟机（在我的示例中为 [mp-image5-1-0]）> 从下拉列表中选择镜像的 [OS] > 提供镜像本地管理员的用户名/密码 > [Add]。

![图片](img_029.webp)

![图片](img_030.webp)

您可以看到，将镜像添加到 Horizon Cloud Next Gen 的操作处于 [In progress] 状态 > 一段时间后状态将变为 [Ready to Publish] > 点击 [Image Name] 超链接。

![图片](img_031.webp)

![图片](img_032.webp)

选择镜像 [Version] > [Publish] > 选择 [Edge] > [Next] > 在属性部分点击 [Next] > 在 Agent 部分，打开 [Install Agent] 切换按钮 > [Next] > 在已发布镜像操作部分，选择用于 HCS – Next Gen 的 Azure [vNet] 和 [Subnet] > [Publish]。

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

![图片](img_037.webp)

镜像发布处于 [In progress] 状态。

![图片](img_038.webp)

镜像状态显示为 [Published]，可用于在 HCS – Next Gen 上部署桌面池！！！

![图片](img_039.webp)

![图片](img_040.webp)
