---
title: "VCSA 6.5 文件系统损坏：进入紧急模式（Emergency Mode）的修复"
date: 2017-08-02T21:15:34+02:00
lastmod: 2017-08-02T21:17:54+02:00
categories:
  - "virtualization"
tags: ["VCSA", "Linux", "VMware", "文件系统", "排错"]
aliases:
---
今天我在家庭实验室里把存储搞崩了。把 FreeNAS 修好之后，我的 vCenter Server Appliance（版本 6.5 Update 1）仍然无法启动，打开控制台后看到了下面的错误信息：

> **欢迎进入紧急模式！登录后，输入 "journalctl -xb" 查看系统日志，输入 "systemctl reboot" 重启，输入 "systemctl default" 或按 ^D 再次尝试进入默认模式。**
> **输入 root 密码进行维护**
> **（或按 Control-D 继续）：**

通常这个问题由文件系统故障引起。本文介绍如何修复文件系统，并让设备恢复正常启动。

![VCSA 6.5 控制台显示进入紧急模式](img_001.webp)

注意：在修复 VCSA 文件系统之前，请先创建快照；如果不确定自己在做什么，请向 VMware GSS 寻求支持。

打开控制台时会看到以下信息：

![VCSA 6.5 启动时的错误信息](img_002.webp)

系统提示多个服务启动失败，但最主要的原因已经滚出了屏幕，所以首先需要向上滚动（**Shift + Page Up**）：

![向上滚动查看挂载问题](img_003.webp)

第一行指出了日志文件系统的问题：**“[FAILED] Failed to start Filesystem Check on /dev/log_vg/log.”** 向下滚回底部，然后使用 VCSA 的 root 密码登录。（如果忘记了 root 密码，可以参考 [vSphere 6.5 组件密码恢复：vCenter SSO 与 ESXi](https://www.virten.net/2017/01/vsphere-6-5-component-password-recovery-vcenter-sso-and-esxi/) 一文。）

使用 `# df -h` 确认没有文件系统已满，并将输出与文件系统表（`# cat /etc/fstab`）进行对比。可以看到，`df -h` 的输出中缺少了 `/storage/log` 文件系统：

![df -h 输出中缺少 /storage/log](img_004.webp)

因此，正如最初的错误信息所示，`/dev/log_vg/log` 设备存在问题。下一步是执行文件系统检查。使用 `-y` 选项自动修复所有问题，或者对每个错误手动输入 `y`：

```
# e2fsck -y /dev/log_vg/log
```

![正在检查并修复文件系统](img_005.webp)

所有错误修复完成后，重启 vCenter Server Appliance：

```
# reboot -f
```

现在它应该可以正常启动了。
