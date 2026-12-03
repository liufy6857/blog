---
title: "群晖挂载阿里云网盘(威联通类似)"
date: 2022-02-01T20:53:00
categories:
  - "nas"
tags: ["群晖", "阿里云"]
params:
aliases:
  - "/posts/群晖挂载阿里云网盘-威联通类似/"
---
## 获取 Refresh Token

首先获取 refreshtoken，浏览器登录阿里云，
登录之后按 F12，跟随下面这张图找到【refreshtoken】，复制 token，后面会用到。
![](/blog/images/2022/02/01/I78zWf.webp)
## 创建 aliyun 文件夹

和之前一样在 docker 文件夹创建一个文件夹，起名 aliyun，权限给足。
![](/blog/images/2022/02/01/nz5v4a.webp)
## 下载并启动 Docker 映像

启动 docker，注册表搜索 zx5253,选择阿里云盘那个映像并下载
![](/blog/images/2022/02/01/cHPBGU.webp)
默认的 latest 就行
![](/blog/images/2022/02/01/iTTKZM.webp)
## 配置容器参数

下载好后双击打开，高级设置
![](/blog/images/2022/02/01/0VAqSU.webp)
【存储空间】添加文件夹，选择之前创建的 aliyun 文件夹，装载路径填入以下地址，最后如图所示
`/etc/aliyun/aliyun-driver/`
![](/blog/images/2022/02/01/x1TRDG.webp)
【端口设置】这里随便填，别和其他端口冲突就行，我这里随便填的 8111
![](/blog/images/2022/02/01/AcXisO.webp)
【环境】这里新建几个变量，token 就是前面获取的数字，账号密码分别填到对应的数值。为了方便大家复制我把这几个变量名称写在后面。
```c
ALIYUNDRIVE_REFRESH_TOKEN
ALIYUNDRIVE_AUTH_USER-NAME
ALIYUNDRIVE_AUTH_PASSWORD
```
![](/blog/images/2022/02/01/HX9OEV.webp)
## 启动容器并验证

启动容器，浏览器地址栏输入群晖 IP+设定的端口就会弹出登录选项，输入阿里云登录的账号密码可以看到网盘内的文件，至此 docker 的设定结束。
![](/blog/images/2022/02/01/lnqpbS.webp)
## 配置 Cloud Sync WebDAV

启动【Cloud Sync】，点击左下“+”号，弹出的页面选择【webdav】。
![](/blog/images/2022/02/01/YjJQun.webp)
弹出设置页面，服务器地址就是上一步浏览器打开的地址，账号密码自行输入
![](/blog/images/2022/02/01/df1L9L.webp)
路径设定，本地路径指的是同步数据在 NAS 上的保存位置，自行设定，这里我直接用的之前在 docker 里设定的 aliyun 文件夹，远程路径指网盘中被同步的文件夹，这里我单独创建了个 aliyun 文件夹。
![](/blog/images/2022/02/01/HtkK3i.webp)
最后设定为这样，下方的同步方向可以自行设定双向或单向
![](/blog/images/2022/02/01/QeBbNw.webp)
下一步完成设定
![](/blog/images/2022/02/01/f5zLAe.webp)
## 完成挂载与同步

挂载结束，点击【webdav】进行设置，将连接名称改为阿里云并应用。
![](/blog/images/2022/02/01/PnsFqD.webp)
将需要同步的文件移动到阿里云盘 aliyun 目录中，群晖就会自动进行同步。

阿里云是不限速网盘，同步速度几乎取决于你的网速，比百度云盘良心太多。至此也就完成。过了群晖同步阿里云盘
![](/blog/images/2022/02/01/m3dm7Z.webp)
