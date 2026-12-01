---
title: "从系统托盘中删除 VMware Tools 图标"
date: 2023-07-17T14:47:46
categories:
  - "virtualization"
tags: ["虚拟化", "vmtools", "注册表", "虚拟机"]
params:
  original_url: "https://omom.cc:4433/?p=2987"
aliases:
  - "/posts/从系统托盘中删除-vmware-tools-图标/"
---
如果您在安装了 VMware Tools 的 vSphere 服务器上运行 RDS，则可能需要移除/隐藏系统托盘图标。这可以通过设置某个注册表值来完成。
注册表值为：
```c
Key: HKEY_LOCAL_MACHINE\SOFTWARE\VMware, Inc.\VMware Tools
Value: ShowTray
```
将值更改为 0 将在用户下次登录时有效地禁用该图标。
