---
title: "BGP 的 13 条选路背到崩溃，我把它抄成了七块黑板-HCIE必考-面试必问"
date: 2026-12-30T14:59:00
categories:
  - "network"
tags: ["BGP", "HCIE", "网络协议", "面试", "黑板笔记"]
series: ["HCIE 手绘黑板笔记"]
series_order: 2
params:
aliases:
  - "/posts/BGP的13条选路背到崩溃-我把它抄成了七块黑板/"
---
收到大家的反馈，OSPF 那篇文章的效果还不错，感谢大家的支持。这次再把 BGP 这个大家伙盘清楚。简单总结为：6 个状态、5 种报文、4 类属性、13 条选路、5 道防环——把整份 BGP 笔记抄成七块手绘黑板，打印贴墙或存手机里翻都行。

BGP 的坑很多：邻居一直停在 Active，十三条选路比到第五条就乱了，BGP 表里明明有路由，IP 路由表里却查不到。知识点都学过，问题是它们散在六个状态、五种报文、四类属性和一堆策略里，谁也接不上谁。

干脆把整份 BGP 笔记重画成七块黑板，一块讲一件事，按顺序贴墙上。这七张是成品，配一段串词连着看。

## 一、BGP 邻居是怎么爬到 Established 的？

六个状态一条线，出错就回 Idle。Idle 等 Start 事件（配置 bgp / 重置进程），Start 一到进 Connect；TCP 建成发 Open 进 OpenSent，建不成进 Active 反复试，超时退回 Connect。

OpenSent 检查对端 Open 的 AS 号 / 版本 / 认证码，对了回 Keepalive 进 OpenConfirm；收到 Keepalive 才 Established。老卡 Connect ↔ Active 来回跳，说明 TCP 一直没建成，先查可达性、179 端口、MTU，别先改 BGP 参数。

![](img_001.webp)

*从 Idle 到 Established 的六个状态，Connect ↔ Active 的回退与两处关键检查。*

## 二、五封报文，谁谈条件、谁交货？

任何一条 BGP 报文都是 19 字节公共头 + 正文：Marker 16 字节查同步、做认证，不验证时全 FF；Length 2 字节；Type 1 字节。

Type 1 Open 谈条件，2 Update 交货（撤销 + 属性 + NLRI），3 Notification 报错断连，4 Keepalive 续命，5 Route-refresh 点单。一句话：Open 谈条件、Keepalive 续命、Update 交货、Notification 掀桌。

![](img_002.webp)

*19 字节公共头部（Marker / Length / Type）与五种报文的各自分工。*

## 三、为什么要 BGP？邻居建不起来先查哪？

IGP 在 AS 内找路，BGP 在 AS 之间选路——IGP 看最短路径，BGP 看策略。

邻居起不来，按七条对：版本（默认 4）、AS 号（IBGP 一致 / EBGP 不一致）、Router-ID 不能撞、179 端口没被封、对端可达、认证方式与密钥一致、connect-interface 源地址跟 peer 一样。顺序不要搞反：先 ping，再 telnet 179，最后看 Open。

![](img_003.webp)

*IGP 与 BGP 的分工对照，以及建不起邻居的 7 个因素和排查顺序。*

## 四、四类属性，谁必带、谁能传出去？

公认必遵 ORIGIN / AS_PATH / NEXT_HOP，缺了邻居直接重置；公认可选 LOCAL_PREF / ATOMIC_AGGREGATE，LOCAL_PREF 只在本 AS 传，进不了 EBGP；可选传递 AGGREGATOR / COMMUNITY（No_Advertise、No_Export、扩展团体 RT / SoO）；可选非传递 MED / CLUSTER_LIST / ORIGINATOR_ID。

记法：必遵不能少，可选能不带，传递看邻居认不认。

![](img_004.webp)

*四类路径属性与常见属性的携带范围、默认值。*

## 五、十三条选路，一条一条往下比

先比权重：首选值大、Local_PREF 大。再比路径：本地产生 > AS-Path 短 > Origin i>e>? > MED 小 > EBGP 优于 IBGP > IGP 开销小。

前面全打平，最后比小：Cluster-List 越短、Originator-ID 越小、Router-ID 越小、邻居下一跳地址越小。一条分出胜负，后面的就不用看；前八条是主战场。

![](img_005.webp)

*十三条选路原则按「权重 → 来源与路径 → 比小」分三关排列。*

## 六、同步防黑洞，防环防自己

同步规则：从 IBGP 学到的路由不传给 EBGP，除非本 AS 的 IGP 也学到了——防止 AS 内部出现路由黑洞。华为 VRP 默认关同步，且不能手动开。

绕开同步四条路：IBGP 全互联 N×(N−1)/2 条、MPLS VPN、路由反射器 RR（只需 N−1 条）、联盟。五道防环是：AS-Path、IBGP 水平分割、RR 的 Originator-ID 与 Cluster-List、聚合产生指向 NULL0 的路由、IBGP 默认不重发布给 IGP。

![](img_006.webp)

*BGP 同步规则、四种绕开同步的方案，以及五道防环闸门。*

## 七、BGP 表里有，为什么路由表里没有？

六种情况不加表：下一跳不可达、同步不满足、VPNv4 隧道迭代失败、被 dampening 抑制（振荡一次 +1000，超过 2000 就压制）、bgp-rib-only、active-route-advertise 只发布路由表里优选的。

还有三种干脆不接收：EBGP 收到 AS-Path 含自己 AS、IBGP 收到 Originator-ID 是自己的 Router-ID、RR 收到 Cluster-List 含自己的 Cluster-ID。不发是防环，不收也是防环。

![](img_007.webp)

*6 种不加入 IP 路由表的情况（含 dampening 惩罚阈值），与 3 种不接收场景。*

七块板写完，复习顺序也就定了：状态机 → 五种报文 → 七个因素 → 四类属性 → 十三条选路 → 同步防环 → 路由表。卡邻居翻第三块，选路想不通翻第五块。
