---
title: "Linux如何查看文件的创建、修改时间？"
date: 2021-03-19T17:44:48
lastmod: 2021-03-20T16:33:26
categories:
  - "linux"
tags: ["系统", "liunx", "文件"]
params:
aliases:
  - "/posts/linux如何查看文件的创建-修改时间/"
---
Linux 如何查看文件的创建、修改时间？
利用 stat 指令查看文件信息
![](/blog/images/2021/03/19/20180308103908708.webp)
## 三种时间的介绍
### ATime ——文件的最近访问时间
只要读取时间，ATime 就会更新
![ATime](/blog/images/2021/03/19/20180308103908709.webp)
### MTime ——文件的内容最近修改的时间
当文件进行被写的时候，CTime 就会更新
![MTime](/blog/images/2021/03/19/20180308103908710.webp)
### CTime——文件属性最近修改的时间
当文件的目录被修改，或者文件的所有者，权限等被修改时
CTime 也就会更新
![CTime](/blog/images/2021/03/19/20180308103908711.webp)
