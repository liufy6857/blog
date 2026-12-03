---
title: "群晖Docker应用——公网动态域名解析神器DDNS-GO"
date: 2021-11-15T15:36:09
categories:
  - "network"
tags: ["群晖", "DDNS", "IP"]
params:
aliases:
  - "/posts/群晖docker应用-公网动态域名解析神器ddns-go/"
---
## ddns-go
- 自动获得你的公网 IPV4 或 IPV6 并解析到域名中
- 支持 Mac、Windows、Linux 系统，支持 ARM、x86 架构
- 支持的域名服务商 Alidns(阿里云) Dnspod(腾讯云) Cloudflare
- 间隔 5 分钟同步一次
- 支持多个域名同时解析，公司必备
- 支持多级域名
- 网页中配置，简单又方便，可设置登录用户名和密码
- 网页中方便快速查看最近 50 条日志，不需要跑 docker 中查看
`使用前提是你有自己的域名，和公网IP地址`
## 安装步骤

1、打开群晖 File Station，在群晖的共享文件夹下建立一个子文件夹，取名 ddns-go（本文在 docker 共享文件夹下建立子文件夹）
![File Station](/blog/images/2021/11/15/5gCUXL.webp)
2、打开套件中心，安装 Docker，如果已经安装的，此步骤可跳过；
![](/blog/images/2021/11/15/PhAIfi.webp)
3、打开 Docker，在注册表输入“ddns-go”，搜索；找到“jeessy/ddns-go”，选中，下载；
![](/blog/images/2021/11/15/XQXs7U.webp)
4、在 Docker 的映像，找到下载好的“jeessy/ddns-go”，选中，启动；
![](/blog/images/2021/11/15/ypr81Q.webp)
5、在弹出的界面中，点“高级设置”，按截图配置系统运行参数；
![](/blog/images/2021/11/15/Yf3Bpw.webp)
![](/blog/images/2021/11/15/2HRb0F.webp)
![](/blog/images/2021/11/15/jYmXIl.webp)
6、配置完成后点应用启动容器
![](/blog/images/2021/11/15/aXJmrC.webp)
7、浏览器打开 `http://<群晖IP地址>:9876/`，进入DDNS-GO的设置界面
![](/blog/images/2021/11/15/8r6gqj.webp)
8、根据你的 dns 服务商填写下面内容；
![](/blog/images/2021/11/15/qKzKPr.webp)
9、下面填写你的域名，使用 IPv4 解析还是 IPv6 解析
![](/blog/images/2021/11/15/bhnizA.webp)
![](/blog/images/2021/11/15/aURj2o.webp)
10、保存后程序就运行开始解析了，在右边可以看到解析日志，如果接口获取不到 IP 可以使用通过网卡获取
![](/blog/images/2021/11/15/gTllb4.webp)
![](/blog/images/2021/11/15/hHvBey.webp)
11、DDNS 的设置就设置好了接下来还需要到光猫或者路由器上做相应的端口映射：这样就可以通过域名访问内网资源了。
