---
title: "一键关闭你的VMware实验环境"
date: 2023-08-21T16:43:19
categories:
  - "virtualization"
tags: ["虚拟化", "powershell", "关机", "脚本", "虚拟机"]
params:
  original_url: "https://omom.cc:4433/?p=3033"
aliases:
  - "/posts/一键关闭你的vmware实验环境/"
---
最近我发现自己不得不经常关闭我的家庭实验室，因为天气比预期的要好，温度急剧上升。

为了加快关闭所有虚拟机（目前为 68 个）的过程，我决定敲出一个非常简单的 PowerCLI 脚本：
```powershell
# Variables
 
$esxi = &quot;esxi.mdb-lab.com&quot;
$credential = Get-Credential
 
Connect-VIServer $esxi -Credential $credential
 
Get-VM | where {$_.Powerstate -eq &quot;PoweredOn&quot;} | Shutdown-VMGuest -Confirm:$false
 
Start-Sleep -s 600
 
Stop-VMHost -Confirm:$false -Force:$true
 
Disconnect-VIserver $esxi -Confirm:$false
```
