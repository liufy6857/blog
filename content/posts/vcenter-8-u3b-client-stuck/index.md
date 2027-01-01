---
title: "【VMware vCenter】升级到 vCenter Server 8.0 U3b 后 vSphere Client 出现卡死和不响应等问题的解决方法。"
date: 2024-09-26T14:14:00+08:00
lastmod: 2024-09-26T14:27:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "虚拟化", "升级", "CLI"]
---

最近 VMware 发布了 [VMSA-2024-0019](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/24968) 安全通告，更新并修复了 CVE-2024-38812 和 CVE-2024-38813 编号中发现的 vCenter Server 漏洞，可能很多人都已经更新了，我也将自己的实验环境更新到了说明中所修复的版本，[vCenter Server 8.0 U3b](https://docs.vmware.com/en/VMware-vSphere/8.0/rn/vsphere-vcenter-server-80u3b-release-notes/index.html)，内部版本号 24262322。

![图片](img_001.webp)

但是，更新之后使用遇到了一些问题，登录 vCenter Server（vSphere Client）后，隔一段时间会出现“您没有查看此对象的特权或此对象已删除”的提示。

![图片](img_002.webp)

点击任何一个选项都显示同样的结果，如果你在浏览器中点击刷新 vSphere Client UI，它会一直显示转圈，并且不能正常进入 vSphere Client 管理视图。

![图片](img_003.gif)

经过一些了解，VMware 专门针对这个问题发布了一个 [KB 377734](https://knowledge.broadcom.com/external/article/377734)，解释了升级到 vCenter Server 8.0 U3b 后 vSphere Client 变得无响应的原因，是由于该发行版 Tomcat 中 <strong>RECYCLE_FACADES</strong> 的默认行为发生了变化而导致的。如果登录 vCenter Server（vSphere Client）后，长时间（1-2 小时）空闲不操作则会发生上面这种情况，VMware 会在未来的发行版本中解决此问题。

参考 KB 中的方法，临时处理过程如下：

1.使用 SSH 登录到 vCenter Server。

```bash
ssh root@vcenter-ip-or-fqdn
```

2.创建 catalina.properties 文件的备份。

```bash
cp /usr/lib/vmware-vsphere-ui/server/conf/catalina.properties /root/catalina.properties.bak
```

3.运行以下命令，在原始 catalina.properties 文件的末尾添加一行以禁用 RECYCLE_FACADES。

```bash
echo "org.apache.catalina.connector.RECYCLE_FACADES=false" >> /usr/lib/vmware-vsphere-ui/server/conf/catalina.properties
```

4.最后，重新启动 vsphere-ui 服务。

```bash
service-control --restart vsphere-ui
```

执行上述操作后，vCenter Server 使用正常。
