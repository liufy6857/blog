---
title: "VCSA 6.0 破解 GRUB 密码并重置 root 密码"
date: 2016-04-02T11:42:44+00:00
lastmod: 2024-10-13T11:02:49+00:00
categories:
  - "virtualization"
tags: ["VCSA", "GRUB", "Linux", "root", "密码", "重置"]
aliases:
---
本文通过逐步截图介绍如何恢复 VCSA 6.0 的 root 密码，以及如何破解 GRUB 密码。VMware vCenter Server Appliance（VCSA）是一台预配置的 Linux 虚拟机，基于 SUSE Linux。如果忘记了设备的 root 密码，就需要像其他 Linux 系统一样恢复 root 密码。如果没有设置 GRUB 密码，或者知道 GRUB 密码，恢复 root 密码非常简单；如果不知道 GRUB 密码，则需要先使用 Red Hat 或 SUSE Linux DVD 重置 GRUB 密码。

### 环境与软件

- VMware vCenter Server Appliance 6.0（虚拟机）
- Red Hat Enterprise Linux 7.2 或 [CentOS 7.2](https://www.centos.org/download/) ISO

### 破解 VCSA 6.0 的 GRUB 密码

1. 关闭 VCSA 6.0 虚拟机，并在虚拟光驱中挂载 RHEL 7.2 ISO 镜像。

![将 RHEL 7.2 DVD 挂载到 VCSA 6.0 虚拟机](img_001.webp)

*图 1：将 RHEL 7.2 DVD 挂载到 VCSA 6.0 虚拟机*

2. 让虚拟机从已挂载的 RHEL 7.2 DVD 启动。可以在 BIOS 中调整启动设备顺序，使虚拟机从 DVD 启动。选择 “Troubleshooting” 后按 Enter 继续。

![从 RHEL 7.2 DVD 启动虚拟机](img_002.webp)

*图 2：从 RHEL 7.2 DVD 启动虚拟机*

3. 选择救援模式（Rescue Mode），按 Enter 继续。

![RHEL 7.2 救援模式](img_003.webp)

*图 3：RHEL 7.2 救援模式*

4. 选择 “Continue”，将 VCSA 6.0 的根文件系统以读写模式挂载到 `/mnt/sysimage` 下。RHEL 7.2 能够识别 VCSA 的根分区并将其挂载。

![选择 Continue 以读写模式挂载根文件系统](img_004.webp)

*图 4：选择 Continue，以读写模式挂载 VCSA 6.0 的根文件系统*

5. VCSA 6.0 的根文件系统已经挂载到 `/mnt/sysimage`，随后会进入可操作的 shell。

![VCSA 6.0 根文件系统已挂载到 /mnt/sysimage](img_005.webp)

*图 5：VCSA 6.0 的根文件系统已挂载到 /mnt/sysimage*

6. 进入 `/mnt/sysimage/boot` 目录并列出其中的内容。

![列出 /mnt/sysimage 目录内容](img_006.webp)

*图 6：列出 `/mnt/sysimage` 目录内容*

7. 进入 `grub` 目录并列出其中的内容。`menu.lst` 就是保存 GRUB 引导加载器密码的文件。

![列出 VCSA 6.0 中 GRUB 目录的内容](img_007.webp)

*图 7：列出 VCSA 6.0 中 GRUB 目录的内容*

8. 使用 `vi` 编辑 `menu.lst`（执行 `vi menu.lst`）。

![从 menu.lst 中删除 password 行](img_008.webp)

*图 8：从 `menu.lst` 中删除 password 行*

*使用方向键定位到 `password` 行，按 `dd` 删除整行。完成后输入 `:wq` 保存并退出。*

修改后：

![password 行已删除](img_009.webp)

*图 9：GRUB 的 password 行已删除*

9. 退出 shell（系统会自动重启）。需要从虚拟机硬件设置中移除 ISO 镜像。

![退出 shell](img_010.webp)

*图 10：退出 shell*

系统从硬盘启动后，等待出现 GRUB 菜单。此时可以看到 GRUB 已不再受密码保护。

### 重置 VCSA 6.0 的 root 密码

1. 启动 VCSA 6.0 虚拟机，在出现 GRUB 菜单时按 **Esc** 键中断启动。按 **e** 编辑启动命令。

![VCSA 6.0 的 GRUB 菜单](img_011.webp)

*图 11：VCSA 6.0 的 GRUB 菜单*

如果知道 GRUB 密码，可以按 **p** 并输入密码。如果不知道 GRUB 密码，则需要先按上述步骤清除 GRUB 密码。

2. 再次按 **e** 编辑内核启动命令。

![编辑 VCSA 6.0 的内核启动行](img_012.webp)

*图 12：编辑 VCSA 6.0 的内核启动行*

3. 追加 `init=/bin/bash`，然后按 Enter。

![设置传给内核的 shell 参数](img_013.webp)

*图 13：设置传给内核的 shell 参数*

4. 按 **b** 使用修改后的内核参数启动系统。

![按 b 使用修改后的内核参数启动](img_014.webp)

*图 14：按 b 使用修改后的内核参数启动*

5. 随后会进入类似下面的 bash shell。

![VCSA 6.0 的单用户 shell](img_015.webp)

*图 15：VCSA 6.0 的单用户 shell*

6. 为 VCSA 6.0 设置新的 root 密码。

![设置新的 root 密码](img_016.webp)

*图 16：设置新的 root 密码*

7. 使用 `exit` 命令退出 shell。

系统完成启动后，应该可以使用新的 root 密码登录。

![使用新密码成功登录](img_017.webp)

*图 17：使用新密码成功登录*

希望本文对你有所帮助。欢迎分享、评论和交流！
