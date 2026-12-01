---
title: "同时使用Horizon Client和VPN Client"
date: 2023-08-21T16:13:17
categories:
  - "virtual-desktop"
tags: ["虚拟化", "UAG", "VDI", "VPN", "客户端", "注册表"]
params:
  original_url: "https://omom.cc:4433/?p=3027"
aliases:
  - "/posts/同时使用horizon-client和vpn-client/"
---
对于工程师来说，Horizon 环境中使用的 VDI 对于拥有可以安装客户 VPN 客户端的环境也很有用。
通常，如果客户没有 Horizon 基础架构让我们从外部访问（通过 UAG、MFA ...所有可能的安全性），不同的VPN客户端来支持我们的客户，结果可能是客户端之间的兼容性问题和笔记本电脑的降级。

要防止我的 Horizon 会话在激活 VPN 连接时结束，要进行的唯一更改是输入以下注册表项

`HKLM\Software\VMware， Inc.\VMware VDM\IpPrefix = n.n.n.n/m （REG_SZ）`

其中 n.n.n.n 是子网，m 是子网掩码中的位数。具体而言，必须用于 horizon Agent 与各种组件（Horizon Client、连接服务器等）之间连接的网络。

![](https://vmvirtual.blog/wp-content/uploads/2023/08/image-1024x634.png)
