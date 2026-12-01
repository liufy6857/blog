---
title: "增加 vSphere 6.0 中 VMware vCenter Server Appliance 的磁盘空间"
date: 2020-06-10T07:08:05
categories:
  - "virtualization"
tags: ["虚拟化"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=597"
aliases:
  - "/posts/增加-vsphere-6-0-中-vmware-vcenter-server-appliance-的磁盘空间/"
---
**注意:**本知识库文章不适用于增加根 ( / ) 分区的大小，因为根分区不是 LVM，我们无法修改根 ( / ) 分区的大小

> 
确定分区对应的VMDK的磁盘方法
[vCenter Server Appliance 6.0 的 VMDK 列表 - 大小、挂载点和用途](/blog/posts/vcsa-6-vmdk-partition-list/)

- 使用 SSH 和 root 凭据登录到 vCenter Server Appliance。
- 运行以下命令以启用 Bash shell：

shell.set --enabled true
 
- 键入 shell，然后按 Enter。
- 使用以下命令确定存在磁盘空间问题的磁盘：

df -h
 
- 使用 vSphere Client 或 vSphere Web Client 找到 vCenter Server Appliance 虚拟机，并增加受影响虚拟磁盘上的磁盘空间

**注意**：如果 vCenter Server Appliance 不可访问，则直接连接到正在运行虚拟机的主机。
- 增加虚拟磁盘空间后，返回 SSH 会话，然后运行以下命令以自动展开所有增加了物理卷的逻辑卷：

vpxd_servicecfg storage lvm autogrow

增长操作成功后，您会看到类似以下内容的输出：

VC_CFG_RESULT=0
 
- 运行以下命令以确认虚拟磁盘已成功增长：

df -h

## 在 PSC 6.0 U2a 或更高版本上增加特定 VMDK 的磁盘容量

- 使用 root 凭据通过 SSH 登录到 PSC。
- 运行以下命令以启用 Bash shell：

shell.set --enabled true
 
- 键入 shell，然后按 Enter。
- 使用以下命令确定存在磁盘空间问题的磁盘：

df -h
 
- 使用 vSphere Client 或 vSphere Web Client 找到 PSC 虚拟机，并增加受影响虚拟磁盘上的磁盘空间。有关详细信息。

**注意**：如果 PSC 不可访问，则直接连接到正在运行虚拟机的主机。
- 增加虚拟磁盘空间后，返回 SSH 会话，然后运行以下命令以自动展开所有增加了物理卷的逻辑卷：

/usr/lib/applmgmt/support/scripts/lvm_cfg.sh storage lvm autogrow
 
- 运行以下命令以确认虚拟磁盘已成功增长：

df -h

> 
 [https://kb.vmware.com/s/article/1004047?lang=zh_cn](https://kb.vmware.com/s/article/1004047?lang=zh_cn) 
 增加 vSphere 6.0 中 VMware vCenter Server Appliance 的磁盘空间 (2126276) 

> 
 [https://kb.vmware.com/s/article/70643?lang=zh_cn](https://kb.vmware.com/s/article/70643?lang=zh_cn) 
 vCenter Server Appliance 6.0 的 VMDK 列表 - 大小、挂载点和用途 (70643)
