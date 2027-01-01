---
title: "VMware vSphere Supervisor 9.1.0 部署_07_vyos虚拟路由器部署"
date: 2026-10-25T20:21:52+08:00
categories:
  - "virtualization"
tags: ["VMware", "Supervisor", "VyOS", "网络"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 7
---
## 1.VYOS虚拟路由器部署

### 1.1.VYOS虚拟路由器镜像下载

- 在此处可以下载VYOS虚拟路由器镜像：https://vyos.net/get/nightly-builds/

### 1.2.VYOS虚拟路由器部署

- 创建虚拟机时，选择debian10

![图片](img_001.webp)<br> ![图片](img_002.webp)<br> ![图片](img_003.webp)

- **vyos默认用户名和密码均为vyos**

![图片](img_004.webp)<br> ![图片](img_005.webp)<br> ![图片](img_006.webp)<br> ![图片](img_007.webp)<br> ![图片](img_008.webp)<br> ![图片](img_009.webp)<br> ![图片](img_010.webp)<br> ![图片](img_011.webp)

### 1.3.VYOS虚拟路由器接口配置

```bash
set interfaces ethernet eth0 address 10.22.7.2/24
set interfaces ethernet eth1 address 10.22.40.1/24
set interfaces ethernet eth2 address 10.22.41.1/24
set interfaces ethernet eth0 description 'vlan1-mgmt'
set interfaces ethernet eth1 description 'vlan40-workload'
set interfaces ethernet eth2 description 'vlan41-fortend'
```

![图片](img_012.webp)

### 1.4.VYOS配置静态路由

```bash
set protocols static route 0.0.0.0/0 next-hop 10.22.7.1
```

### 1.5.VYOS配置NAT

```bash
set nat source rule 50 translation address 10.22.40.0/22
set nat source rule 50 outbound-interface name "eth0"
set nat source rule 50 translation address 'masquerade'
```

### 1.6.VYOS开启SSH服务

```bash
set service ssh port 22
```

### 1.7.VYOS应用配置并生效

```bash
commit
save
```
