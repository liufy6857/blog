---
title: "VMware 兼容性查询使用说明"
date: 2023-09-01T15:20:40
lastmod: 2024-01-30T11:11:16
categories:
  - "virtualization"
tags: ["虚拟化", "esxi", "VMware", "兼容性", "硬件", "网卡"]
params:
aliases:
  - "/posts/vmware-兼容性查询使用说明/"
---
## # **网卡（Network）**
---
先使用`esxcli network nic list`获取到全部网卡列表
![](img_001.png)
可用看到获取到两个网卡型号
- Ethernet Controller X710 for 10GbE SFP+
- Corporation NetXtreme BCM5720 Gigabit Ethernet

使用`vmkchdev -l | grep vmnic4`命令获取到网卡的 4 个关键参数 VID、DID、SVID、SSID。通过获取到这个 4 个参数才能在[VMware 兼容性列表网站](https://www.vmware.com/resources/compatibility/search.php)查到准确的兼容性
![](img_002.png)
0000:82:00.0 8086:1572 8086:0008 vmkernel vmnic4
0000:82:00.1 8086:1572 8086:0000 vmkernel vmnic5
0000:05:00.0 8086:1572 8086:0008 vmkernel vmnic6
0000:05:00.1 8086:1572 8086:0000 vmkernel vmnic7

```c
VID=8086
DID=1572
SVID=8086
SSID=0008
```

这四个参数可用参考[VID、DID、SID/SSID、SVID 都是些什么东西](/blog/posts/vid-did-sid-ssid-svid-explained/)文章
有了这四个参数就在[VMware 兼容性列表网站](https://www.vmware.com/resources/compatibility/search.php)查找
因为要查的网络适配器的兼容性属于 IO 类型，所以要切换到【IO Device】菜单选项。
![](img_003.webp)
此时可用把获取到的四个重要参数放入对应菜单中，如果查询出多个结果，可以填写更多的参数进行精确查找，如【品牌名称】【I/O 设备类型】
![](img_004.webp)
参数全部完成后就可以【更新并查看结果】
此时可以看到网卡的详细名称以及设备类型和能够支持的 vSphere 版本
![](img_005.webp)
进入网卡的详细界面可以看到这个兼容的驱动版本、固件版本，同时可以切换 vSphere 版本，不同的 vSphere 版本对应硬件的固件和驱动版本要求也不一样，
![](img_006.webp)

通过使用`esxcli network nic get -n vmnic4`查看网卡的驱动和固件
![](img_007.webp)
此时在 Drive Info 下可以看到需要的信息
```c
   Driver Info:
         Bus Info: 0000:05:00:1
         Driver: i40en
         Firmware Version: 6.01 0x800035b1 1.1747.0
         Version: 1.14.1.0
```
通过```vmware -v```查到当前的 vSphere 版本为 8.0U1 版本
![](img_008.webp)
至此对于网卡的兼容性差和讯完成，可以看到我目前服务器使用的驱动版本和固件版本与 ESXi 系统版本并不兼容。

## **Raid 卡**
---
通过使用`esxcli storage san sas list`获取到服务器 Raid 卡的 hba 号
![](img_009.webp)
通过使用`vmkchdev -l | grep vmhba0`获取到 VID、DID、SVID、SSID、驱动和固件版本
![](img_010.webp)
0000:03:00.0 1000:005d 1028:1f49 vmkernel vmhba0
```c
VID=1000
DID=005d
SVID=1028
SSID=1f49
```
![](img_011.webp)
![](img_012.webp)
![](img_013.webp)

### **HBA 卡**
---
使用`esxcfq-scsidevs -a`获取到主机当前使用的是 vmhba2 和 vmhb3，或者在 vCenter、主机标签、存储适配器中却确认。
![](img_014.webp)
使用`vmkchdev -l | grep vmhb2`和`vmkchedev -l | grep vmhba3`查看当前网卡的 VID、DID、SVID、SSID
![](img_015.webp)
使用`esxcli storage san fc list`查看当前 HBA 的驱动和固件版本
![](img_016.webp)
在 VMware 的[兼容性列表](https://www.vmware.com/resources/compatibility/search.php)网站中选择【IO Device】
![](img_017.webp)
在菜单中输入从主机上获取到的 VID、DID、SVID、SSID
![](img_018.webp)
更新列表查看结果，在结果中筛选出对应的 ESXi 版本
![](img_019.webp)
