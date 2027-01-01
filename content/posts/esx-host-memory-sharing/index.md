---
title: "ESXi 主机内存共享"
date: 2024-11-12T09:26:30Z
lastmod: 2024-11-12T09:26:30Z
categories:
  - "virtualization"
tags: ["VMware", "内存共享", "TPS"]
---

## 简介

首先，为什么我会在 2024 年把主机称为 ESX？嗯，因为博通（Broadcom）在今年 10 月将名称改回了 ESX。然而，就像许多品牌更名一样，用户界面（UI）未必会立刻同步跟进。在这篇博文中，你仍然会看到我提到 ESXi Host Client，因为这目前仍是已安装产品的名称。因此在接下来的内容中，当提到 VMware 主机操作系统时，它们运行的将是 ESX 而不是 ESXi。我知道这很奇怪（我们大家都有同感！）。

回到这篇博文的正题……

在我的实验环境中，我并不担心某些安全设置。内存共享就是其中之一。我想尽可能压榨出我那简陋的双主机实验环境的全部性能。这里我不会深入探讨透明页共享（Transparent Page Sharing, TPS）的具体细节，但如果你感兴趣，可以阅读更多内容。（[https://knowledge.broadcom.com/external/article/32362](https://knowledge.broadcom.com/external/article/323624/additional-transparent-page-sharing-mana.html)[4](https://knowledge.broadcom.com/external/article/323624/additional-transparent-page-sharing-mana.html)[/additional-transparent-page-sharing-mana.html](https://knowledge.broadcom.com/external/article/323624/additional-transparent-page-sharing-mana.html)）

## 操作方法

这是一个非常容易配置的设置，但它确实需要重启主机，因此最好在构建和配置虚拟机之前尽早完成。更不用说，如果已经构建了虚拟机，在虚拟机也重启之前，该设置是不会生效的。

唯一需要配置的就是将主机的 <strong>高级设置（Advanced Setting）</strong> `Mem.ShareForceSalting` 修改为 0。

在 <strong>ESXi Host Client</strong> 中，选择 <strong>管理（Manage）</strong> 菜单项。在 <strong>系统（System）</strong> 选项卡上，选择 <strong>高级设置（Advanced settings）</strong>，然后筛选 `Mem.ShareForceSalting`。

![图片](img_001.webp)

从列表中选择该 <strong>键（Key）</strong>，然后选择 <strong>编辑选项（Edit option）</strong>。

![图片](img_002.webp)

在 <strong>Edit option – Mem.ShareForceSalting</strong> 窗口中，将 <em>新值（New value）</em> 配置为 0，然后选择“保存（Save）”。

![图片](img_003.webp)

继续为所有希望启用透明页共享（TPS）的主机配置此设置，这意味着虚拟机在条件允许时<strong>可以</strong>共享内存空间。

---
