---
title: "VCSA开启winscp"
date: 2023-05-24T17:13:05
tags: ["虚拟化", "shell", "SSH", "vCenter", "vcsa"]
aliases:
  - "/2829.html"
params:
  original_url: "https://omom.cc:4433/?p=2829"
---
1、ssh登录VCSA
2、启用Shell
3、启用bash Shell
`chsh -s /bin/bash root`
4、改回 Appliance Shell
`chsh -s /bin/appliancesh root`
