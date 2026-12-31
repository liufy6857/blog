---
title: "VMware vSphere Tanzu 7.0 部署_06_haproxy部署"
date: 2024-07-03T16:12:00
categories:
  - "virtualization"
tags: ["HAProxy", "负载均衡", "网络", "Tanzu"]
series: ["VMware vSphere Tanzu 7.0 部署"]
series_order: 6
params:
aliases:
---
## 1.下载HAProxy

- HAproxy下载地址：https://github.com/haproxytech/vmware-haproxy/releases/tag/v0.2.0
- 本次使用的HAProxy版本：https://cdn.haproxy.com/download/haproxy/vsphere/ova/haproxy-v0.2.0.ova

## 2.部署HAProxy

### 2.1.部署HAProxy ova

![](img_001.webp)

![](img_002.webp)

![](img_003.webp)

![](img_004.webp)

![](img_005.webp)

- 选择网络模式为Fortend Network

![](img_006.webp)

![](img_007.webp)

### 2.2.配置HAProxy模板

- 配置对应的vds虚拟网络

![](img_008.webp)

- 配置root用户名的账号密码

![](img_009.webp)

- 配置haproxy的管理IP和主机名

![](img_010.webp)

- 配置haproxy workload网络

![](img_011.webp)

- 配置haproxy fortend网络和负载均衡网段

![](img_012.webp)

- 配置haproxy api端口和认证密码

![](img_013.webp)

![](img_014.webp)
