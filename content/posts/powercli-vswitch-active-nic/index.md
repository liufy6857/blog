---
title: "PowerCLI 配置 vSwitch 活动网卡"
date: 2026-12-21T00:00:00+08:00
lastmod: 2026-12-21T00:00:00+08:00
categories:
  - "network"
tags: ["PowerCLI", "VMware", "ESXi"]
---

```powershell
#Import-Module VMware.VimAutomation.Core
#如果使用 6.5.0 之前版本，需要先导入模块

Connect-VIServer -Server 192.168.1.1
#连接vCenter

$selectedlocation="Datacenter"
#此处可以设置 Datacenter 名称或者 Cluster 名称以限制范围

$uplink1="vmnic0"
$uplink2="vmnic2"
#指定 Uplink 网卡

$vswitch="vSwitch0"
#指定虚拟交换机名称


$VMHostlist = Get-VMHost -location $selectedlocation | Sort-Object

foreach ($VMHost in $VMHostlist){

Get-VMHost $VMHost | Get-VirtualSwitch -name $vswitch | Get-NicTeamingPolicy | Set-NicTeamingPolicy -MakeNicActive $uplink1,$uplink2

Get-VMHost $VMHost | Get-VirtualSwitch -name $vswitch | Get-NicTeamingPolicy 
}
```
