---
title: "ESXi无法识别NVME磁盘的原因及解决方式"
date: 2025-12-22T15:52:50
lastmod: 2025-12-22T15:57:45
categories:
  - "storage"
tags: ["虚拟化", "esxi", "NVME", "SSD"]
params:
  original_url: "https://omom.cc:4433/?p=4418"
aliases:
  - "/posts/esxi无法识别nvme磁盘的原因及解决方式/"
---
# 4Kn 硬盘
4096 字节（4K）扇区硬盘为了通过优化数据布局来提高空间利用率，从而支持更高的硬盘容量。与硬盘驱动器一样，固态硬盘也可以格式化为不同的扇区大小。
操作系统在 4096 字节的扇区大小下提供最佳性能，许多最新设备的默认设置。一些系统和应用程序未能够充分利用 4Kn（原生 4K）硬盘，并且需要重新格式化以实现兼容性，因此在使用前需要将其重新格式化为 512 字节。
# 确认设备信息
登录服务器带外管理控制台，确认NVME磁盘硬件可以正常识别。
![](img_001.png)
登录vCenter控制台，在【存储适配器】选项中确认磁盘可以被ESXi获取到设备信息，【目标】【设备】列显示“0”这个是识别错误的磁盘记录vmhba号。
![](img_002.png)
# 第一种解决方式（推荐）
开启主机ssh服务
![](img_003.png)
执行命令，确认获取到的vmhba数量和ESXi的web控制台获取到的数量一致。
```bash
[root@localhost:~] esxcli nvme device  list
HBA Name  Status  Signature
--------  ------  ---------
vmhba3    Online  nvmeMgmt-nvmhba0
vmhba4    Online  nvmeMgmt-nvmhba1
vmhba5    Online  nvmeMgmt-nvmhba2
vmhba6    Online  nvmeMgmt-nvmhba3
[root@localhost:~]
执行命令，获取识别错误磁盘的SN号、型号。
[root@localhost:~] esxcli nvme device get -A vmhba3 | egrep &quot;Model|Serial&quot;
   Serial Number: PHLJ924100WP4P0DGN  
   Model Number: INTEL SSDPE2KX040T8                     
[root@localhost:~]
执行命令，获取NVME磁盘的namespace编号
[root@localhost:~] esxcli nvme device namespace  list -A vmhba3
Namespace ID  Status  Device Name
------------  ------  -----------
           1  Active  N/A (Unclaimed)
[root@localhost:~]
执行命令，要格式化为512字节的扇区大小，需要知道设备的Format ID。
可以看到LBAData Size: 512对应的Format ID: 0
[root@localhost:~] esxcli nvme device namespace get -A vmhba3 -n 1
Namespace Identify Info:
   Namespace Size: 0x3a3817d6 Logical Blocks
   Namespace Capacity: 0x3a3817d6 Logical Blocks
   Namespace Utilization: 0x3a3817d6 Logical Blocks
   Thin Provisioning Support: false
   Namespace Atomic Support: false
   Deallocated or Unwritten Logical Block Error Support: false
   Number of LBA Formats: 1
   LBA Format: 1
   Extended Metadata: false
   Metadata as Seperate Buffer Support: false
   Metadata as Extended Buffer Support: false
   PI Type 1 Support: false
   PI Type 2 Support: false
   PI Type 3 Support: false
   PI in First Eight Bytes of Metadata Support: false
   PI in Last Eight Bytes of Metadata Support: false
   PI Enabled Type: 0
   MetaData Location: PI Disabled
   Namespace Shared by Multiple Controllers: false
   Persist Through Power Loss Support: false
   Write Exclusive Reservation Type Support: false
   Exclusive Access Reservation Type Support: false
   Write Exclusive Registrants Only Reservation Type Support: false
   Exclusive Access Registrants Only Reservation Type Support: false
   Write Exclusive All Registrants Reservation Type Support: false
   Exclusive Access All Registrants Reservation Type Support: false
   Format Progress Indicator Support: false
   Percentage Remains to Be Formatted: 0 %
   Namespace Atomic Write Unit Normal: 0
   Namespace Atomic Write Unit Power Fail: 0
   Namespace Atomic Compare and Write Unit: 0
   Namespace Atomic Boundary Size Normal: 0
   Namespace Atomic Boundary Offset: 0
   Namespace Atomic Boundary Size Power Fail: 0
   NVM Capacity: 0x3a3817d6000
   Namespace Globally Unique Identifier: 01000000010000005cd2e45d1ceb5051
   IEEE Extended Unique Identifier: 5cd2e45d1ceb0100
   LBA Format Support: 
         Format ID: 0
         LBAData Size: 512
         Metadata Size: 0
         Relative Performance: Good performance
      
         Format ID: 1
         LBAData Size: 4096
         Metadata Size: 0
         Relative Performance: Best performance
[root@localhost:~]
执行命令，重建NVME的namespace，等待30秒左右出现Format successfully!。
[root@localhost:~] esxcli nvme device namespace format -A vmhba3 -f 0 -n 1 -m 0 -p 0 -l 0 -s 0
Format successfully!
[root@localhost:~]
命令参数解释：
   vmhba3         #对应的无法正常识别的nvme磁盘vmhba编号
   -f             #对应的&#x60;Format ID&#x60;编号
   -n             #对应的获取到的nvme磁盘的namespace编号
   -m、-p、-l、-s  #命令参数必选
```
>参考命令
https://developer.broadcom.com/xapis/esxcli-command-reference/latest/namespace/esxcli_nvme.html

重新回到vCenter的目标主机【存储适配器】选项中确认对应的vmhba号中【目标】列中出现磁盘信息
![](img_004.png)
# 第二种解决方式（不推荐）
```bash
执行命令，可以看到Format Type字段都是512字节。
[root@localhost:~] esxcli storage core device capacity list
Device                                                                Physical Blocksize  Logical Blocksize  Logical Block Count         Size  Format Type
--------------------------------------------------------------------  ------------------  -----------------  -------------------  -----------  -----------
t10.NVMe____INTEL_SSDPE2KX040T8_____________________000133F3AAE4D25C                4096                512           7814037168  3815447 MiB  512e
naa.500a07512ced9470                                                                 512                512            500118192   244198 MiB  512n
t10.NVMe____INTEL_SSDPE2KX040T8_____________________000133D314E4D25C                4096                512           7814037168  3815447 MiB  512e
naa.500a07512ced9410                                                                 512                512            500118192   244198 MiB  512n
t10.NVMe____INTEL_SSDPE2KX040T8_____________________00010BC433E4D25C                4096                512           7814037168  3815447 MiB  512e
[root@localhost:~]
```
在目标ESXi主机【高级系统设置】选择中【编辑】。
![](img_005.png)
使用筛选功能，找到Disk.Disable4knSSD值默认为1修改为0，不需要重启主机立即生效。
```bash
1  #禁用4kn SSD
0  #启用4kn SSD
```
![](img_006.png)
执行命令，修改完成后重新获取磁盘信息，可以看到多了一个4Kn SWE 格式的磁盘，此时vCenter上可以看到原来识别错误的磁盘。
关闭ESXi识别4Kn格式磁盘需要修改Disk.Disable4knSSD值为0，修改完成后需要重启主机生效。

```bash
[root@localhost:~] esxcli storage core device capacity list
Device                                                                Physical Blocksize  Logical Blocksize  Logical Block Count         Size  Format Type
--------------------------------------------------------------------  ------------------  -----------------  -------------------  -----------  -----------
t10.NVMe____INTEL_SSDPE2KX040T8_____________________000133F3AAE4D25C                4096                512           7814037168  3815447 MiB  512e
naa.500a07512ced9470                                                                 512                512            500118192   244198 MiB  512n
t10.NVMe____INTEL_SSDPE2KX040T8_____________________000133D314E4D25C                4096                512           7814037168  3815447 MiB  512e
t10.NVMe____INTEL_SSDPE2KX040T8_____________________0001ECFEE5E4D25C                4096                512           7814037168  3815447 MiB  4Kn SWE
naa.500a07512ced9410                                                                 512                512            500118192   244198 MiB  512n
t10.NVMe____INTEL_SSDPE2KX040T8_____________________00010BC433E4D25C                4096                512           7814037168  3815447 MiB  512e
[root@localhost:~]
```

# 不推荐原因

>https://techdocs.broadcom.com/cn/zh-cn/vmware-cis/vsphere/vsphere/8-0/vsphere-storage-8-0/managing-esxi-storage-devices/device-sector-formats.html
使用 4Kn 设备时，需要考虑以下注意事项：
•	ESXi
•	仅支持本地 4Kn SAS 和 SATA HDD。
•	ESXi
•	不支持 4Kn SSD 和 NVMe 设备，或 4Kn 设备作为 RDM。
•	ESXi
•	只能从具有 UEFI 的 4Kn 设备引导。
•	您可以使用 4Kn 设备来配置 coredump 分区和 coredump 文件。
•	只有 NMP 插件可声明 4Kn 设备。您不能使用 HPP 来声明这些设备。
•	通过 vSAN，您只能对 vSAN 混合阵列使用 4Kn 容量 HDD。有关信息，请参见 
•	《管理 VMware vSAN》
•	文档。
•	由于软件模拟层，4Kn 设备的性能取决于 I/O 对齐。为获得最佳性能，请运行主要发出 4K 对齐 I/O 的工作负载。
•	工作负载直接使用分散/集中 I/O (SGIO) 访问模拟的 4Kn 设备时，必须发出与 512e 磁盘兼容的 I/O。
