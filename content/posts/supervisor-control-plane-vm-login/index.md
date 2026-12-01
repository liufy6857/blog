---
title: "怎么登录Supervisor Control Plane VMs以及和VCSA通讯"
date: 2025-01-10T14:45:14
lastmod: 2025-01-10T14:45:47
categories:
  - "cloud-native"
tags: ["kubernetes", "网络", "虚拟化", "K8S", "Tanzu"]
params:
  original_url: "https://omom.cc:4433/?p=4123"
aliases:
  - "/posts/怎么登录supervisor-control-plane-vms以及和vcsa通讯/"
---
# vSphere With Tanzu网络通信图
![](img_001.png)

# 登录Supervisor Control Plane VMs虚拟机
First SSH into vCenter and run /usr/lib/vmware-wcp/decryptK8Pwd.py

```python
root@vcenter [ ~ ]# /usr/lib/vmware-wcp/decryptK8Pwd.py
Read key from file

Connected to PSQL

Cluster: domain-c8:******-ghkl-256l-a32c-*******
IP: 10.10.10.10
PWD: X********Y
------------------------------------------------------------

root@vcenter [ ~ ]#
```
