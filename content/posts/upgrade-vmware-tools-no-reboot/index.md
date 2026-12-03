---
title: "如何在 vSphere 中不重新引导的情况下升级 VMware Tools？"
date: 2023-11-13T17:11:00
categories:
  - "virtualization"
tags: ["虚拟化", "vmtools", "升级", "虚拟机"]
params:
aliases:
  - "/posts/如何在-vsphere-中不重新引导的情况下升级-vmware-tools/"
---
重新启动生产服务器始终是一个困难而复杂的过程。如果使用“自动升级”选项从 vSphere 升级 VMware Tools，则生产服务器将在升级完成后自动重新引导。本文将介绍如何防止服务器在升级 VMware Tools 后自动重新引导。
## 操作步骤

步骤 1：选择**“自动升级”**选项。
步骤 2：在高级选项中输入以下文本：
![](img_001.webp)
```c
/s /v "/qn REBOOT=ReallySuppress"
```
第 3 步：单击**“升级”**按钮，高级选项自动升级 VMware Tools。
第 4 步：VMware Tools 升级完成后，VMware Tools 将停止并重新启动，而无需重新启动服务器。您可以从任务管理器中检查 VMware Tools 版本。
步骤 5：由于完整的升级过程需要重新启动，因此您可以安排稍后重新启动以正确完成该过程。
