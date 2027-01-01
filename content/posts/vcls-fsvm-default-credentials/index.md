---
title: "【VMware vSphere】vCLS 和 FSVM代理虚拟机的默认用户名和密码。"
date: 2024-04-26T18:51:00+08:00
lastmod: 2024-09-08T13:57:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "虚拟化", "密码", "vCLS"]
---

vCLS 代理虚拟机由 [vSphere 集群服务](https://docs.vmware.com/cn/VMware-vSphere/8.0/vsphere-vcenter-esxi-management/GUID-96BD6016-4BE7-4B1C-8269-568D1555B08C.html)自动生成并用于维护集群服务的运行状况。默认情况下，当集群内主机大于等于三台时，vCLS 虚拟机为三个，若集群内主机数小于三台时，vCLS 虚拟机等于主机的数量。这些代理虚拟机由 [vSphere ESX Agent Manager](https://docs.vmware.com/cn/VMware-vSphere/7.0/com.vmware.vsphere.monitoring.doc/GUID-D56ABFF4-4529-409C-9AA2-8D8D4E235601.html) 解决方案管理，通常情况下不应该去手动干预它。

![图片](img_001.webp)

vCLS 代理虚拟机的默认用户名是 <strong>root</strong> ，默认密码可以通过登录vCenter Shell，使用下面命令进行查看。

```bash
/usr/lib/vmware-wcp/decrypt_clustervm_pw.py
```

![图片](img_002.webp)

获取PWD后面的密码后，登录虚拟机WEB控制台，查看vCLS 代理虚拟机的系统版本。

![图片](img_003.webp)

FSVM 代理虚拟机由 [vSAN 文件服务](https://docs.vmware.com/cn/VMware-vSphere/8.0/vsan-administration/GUID-82565B82-C911-42F7-85B1-E9EF973EE90C.html)创建生成并用于管理 vSAN 数据存储中的文件共享。默认情况下，配置vSAN文件服务的时候，会在每台主机上都放置一个FSVM代理虚拟机。这些代理虚拟机由 [vSphere ESX Agent Manager](https://docs.vmware.com/cn/VMware-vSphere/7.0/com.vmware.vsphere.monitoring.doc/GUID-D56ABFF4-4529-409C-9AA2-8D8D4E235601.html) 解决方案管理，通常情况下不应该去手动干预它。

![图片](img_004.webp)

FSVM 代理虚拟机的默认用户名是 <strong>root</strong> ，默认密码是 <strong>vmware</strong> 。登录虚拟机WEB控制台，查看FSVM 代理虚拟机的系统版本。

![图片](img_005.webp)

注：当前环境是 vCenter Server 8.0 U2b（内部版本号 23319993），vSAN FSVM 版本是 8.0 U2b（内部版本号 23305546）。
