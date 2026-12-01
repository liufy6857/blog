---
title: "M1 芯片打开软件提示：“XXXX” 因为出现问题而无法打开 怎么解决？"
date: 2021-11-06T19:02:20
categories:
  - "系统与Linux"
tags: ["系统", "Mac", "软件"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2104"
aliases:
  - "/posts/m1-芯片打开软件提示-xxxx-因为出现问题而无法打开-怎么解决/"
---
目前有些软件开始适配 Apple Silicon M1 芯片的电脑，但使用破解版可能会在 M1 芯片上运行会遇到闪退并提示：“******”因为出现问题而无法打开。如下图：
![](/blog/images/2021/11/06/iShot2021-11-06-18.58.27.png)
如何解决看下面的教程：
注意：此教程只能解决软件支持Rosetta运行的，不支持的无法解决！只能等软件开发者适配。
1、打开应用程序，找到提示错误的软件，鼠标右键软件图标，选择并点击【显示简介】，如下图：

![](/blog/images/2021/11/06/iShot2021-11-06-18.59.33.png)
2、勾选【使用Rosetta打开】，然后再重新打开软件即可，如下图：（如果应用没有【使用Rosetta打开】的选择，就说明软件不支持Rosetta运行，只能等软件开发者适配。）
![](/blog/images/2021/11/06/iShot2021-11-06-19.00.05.png)
如果没有【使用Rosetta打开】选项（一般不会出现），可以尝试打开终端，输入以下命令回车，安装Rosetta，如果安装后还是没有【使用Rosetta打开】，就说明软件不支持Rosetta运行，只能等软件开发者适配。
```C
/usr/sbin/softwareupdate --install-rosetta --agree-to-license
```
