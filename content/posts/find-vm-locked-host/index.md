---
title: "查找虚拟机锁定的主机"
date: 2025-07-02T15:37:33
lastmod: 2025-07-02T15:38:23
categories:
  - "security"
tags: ["虚拟化", "esxi", "lock", "vm", "锁定"]
params:
  original_url: "https://omom.cc:4433/?p=4188"
aliases:
  - "/posts/查找虚拟机锁定的主机/"
---
```bash
[root@ESXI-160:~] 
[root@ESXI-160:~] vmfsfilelockinfo -p /vmfs/volumes/NETAPP-A200_SSD_3.8T_ISO/centos7.6-oracle19c/centos7.6-oracle19c-flat.vmdk
vmfsfilelockinfo Version 2.0
Looking for lock owners on &quot;centos7.6-oracle19c-flat.vmdk&quot;
&quot;centos7.6-oracle19c-flat.vmdk&quot; is locked in Exclusive mode by host having mac address [&#039;b4:7a:f1:75:62:78&#039;]
Trying to use information from VMFS Heartbeat


Host owning the lock on file is 10.8.1.161, lockMode : Exclusive
Total time taken : 4.402859449386597 seconds.
[root@ESXI-160:~] 
```
