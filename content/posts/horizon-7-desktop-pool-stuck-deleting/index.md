---
title: "vmware horizon 7 桌面池无法删除或者一直卡在删除界面问题解决方法"
date: 2024-05-22T09:44:51
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "VMware", "云桌面", "桌面池", "虚拟桌面"]
params:
  original_url: "https://omom.cc:4433/?p=3794"
aliases:
  - "/posts/vmware-horizon-7-桌面池无法删除或者一直卡在删除界面问题解决方法/"
---
1.打开connection server控制台
![](img_001.png)
2.点击powershell
![](img_002.png)
3.输入命令adsiedit.msc回车
![](img_003.png)
4.出现如下界面，点击连接到
![](img_004.png)
5.进行如下图设置并点击确定
![](img_005.png)
6.依次展开
![](img_006.png)
![](img_007.png)
![](img_008.png)
7.在OU=Server Groups和OU＝Applications中找到你需要删除的桌面池名称删除即可
![](img_009.png)
![](img_010.png)
8.回到管理界面刷新，一直提示删除的桌面池已经成功删除
![](img_011.png)
