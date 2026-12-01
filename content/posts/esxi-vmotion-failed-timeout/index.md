---
title: "ESXi虚拟机vMotion失败：等待迁移数据超时"
date: 2024-03-14T10:44:15
categories:
  - "storage"
tags: ["虚拟化", "存储", "存储迁移", "虚拟机", "迁移"]
params:
  original_url: "https://omom.cc:4433/?p=3724"
aliases:
  - "/posts/esxi虚拟机vmotion失败-等待迁移数据超时/"
---
在虚拟机做Storage vMotion，如果虚拟机的磁盘特别大，虚拟机在迁移过程中内存的数据变化量非常大,迁移过程中都告警：等待迁移数据超时。
![](img_001.png)
解决办法：

主机，配置，高级系统设置，找到Migrate.NetTimeout，将默认值20秒修改成90秒。
![](img_002.png)
再次迁移，成功了。
