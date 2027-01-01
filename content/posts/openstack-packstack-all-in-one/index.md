---
title: "OpenStack All in one 单节点部署（Packstack 安装）"
date: 2021-03-04T18:07:00+08:00
lastmod: 2021-06-28T20:23:00+08:00
categories:
  - "virtualization"
tags: ["OpenStack", "Packstack", "部署", "云计算"]
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/14482011.html"
---
## 1. 虚拟机创建

CentOS 7 最小化版本：

https://mirrors.aliyun.com/centos/7.9.2009/isos/x86_64/CentOS-7-x86_64-Minimal-2009.iso

虚拟机配置：

双核（开启虚拟化）+ 8GB 以上 + 200G 硬盘

## 2. 准备工作

### 设置静态 IP

![img](img_001.webp)

### 修改主机名

![img](img_002.webp)

![img](img_003.webp)

### 将主机名（域名）与 IP 的映射关系写入 hosts

![img](img_004.webp)

### 重启然后测试 ping $HOSTNAME 看是否生效

![img](img_005.webp)

### 设置永久镜像挂载点（可选择用阿里源）

![img](img_006.webp)

![图片](img_007.webp)

![img](img_008.webp)

### 更换阿里源

备份:

```
cp /etc/yum.repos.d/CentOS-Base.repo /etc/yum.repos.d/CentOS-Base.repo.backup
```

更换：

CentOS7

```
wget -O /etc/yum.repos.d/CentOS-Base.repo https://mirrors.aliyun.com/repo/Centos-7.repo
```

### 更新 yum 源

![图片](img_009.webp)

![图片](img_010.webp)

### 安装 vim

![img](img_011.webp)

iso9660 一般指 ISO 9660。ISO 9660 文件系统是一个标准 CD-ROM 文件系统，它允许您在 PC，Mac 和其它主要计算机平台上读 CD-ROM 文件。

### 禁用 firewalld、NetworkManager

![img](img_012.webp)

sudo systemctl disable firewalld

sudo systemctl stop firewalld

sudo systemctl disable NetworkManager

sudo systemctl stop NetworkManager

sudo systemctl enable network

### SELinux

![图片](img_013.webp)

sudo setenforce 0

![img](img_014.webp)

## 3. 时钟源设置

### 时钟同步

![img](img_015.webp)

如果没有，则 yum install -y chrony

![img](img_016.webp)

将原来的注释掉，添加上阿里云的时钟源

![img](img_017.webp)

server ntp.aliyun.com iburst

server ntp1.aliyun.com iburst

server ntp2.aliyun.com iburst

设置为开机启动

![img](img_018.webp)

手动同步时钟源

![img](img_019.webp)

查看时钟源

![图片](img_020.webp)

查看时钟源状态

![图片](img_021.webp)

## 4. 安装 Openstack Queens 版本库

![img](img_022.webp)

![img](img_023.webp)

sudo yum install -y centos-release-openstack-queens

sudo yum update -y # 升级系统内核

由于默认的源在国外，可以通过为 Openstack Queens 版本配置国内源（华为镜像仓库）来提高下载速度

参考： https://www.cnblogs.com/Skybiubiu/p/14492366.html

## 5. 安装 Packstack 库

![img](img_024.webp)

## 6. 开始安装

### 单节点部署 （大概 20 分钟安装完成）

![img](img_025.webp)

![img](img_026.webp)

### 在 /root 目录下找到密码

![img](img_027.webp)

![img](img_028.webp)

### 登录

![img](img_029.webp)
