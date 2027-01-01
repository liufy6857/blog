---
title: "总结：L2 特性"
date: 2013-01-31T16:06:00.001-05:00
lastmod: 2013-01-31T16:12:52.309-05:00
categories:
  - "network"
tags: ["二层网络", "VLAN", "STP", "网络"]
---

以下是一些用于查找二层特性的表格。

- <strong>Etherchannel</strong>

| SW A | SW B | MODE | STANDARD |
| --- | --- | --- | --- |
| Desirable<br>Desirable | Auto<br>Desirable | PAgP | Cisco |
| Active<br>Active | Passive<br>Active | LACP | 802.3ad |
| On | On | Manual | - |

- <strong>端口保护（Port Protected）</strong>

| 违规模式 | 发送 SNMP | 发送 SYSLOG | 违规计数器 | 关闭端口（默认） |
| --- | --- | --- | --- | --- |
| Protect | 否 | 否 | 否 | 否 |
| Restrinct | 是 | 是 | 是 | 否 |
| Shutdown | 是 | 是 | 是 | 是 |

- <strong>生成树（Spanning-Tree）</strong>

影响根桥选举：

- spanning-tree vlan ID root primary
- spanning-tree vlan ID priority 4096（默认值：32768，数值越小越优先）

影响非根交换机端口属性：

1. interface fastX/X
2. spanning-tree vlan ID cost VALUE

> 提示：

> - 10 Mb，VALUE = 100，
> - 100 Mb，VALUE = 10，
> - 1 Gb，VALUE = 4，
> - 10 Gb，VALUE = 2。

影响根交换机端口属性：

> 1. interface fastX/X
> 2. spanning-tree vlan ID port-priority VALUE（默认值：128，数值越小越优先）
