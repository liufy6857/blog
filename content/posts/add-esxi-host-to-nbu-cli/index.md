---
title: "命令行添加ESXI主机到NBU控制台"
date: 2025-07-14T14:10:39
categories:
  - "storage"
tags: ["备份", "NBU"]
params:
  original_url: "https://omom.cc:4433/?p=4195"
aliases:
  - "/posts/命令行添加esxi主机到nbu控制台/"
---
控制台添加ESXI主机提示凭据不正确
注意：

如果媒体管理器设备守护进程正在运行，请使用 stopltid 命令停止它。

从 UNIX Shell 启动 tpconfig

在 UNIX Shell 中输入以下命令（你必须具有 root 用户权限）：
```/usr/openv/volmgr/bin/tpconfig```
```
tpconfig -add -virtual_machine 172.32.100.2 -vm_user_id root  -vm_type 2  -requiredport 443 -password password
```
