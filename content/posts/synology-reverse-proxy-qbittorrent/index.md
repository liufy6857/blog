---
title: "群晖反向代qBittorrent使用域名不能访问"
date: 2024-05-09T11:02:18
categories:
  - "NAS与家庭"
tags: ["群晖", "下载"]
params:
  original_url: "https://omom.cc:4433/?p=3769"
aliases:
  - "/posts/群晖反向代qbittorrent使用域名不能访问/"
---
使用群晖的反向代理qBittorrent后，通过借助群晖可信证书使用域名访问后提示```Unauthorized```
需要修改```qBittorrent.conf```文件，增加一行 ```WebUI\HostHeaderValidation=false``` 关闭主机头验证就可以看到登陆界面。
