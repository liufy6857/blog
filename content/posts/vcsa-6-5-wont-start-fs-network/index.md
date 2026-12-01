---
title: "VCSA 6.5无法启动文件系统检查和网络服务"
date: 2021-04-02T13:00:22
lastmod: 2021-06-19T20:34:38
categories:
  - "virtualization"
tags: ["虚拟化", "vCenter", "vcsa", "文件系统"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1927"
aliases:
  - "/posts/vcsa-6-5无法启动文件系统检查和网络服务/"
---
![](/blog/images/2021/03/24/vcsa65error01.jpg)
在VMware VCSA 6.5的启动过程中，您可能会遇到一些阻碍设备正常启动的问题。

错误如下：
- 无法启动文件系统检查
- 无法启动网络服务
## 无法启动文件系统检查
该错误在引导过程中发生。设备显示错误“无法启动文件系统检查”，并且卡在紧急模式下。
![](/blog/images/2021/03/24/vcsa65error02-600x321.jpg)
要解决此错误，请运行以下命令：

`fsck / dev / sda3`
![](/blog/images/2021/03/24/vcsa65error03-600x80.jpg)
对有关维修，索引节点和修复问题的所有问题回答“yes”。
![](/blog/images/2021/03/24/vcsa65error04-600x668.jpg)
修复所有检测到的问题后，通过 从控制台选择“操作”>“电源”>“重置”选项，重新启动VCSA 。

![](/blog/images/2021/03/24/vcsa65error05-600x184.jpg)
单击确定进行确认。
![](/blog/images/2021/03/24/vcsa65error06.jpg)
## 无法启动网络服务
在启动过程中，您可能会遇到的另一个问题是“无法启动网络服务”错误。
![](/blog/images/2021/03/24/vcsa65error07-600x200.jpg)
输入root密码并启动BASH shell。

命令>外壳
![](/blog/images/2021/03/24/vcsa65error08-600x176.jpg)
运行命令：
`fsck / dev / mapper / log_vg-log`
![](/blog/images/2021/03/24/vcsa65error09-600x80.jpg)
 对所有问题回答“是”，以修复所有检测到的错误。
![](/blog/images/2021/03/24/vcsa65error10-600x740.jpg)
重启VCSA后，系统成功启动。
![](/blog/images/2021/03/24/vcsa65error11-600x94.jpg)
现在可以从首选浏览器访问vCenter Server，该设备已启动并正在运行。
![](/blog/images/2021/03/24/vcsa65error12-600x391.jpg)
