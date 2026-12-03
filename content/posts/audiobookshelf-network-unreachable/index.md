---
title: "Audiobookshelf提示网络无法连接"
date: 2024-04-07T10:44:25
categories:
  - "nas"
tags: ["建站", "群晖"]
params:
aliases:
  - "/posts/audiobookshelf提示网络无法连接/"
---
## 问题现象

在群晖上部署通过 Docker 部署 audiobookshlf 后不使用 https 登陆就没问题，如果通过群晖的反向代理使用 https 登陆后就会提示【网络连接失败】
![](img_001.webp)
## 解决办法

此时需要在群晖的反向代理控制面板，编辑用于 audiobookshlt 的那条
在自定义标题中新增一个 Websockets ，后保存即可
![](img_002.webp)
在此登陆 audiobookshlt 就不会提示网络连接错误
