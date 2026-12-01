---
title: "mac下镜像飞速安装Homebrew教程"
date: 2021-05-17T11:20:49
lastmod: 2021-05-17T11:22:31
categories:
  - "系统与Linux"
tags: ["系统", "Arm", "brew", "Homebrew", "Mac", "telnet"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1970"
aliases:
  - "/posts/mac下镜像飞速安装homebrew教程/"
---
Homebrew是一款包管理工具，目前支持macOS和linux系统。主要有四个部分组成: brew、homebrew-core 、homebrew-cask、homebrew-bottles。
![](/blog/images/2021/05/17/v2-c62ae8d13e72cb89e9e4770bb9a10b64_1440w.jpg)
写在前面
百度查安装brew，会告诉你在这个网站 https://brew.sh/

一般会报错这个
```c
curl: (7) Failed to connect to raw.githubusercontent.com port 443: Operation timed out
```

建议更换镜像源
官方地址
https://brew.idayer.com/

```c
/bin/bash -c &quot;$(curl -fsSL https://cdn.jsdelivr.net/gh/ineo6/homebrew-install/install.sh)&quot;
```

安装完成后提示添加环境变量，命令在提示地方有
