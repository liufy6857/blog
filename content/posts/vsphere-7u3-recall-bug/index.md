---
title: "VMware vSphere 7.0 Update 3严重bug撤回发布"
date: 2021-11-23T11:03:51
categories:
  - "virtualization"
tags: ["虚拟化", "bug", "esxi", "补丁"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2165"
aliases:
  - "/posts/vmware-vsphere-7-0-update-3严重bug撤回发布/"
---
VMware发出的严重问题邮件，也请各位已经安装vSphere 7.0 Update 3、Update 3a 和 Update 3b的用户注意。
![](/blog/images/2021/11/23/RfRFdd.jpg)
主要问题来源于

[vSphere 7.0 Update 3 Critical Known Issues and Workarounds (86287)](https://kb.vmware.com/s/article/86287)

[vSphere 7.0 Update 3 Known Issues and Workarounds (86281)](https://kb.vmware.com/s/article/86281 "vSphere 7.0 Update 3 Known Issues and Workarounds (86281)")

vSphere 7.0 u3做出了比较大的改进，也带来了相关严重bug，

主要问题为：

[在VMFS6 进行thin磁盘空间回收UNMAP/TRIM时导致主机宕机PSOD（VMFS6默认开启了该功能）](https://kb.vmware.com/s/article/86100)

对策：

如果您将要使用vSphere 7.0 u3，请计划使用vSphere 7.0 u2版本，等待新版本更新后，再考虑升级。

如果您正在使用vSphere 7.0 u3，请考虑一下方案

临时解决方案：

1.esxi降级到7.0U2之前版本。

恢复到不受此问题影响的先前版本的 ESXi。
REF：https : //kb.vmware.com/s/article/1033604

or

2.临时禁用VMFS6 UNMAP/TRIM功能

注意：请查阅有关如何调整 TRIM/UNMAP 功能的操作系统文档，以全面了解操作系统特定的配置需求。注意：功能和能力可能会因操作系统特性而异，因发行版和版本而异。
例如：https://kb.vmware.com/s/article/2150591，https://www.suse.com/support/kb/doc/?id=000019447

or

3.将虚拟机thin磁盘转换为thick模式

REF：确定虚拟磁盘格式并将虚拟磁盘从精简置备格式转换为厚置备格式
https ://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vm_admin.doc/GUID-E8F50BEC-F575-4AB1-BC77-D9A13CDBDCF7.html
