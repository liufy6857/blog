---
title: "获取Tanzu的SupervisorControlPlaneVM的Root密码"
date: 2022-01-10T10:54:20
categories:
  - "cloud-native"
tags: ["虚拟化", "K8S", "Tanzu", "VMware", "容器"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2185"
aliases:
  - "/posts/获取tanzu的supervisorcontrolplanevm的root密码/"
---
获得对 Supervisor 控制平面的 SSH 访问权限。通过在 vCSA 上运行以下脚本，可以从 vCenter Server 检索 root 密码：
```c
root@vcenter [ ~ ]# /usr/lib/vmware-wcp/decryptK8Pwd.py
Read key from file

Connected to PSQL

Cluster: domain-c46:def22104-2b40-4048-b049-271b1de46b94
IP: 192.168.250.50
PWD: WpDPx87AQpMerTZ0nUN9CUlc6GmroZglczLp4AGFKd+5bUJEc7XolVfMjt9IBhy7gXIMd9tI
------------------------------------------------------------
```
使用密码以 root 身份登录 SupervisorControlPlaneVM
```c
ssh root@192.168.250.50
```
PWD后边的内容就是SupervisorControlPlaneVM控制平面的密码，也是单独登陆其中一个节点
