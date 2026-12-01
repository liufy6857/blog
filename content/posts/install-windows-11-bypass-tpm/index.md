---
title: "全新安装Windows 11 绕过TPM方法"
date: 2023-05-09T09:26:47
categories:
  - "storage"
tags: ["系统", "TPM", "Windows11", "注册表"]
params:
  original_url: "https://omom.cc:4433/?p=2705"
aliases:
  - "/posts/全新安装windows-11-绕过tpm方法/"
---
新建一台虚拟机，然后DVD光驱选择Windows 11 的 iso，正常启动。然后要安装界面
![](img_001.jpg)
按`SHIFT+F10`进入命令提示符
输入`regedit`，启动注册表编辑器，导航到`HKEY_LOCAL_MACHINE > SYSTEM > Setup`并新建项`LabConfig`。
![](img_002.jpg)
![](img_003.jpg)
![](img_004.jpg)
![](img_005.jpg)
可以正常安装了
![](img_006.jpg)
