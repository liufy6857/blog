---
title: "VCSA开启winscp"
date: 2023-05-24T17:13:05
categories:
  - "virtualization"
tags: ["虚拟化", "SSH", "vCenter", "vcsa"]
params:
aliases:
  - "/posts/vcsa开启winscp/"
---
1、ssh 登录 VCSA
2、启用 Shell
3、启用 bash Shell
`chsh -s /bin/bash root`
4、改回 Appliance Shell
`chsh -s /bin/appliancesh root`
