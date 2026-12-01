---
title: "华为交换机基础配置"
date: 2025-10-09T10:40:55
lastmod: 2025-10-17T10:51:52
categories:
  - "network"
tags: ["网络", "VLAN"]
params:
  original_url: "https://omom.cc:4433/?p=4377"
aliases:
  - "/posts/华为交换机基础配置/"
---
对于一个企业网络，通常需要根据部门划分不同的VLAN，用于隔离广播域和网络隔离。首先配置交换机全局的VLAN，根据端口所连接的终端，给端口分配不同的VLAN，端口类型配置成access模式；交换机和交换机之间的互联端口配置成trunk模式，并且允许所有的VLAN通过，实现局域网内部的互联。

# 1、创建vlan
```bash
&lt; Quidway &gt; //用户视图，也就是在Quidway模式下运行命令。
&lt; Quidway &gt;system-view //进入配置视图
[Quidway] vlan 10 //创建vlan 10，并进入vlan10配置视图，如果vlan10存在就直接进入vlan10配置视图
[Quidway-vlan10] quit //回到配置视图
[Quidway] vlan 100 //创建vlan 100，并进入vlan100配置视图，如果vlan10存在就直接进入vlan100配置视图
[Quidway-vlan100] quit //回到配置视图
```

2、将端口加入到vlan中：
```bash
[Quidway] interface GigabitEthernet2/0/1 (10G光口)
[Quidway- GigabitEthernet2/0/1] port link-type access //定义端口传输模式
[Quidway- GigabitEthernet2/0/1] port default vlan 100 //将端口加入vlan100
[Quidway- GigabitEthernet2/0/1] quit //回到配置视图
[Quidway] interface GigabitEthernet1/0/0 //进入1号插槽上的第一个千兆网口配置视图中。0代表1号口
[Quidway- GigabitEthernet1/0/0] port link-type access //定义端口传输模式
[Quidway- GigabitEthernet2/0/1] port default vlan 10 //将这个端口加入到vlan10中
[Quidway- GigabitEthernet2/0/1] quit
```

3、将多个端口加入到VLAN中
```bash
&lt; Quidway &gt;system-view
[Quidway]vlan 10
[Quidway-vlan10]port GigabitEthernet 1/0/0 to 1/0/29 //将0到29号口加入到vlan10中
[Quidway-vlan10]quit
```

4、交换机配置IP地址
```bash
[Quidway] interface Vlanif100 // 进入vlan100接口视图与vlan 100命令进入的地方不同
[Quidway-Vlanif100] ip address 119.167.200.90 255.255.255.252 // 定义vlan100管理IP三层 交换网关路由
[Quidway-Vlanif100] quit //返回视图
[Quidway] interface Vlanif10 // 进入vlan10接口视图与vlan 10命令进入的地方不同
[Quidway-Vlanif10] ip address 119.167.206.129 255.255.255.128 // 定义vlan10管理IP三层交换网关路由
[Quidway-Vlanif10] quit
```

5、配置默认静态路由：
```bash
[Quidway]ip route-static 0.0.0.0 0.0.0.0 119.167.200.89 //配置默认静态路由。
```

6、 交换机保存设置和重置命令
```bash
&lt; Quidway &gt;save //保存配置信息
&lt; Quidway &gt;reset saved-configuration //重置交换机的配置
&lt; Quidway &gt;reboot //重新启动交换机
```

7、交换机常用的显示命令
```bash
用户视图模式下： &lt; Quidway &gt;display current-configuration //显示现在交换机正在运行的配置明细
&lt; Quidway &gt;display device //显示各设备状态
&lt; Quidway &gt;display interface ？ //显示端口状态，用？可以查看后边跟的选项
&lt; Quidway &gt;display version //查看交换机固件版本信息
&lt; Quidway &gt;display vlan ？ // 查看vlan的配置信息
```

8、恢复交换机出厂设置
```bash
&lt; Quidway &gt;reset saved-configuration //重置交换机的配置
```
