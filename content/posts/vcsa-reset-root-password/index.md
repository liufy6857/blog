---
title: "忘记VCSA的root密码和administrator@vsphere.local密码"
date: 2023-05-24T16:41:22
lastmod: 2023-05-24T16:44:57
categories:
  - "security"
tags: ["虚拟化", "root", "vCenter", "vcsa", "密码", "重置"]
params:
aliases:
  - "/posts/忘记vcsa的root密码和administrator-vsphere-local密码/"
---
## 忘记 root 密码
可以找到 vCenter 所在的主机打开 vCenter 的控制台，开启 shell 或者 ssh
```c
Command> shell #进入shell
Shell access is granted to root
root@photon-machine [ ~ ]# passwd #修改root密码
New password:
Retype new password:
passwd: password updated successfully
```
## 忘记 vCenter 的 administrator@vsphere.loca(SSO)密码
```c
root@photon-machine# cd /usr/lib/vmware-vmdir/bin
root@photon-machine# ./vdcadmintool
==================
Please select:

exit
Test LDAP connectivity
Force start replication cycle
Reset account password
Set log level and mask
Set vmdir state
Get vmdir state
Get vmdir log level and mask
3 #选择3重置密码
Please enter account UPN : administrator@vsphere.local #administrator域名
New password is -
i'dH/yDt+ZU\6RNT~; #系统生成的密码

==================
==================
Please select:

exit
Test LDAP connectivity
Force start replication cycle
Reset account password
Set log level and mask
Set vmdir state
Get vmdir state
Get vmdir log level and mask
0 #退出
```
登陆 vCenter，修改密码为自己的密码即可。
![](img_001.webp)
![](img_002.webp)
