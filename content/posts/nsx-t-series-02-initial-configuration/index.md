---
title: "NSX-T 系列：第 02 部分 - 初始化配置"
date: 2021-08-14T12:45:54+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "部署"]
series: ["NSX-T 系列"]
series_order: 2
---

## 1、NSX Manager 开机

①NSX Manager 导入完成之后，打开电源，等大约10分钟左右，全部服务启动完毕。

②或者打开虚拟机控制台，用admin用户登录，输入get services查看服务启动状态。

## 2、NSX Manager 登录

①服务全部启动成功后，通过浏览器登录NSX Manager 管理界面，输入admin账号密码登录。

![图片](img_001.webp)

## 3、接受协议

①在接下来的页面中，勾选 “本人已了解并接受许可协议的的条款”，点击【继续】。

![图片](img_002.webp)

## 4、添加许可证

![图片](img_003.webp)

![图片](img_004.webp)

![图片](img_005.webp)

至此，NSX Manager 许可证添加完成。

## 5、配置密码过期选项

①NSX-Manager默认账户(admin和root)密码90天过期，需要通过ssh登录到 NSX-Manager设备，使用使用命令配置密码过期，如果使用root登录，需要切换到 admin账户。

②查看密码过期时间：get user admin password-expiration

③配置密码过期时间： set user admin password-expiration 9999

![图片](img_006.webp)

④查看密码过期时间：get user root password-expiration

⑤配置密码过期时间： set user root password-expiration 9999

![图片](img_007.webp)

⑥配置audit密码过期： set user audit password-expiration 9999

![图片](img_008.webp)
