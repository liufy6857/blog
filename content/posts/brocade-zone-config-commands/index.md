---
title: "博科光纤交换机zone配置及常用命令"
date: 2024-12-19T09:40:20
categories:
  - "network"
tags: ["网络", "LUN", "SAN", "Zone", "光纤", "存储"]
params:
  original_url: "https://omom.cc:4433/?p=4021"
aliases:
  - "/posts/博科光纤交换机zone配置及常用命令/"
---
1.依端口号划zone
  创建zone
```c
	交换机的端口号由“Domain ID和Port ID”组成，Domain ID代表交换机自身的ID号，缺省都为1，在级联情况下，两台交换机的Domain ID要区别开。Port ID代表交换机上的端口号，缺省从0开始。
	zonecreate zone1,&quot;1,0;1,1;1,4&quot; 将交换机的0、1、4三个端口划到一个zone里面，并取名为“zone1”，端口号之间用分号隔开。
	zonecreate zone2,&quot;1,0;1,2;1,4&quot;
	zonecreate zone3,&quot;1,0;1,3;1,4&quot;
```
  创建cfg
```c
	划好的zone必须加入cfg并激活才可生效。
	cfgcreate cfg1,&quot;zone1;zone2;zone3&quot; 创建一个名为“cfg1”的cfg，并将zone1、zone2、zone3加入其中，zone名之间用分号隔开。
	cfgsave 保存配置，如果配置不保存或不激活，则重启丢失。
	cfgenable cfg1 激活cfg1，每台交换机同时间只能激活一个cfg。
```



2.  依wwn号划zone
  创建别名
![](img_001.png)
  创建zone
 ![](img_002.png)
 
 创建cfg
```c
cfgcreate cfg1,”DJ6000_RAC1;DJ6000_RAC2”
cfgsave 保存
cfgenable cfg1 激活
```

3.  常用命令
```c
cfgshow：查看zoning配置
zoneshow：查看zone信息
alishow：查看别名信息
switchshow：交换机、端口状态
licenseshow：查看当前交换机的license
licenseadd：添加license
switchdisable：将当前交换机禁用，一般用于设置交换机配置时使用
configure：将交换机switchdisable以后，执行configure进入菜单配置界面，第一项Fabric parameters如选yes，可以进入子选项去更改domain ID
domainshow：查看domain ID
switchenable：启用当前交换机
chassisshow（外壳信息、SN号）
hashow（CP卡状态）
slotshow（slot状态）
psshow（电源状态）
tempshow（温度状态）
fanshow（风扇状态）
firmwareshow（微码状态）
uptime（启动时间）
porterrshow（查看端口的错误信息）
errshow（查看交换机的报错信息）
zoneobjectcopy：复制一个zone到一个新的zone
zoneobjectrename：重新命名一个zone
zoneobjectexpunge：删除一个zone
cfgclear：删除所有配置
cfgsize：查看zone数据库大小
cfgtransshow：查看是否有未被保存的zone相关信息
cfgtransabort：放弃未被保存的zone相关信息
cfgactvshow：显示激活中的zone配置
configupload：将交换机的配置信息保存到指定的FTP服务器上
fabricshow：查看当前fabric中有哪些交换机
nsshow：查看当前交换机中有哪些node（设备）
nsallshow：查看当前fabric中有哪些node（设备）
version：查看OS版本信息（linux内核版本、交换机OS版本）
sfpshow：查看sfp状态
ipaddrset：修改管理IP
ipaddrshow：查看管理IP
supportshow：收日志
```
