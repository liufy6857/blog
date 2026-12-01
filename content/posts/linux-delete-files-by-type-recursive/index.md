---
title: "Linux删除某一目录及其子目录下的同类型所有文件"
date: 2023-01-08T12:34:14
categories:
  - "系统与Linux"
tags: ["系统", "find", "liunx", "文件"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2329"
aliases:
  - "/posts/linux删除某一目录及其子目录下的同类型所有文件/"
---
删除当前目录及其子目录下的所有xml文件:
```c
find . -type f -name &#039;*.xml&#039; -exec rm -rf {} \;
```
删除某个目录下及其子目录下的所有的.svn 文件夹:
```c
find /test/subtest -type d -name &#039;.svn&#039; -exec rm -rf {} \;
```
