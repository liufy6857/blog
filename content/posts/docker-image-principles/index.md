---
title: "Docker - 镜像原理"
date: 2021-12-10T18:08:00+08:00
categories:
  - "cloud-native"
tags: ["Docker", "容器", "云原生", "镜像", "OverlayFS"]
series: ["Docker 入门系列"]
series_order: 2
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/15673175.html"
---
<strong>参考：</strong>

- [黑马程序员 Docker 容器化技术，从零学会 Docker 教程_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1CJ411T7BK?p=18)

## 关于 Docker 镜像的思考？

- Docker 镜像的本质是什么？
- Docker 中一个 CentOS 镜像为什么只有 200MB，而一个 CentOS 操作系统的 ISO 文件要几个 G。
- Docker 中一个 tomcat 镜像为什么有 500MB，而一个 tomcat 安装包只有 70 多 MB？

## 操作系统与文件系统

![image-20211210175109056](img_001.webp)

<strong>操作系统组成部分：</strong>

- 进程调度子系统
- 进程通信子系统
- 内存管理子系统
- 设备管理子系统
- 文件管理子系统
- 网络通信子系统
- 作业控制子系统

<strong>Linux 文件系统由 bootfs 和 rootfs 两部分组成</strong>

- bootfs：包含 bootloader（引导加载程序）和 kernel（内核）。
- rootfs：root 文件系统，包含的就是典型 Linux 系统中的/dev、/proc、/bin、/etc 等标准目录和文件。
- 不同的 Linux 发行版，bootfs 基本一样，而 rootfs 不同，如 ubuntu 和 centos 等。

## Docker 镜像原理

![image-20211210175633196](img_002.webp)

- Docker 镜像是由特殊的文件系统叠加而成的。
- 最底端的是 bootfs，多个容器共享宿主机的 bootfs。
- 第二层是 rootfs，称为 base image（centos、ubuntu 这些）。
- 然后再往上可以叠加其它的镜像文件。
- 联合文件系统（A Union File System，AUFS）技术能够将不同的层整合成一个文件系统，为这些层提供了一个统一的视角，这样就隐藏了多层的存在，在用户的角度看来，只存在一个文件系统。
- 一个镜像可以放在另一个镜像的上面，位于下面的镜像称为父镜像，最底部的镜像称为基础镜像。
- 当从一个镜像启动容器时，Docker 会在最顶层加载一个读写文件系统作为容器（可写容器中保存着更改的数据）。

## 解答关于 Docker 镜像的思考

<strong>问：Docker 镜像本质是什么？</strong>

答：是一个分层文件系统。

<strong>问：Docker 中一个 centos 镜像为什么只有 200MB，而一个 centos 操作系统的 iso 文件要几个 G？</strong>

答：Centos 的 iso 镜像文件包含 bootfs 和 rootfs，而 docker 的 centos 镜像复用操作系统的 bootfs，只有 rootfs 和其他镜像层。

<strong>问：Docker 中一个 tomcat 镜像为什么有 500MB，而一个 tomcat 安装包只有 70 多 MB？</strong>

答：由于 docker 中镜像是分层的，tomcat 虽然只有 70 多 MB，但他需要依赖于父镜像和基础镜像所有整个对外暴露的 tomcat 镜像大小 500 多 MB。
