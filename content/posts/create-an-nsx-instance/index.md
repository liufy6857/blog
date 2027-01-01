---
title: "创建 NSX+ 实例"
date: 2023-10-12T13:00:55Z
lastmod: 2023-10-12T13:00:55Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全"]
---

购买 NSX+ 或开始试用时，您会收到一封类似于下面的电子邮件（我这里收到的是试用邮件）：

![图片](img_001.webp)

点击邮件中的“link”链接将跳转到 VMware Cloud Services Platform (CSP)。您需要选择一个与 NSX+ 配合使用的组织，或新建一个组织。

![图片](img_002.webp)

![图片](img_003.webp)

我选择创建一个新组织，并点击了 <strong>Create Organization</strong> 按钮。

输入组织名称，并勾选复选框以同意《服务条款》（Terms of Service）。

![图片](img_004.webp)

点击 <strong>Create Organization and Complete Sign-Up</strong> 按钮。

接受“向合作伙伴披露数据”（Data Disclosure to Partners）协议。

![图片](img_005.webp)

点击 <strong>Continue</strong> 按钮。

随后您应该会进入 NSX+ Onboarding 页面。

![图片](img_006.webp)

在 CSP 中，您需要为用户或组添加相应的角色，以便他们能够访问 NSX+。

点击用户名/组织旁边的下拉菜单。

![图片](img_007.webp)

点击 <strong>View Organization</strong>。

![图片](img_008.webp)

在“Identity & Access Management”下，选择 <strong>Active Users</strong>（您也可以在用户组上完成以下操作）

![图片](img_009.webp)

选择要修改的用户，然后点击 <strong>Edit Roles</strong> 链接。

在 NSXPlus 角色下拉菜单下，为该用户选择相应的角色（可以看到我为自己选择了所有角色）。

![图片](img_010.webp)

点击 <strong>Save</strong> 按钮。

![图片](img_011.webp)

现在，您应该能在该用户下看到相应的角色。

点击左侧的 <strong>Services</strong> 选项。

![图片](img_012.webp)

点击 NSX Plus 卡片上的 <strong>Launch Service</strong> 链接

![图片](img_013.webp)

点击 <strong>Set Up NSX Services</strong> 按钮。

为您的第一个实例命名（本示例中为 EPSG Pre-Prod Trial Instance）。

![图片](img_014.webp)

单击 <strong>Next</strong> 按钮。

![图片](img_015.webp)

选择合适的订阅。在本示例中，仅选择了 VMware NSX+ Enterprise with Threat Prevention / VMware NSX+ Distributed Firewall with Threat Prevention / VMware NSX+ Policy Management for VMC on AWS (hidden)。该选项有时也称为策略管理器即服务（Policy Manager as a Service，PMaaS）选项。

单击 <strong>Deploy Instance</strong> 按钮。

![图片](img_016.webp)

在此过程进行期间，用户界面中不会显示太多内容。

![图片](img_017.webp)

如果单击正在部署的实例，您只会看到其状态为 <strong>In Progress</strong>。

![图片](img_018.webp)

您可以单击“Subscriptions”旁边的“1”来查看正在部署的内容。

![图片](img_019.webp)

创建实例后，您应该会看到 Deployment State 显示为 Success。

![图片](img_020.webp)

现在，您应该已准备好载入一个或多个本地 NSX Manager。
