---
title: "修改了qBittorrent WebUI的皮肤悲剧了"
date: 2024-04-22T22:11:03
lastmod: 2024-04-22T22:15:29
categories:
  - "NAS与家庭"
tags: ["建站", "群晖", "BT", "PT", "qb", "下载", "皮肤", "种子"]
params:
  original_url: "https://omom.cc:4433/?p=3756"
aliases:
  - "/posts/修改了qbittorrent-webui的皮肤悲剧了/"
---
今天无意间在网上看到一篇文章可以修改qBittorrent的皮肤，很好奇就试了一下，文章介绍的方法如下：



操作后重启qBittorrent打开网页就显示“不可接受的文件类型, 只允许使用常规文件。”
发现修改失败了，就按照那个文章介绍的补救方法恢复：

如果不小心设置了错的路径，导致 WebUI 打不开，需要修改配置文件
配置文件路径参考：
```c
/xxx/xxx/config/qBittorrent/qBittorrent.conf
WebUI\AlternativeUIEnabled=true
```

改为

```c
WebUI\AlternativeUIEnabled=false
```
保存后，重启
