---
title: "将虚拟机移除网卡后重新添加网卡，Horizon控制台显示无法访问代理"
date: 2024-05-11T11:01:52
lastmod: 2024-05-11T11:04:15
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "vdmadmin", "代理", "虚拟桌面"]
params:
  original_url: "https://omom.cc:4433/?p=3775"
aliases:
  - "/posts/将虚拟机移除网卡后重新添加网卡-horizon控制台显示无法访问代理/"
---
经常有管理员因为没有在虚拟机模板设置禁用移除插拔设备，导致网卡被移除，被移除后，管理员重新将虚拟机添加网卡，虚拟机却一直显示无法访问代理。

重新添加新网卡之后，控制台报错显示无法访问代理。

解决办法：

进入连接服务器，CD到```C:\Program Files\VMware\VMware View\Server\tools\bin```
之后运行 ```vdmadmin -A -d desktop-pool-name -m name-of-machine-in-pool -resetkey```

其中```desktop-pool-name```是池的名称，```name-of-machine-in-pool```是池中计算机的名称
（注意以管理员身份运行上述命令），之后重启虚拟机。

如图：
![](img_001.png)
如上图，就是win7是桌面池的名称，new-win7是虚拟机的名称。
![](img_002.png)
为了规避这类问题发生，可以将虚拟机（模板）添加一个参数。
- 附 <[在Esxi中对虚拟机禁用热添加/热插拔](/blog/posts/esxi-disable-hot-add-remove/)>
