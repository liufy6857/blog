---
title: "NSX-T 3.0.0 admin 账号密码过期，设置密码不过期"
date: 2021-04-02T23:04:16
lastmod: 2021-04-02T23:04:43
categories:
  - "network"
tags: ["网络", "NSXT"]
params:
aliases:
  - "/posts/nsx-t-3-0-0-admin-账号密码过期-设置密码不过期/"
---
## 现象
使用 admin 账号登录 NST-T Web 管理界面提示：Your password has expired.

## 原因
NSX 账号密码有效期默认 90 天。

## 解决方法
此时登录到 `nsxcli`，提示密码过期需要重新修改密码。

登录到 `nsxcli` 的方法：直接 SSH 登录，或者使用 NSX-T Appliance vm 控制台直接登录。

使用 admin 账号密码登录即可。

注意：至少 12 位长度的复杂密码，连续数字最多 1-4 位。
```c
nsxt> set user admin password Abcd@1234!@#$
Current password:
nsxt>
```

设置密码有效期（默认值 90 天，最大值 9999 天）
```c
nsxtmgr> set user admin password-expiration
<password-expiration> Number of days password valid after change (1 - 9999)
nsxtmgr> set user admin password-expiration 9999
```

设置密码不过期
```c
nsxtmgr> clear user <username> password-expiration
clear user root password-expiration
clear user admin password-expiration
clear user audit password-expiration
```
> 默认三个用户，root 为系统内置，admin 和 audit 为默认名称可以自定义
