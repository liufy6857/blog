---
title: "Lockdown模式"
date: 2024-08-29T16:19:13
categories:
  - "virtualization"
tags: ["虚拟化"]
params:
aliases:
  - "/posts/lockdown模式/"
---
## 启用锁定模式

针对 ESXI 主机配置，一般都是 `disabled`，即不配置。

启用锁定模式后可控制访问 ESXi 的途径：

- `disabled`: 不启用
- `normal`: 只能通过 DCUI 和 VC 访问
- `strict`: 只能通过 VC 访问

  - 方法 1：在 VMware Host Client 的 ESXi 主机上右击 > **锁定模式**
  - 方法 2：在 VC 的 ESXi 主机上右击 > **设置 > 系统 > 安全配置文件 > 锁定模式**

## 注意事项

第一个 ESXi 主机的 Lockdown 模式不能在 DCUI 下面配置（有这个选项，但是是灰色的），因为这个时候还没有加入 VC，如果误配置的 Lockdown 模式，将导致 ESXi 主机不可管理。

为了应对 strict 模式下 VC 挂了的情况，可以在 VC 的 LockDown 配置界面添加 except user。这些用户是 ESXi 主机上的，这些用户可以通过 SSH 连接到 ESXi 主机（前提是开通了 SSH）。

尽管如此，还是不建议启用 Lockdown 模式。一方面是为了防止 VC 挂掉的情况，必须引入更多的设置，另一方面，当我们在 VC 上操作有问题时，可以直接在 ESXi 的 Host Client 上操作，例如上传文件或者 ISO 镜像到 DATASTORE，又或者当 VC 挂掉时，我们需要通过 Host Client 找到 VC 虚拟机，对其进行相关操作和恢复。
