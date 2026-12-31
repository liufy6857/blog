---
title: "VMware NSX Federation —— 第 6 部分"
date: 2023-02-24T16:13:56
lastmod: 2023-02-24T16:22:05
categories:
  - "network"
tags: ["NSX", "Federation", "网络", "多站点"]
series: ["VMware NSX Federation"]
series_order: 6
params:
aliases:
  - "/posts/VMwareNSXFederation——第6部分/"
---
欢迎回来！

在上一篇博客中，我们讨论了在使用 NSX Federation 将网络 Stretched 到两个不同物理位置时，北向-南向（N-S）流量的报文转发路径。

今天，我们将创建一个 **Global Policy**，并在其下编写一条 Deny 规则。

**所用拓扑 ——**

![](img_001.webp)

**使用场景** —— 我们将在以下源与目的之间**拒绝现有的 HTTP 通信**。

源 —— 172.20.10.80

目的 —— 172.16.10.11 与 172.16.10.15

**本文执行并讨论的任务：**

1. **前置检查（Pre-Check）：** 验证给定源与目标之间现有的 Ping 与 HTTP 连通性。
2. **创建全局组（global group）。**
3. **配置全局防火墙策略与规则**。
4. **在承载相关 VM 的 ESXi 上验证规则的 data plane 下发结果。**
5. **后置检查（Post-Check）：** 再次验证 Ping 与 HTTP 连通性并得出结论。

==============================================================================================================

- **前置检查（Precheck）** —— 我们先通过 Ping 验证 ICMP 通信、通过 Telnet 验证 HTTP 通信，可以看到现有的通信是成功的。

![](img_002.webp)

![](img_003.webp)

![](img_004.webp)

- **创建全局组（global group）**，它可以作为源字段和目标字段使用：

GM 界面 > 清单（Inventory）> 组（Groups）> 添加组（Add group）。

![](img_005.webp)

这里我们为一个安全组命名并选择区域（region），该区域可以是全局的，也可以是特定于站点的，这个 region 字段决定了该组的 Span 范围。

![](img_006.webp)

成员既可以静态设置，也可以动态设置。

![](img_007.webp)

我们为组 “Global-web-servers” 设置动态条件：VM 名称包含 “web” 关键字。

名称中包含 “web” 关键字的 VM（无论是现有还是新建的），都会自动分配到该组中。

![](img_008.webp)

![](img_009.webp)

可以看到，两个目的 Web VM **SA-web-01** 与 **SB-web-01** 现在都已成为该组的成员。

![](img_010.webp)

- **配置全局防火墙策略与规则**

GM 界面 > 安全（Security）> 分布式防火墙（Distributed firewall）> 类别特定规则（Category specific rule）> 添加策略（Add Policy）

![](img_011.webp)

![](img_012.webp)

在 “**Global-external**” 策略下编写一条阻止 HTTP 的规则。

![](img_013.webp)

- **在承载相关 VM 的 ESXi 上验证规则的 data plane 下发结果** —— 在运行源与目标 VM 的 ESXi 主机上执行以下命令。

- summarize-dvfilter | grep -A5 “VM name”
- vsipioctl getrules -f “Nic involved”
- vsipioctl getaddrsets -f “Nic involved”

![](img_014.webp)

![](img_015.webp)

- **后置检查（Post Check）** —— 再次验证相同源与目标之间的 ICMP 与 HTTP 通信。

![](img_016.webp)

**结论** —— 由于在我们的使用场景中只阻止了 HTTP，**通过 telnet 访问 80 端口不再有响应，而 ICMP 仍然正常工作。**

以上就是今天博客的全部内容，我们将在后续博客中讨论新的主题/内容。

PS：欢迎提出任何改进意见或建议。
