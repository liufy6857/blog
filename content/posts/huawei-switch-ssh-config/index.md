---
title: "华为交换机配置ssh登录"
date: 2025-10-03T11:24:56
lastmod: 2025-10-17T10:51:20
categories:
  - "network"
tags: ["网络", "SSH", "交换机", "华为"]
params:
aliases:
  - "/posts/华为交换机配置ssh登录/"
---
SSH (Secure Shell) 是一种面向网络设备提供安全的远程访问连接的协议。在 SSH V1 和 SSH V2 中，客户端与服务器之间的通信是加密的。由于 SSH V2 版本使用了更强大的安全加密算法，因此推荐配置 SSH V2 版本 。

Telnet 协议存在安全风险，推荐使用 STelnet 登录设备。登录设备前，需要确保终端 PC 和设备之间路由可达。

使用 `system-view` 命令从用户视图进入系统视图

## 开户 stelnet 权限

`[HUAWEI]stelnet server enable`

## 创建本地密钥对

`[HUAWEI]rsa local-key-pair create`

## 创建 ssh 用户名为 user

`[HUAWEI]ssh user user //创建用户`

`[HUAWEI]ssh user user authentication-type password //创建用户认证为密码认证`

`[HUAWEI]ssh user user service-type stelnet //服务类型为 ssh`

## 进入 aaa 模式下配置用户

`[HUAWEI]aaa //进入 aaa 模式`

`[HUAWEI-aaa]local-user user password cipher user123 //配置用户密码为 user123`

`[HUAWEI-aaa]local-user user privilege level 15 //配置用户权限级别`

`[HUAWEI-aaa]local-user user service-type ssh //允许用户 ssh 访问权限`

## 配置 vty 界面支持的登录协议

`[HUAWEI]user-interface vty 0 4`

`[HUAWEI-ui-vty0-4]authentication-mode aaa //认证为 aaa`

`[HUAWEI-ui-vty0-4]protocol inbound ssh //登录协议为 ssh 登入`

## quit 命令退至用户视图，save 命令保存
