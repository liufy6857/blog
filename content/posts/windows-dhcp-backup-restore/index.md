---
title: "Windows DHCP备份还原命令"
date: 2023-05-09T09:31:34
categories:
  - "storage"
tags: ["系统", "DHCP", "备份", "还原"]
params:
  original_url: "https://omom.cc:4433/?p=2713"
aliases:
  - "/posts/windows-dhcp备份还原命令/"
---
DHCP服务器如果要更换，最简单的方法就是命令导入导出 

导出
`netsh dhcp server export e:\dhcp.txt all`

导入
`netsh dhcp server import c:\dhcp.txt all`
