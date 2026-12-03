---
title: "HBA卡和万兆网卡驱动和固件查询方法"
date: 2023-05-24T15:18:12
lastmod: 2023-05-24T15:19:35
categories:
  - "storage"
tags: ["虚拟化", "esxi", "hba", "固件", "网卡", "驱动"]
params:
aliases:
  - "/posts/hba卡和万兆网卡驱动和固件查询方法/"
---

## 查看 esxi 系统下网卡信息


### 查看驱动信息


```bash
[root@G14ESXI01:~] esxcfg-nics -l   ——查看网卡接口名称
Name    PCI          Driver      Link Speed      Duplex MAC Address       MTU    Description
vmnic0  0000:28:00.2 i40en       Up   1000Mbps   Full   58:25:75:45:db:e8 1500   Intel(R) Ethernet Connection X722 for 1GbE
vmnic1  0000:28:00.3 i40en       Down 0Mbps      Half   58:25:75:45:db:e9 1500   Intel(R) Ethernet Connection X722 for 1GbE
vmnic2  0000:28:00.1 i40en       Up   10000Mbps  Full   58:25:75:45:db:e7 1500   Intel(R) Ethernet Connection X722 for 10GbE SFP+
vmnic3  0000:28:00.0 i40en       Down 0Mbps      Half   58:25:75:45:db:e6 1500   Intel(R) Ethernet Connection X722 for 10GbE SFP+
vmnic4  0000:65:00.0 ixgben      Down 0Mbps      Half   fc:1b:d1:88:4b:70 1500   Intel(R) 82599 10 Gigabit Dual Port Network Connection
vmnic5  0000:65:00.1 ixgben      Down 0Mbps      Half   fc:1b:d1:88:4b:71 1500   Intel(R) 82599 10 Gigabit Dual Port Network Connection
vmnic6  0000:63:00.0 ixgben      Down 0Mbps      Half   fc:1b:d1:88:4a:d8 1500   Intel(R) 82599 10 Gigabit Dual Port Network Connection
vmnic7  0000:63:00.1 ixgben      Down 0Mbps      Half   fc:1b:d1:88:4a:d9 1500   Intel(R) 82599 10 Gigabit Dual Port Network Connection
[root@G14ESXI01:~] localcli software vib list  | grep -i ixgben
ixgben                         1.7.1.16-1vmw.670.3.73.14320388       VMW     VMwareCertified   2020-08-25
[root@G14ESXI01:~] localcli software vib list  | grep -i i40en
i40en                          1.7.11-1OEM.670.0.0.8169922           INT     VMwareCertified   2020-08-25
[root@G14ESXI01:~]

```

### 查看固件信息


```bash
[root@G14ESXI01:~]  ethtool -i vmnic0

......
version: 1.2.3a-1vmw
firmware-version: 7.8.9
bus-info: 0000:02:04.00



```

## 查看 esxi 系统下的 HBA 卡信息


### 查看驱动信息


```bash
[root@G14ESXI01:~] esxcfg-scsidevs -a    ——查看HBA卡接口名称
vmhba0  vmw_ahci          link-n/a  sata.vmhba0                             (0000:00:17.0) Intel Corporation Lewisburg SATA AHCI Controller
vmhba1  vmw_ahci          link-n/a  sata.vmhba1                             (0000:00:11.5) Intel Corporation Lewisburg SATA AHCI Controller
vmhba2  smartpqi          link-n/a  sas.50000d1e00637c00                    (0000:25:00.0) Microsemi MSCC SmartRAID 3152-8i
vmhba3  lpfc              link-up   fc.200000109ba0306f:100000109ba0306f    (0000:44:00.0) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
vmhba4  lpfc              link-n/a  fc.200000109ba03070:100000109ba03070    (0000:44:00.1) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
vmhba5  lpfc              link-n/a  fc.200000109ba02ef3:100000109ba02ef3    (0000:a3:00.0) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
vmhba6  lpfc              link-n/a  fc.200000109ba02ef4:100000109ba02ef4    (0000:a3:00.1) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
vmhba7  lpfc              link-n/a  fc.200000109ba03093:100000109ba03093    (0000:46:00.0) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
vmhba8  lpfc              link-n/a  fc.200000109ba03094:100000109ba03094    (0000:46:00.1) Emulex Corporation Emulex LightPulse LPe16000 PCIe Fibre Channel Adapter
[root@G14ESXI01:~] localcli software vib list  | grep -i  lpfc
lpfc                           12.0.257.5-1OEM.670.0.0.8169922       EMU     VMwareCertified   2020-08-25
```

### HBA 卡固件查看

```bash
[root@G14ESXI01:~] localcli storage san fc list

FcDevice:
   Adapter: vmhba3
   Port ID: 012A00
   Node Name: 20:00:00:10:9b:a0:30:6f
   Port Name: 10:00:00:10:9b:a0:30:6f
   Speed: 16 Gbps
   Port Type: NPort
   Port State: ONLINE
   Model Description: Emulex LPe16002B-M6 PCIe 2-port 16Gb Fibre Channel Adapter
   Hardware Version: 0000000d
   OptionROM Version: 12.4.243.11
   Firmware Version: 12.4.243.11
   Driver Name: lpfc
   Error getting field DriverVersion

```
