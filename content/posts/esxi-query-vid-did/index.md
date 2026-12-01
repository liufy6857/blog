---
title: "Esxi通过命令行查询VID，DID"
date: 2020-04-15T10:08:30
lastmod: 2021-03-22T22:44:27
categories:
  - "virtualization"
tags: ["虚拟化"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=237"
aliases:
  - "/posts/esxi通过命令行查询vid-did/"
---
开启主机SSH服务

通过SSH连接主机。

会看到类似以下内容的输出：

vmkchdev -l


```c
000:000:03.0 1002:515e 103c:31fb console
000:000:25.4 1022:1204 0000:0000 console
000:001:13.0 1166:0104 0000:0000 console
000:001:14.0 1166:024a 103c:3112 vmkernel vmhba3
000:003:00.0 14e4:1639 103c:7055 vmkernel vmnic0
000:003:00.1 14e4:1639 103c:7055 vmkernel vmnic1
000:065:00.0 14e4:1639 103c:7055 vmkernel vmnic2
000:065:00.1 14e4:1639 103c:7055 vmkernel vmnic3
```

例如，要检查 vmnic1 和 vmhba0 的兼容性，请记下硬件 ID：

```c
000:003:00.0 14e4:1639 103c:7055 vmkernel vmnic0
000:069:00.0 103c:323a 103c:3243 vmkernel vmhba0
```

或者单独查询某一个，输入命令vmkchdev -l |grep vmhba名称，如下图:
vmhba名称可以直接在配置->存储适配器中查看或者esxcfg-scsidevs -a命令行中查看
登录VMware兼容性网站在IO Device内容中查询
VID = 供应商 Id
DID = 设备 Id
SVID = 子供应商 Id
SSID = 子设备 Id
