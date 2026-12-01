---
title: "VCSA开启winscp"
date: 2023-05-24T17:13:05
categories:
  - "virtualization"
tags: ["虚拟化", "shell", "SSH", "vCenter", "vcsa"]
params:
  original_url: "https://omom.cc:4433/?p=2829"
aliases:
  - "/posts/vcsa开启winscp/"
---
1、ssh登录VCSA
2、启用Shell
3、启用bash Shell
`chsh -s /bin/bash root`
4、改回 Appliance Shell
`chsh -s /bin/appliancesh root`
