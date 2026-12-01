---
title: "不用买服务器，利用 Cloudflare 搭建免费翻墙服务"
date: 2024-07-16T16:58:49
categories:
  - "network"
tags: ["其他", "VPN"]
params:
  original_url: "https://omom.cc:4433/?p=3812"
aliases:
  - "/posts/不用买服务器-利用-cloudflare-搭建免费翻墙服务/"
---
今天给大家带来一种最新的免费翻墙教程，不需要自己花费一分钱，不需要购买服务器，也不需要购买域名，使用免费的 Cloudflare 就可以轻松搭建一个可以非常流畅访问 Youtube、ChatGPT、Netflix 平台的梯子。

![](img_001.jpg)
按下面的教程，只需要 5 分钟就能搭建一个免费翻墙服务：

# 注册 Cloudflare
Cloudflare 地址为: https://dash.cloudflare.com/login，输入自己的邮箱，然后填写自己设定的密码，就能注册了。
![](img_002.png)
注册完登录进去就行，进入界面如下，如果有提示要验证邮箱，就验证一下就行。在 Cloudflare 后台主页里，我们主要关注【Workers 和 Pages】这个菜单，如下图红框所示。
![](img_003.png)
# 部署翻墙代理
点击【Workers 和 Pages】菜单，我们可以看到如下界面，右侧是我之前创建的一个免费代理服务，右侧有一些免费额度，每天免费 10 万请求，妥妥的 OK 。我们也可以看到【创建】按钮。
![](img_004.png)
点击【创建】按钮就行，出现如下界面，我们选择 【Pages】菜单。
![](img_005.png)
点击【Pages】菜单后，可以看到如下界面，我们选择【上传资产】。
![](img_006.png)
点击【上传资产】后，出现如下界面，需要补充一下项目名，这个随便你自己填就行，我这里填了 jiyirentest ，这个名字需要都是英文，且最好个性化一点，因为会生成一个独特的域名，如果和别人重复的话就不行了。
![](img_007.png)
填完项目名称，保存之后，看到如下界面，选择从计算机上传，再点击【上传压缩文件】。
![](img_008.png)
上传 worker.zip 文件，这是一个代码包，下载地址为: https://raw.githubusercontent.com/cmliu/edgetunnel/main/worker.zip 。上传这个文件就行。最后选择部署站点，会出现如下提示，我们选择继续处理项目。
![](img_009.png)
点击继续处理项目之后，出现如下界面，我们点击【设置】菜单即可。
![](img_010.png)
点击设置之后，可以看到如下界面，我们点击【添加变量】。
![](img_011.png)
然后，出现如下界面， 变量名称里填写 uuid ， 值填写一个随机生成的值就行，我这里提供一个地址: https://1024tools.com/uuid ，随便复制一个就行，然后填入值里。最后点击保存即可，不需要点击加密。
![](img_012.png)
然后，我们回到部署菜单界面，点击访问站点。
![](img_013.png)
我们就能看到如下界面，访问对应的域名可以看到有数据出现了。这表示你自己的翻墙域名搭建好了。这个域名的前部分名称就是你的项目名，是属于你的翻墙数据入口。
![](img_014.png)
然而，翻墙服务器还没有搭建完成，因为我们需要真实的代理 URL，上面完成的只是域项目名能访问而已。我们之前不是填了一个随机的 uuid 值嘛，将这个值填在域名之后，如下:
![](img_015.png)
我们可以看到这个是 Not Found，还没有翻墙入口，因此我们需要接着来完成流量转发部署。

仍然在部署菜单页面，点击右下角的【创建新部署】：
![](img_016.png)
出现如下界面，选择从计算机中选择，选择压缩包，仍然选择之前我们下载的 worker.zip 包，上传完之后保存即可。

![](img_017.png)
保存完之后出现如下，这才是真正将翻墙服务器彻底搭建完了。

![](img_018.png)
此时再次访问域名+uuid 地址，如下，终于出现了流量代理的订阅地址了：

![](img_019.png)
我们可以看到页面上显示的订阅地址, 支持 Base64、clash-meta、sing-box 等订阅格式。实际上上面的服务最终使用的是 Vless 协议来利用 Cloudflare 全球服务器来作为翻墙服务器使用的。从而我们要使用这些订阅地址，就需要下载支持 Vless 协议的代理软件才行。这里小编分享两个:
Windows 系统: [V2rayN](https://github.com/2dust/v2rayN)
Mac 系统: [V2rayU](https://github.com/yanue/V2rayU)
# 代理工具使用
## 下载
Windows 系统的代理软件为 V2rayN :

- 软件项目代码页(想看源码的看看): https://github.com/2dust/v2rayN
- 软件版本下载页(想选择版本下载的看看): https://github.com/2dust/v2rayN/releases
- 软件直接下载(懒人直接点击下载): v2rayN-With-Core.zip
- 下载软件打开就行。复制自适应的订阅地址导入就行：
![](img_020.jpg)
- Mac 系统的代理软件为 V2rayU :

软件项目代码页(想看源码的看看): (https://github.com/yanue/V2rayU
软件版本下载页(想选择版本下载的看看): https://github.com/yanue/V2rayU/releases
软件直接下载(懒人直接点击下载): 苹果系统有两个版本自己根据自己系统选择。
M1/M2/M3/M4 处理器软件 [V2rayU-64.dmg](https://github.com/yanue/V2rayU/releases/download/v4.1.0/V2rayU-64.dmg)
Intl 处理器系统软件: [V2rayU-arm64.dmg](https://github.com/yanue/V2rayU/releases/download/v4.1.0/V2rayU-arm64.dmg)

# 配置
小编的是 Mac 电脑，我这里以 V2rayU 使用说明下。电脑安装完代理软件后，打开后，点击图标显示如下:

![](img_021.png)
点击【订阅设置】菜单，出现配置界面，点击订阅一栏，英文为 Subscription ，如下界面，加入刚刚的域名 URL，一定是带 uuid 的 URL 就行：

![](img_022.png)
然后选中添加的那项，点击更新即可。关闭页面，然后再点击【服务器列表】出现新的选项，我这里只是示例:

![](img_023.jpg)
鼠标放进新出现的 vlesspage 项，里面就是我们刚刚更新出来的所有翻墙服务器，选择一个延迟低的选中就行。

![](img_024.png)
最后，点击【Turn v2ray-core On】来开启软件，当然默认开启的手动模式。

![](img_025.png)
点击图标可以看到:

全局模式: 这个模式只要打开，那么我们电脑系统全局就都会走这个代理，直接打开浏览器就能访问翻墙的网站。
手动模式: 这个模式是你需要配置专门的代理入口，走本地的 Socks5 协议的 1080 端口才能访问。
开启软件默认是手动模式，如果自己会配置，则忽略，如果不会，那么你就选择全局模式就行。
![](img_026.png)
访问测试
# 打开 Youtube 网站:

![](img_027.png)
打开 ChatGPT 网站:
![](img_028.png)
打开 Netflix 网站:
![](img_029.png)
好了，今天就分享这个免费的翻墙服务器，速度也非常快。
