---
title: "总结：路由协议计时器"
date: 2013-01-31T16:12:00.001-05:00
lastmod: 2013-01-31T16:12:42.714-05:00
categories:
  - "network"
tags: ["路由协议", "OSPF", "BGP", "网络"]
---

以下是各路由协议的定时器汇总。

1. RIP
  - <strong>Update</strong>：30 秒，
  - <strong>Invalid</strong>：180 秒，
  - <strong>Holddown</strong>：240 秒，
  - <strong>Flush</strong>/<strong>Garbage</strong>：240 秒（Cisco）或 300 秒（IETF）。
2. EIGRP
  - <strong>Hello</strong>：若 BW > T1 则为 5 秒，否则为 60 秒，
  - <strong>Hold</strong>：若 BW > T1 则为 15 秒，否则为 180 秒，
  - <strong>Active</strong>：180 秒，
  - <strong>SIA</strong><strong>Retransmit</strong>：90 秒。
3. OSPF
  - <strong>Hello</strong>：若网络类型为 Broadcast 或 Point2point 则为 10 秒，否则 NBMA 为 30 秒，
  - <strong>Dead</strong>：若网络类型为 Broadcast 或 Point2point 则为 40 秒，否则 NBMA 为 120 秒，
  - <strong>LSA Retransmissions</strong>：5 秒，
  - <strong>LSU Transmit</strong>：1 秒，
  - <strong>LSA Flooding</strong>：1800 秒。
4. BGP
  - <strong>Keepalive</strong>：60 秒，
  - <strong>Holdtime</strong>：180 秒。
