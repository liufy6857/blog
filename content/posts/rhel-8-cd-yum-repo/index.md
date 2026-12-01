---
title: "RHEL 8配置光驱CD yum源"
date: 2025-09-05T09:46:28
lastmod: 2025-09-05T09:47:29
categories:
  - "系统与Linux"
tags: ["系统", "CD", "liunx", "yum"]
params:
  original_url: "https://omom.cc:4433/?p=4215"
aliases:
  - "/posts/rhel-8配置光驱cd-yum源/"
---
1. 挂载光盘镜像配置本地yum源
先移走系统默认的repo文件
```bash
cd /etc/yum.repos.d/
mkdir repobak
mv *.repo repobak/
```

2. 挂载本地光盘镜像
```bash
mkdir /mnt/cdrom
```
3. 编辑本地yum源repo文件
```bash
vi CentOS-LocalMedia.repo
```
```bash
[local-BaseOS]
name=CentOS-BaseOS
baseurl=file:///mnt/cdrom/BaseOS
gpgcheck=0
enabled=1
[local-AppStream]
name=CentOS-AppStream
baseurl=file:///mnt/cdrom/AppStream
gpgcheck=0
enabled=1
```

4. 生成本地缓存和测试
```bash
dnf clean all
dnf makecache
dnf install iotop -y
```
