---
title: "重置 vCenter Server Appliance root 密码"
date: 2023-05-25T12:13:06
categories:
  - "security"
tags: ["虚拟化", "root", "vCenter", "vcsa", "密码", "重置"]
params:
  original_url: "https://omom.cc:4433/?p=2857"
aliases:
  - "/posts/重置-vcenter-server-appliance-root-密码/"
---
您如何重设密码
重置 vCSA root 密码非常简单。请注意，您需要事先使用 vCSA 为您的 VM 制作快照或备份。请不要忽略这一步！如果出现问题，您将始终拥有 VM 的副本。
1. 备份后重启 vCSA VM。
![](img_001.jpg)
2. 操作系统启动后按E以打开 GNU GRUB 菜单。
3. 在以“ linux”/”$photon_linux”开头的行中键入以下命令（它跟在setparams 'Photon' one 之后）
`rw init=/bin/bash`
![](img_002.jpg)
4. 按 F10 继续加载 Photon OS。
![](img_003.jpg)
5. 然后，键入passwd设置新密码。
6. 输入两次新的 root 密码。
7. 使用以下命令卸载操作系统：
`umount /`
8. 使用 reboot -f 重新启动 vCSA 6.7U2 VM 。
![](img_004.jpg)
9. 确保您可以使用新密码访问 vCSA。如果有什么不对劲，回到原点。
10.如果一切正常，请删除您一开始所做的备份，以免系统意外回滚。
