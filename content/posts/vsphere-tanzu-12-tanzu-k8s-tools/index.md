---
title: "VMware vSphere Tanzu 7.0 部署_12_下载使用Tanzu-K8S工具"
date: 2024-07-03T17:46:00
categories:
  - "cloud-native"
  - "virtualization"
tags: ["Tanzu", "Tanzu CLI", "kubectl", "Kubernetes"]
series: ["VMware vSphere Tanzu 7.0 部署"]
series_order: 12
params:
aliases:
---
## 下载使用Tanzu-K8S工具

- Tanzu-K8S工具支持windows、linux、macos

### windows下载安装tanzu-k8s工具

- 访问命名空间内的链接到CLI工具链接

![](img_001.webp)

![](img_002.webp)

- 将二进制文件复制到windows内的system32文件夹内

![](img_003.webp)

### linux下载安装tanzu-k8s工具

```sh
# 192.168.203.194这个IP地址替换为您环境下看到的IP地址
wget --no-check-certificate https://192.168.203.194/wcp/plugin/linux-amd64/vsphere-plugin.zip
unzip vsphere-plugin.zip
cd bin/
sudo mv kubectl* /usr/bin/
```

![](img_004.webp)

![](img_005.webp)
