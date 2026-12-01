---
title: "修改Centos源为阿里云源自动化脚本"
date: 2025-11-08T19:18:49
categories:
  - "系统与Linux"
tags: ["系统", "Centos", "阿里云"]
params:
  original_url: "https://omom.cc:4433/?p=4402"
aliases:
  - "/posts/修改centos源为阿里云源自动化脚本/"
---
```
#!/bin/bash

# 备份原有yum源
mkdir -p /etc/yum.repos.d/backup
mv /etc/yum.repos.d/*.repo /etc/yum.repos.d/backup/ 2&gt;/dev/null

# 下载阿里云源配置
curl -o /etc/yum.repos.d/CentOS-Base.repo https://mirrors.aliyun.com/repo/Centos-7.repo

# 下载阿里云epel源配置
curl -o /etc/yum.repos.d/epel.repo https://mirrors.aliyun.com/repo/epel-7.repo

# 清除并生成缓存
yum clean all
yum makecache

echo &quot;阿里云源配置完成！&quot;



将上述脚本保存为change_aliyun_repo.sh，添加执行权限并运行：


chmod +x change_aliyun_repo.sh
sudo ./change_aliyun_repo.sh
```
