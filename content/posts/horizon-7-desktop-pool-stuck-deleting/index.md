---
title: "vmware horizon 7 桌面池无法删除或者一直卡在删除界面问题解决方法"
date: 2024-05-22T09:44:51
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "VMware", "虚拟桌面"]
params:
aliases:
  - "/posts/vmware-horizon-7-桌面池无法删除或者一直卡在删除界面问题解决方法/"
---

## 解决方法

1.打开 connection server 控制台
![](img_001.webp)
2.点击 powershell
![](img_002.webp)
3.输入命令 `adsiedit.msc` 回车
![](img_003.webp)
4.出现如下界面，点击**连接到**
![](img_004.webp)
5.进行如下图设置并点击**确定**
![](img_005.webp)
6.依次展开
![](img_006.webp)
![](img_007.webp)
![](img_008.webp)
7.在 `OU=Server Groups` 和 `OU＝Applications` 中找到你需要删除的桌面池名称删除即可
![](img_009.webp)
![](img_010.webp)
8.回到管理界面刷新，一直提示删除的桌面池已经成功删除
![](img_011.webp)
