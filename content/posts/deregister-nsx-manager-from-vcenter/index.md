---
title: "从 vCenter 注销 NSX Manager"
date: 2024-09-26T13:45:12
categories:
  - "virtualization"
tags: ["NSX", "vCenter", "VMware", "虚拟化"]
params:
aliases:
  - "/posts/从vCenter注销NSXManager/"
---
在 NSX 实施过程中添加计算管理器（compute manager）时，我们经常会遇到一条报错 “compute manager already registered with other NSX manager node”，原因在于该计算管理器/vCenter 之前曾添加到另一个 NSX Manager，但当时没有清理干净，vCenter 中仍残留着过期的条目。

在本文中，我们将介绍这个问题以及它的解决方法。

**问题现象** —— 向 NSX-T Manager 添加计算管理器时，报错 “compute manager already registered with other NSX manager”。

**原因** —— vCenter 的数据库中残留着某个先前 NSX Manager 的过期条目。

![](img_001.webp)

**临时解决办法（Workaround）**：使用 Multi NSX 选项将该 vCenter 添加到新的 NSX Manager 中，但这只在此前你是以 Multi NSX 模式将该 vCenter 添加到其他 NSX Manager 的情况下才有效，而我的情况并非如此。

![](img_002.webp)

**永久修复方法**是从 vCenter 中删除旧 NSX Manager 的过期条目，具体步骤如下。

访问 vCenter [https://fqdn/mob](https://fqdn/mob)

![](img_003.webp)

登录后，进入 “content” 超链接。

![](img_004.webp)

进入 “Extension Manager”

![](img_005.webp)

点击下方高亮的 “more”，查看所有扩展。

![](img_006.webp)

我们可以在扩展列表中看到相关的 NSX Manager 扩展。

![](img_007.webp)

点击该 NSX Manager 扩展进入详情，可以看到与 NSX-T 3.2.3.1 的关联已经存在。

复制截图中高亮的 Key/string，这个 Key/string 将在后续步骤中用于删除该 NSX Manager 的关联。

![](img_008.webp)

再次进入 Extension 列表，这次点击 “UnregisterExtension” 超链接

![](img_009.webp)

用之前复制的 Key/String 进行搜索，然后点击 Invoke method

![](img_010.webp)

我们再检查一次 Extension 列表：可以看到 **“NSX manager association is no longer present”**

![](img_011.webp)

**最后一步** —— 尝试重新向 NSX Manager 添加计算管理器。

**结果** —— 计算管理器添加成功。

![](img_012.webp)

以上就是今天博客的全部内容，后续博客中我们还会讨论一些新话题，敬请关注……！！
