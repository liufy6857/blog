---
title: "VMware Horizon View 8.0－创建即时克隆桌面池"
date: 2021-12-22T15:27:42
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon View", "VDI", "Win10", "Win7", "即使克隆", "桌面", "虚拟桌面"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2177"
aliases:
  - "/posts/vmware-horizon-view-8-0-创建即时克隆桌面池/"
---
即时克隆桌面池，即时克隆共享了父虚拟机的内存和虚拟硬盘，创建桌面时速度特别快，桌面池创建后会一直处理电源打开状态，方便用户随时连接，但即时克隆没有永久磁盘，如果注销或者关机后，桌面虚拟机会被删除，所以不保存文件，如果需要保存文件，需要创建完整虚拟机或者链接克隆

创建即时克隆桌面池之前，需要在连接服务器管理平台中先添加即时克隆时的域管理员账户
![](/blog/images/2021/12/22/q84Vjm.png)
点添加，输入域管理员账号和密码，确定
![](/blog/images/2021/12/22/8deBzG.png)
![](/blog/images/2021/12/22/AgamS5.png)
创建即时克隆父虚拟机
在VCSA模板中，通过Win10和Win7克隆新的虚拟机
![](/blog/images/2021/12/22/92kktH.png)
打开克隆好的Win10虚拟机，安装horizon view angent X64位8.0版
![](/blog/images/2021/12/22/QeDjUa.png)
接受协议
![](/blog/images/2021/12/22/iEYoEe.png)
IPV4
![](/blog/images/2021/12/22/iWP2FS.png)
安装USB重定向，客户端驱动器重定向根据自己实际情况选择是否安装（如果安装，在使用vmware horizon view client访问虚拟桌面时，物理主机上的硬盘分区会映射到虚拟桌面中，）
instant clone 为即时克隆，composer agent为链接克隆时需要安装的， 两者不能同时安装，这个虚拟机作为即时克隆模板机，只需安装instant clone，其它选项根据实际需要选择，
![](/blog/images/2021/12/22/oFfdcn.png)
保持默认
![](/blog/images/2021/12/22/TxMUbf.png)
安装 
![](/blog/images/2021/12/22/rBJyCT.png)
![](/blog/images/2021/12/22/FP0Oby.png)
![](/blog/images/2021/12/22/mzzk7p.png)
![](/blog/images/2021/12/22/KKfjDr.png)
重启服务器后，登陆Win10看一下，没有问题的话，运行ipconfig /relese释放掉IP地址后，直接关机
即时克隆和链接克隆模板虚拟机是不需要加域和修改IP地址的，
即时克隆时虚拟机是不需要开机的
关机后，对虚拟机创建快照
![](/blog/images/2021/12/22/1W7Hsk.png)
![](/blog/images/2021/12/22/N0zseS.png)
![](/blog/images/2021/12/22/O2BWKm.png)
![](/blog/images/2021/12/22/plLiac.png)
创建好快照后，访问连接服务器管理平台，在桌面中，点添加，创建即时克隆桌面池
![](/blog/images/2021/12/22/m6miHO.png)
选择自动桌面池
![](/blog/images/2021/12/22/XITtml.png)
因为链接克隆会在8.1版本中取消掉，所以会有提示，
![](/blog/images/2021/12/22/MA66NE.png)
浮动和专用的区别，
浮动指的是某个账号在登陆到虚拟桌面后，当前桌面会一直由他使用，但如果他从此桌面注销账号、或者重启关机后，则该桌面会自动在分配给下一个登陆的账号使用。
专用指的是此账号在登陆桌面后，如果不重启或者关闭虚拟机，并且管理员不从管理平台注销此账号时，此桌面会一直由此账号使用，

但浮动和专用在即时克隆桌面池中是没有什么区别的，因为在即时克隆中，注销和重启或者关机后，虚拟机都会再重新生成一个全新的桌面，
所以此处直接选择浮动
![](/blog/images/2021/12/22/rUaoNo.png)
因为本环境没有VSAN，所以直接点下一步
![](/blog/images/2021/12/22/2zMYOP.png)
输入ID和显示名称
![](/blog/images/2021/12/22/1bP5yE.png)
按命名模式输入命名规则
![](/blog/images/2021/12/22/wqtvdQ.png)
克隆时会自动在后面加上数字
先克隆2台虚拟机，点下一步
![](/blog/images/2021/12/22/qPyvQv.png)
选定父虚拟机，快照、文件夹位置、群集、资源池、数据存储，点下一步
![](/blog/images/2021/12/22/PpaXcR.png)
![](/blog/images/2021/12/22/SSuLHn.png)
桌面池保持默认，下一步
![](/blog/images/2021/12/22/2RtANl.png)
显示协议保持默认
![](/blog/images/2021/12/22/lVcQT2.png)
客户机自定义中选择对应的容器
![](/blog/images/2021/12/22/Y0qkyw.png)
检查下设置选项，如果没有问题勾选添加池后授权用户（也可以后期单独授权），并提交
![](/blog/images/2021/12/22/xihdNl.png)
添加test group组，点确定
![](/blog/images/2021/12/22/HrRygZ.png)
点确定
![](/blog/images/2021/12/22/dSAFq8.png)
查看VCSA和桌面池信息中，发现正在置备虚拟机
![](/blog/images/2021/12/22/qmb8A7.png)
![](/blog/images/2021/12/22/IlJ6V8.png)
等待一段时间后，发现虚拟机克隆完成
![](/blog/images/2021/12/22/vvaiqD.png)
通过网页或者vmware horizon view client访问
![](/blog/images/2021/12/22/6vHKUP.png)
可以下载客户端，本次直接使用网页登陆
![](/blog/images/2021/12/22/gLsL2S.png)
可以看到Win10即时克隆桌面池，直接点击登陆
![](/blog/images/2021/12/22/ZLYdPN.png)
正在登陆
![](/blog/images/2021/12/22/5UVa88.png)
登录进去后，查看电脑名和IP地址
![](/blog/images/2021/12/22/OyG1xY.png)
查看后台会话中，发现user1已经登录到第一台Win10即时克隆虚拟机中
Win10即时克隆已完成，再次部署Win7即时克隆桌面池
打开刚才克隆好的Win7虚拟机，初始化虚拟机，并安装agent客户端
![](/blog/images/2021/12/22/SCZSfB.png)
Win7系统只能使用老版本的horizon view agent，这里选择使用7.7的agent
![](/blog/images/2021/12/22/amWf0z.png)
其它安装与部署都与win10一样
![](/blog/images/2021/12/22/ClhnmX.png)
制作快照并新建桌面池
![](/blog/images/2021/12/22/6SgGep.png)
等克隆完成后登录查看
![](/blog/images/2021/12/22/r1JNVw.png)
![](/blog/images/2021/12/22/T2cRNY.png)
![](/blog/images/2021/12/22/Qo7y8R.png)
