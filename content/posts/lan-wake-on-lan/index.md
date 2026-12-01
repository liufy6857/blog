---
title: "使用通过网络(LAN)唤醒 (WOL)"
date: 2021-06-16T16:08:36
categories:
  - "network"
tags: ["系统", "WOL", "唤醒", "开机", "网络"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1978"
aliases:
  - "/posts/使用通过网络-lan-唤醒-wol/"
---
通过网络(LAN)唤醒(WOL)功能允许您通过网络中的设备来唤醒计算机
![](/blog/images/2021/06/16/6e36620a-1640-4459-a201-ff5dc39386fd.png)

# 目标计算机设置
设备管理器(系统) -> 选择网络适配器，右键单击 -> 内容 -> 电源管理 -> 点选"允许这个装置唤醒计算机"和"只许允Magic封包唤醒计算机"
![](/blog/images/2021/06/16/5cf49f48-4274-4dab-a151-09d0e79ef69c.png)
路由器端设置
首先将计算机与路由器以网络线连接,开启浏览器，输入http://router.asus.com 进入路由器登录界面 (ASUSWRT)
![](/blog/images/2021/06/16/e1987fe8-b02a-450e-a3e2-33c14b714e62.png)
 请到[网络工具] -> [通过网络(LAN)唤醒]
请输入MAC地址，点击 [唤醒] 来唤醒您的计算机
![](/blog/images/2021/06/16/0f68e26b-4500-4ba4-9aa3-b31d0fa72096.png)
您也可以将装置储存在离线列表中。如果装置是离线状态，请复制MAC地址以添加到[目标]的字段中，再点击 [唤醒] 。
点击[应用本页面设置]保存此次设定.
![](/blog/images/2021/06/16/d6f364bb-32ef-4146-a4d6-c33828ef7368.png)
