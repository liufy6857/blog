---
title: "使用esxtop查看vSphere各项关键性能监控指标"
date: 2023-06-26T09:32:12
categories:
  - "network"
tags: ["虚拟化", "CPU", "esxi", "IO", "内存", "存储", "性能", "磁盘", "网络", "虚拟机", "资源"]
params:
aliases:
  - "/posts/使用esxtop查看vsphere各项关键性能监控指标/"
---
VMware vSphere 提供了一个叫 esxtop 的性能监控与故障排错工具供管理员日常维护 vSphere 虚拟化平台使用，接下来，让我们分别从 CPU、内存、磁盘和网络等四个维度去说明如何通过 esxtop 工具实现性能与故障排错。
## （1）esxtop 工具使用
> 执行环境：
进到 ESXi shell 或者 SSH 连接到 ESXi 的控制台（默认 shell 和 SSH 的服务是关闭的，需要打开，执行命令 esxtop 即可
运行模式：
esxtop 有三种模式：
- 交互模式，执行 esxtop
- 批处理模式：执行 `esxtop -b`
- 回放模式：执行 `esxtop -R`

交互模式常用命令：
- 默认是 CPU 监控视图，或者在其他视图下按“c”
- “m”代表内存视图
- “n”代表网络视图
- “V”（大写）代表虚拟机视图
- “d”代表适配器视图
- “u”代表存储设备视图
- “v”（小写）代表虚拟磁盘视图
- “x”代表 vSAN 视图
- “h”代表在线帮助
- “f”可以选择视图中显示的列
- “i”代表中断
- “p”代表电源管理
- “o”可以对计数器进行排序
- “s”代表屏幕的刷新间隔，默认 5 秒钟
- “q”代表退出
- “#”代表显示的实例数，0 代表无限制
- “space”（空格）代表刷新显示数据
- “W”（大写）可以保存当前的视图配置到配置文件
## （2）CPU
![](img_001.webp)
![](img_002.webp)
![](img_003.webp)
## （3）内存
![](img_004.webp)
![](img_005.webp)
![](img_006.webp)
##（4）磁盘
![](img_007.webp)
![](img_008.webp)
![](img_009.webp)
![](img_010.webp)
![](img_011.webp)
![](img_012.webp)
![](img_013.webp)
![](img_014.webp)
## (5)网络
![](img_015.webp)
![](img_016.webp)
![](img_017.webp)
![](img_018.webp)
![](img_019.webp)
![](img_020.webp)
