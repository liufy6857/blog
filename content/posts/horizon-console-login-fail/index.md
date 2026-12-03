---
title: "使用IP登陆Horizon控制台报错登陆失败"
date: 2022-03-28T11:23:46
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "View", "虚拟桌面"]
params:
aliases:
  - "/posts/使用ip登陆horizon控制台报错登陆失败/"
---
## 问题现象

VMware Horizon 在 2006 版本后回出现安装完成 Connect Server 服务器后，使用 IP 登陆控制回提示登陆失败，但是使用域名登陆就没问题。
![Horizon View](/blog/images/2022/03/28/24H1uY.webp)
## 解决办法

1. 在 `C:\Program Files\VMware\VMware View\Server\sslgateway\conf` 中，为每个连接服务器创建一个名为 `locked.properties` 的文本文件。
2. 使用纯文本编辑器打开 `locked.properties` 文件。
添加以下行：
```c
checkOrigin=false
enableCORS=false
```
>注意：确保在保存 `locked.properties` 文件后，文件扩展名不是 `.txt`。

3. 保存并关闭该文件。
4. 重新启动 VMware Horizon View Connection Server 服务。
![](/blog/images/2022/03/28/MWa8rU.webp)
## 验证结果

创建 `locked.properties` 文件后可以使用 IP 正常登陆 Horizon View 控制台
