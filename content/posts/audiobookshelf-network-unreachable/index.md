---
title: "Audiobookshelf提示网络无法连接"
date: 2024-04-07T10:44:25
categories:
  - "NAS与家庭"
tags: ["建站", "群晖"]
params:
  original_url: "https://omom.cc:4433/?p=3751"
aliases:
  - "/posts/audiobookshelf提示网络无法连接/"
---
在群晖上部署通过Docker部署audiobookshlf后不使用https登陆就没问题，如果通过群晖的反向代理使用https登陆后就会提示【网络连接失败】
![](img_001.png)
此时需要在群晖的反向代理控制面板，编辑用于audiobookshlt的那条
在自定义标题中新增一个Websockets ，后保存即可
![](img_002.png)
在此登陆audiobookshlt就不会提示网络连接错误
