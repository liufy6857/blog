---
title: "NSX-T Edge和Manager节点的管理员帐户被锁定"
date: 2021-04-02T22:55:05
lastmod: 2021-04-02T22:55:57
categories:
  - "network"
tags: ["网络", "esxcli", "NSXT", "root"]
params:
aliases:
  - "/posts/nsx-t-edge和manager节点的管理员帐户被锁定/"
---
在尝试多次登录失败后，NSX-T Manager 或 Edge 节点自动锁定
默认情况下，在 5 次失败尝试后触发锁定，锁定时间为 900 秒（15 分钟）。

NSX 锁定策略是一项安全功能，当由于在一定时间间隔内输入错误密码而导致一定次数的失败登录尝试时，该功能将禁用用户帐户。

## 注意事项
- 在锁定期间，如果尝试登录失败，则锁定期间将重置。
- 锁定期到期后（没有任何失败的登录尝试），该帐户将自动解锁。
![20210402225143](/blog/images/2021/04/02/20210402225143.webp)
SSH 方式登录 NSX Manager 或者 Edge 节点执行一下命令

## 查询默认锁定时间
```c
nsx> get auth-policy cli lockout-period
Fri Apr 02 2021 UTC 14:43:41.259
900 seconds
```

## 更改锁定时间为 120 秒
```c
nsx> set auth-policy cli lockout-period 120
nsx>
nsx>
nsx> get auth-policy cli lockout-period
Fri Apr 02 2021 UTC 14:46:39.858
120 seconds
```

## 设置尝试几次锁定（设置尝试 2 次失败后锁定）
```c
nsx> set auth-policy cli max-auth-failures 2
```
