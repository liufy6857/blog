---
title: "PowerCLI 配置 NTP 服务"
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

$ntpsrv1="172.16.1.1"
$ntpsrv2="172.16.1.2"
#设置 NTP 服务器

$VMHostlist = Get-VMHost -location $selectedlocation | Sort-Object

foreach ($VMHost in $VMHostlist){
Add-VmHostNtpServer -NtpServer $ntpsrv1 -VMHost $VMHost -Confirm:$false | Out-Null
#设置单台 NTP

Add-VmHostNtpServer -NtpServer $ntpsrv1,$ntpsrv2 -VMHost $VMHost -Confirm:$false | Out-Null
#设置多台 NTP

Get-VmHostService -VMHost $VMHost | Where-Object {$_.key -eq "ntpd"} | Restart-VMHostService -Confirm:$false | Out-Null
#重启 NTP 服务

}
```
