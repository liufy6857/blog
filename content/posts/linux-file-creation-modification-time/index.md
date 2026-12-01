---
title: "Linux如何查看文件的创建、修改时间？"
date: 2021-03-19T17:44:48
lastmod: 2021-03-20T16:33:26
categories:
  - "系统与Linux"
tags: ["系统", "liunx", "文件", "时间戳"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1893"
aliases:
  - "/posts/linux如何查看文件的创建-修改时间/"
---
Linux如何查看文件的创建、修改时间？
利用stat指令查看文件信息
![](/blog/images/2021/03/19/20180308103908708.png)
# 三种时间的介绍
## ATime ——文件的最近访问时间
只要读取时间，ATime就会更新
![ATime](/blog/images/2021/03/19/20180308103908709.png)
## MTime ——文件的内容最近修改的时间
当文件进行被写的时候，CTime就会更新
![MTime](/blog/images/2021/03/19/20180308103908710.png)
## CTime——文件属性最近修改的时间
当文件的目录被修改，或者文件的所有者，权限等被修改时
CTime也就会更新
![CTime](/blog/images/2021/03/19/20180308103908711.png)
