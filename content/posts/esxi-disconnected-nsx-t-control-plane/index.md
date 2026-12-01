---
title: "ESXi 显示断开与 NSX-T 控制器平面的连接"
date: 2025-01-20T14:59:59
categories:
  - "network"
tags: ["虚拟化", "NSX"]
params:
  original_url: "https://omom.cc:4433/?p=4146"
aliases:
  - "/posts/esxi-显示断开与-nsx-t-控制器平面的连接/"
---
![](img_001.png)

在 NSX-T UI 控制面板中，NSX 传输节点显示 NSX-T 控制器的“断开连接”状态。

在出现故障的 ESXi 节点上，运行以下命令后，它将显示 NSX 控制器的断开连接状态。
`nsxcli -c get controllers`
![](img_002.png)
当您运行以下命令以测试传输控制协议 （TCP） 端口 1235 时，某些 NSX 管理器无法访问。
`nc -z 192.168.1.1 1235`
```shell
2023-12-13T05:59:04.213Z nsx-proxy[2103782]: NSX 2103782 - [nsx@6876 comp=&quot;nsx-esx&quot; subcomp=&quot;nsx-proxy&quot; s2comp=&quot;nsx-rpc&quot; tid=&quot;2103786&quot; level=&quot;WARNING&quot;] RpcConnection[1210 Connecting to ssl://NSX manager IP :1234 0] Couldn&#039;t connect to ssl://NSX manager IP :1234 (error: 110-Connection timed out)
2023-12-13T05:59:05.768Z nsx-proxy[2103782]: NSX 2103782 - [nsx@6876 comp=&quot;nsx-esx&quot; subcomp=&quot;nsx-proxy&quot; s2comp=&quot;nsx-net&quot; tid=&quot;2103786&quot; level=&quot;WARNING&quot;] StreamConnection[1209 Connecting to ssl://NSX manager IP :1235 sid:1209] Couldn&#039;t connect to &#039;ssl://NSX manager IP :1235&#039; (error: 110-Connection timed out)
```
原因
NSX Manager 与 NSX 代理

NSX Manager 之间的通信问题通过端口 1234 与 NSX-Proxy 通信。
中央控制平面 （CCP） 通过端口 1235 与 NSX 代理通信。

在 NSX-T 环境中，NSX-T Manager 还包含 NSX-T 控制器组件。NSX-T 控制器控制虚拟网络和覆盖传输隧道。控制器负责在整个 NSX-T 体系结构中编程部署虚拟网络。
解决方案
故障处理步骤： 
查看 ESXi 节点的 nsx-syslog.log。检查节点和 NSX-T 管理器之间是否存在任何错误。 
用于测试从 ESXi 节点到所有 NSX-T Manager TCP 端口 1234 和 1235 的通信。
原因
NSX Manager 与 NSX 代理

NSX Manager 之间的通信问题通过端口 1234 与 NSX-Proxy 通信。
中央控制平面 （CCP） 通过端口 1235 与 NSX 代理通信。

在 NSX-T 环境中，NSX-T Manager 还包含 NSX-T 控制器组件。NSX-T 控制器控制虚拟网络和覆盖传输隧道。控制器负责在整个 NSX-T 体系结构中编程部署虚拟网络。
解决方案
故障处理步骤： 
查看 ESXi 节点的 nsx-syslog.log。检查节点和 NSX-T 管理器之间是否存在任何错误。 
用于测试从 ESXi 节点到所有 NSX-T Manager TCP 端口 1234 和 1235 的通信。
