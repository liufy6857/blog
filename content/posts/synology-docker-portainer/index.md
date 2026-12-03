---
title: "群晖Docker应用——管理Docker的神器Portainer中文可视化面板"
date: 2021-11-15T15:44:20
categories:
  - "cloud-native"
tags: ["群晖", "Docker", "容器"]
params:
aliases:
  - "/posts/群晖docker应用-管理docker的神器portainer中文可视化面板/"
---
Portainer 是 Docker 的图形化管理工具，提供状态显示面板、应用模板快速部署、容器镜像网络数据卷的基本操作（包括上传下载镜像，创建容器等操作）、事件日志显示、容器控制台操作、Swarm 集群和服务等集中管理和操作、登录用户管理和控制等功能。功能十分全面，基本能满足中小型单位对容器管理的全部需求。群晖的套件中心有 Docker 套件，但是这个管理工具功能太少，所以很多人喜欢用 Portainer 来管理，但是官方的 Portainer 只有英文版，今天来教大家安装一个中文的 Portainer。

## 下载 Portainer 中文可视化面板

[下载链接](https://wp.gxnas.com/wp-content/uploads/2020/02/public.rar)

## 上传文件到群晖

登录群晖系统，打开 File Station，在 docker 文件夹下，右键把刚才下载的文件 `public.rar` 上传到群晖；
![](/blog/images/2021/11/15/L4fT6T.webp)
![](/blog/images/2021/11/15/Xi8n7O.webp)
![](/blog/images/2021/11/15/Gr0UWR.webp)

## 解压文件

把上传的 `public.rar` 解压出来；
![](/blog/images/2021/11/15/CkF3ju.webp)

## 删除压缩包

保留解压出来的 public 的文件夹，删除 `public.rar` 这个压缩包；
![](/blog/images/2021/11/15/AkvPwC.webp)

## 登录群晖 SSH

以 root 用户登录群晖的 SSH，我这里使用的是 xshell 这个软件；
![](/blog/images/2021/11/15/xeASBS.webp)

## 运行安装命令

> 注意：这里需要使用群晖的 `9999` 端口，输入本命令之前，请确认群晖的 `9999` 端口没有被占用。

```c
docker run -d --restart=always --name=portainer -p 9999:9000 -v /var/run/docker.sock:/var/run/docker.sock -v portainer_data:/data -v /volume1/docker/public:/public portainer/portainer
```
![](/blog/images/2021/11/15/wyBxbd.webp)

## 等待镜像下载

文件在下载中，需要说明的是：下载等待的时间跟你的网络有关，有可能几分钟，也有可能几个小时。。。如果你做了 Docker 加速，下载等待的时间就很快，几分钟就可以下好。
![](/blog/images/2021/11/15/sTZ3xP.webp)

## 下载完成

下载完成后会回到命令行的状态，这样就是下载好了的，就可以把 xshell 关掉了；
![](/blog/images/2021/11/15/7BX9H6.webp)

## 查看容器状态

回到群晖系统，打开 Docker，在容器这里，看到 portainer 已经在运行了；
![](/blog/images/2021/11/15/16oxUB.webp)

## 初始化 Portainer

在浏览器输入http://群晖的IP地址:9999，登录portainer，首次登录需要设置一个8位的密码，点**创建用户**；
![](/blog/images/2021/11/15/7Q6zA9.webp)

## 连接本地 Docker

我们这是管理群晖的 docker，所以选 **Local**，点 **Connect** 继续；
![](/blog/images/2021/11/15/ZefEYJ.webp)

## 安装完成

好了，中文版的 Portainer 安装完成
![](/blog/images/2021/11/15/2pzsHI.webp)

## 运行状态

在容器这，可以看到 Portainer 正在运行
![](/blog/images/2021/11/15/uzQ9Gs.webp)