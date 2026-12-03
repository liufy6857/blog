---
title: "通过命令行给ESXi 6.x打补丁"
date: 2023-05-09T10:22:34
categories:
  - "virtualization"
tags: ["虚拟化", "esxi", "升级", "补丁"]
params:
aliases:
  - "/posts/通过命令行给esxi-6-x打补丁/"
---
最近补丁来了 大家懂的，要安装下补丁
## 安装补丁

首先把补丁下载到宿主机上，然后运行下面命令，大家命令下面反正用自己的位置
然后出现下面一大堆鸡巴玩意
`esxcli software vib update -d /vmfs/volumes/Data-ESXi1/ESXi670-202103001.zip`
![](img_001.webp)
## 验证补丁

完成之后运行下
`esxcli software vib list`
看到下面个日期，我打补丁的日期，打完了，然后就可以重启宿主机了
![](img_002.webp)
