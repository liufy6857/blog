---
title: "Workspace ONE Access 同意横幅"
date: 2022-07-14T18:39:07Z
lastmod: 2022-07-14T18:39:07Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面"]
---

你可能以为添加许可横幅（consent banner）会很简单。你大概已经查看过 Administration Console 和 Appliance Settings 了。遗憾的是，该设置<em>并不</em>容易找到，而且也没有全局的许可横幅。

首先，导航到 Workspace ONE Access 设备（appliance）的 Administration Console。

单击 Identity & Access Management 选项卡，然后单击 Setup。

![图片](img_001.webp)

单击 Connector 的 worker 链接。

![图片](img_002.webp)

将选项更改为 Auth Adapters

![图片](img_003.webp)

单击 <strong>CertificateAuthAdapter</strong> 链接。系统会将您重定向到 <strong>Authentication Adapter</strong> 页面。注意：页面加载可能需要稍等片刻。如果您只看到一个名称文本框，请刷新浏览器页面。

选中 <strong>Enable Certificate Adapter</strong> 复选框以启用证书适配器。

![图片](img_004.webp)

选中 <strong>Enable Consent Form before Authentication</strong> 复选框，以在身份验证前启用许可表单。

在文本框中添加 <strong>Consent Form Content</strong> 文本。

![图片](img_005.webp)

单击 <strong>Save</strong>。

导航至 <strong>Identity & Access Management</strong> > <strong>Manage</strong> > <strong>Policies</strong>。

![图片](img_006.webp)

单击正在使用的 Policy Name。

![图片](img_007.webp)

单击 <strong>Edit</strong>。

![图片](img_008.webp)

单击 <strong>Configuration</strong>。

![图片](img_009.webp)

在我的情况下，我只关注 <strong>Web Browser Device Type</strong>。在 <strong>Web Browser</strong> 所在行单击 <strong>All Ranges</strong> 链接。根据需要重新排列策略规则。确保将 <strong>then the user may authenticate using</strong> 设置为 <strong>Certificate</strong>，即使未使用智能卡也是如此。

![图片](img_010.webp)

依次单击 <strong>SAVE</strong>、<strong>NEXT</strong>，然后再次单击 <strong>SAVE</strong>。

注销或打开一个新的浏览器窗口，验证在进行身份验证<em>之前</em>是否会显示 <strong>Consent Banner</strong>。

![图片](img_011.webp)
